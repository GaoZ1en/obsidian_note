import { mkdir, mkdtemp, writeFile } from "node:fs/promises";
import { homedir } from "node:os";
import { join } from "node:path";
import type { CallToolResult } from "@modelcontextprotocol/sdk/types.js";
import { formatMathResult, readableArtifact } from "./math-format.js";
import { ProcessTreeError } from "./process-tree.js";

const MAX_INLINE_CHARS = 4096;

export const rawOutputProperty = {
  type: "boolean",
  description:
    "Return the original machine-readable response instead of the default readable view. Normally read the saved full result when more detail is needed; default false.",
};

export function rawOutputArgument(value: unknown): boolean {
  if (value === undefined) return false;
  if (typeof value !== "boolean") throw new Error("rawOutput must be a boolean.");
  return value;
}

export function processFailure(error: unknown): Record<string, unknown> {
  return {
    ok: false,
    error: error instanceof Error ? error.message : String(error),
    ...(error instanceof ProcessTreeError
      ? { failureKind: error.kind, stdout: error.stdout, stderr: error.stderr }
      : {}),
  };
}

// The formatter also accepts the JSON text mirror used by DSH's MCP bridge.
// Make that mirror for display only; the archived response stays unmodified.
function forDisplay(original: CallToolResult): CallToolResult {
  if (original.structuredContent && original.content.length === 0) {
    return {
      ...original,
      content: [{ type: "text", text: JSON.stringify(original.structuredContent) }],
    };
  }
  return original;
}

function prefix(text: string, length: number): string {
  let end = Math.max(0, Math.min(text.length, length));
  if (/^[\uDC00-\uDFFF]$/.test(text.charAt(end)) && /^[\uD800-\uDBFF]$/.test(text.charAt(end - 1))) end--;
  return text.slice(0, end);
}

function clipped(text: string, limit: number): string {
  if (text.length <= limit) return text;
  const marker = (omitted: number) => `… [display omitted ${omitted} chars]`;
  const kept = prefix(text, limit - marker(text.length).length);
  return kept + marker(text.length - kept.length);
}

function transportFailure(original: CallToolResult, limit: number): string | null {
  const payload = original.structuredContent;
  if (payload?.ok !== false || typeof payload.error !== "string") return null;
  const fields = ["error", "failureKind", "stdout", "stderr"]
    .filter((key) => typeof payload[key] === "string" && payload[key] !== "")
    .map((key) => ({ key, value: payload[key] as string }));
  const render = (valueLimit: number) => [
    "Execution failed",
    ...fields.map(({ key, value }) => `${key}: ${clipped(value, valueLimit).replace(/\n/g, "\n  ")}`),
  ].join("\n");
  if (render(Infinity).length <= limit) return render(Infinity);
  let low = 48;
  let high = limit;
  if (render(low).length > limit) return null;
  while (low < high) {
    const mid = Math.ceil((low + high) / 2);
    if (render(mid).length <= limit) low = mid;
    else high = mid - 1;
  }
  return render(low);
}

/** Archive the exact MCP envelope before replacing only its displayed form.
 * Failed evaluations use the same presentation and retain their error status.
 * Explicit raw callers and archive failures retain the complete old response. */
export async function presentResult(
  toolName: string,
  original: CallToolResult,
  rawOutput = false,
  requestArguments: Record<string, unknown> = {},
): Promise<CallToolResult> {
  if (rawOutput) return original;
  const display = forDisplay(original);
  const preview = (budget: number) => formatMathResult(toolName, display, budget)?.text
    ?? transportFailure(original, budget);
  if (preview(MAX_INLINE_CHARS) === null) return original;

  try {
    const root = process.env.MCP_RESULTS_DIR ?? join(homedir(), ".codex", "mcp-results");
    await mkdir(root, { recursive: true, mode: 0o700 });
    const basename = toolName.replace(/[^a-zA-Z0-9_-]/g, "_").slice(0, 80) || "tool";
    const directory = await mkdtemp(join(root, `${basename}-`));
    const rawPath = join(directory, "result.json");
    const readablePath = join(directory, "result.txt");
    const readable = transportFailure(original, Infinity) ?? readableArtifact(toolName, display);
    await writeFile(rawPath, JSON.stringify(original, null, 2) + "\n", { mode: 0o600, flag: "wx" });
    await writeFile(join(directory, "request.json"), JSON.stringify({ tool: toolName, arguments: requestArguments }, null, 2) + "\n", { mode: 0o600, flag: "wx" });
    await writeFile(readablePath, readable, { mode: 0o600, flag: "wx" });
    const references = `\n\nFull readable result: ${readablePath}\nOriginal response: ${rawPath}\nRead the readable file for details; use the JSON for exact data.`;
    const text = preview(MAX_INLINE_CHARS - references.length);
    if (text === null) return original;

    return {
      content: [{ type: "text", text: text + references }],
      ...(original.structuredContent
        ? { structuredContent: { ok: original.structuredContent.ok } }
        : {}),
      ...(original.isError === true || original.structuredContent?.ok === false
        ? { isError: true }
        : {}),
    };
  } catch (error) {
    console.error("Could not save the full MCP result; preserving the original response:", error instanceof Error ? error.message : String(error));
    return original;
  }
}
