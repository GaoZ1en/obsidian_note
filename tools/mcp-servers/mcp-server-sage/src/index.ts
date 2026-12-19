#!/usr/bin/env node

import { createHash, randomUUID } from "node:crypto";
import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { CallToolRequestSchema, ListToolsRequestSchema } from "@modelcontextprotocol/sdk/types.js";
import { runProcessTree, terminateAllProcessTrees } from "./process-tree.js";
import { presentResult, processFailure, rawOutputArgument, rawOutputProperty } from "./result-output.js";

const SAGE_COMMAND = process.env.SAGE_COMMAND ?? "/usr/local/bin/sage";
const DEFAULT_TIMEOUT_MS = 120_000;
const MAX_TIMEOUT_MS = 10 * 60_000;
const DEFAULT_MAX_OUTPUT_CHARS = 20_000;
const MAX_OUTPUT_CHARS = 1_000_000;
const MAX_BUFFER = 20 * 1024 * 1024;

type CheckInput = { label: string; condition: string };

function optionalString(value: unknown): string | undefined {
  return typeof value === "string" && value.trim().length > 0 ? value : undefined;
}

function timeoutArgument(value: unknown): number {
  if (value === undefined) return DEFAULT_TIMEOUT_MS;
  if (typeof value !== "number" || !Number.isFinite(value)) {
    throw new Error("timeoutMs must be a finite number.");
  }
  return Math.max(1_000, Math.min(Math.trunc(value), MAX_TIMEOUT_MS));
}

function maxOutputArgument(value: unknown): number {
  if (value === undefined) return DEFAULT_MAX_OUTPUT_CHARS;
  if (typeof value !== "number" || !Number.isFinite(value)) {
    throw new Error("maxOutputChars must be a finite number.");
  }
  return Math.max(64, Math.min(Math.trunc(value), MAX_OUTPUT_CHARS));
}

function checksArgument(value: unknown): CheckInput[] {
  if (!Array.isArray(value) || value.length === 0) {
    throw new Error("checks must contain at least one labelled condition.");
  }
  return value.map((item, index) => {
    if (typeof item !== "object" || item === null) {
      throw new Error(`checks[${index}] must be an object.`);
    }
    const record = item as Record<string, unknown>;
    const label = optionalString(record.label);
    const condition = optionalString(record.condition);
    if (!label || !condition) {
      throw new Error(`checks[${index}] requires non-empty label and condition strings.`);
    }
    return { label, condition };
  });
}

function sha256(text: string): string {
  return createHash("sha256").update(text).digest("hex");
}

const sageVersionPromise = runProcessTree(SAGE_COMMAND, ["-v"], {
  timeoutMs: 30_000,
  maxBuffer: 1024 * 1024,
}).then(({ stdout, stderr }) => `${stdout}${stderr}`.trim()).catch((error) =>
  `Unavailable: ${error instanceof Error ? error.message : String(error)}`,
);

function pythonPayload(config: Record<string, unknown>, marker: string): string {
  const encoded = Buffer.from(JSON.stringify(config), "utf8").toString("base64");
  return `
import ast, base64, contextlib, hashlib, io, json, traceback, warnings
from sage.repl.preparse import preparse

_cfg = json.loads(base64.b64decode(${JSON.stringify(encoded)}).decode("utf-8"))
_limit = _cfg["maxOutputChars"]

def _clip(value):
    text = value if isinstance(value, str) else repr(value)
    return {
        "text": text[:_limit],
        "truncated": len(text) > _limit,
        "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
    }

def _error(exc):
    summary = "".join(traceback.format_exception_only(type(exc), exc)).strip()
    detail = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__, limit=8)).strip()
    summary_clip = _clip(summary)
    clipped = _clip(detail)
    return {"type": type(exc).__module__ + "." + type(exc).__qualname__, "message": summary_clip["text"],
            "messageTruncated": summary_clip["truncated"], "messageSha256": summary_clip["sha256"],
            "traceback": clipped["text"], "tracebackTruncated": clipped["truncated"],
            "tracebackSha256": clipped["sha256"]}

def _execute(code, namespace):
    tree = ast.parse(preparse(code), mode="exec")
    if tree.body and isinstance(tree.body[-1], ast.Expr):
        prefix = ast.Module(body=tree.body[:-1], type_ignores=[])
        ast.fix_missing_locations(prefix)
        exec(compile(prefix, "<sage-mcp>", "exec"), namespace)
        expression = ast.Expression(body=tree.body[-1].value)
        ast.fix_missing_locations(expression)
        return eval(compile(expression, "<sage-mcp>", "eval"), namespace)
    exec(compile(tree, "<sage-mcp>", "exec"), namespace)
    return None

_namespace = dict(globals())
_namespace["__name__"] = "__main__"
_stdout = io.StringIO()
_stderr = io.StringIO()
_caught = []
_payload = {"mode": _cfg["mode"], "ok": True}

with contextlib.redirect_stdout(_stdout), contextlib.redirect_stderr(_stderr), warnings.catch_warnings(record=True) as _caught:
    warnings.simplefilter("always")
    if _cfg["mode"] == "run":
        try:
            _value = _execute(_cfg["code"], _namespace)
            _result = _clip(repr(_value))
            _payload.update({"result": _result["text"], "resultType": type(_value).__module__ + "." + type(_value).__qualname__,
                             "truncated": _result["truncated"], "resultSha256": _result["sha256"], "error": None})
        except BaseException as _exc:
            _payload.update({"ok": False, "result": "", "resultType": "", "truncated": False,
                             "resultSha256": hashlib.sha256(b"").hexdigest(), "error": _error(_exc)})
    else:
        _setup_error = None
        try:
            _execute(_cfg.get("setup", ""), _namespace)
        except BaseException as _exc:
            _setup_error = _error(_exc)
        _results = []
        for _check in _cfg["checks"]:
            if _setup_error is not None:
                _results.append({"label": _check["label"], "status": "error", "value": "", "valueType": "", "truncated": False,
                                 "valueSha256": hashlib.sha256(b"").hexdigest(), "error": _setup_error})
                continue
            try:
                _value = eval(compile(ast.parse(preparse(_check["condition"]), mode="eval"), "<sage-check>", "eval"), _namespace)
                _result = _clip(repr(_value))
                _status = "passed" if _value is True else "failed" if _value is False else "non_boolean"
                _results.append({"label": _check["label"], "status": _status, "value": _result["text"],
                                 "valueType": type(_value).__module__ + "." + type(_value).__qualname__,
                                 "truncated": _result["truncated"], "valueSha256": _result["sha256"], "error": None})
            except BaseException as _exc:
                _results.append({"label": _check["label"], "status": "error", "value": "", "valueType": "", "truncated": False,
                                 "valueSha256": hashlib.sha256(b"").hexdigest(), "error": _error(_exc)})
        _statuses = [_item["status"] for _item in _results]
        _payload.update({"ok": _setup_error is None and "error" not in _statuses,
                         "allPassed": bool(_results) and all(_status == "passed" for _status in _statuses),
                         "setupError": _setup_error, "checks": _results})

_stdout_clip = _clip(_stdout.getvalue())
_stderr_clip = _clip(_stderr.getvalue())
_warning_results = []
for _w in _caught[:100]:
    _warning_clip = _clip(str(_w.message))
    _warning_results.append({"category": _w.category.__module__ + "." + _w.category.__qualname__,
                             "message": _warning_clip["text"], "truncated": _warning_clip["truncated"],
                             "sha256": _warning_clip["sha256"]})
_payload.update({
    "stdout": _stdout_clip["text"], "stdoutTruncated": _stdout_clip["truncated"], "stdoutSha256": _stdout_clip["sha256"],
    "stderr": _stderr_clip["text"], "stderrTruncated": _stderr_clip["truncated"], "stderrSha256": _stderr_clip["sha256"],
    "warnings": _warning_results, "warningsTruncated": len(_caught) > 100,
})
print(${JSON.stringify(marker + "_BEGIN")})
print(json.dumps(_payload, separators=(",", ":"), ensure_ascii=False))
print(${JSON.stringify(marker + "_END")})
`;
}

function extractPayload(stdout: string, marker: string): Record<string, unknown> {
  const begin = `${marker}_BEGIN`;
  const end = `${marker}_END`;
  const beginIndex = stdout.indexOf(begin);
  const endIndex = stdout.indexOf(end);
  if (beginIndex < 0 || endIndex < 0 || endIndex < beginIndex) {
    throw new Error("Sage evaluation ended without a structured payload.");
  }
  const parsed: unknown = JSON.parse(stdout.slice(beginIndex + begin.length, endIndex).trim());
  if (typeof parsed !== "object" || parsed === null || Array.isArray(parsed)) {
    throw new Error("Sage evaluation returned a non-object payload.");
  }
  return parsed as Record<string, unknown>;
}

async function runPayload(
  config: Record<string, unknown>,
  timeoutMs: number,
  signal?: AbortSignal,
): Promise<Record<string, unknown>> {
  const marker = `SAGE_MCP_${randomUUID().replaceAll("-", "_")}`;
  const startedAt = performance.now();
  const [{ stdout, stderr }, sageVersion] = await Promise.all([
    runProcessTree(SAGE_COMMAND, ["--nodotsage", "-c", pythonPayload(config, marker)], {
      timeoutMs,
      maxBuffer: MAX_BUFFER,
      signal,
    }),
    sageVersionPromise,
  ]);
  const payload = extractPayload(stdout, marker);
  payload.sageVersion = sageVersion;
  payload.elapsedMs = Math.round(performance.now() - startedAt);
  payload.transportStderr = stderr.trim() === "" ? [] : stderr.trim().split(/\r?\n/);
  return payload;
}

async function sageRun(args: Record<string, unknown>, signal?: AbortSignal): Promise<Record<string, unknown>> {
  const code = optionalString(args.code);
  if (!code) throw new Error("sage_run requires a non-empty code string.");
  const timeoutMs = timeoutArgument(args.timeoutMs);
  return runPayload({ mode: "run", code, codeSha256: sha256(code), maxOutputChars: maxOutputArgument(args.maxOutputChars) }, timeoutMs, signal)
    .then((payload) => ({ ...payload, codeSha256: sha256(code) }));
}

async function sageVerifyChecks(args: Record<string, unknown>, signal?: AbortSignal): Promise<Record<string, unknown>> {
  const setup = typeof args.setup === "string" ? args.setup : "";
  const checks = checksArgument(args.checks);
  const timeoutMs = timeoutArgument(args.timeoutMs);
  return runPayload({ mode: "verify", setup, checks, codeSha256: sha256(`${setup}\n${JSON.stringify(checks)}`), maxOutputChars: maxOutputArgument(args.maxOutputChars) }, timeoutMs, signal)
    .then((payload) => ({ ...payload, codeSha256: sha256(`${setup}\n${JSON.stringify(checks)}`) }));
}

const commonInputProperties = {
  rawOutput: rawOutputProperty,
  timeoutMs: { type: "number", description: "Execution timeout in milliseconds, clamped to 1 second through 10 minutes." },
  maxOutputChars: { type: "number", description: "Maximum characters retained for each result, stream, or traceback; defaults to 20000." },
};

const server = new Server({ name: "mcp-server-sage", version: "0.2.0" }, { capabilities: { tools: {} } });

server.setRequestHandler(ListToolsRequestSchema, async () => ({ tools: [
  {
    name: "sage_run",
    description: "Run self-contained SageMath/Python code in a fresh --nodotsage process. Returns a readable result and saved full-response paths; no definitions persist between calls.",
    inputSchema: { type: "object", properties: { code: { type: "string", description: "Self-contained SageMath/Python code." }, ...commonInputProperties }, required: ["code"] },
    outputSchema: { type: "object", properties: { ok: { type: "boolean" }, result: { type: "string" }, resultType: { type: "string" }, truncated: { type: "boolean" } }, required: ["ok"] },
  },
  {
    name: "sage_verify_checks",
    description: "Evaluate labelled Sage conditions and report passed, failed, non_boolean, or error without adding simplification or coercion rules. Returns readable outcomes; full responses are saved to files.",
    inputSchema: { type: "object", properties: {
      setup: { type: "string", description: "Self-contained setup defining rings, groups, characters, bases, ranks, and conventions." },
      checks: { type: "array", items: { type: "object", properties: { label: { type: "string" }, condition: { type: "string" } }, required: ["label", "condition"] }, description: "Labelled expressions that must evaluate to the exact Python booleans True or False." },
      ...commonInputProperties,
    }, required: ["checks"] },
    outputSchema: { type: "object", properties: { ok: { type: "boolean" }, allPassed: { type: "boolean" }, checks: { type: "array" } }, required: ["ok"] },
  },
] }));

function structuredError(error: unknown): Record<string, unknown> {
  return processFailure(error);
}

server.setRequestHandler(CallToolRequestSchema, async (request, extra) => {
  const args = request.params.arguments ?? {};
  try {
    const rawOutput = rawOutputArgument(args.rawOutput);
    let structuredContent: Record<string, unknown>;
    if (request.params.name === "sage_run") structuredContent = await sageRun(args, extra.signal);
    else if (request.params.name === "sage_verify_checks") structuredContent = await sageVerifyChecks(args, extra.signal);
    else throw new Error(`Unknown tool: ${request.params.name}`);
    return presentResult(request.params.name, { content: [], structuredContent, isError: structuredContent.ok !== true }, rawOutput, args);
  } catch (error) {
    return presentResult(request.params.name, { content: [], structuredContent: structuredError(error), isError: true }, args.rawOutput === true, args);
  }
});

async function main(): Promise<void> {
  const transport = new StdioServerTransport();
  server.onclose = () => { void terminateAllProcessTrees(); };
  await server.connect(transport);
}

let shuttingDown = false;
async function shutdown(exitCode: number): Promise<void> {
  if (shuttingDown) return;
  shuttingDown = true;
  await terminateAllProcessTrees();
  try { await server.close(); } finally { process.exit(exitCode); }
}
process.once("SIGINT", () => { void shutdown(0); });
process.once("SIGTERM", () => { void shutdown(0); });
main().catch((error) => {
  console.error("Fatal error in SageMath MCP server:", error);
  void shutdown(1);
});
