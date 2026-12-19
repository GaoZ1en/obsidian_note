import assert from "node:assert/strict";
import { after, before, test } from "node:test";
import { mkdtemp, readFile, rm, stat, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { presentResult, processFailure, rawOutputArgument } from "../build/result-output.js";
import { ProcessTreeError } from "../build/process-tree.js";

let resultRoot;
let oldRoot;
before(async () => {
  resultRoot = await mkdtemp(join(tmpdir(), "mcp-readable-test-"));
  oldRoot = process.env.MCP_RESULTS_DIR;
  process.env.MCP_RESULTS_DIR = resultRoot;
});
after(async () => {
  if (oldRoot === undefined) delete process.env.MCP_RESULTS_DIR;
  else process.env.MCP_RESULTS_DIR = oldRoot;
  await rm(resultRoot, { recursive: true, force: true });
});

const hash = "a".repeat(64);
const sage = (overrides = {}) => ({
  content: [],
  structuredContent: {
    mode: "run", ok: true, result: "4", resultType: "sage.rings.integer.Integer",
    truncated: false, resultSha256: hash, error: null,
    stdout: "", stdoutTruncated: false, stdoutSha256: hash,
    stderr: "", stderrTruncated: false, stderrSha256: hash,
    warnings: [], warningsTruncated: false, transportStderr: [], codeSha256: hash,
    ...overrides,
  },
});

function textOf(result) {
  assert.equal(result.content.length, 1);
  return result.content[0].text;
}
function artifactPath(text, label) {
  const match = text.match(new RegExp(`^${label}: (.+)$`, "m"));
  assert.ok(match, text);
  return match[1];
}

test("default output is readable, archives the exact response and does not expose hashes", async () => {
  const original = sage();
  const before = structuredClone(original);
  const args = { code: "2 + 2", timeoutMs: 5000, maxOutputChars: 500 };
  const result = await presentResult("sage_run", original, false, args);
  const text = textOf(result);
  assert.match(text, /Sage run; ok=true\nresult: 4/);
  assert.doesNotMatch(JSON.stringify(result), /[a-f0-9]{64}|Sha256|stdoutTruncated|structuredContent.*resultType/);
  assert.deepEqual(result.structuredContent, { ok: true });
  assert.deepEqual(original, before);
  const rawPath = artifactPath(text, "Original response");
  const viewPath = artifactPath(text, "Full readable result");
  assert.deepEqual(JSON.parse(await readFile(rawPath, "utf8")), original);
  assert.deepEqual(JSON.parse(await readFile(join(dirname(rawPath), "request.json"), "utf8")), { tool: "sage_run", arguments: args });
  assert.match(await readFile(viewPath, "utf8"), /result: 4/);
  assert.equal((await stat(rawPath)).mode & 0o777, 0o600);
  assert.equal((await stat(viewPath)).mode & 0o777, 0o600);
});

test("failed calculations keep their error, traceback and warning but hide metadata hashes", async () => {
  const original = sage({
    ok: false, result: "", error: {
      type: "builtins.ValueError", message: "bad input", messageSha256: hash,
      traceback: "line 1\nValueError: bad input", tracebackSha256: hash,
    }, warnings: [{ category: "Warning", message: "check the domain", sha256: hash }],
  });
  original.isError = true;
  const result = await presentResult("sage_run", original);
  const text = textOf(result);
  assert.equal(result.isError, true);
  assert.deepEqual(result.structuredContent, { ok: false });
  for (const expected of ["bad input", "ValueError", "line 1", "check the domain"]) assert.ok(text.includes(expected));
  assert.doesNotMatch(text, /Sha256|[a-f0-9]{64}/);
  assert.deepEqual(JSON.parse(await readFile(artifactPath(text, "Original response"), "utf8")), original);
});

test("large responses keep diagnostics inline and retain every result in the readable file", async () => {
  const original = sage({
    result: "😀".repeat(10000), stdout: "partial stdout", stderr: "important stderr",
    warnings: [{ category: "Warning", message: "DO NOT LOSE THIS WARNING", sha256: hash }],
    truncated: true,
  });
  const result = await presentResult("sage_run", original);
  const text = textOf(result);
  assert.ok(text.length <= 4096);
  for (const expected of ["Upstream truncated: true", "display omitted", "important stderr", "DO NOT LOSE THIS WARNING"]) assert.ok(text.includes(expected), expected);
  const view = await readFile(artifactPath(text, "Full readable result"), "utf8");
  assert.equal([...view].filter(char => char === "😀").length, 10000);
  assert.doesNotMatch(view, /display omitted/);
});

test("Mathematica removes the code echo while keeping Wolfram diagnostic text", async () => {
  const original = { content: [{ type: "text", text: 'Mathematica code executed:\n```wl\nPrint["secret echo"]; 1/0\n```\n\nOutput:\nPower::infy: Infinite expression.\nComplexInfinity' }] };
  const result = await presentResult("evaluate_mathematica", original);
  assert.match(textOf(result), /Power::infy.*\nComplexInfinity/);
  assert.doesNotMatch(textOf(result), /secret echo|Mathematica code executed/);
  assert.deepEqual(JSON.parse(await readFile(artifactPath(textOf(result), "Original response"), "utf8")), original);
});

test("xAct zero-with-message and nonzero outcomes retain their exact status and warning", async () => {
  const original = { content: [], structuredContent: {
    ok: true, allZero: false, profile: "core", pipeline: "none",
    checks: [
      { label: "zero with diagnostic", status: "zero", finalResidual: "0", messages: ["Part::partw"], finalResidualSha256: hash },
      { label: "nonzero", status: "nonzero_normal_form", finalResidual: "x", messages: [] },
    ],
  } };
  const result = await presentResult("xact_verify_residuals", original);
  for (const expected of ["allZero=false", "zero with diagnostic: zero", "Part::partw", "nonzero: nonzero_normal_form"]) assert.ok(textOf(result).includes(expected), expected);
  assert.doesNotMatch(textOf(result), /Sha256|[a-f0-9]{64}/);
});

test("timeout and cancellation errors preserve partial process output", async () => {
  for (const kind of ["timeout", "aborted"]) {
    const details = processFailure(new ProcessTreeError("interrupted", kind, "completed first step", "useful diagnostic"));
    const original = { content: [], structuredContent: details, isError: true };
    const result = await presentResult("sage_run", original);
    assert.equal(result.isError, true);
    for (const expected of [kind, "completed first step", "useful diagnostic"]) assert.ok(textOf(result).includes(expected));
    assert.deepEqual(JSON.parse(await readFile(artifactPath(textOf(result), "Original response"), "utf8")), original);
  }
});

test("rawOutput preserves the original envelope and rejects non-boolean flags", async () => {
  const original = sage();
  assert.equal(await presentResult("sage_run", original, true), original);
  assert.equal(rawOutputArgument(undefined), false);
  assert.equal(rawOutputArgument(false), false);
  assert.equal(rawOutputArgument(true), true);
  for (const value of ["true", 1, null]) assert.throws(() => rawOutputArgument(value), /boolean/);
});

test("archive failures preserve the original response instead of losing computation data", async () => {
  const notDirectory = join(resultRoot, "file-not-directory");
  await writeFile(notDirectory, "test");
  process.env.MCP_RESULTS_DIR = notDirectory;
  const oldError = console.error;
  const warnings = [];
  console.error = (...args) => warnings.push(args);
  try {
    const original = sage();
    assert.equal(await presentResult("sage_run", original), original);
    assert.equal(warnings.length, 1);
  } finally {
    console.error = oldError;
    process.env.MCP_RESULTS_DIR = resultRoot;
  }
});
