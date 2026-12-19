import assert from "node:assert/strict";
import { after, before, test } from "node:test";
import { mkdtemp, readFile, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";

const packageInfo = JSON.parse(await readFile(new URL("../package.json", import.meta.url), "utf8"));
const kind = packageInfo.name.replace("mcp-server-", "");
const name = kind === "mathematica" ? "evaluate_mathematica" : `${kind}_run`;
const normalCode = kind === "sage" ? "print('actual kernel output')\n2 + 2" : 'Print["actual kernel output"]; 2 + 2';
const failureCode = kind === "sage" ? "print('before failure')\n1/0"
  : kind === "xact" ? "Part[{1}, 2]" : 'Print["before process exit"]; Quit[3]';
let client;
let resultRoot;

before(async () => {
  resultRoot = await mkdtemp(join(tmpdir(), `mcp-${kind}-integration-`));
  const transport = new StdioClientTransport({
    command: process.execPath,
    args: [new URL("../build/index.js", import.meta.url).pathname],
    cwd: new URL("..", import.meta.url).pathname,
    env: { MCP_RESULTS_DIR: resultRoot },
    stderr: "pipe",
  });
  client = new Client({ name: "readable-output-integration", version: "1.0.0" });
  await client.connect(transport);
});

after(async () => {
  await client?.close();
  if (resultRoot) await rm(resultRoot, { recursive: true, force: true });
});

function textOf(result) {
  assert.equal(result.content.length, 1);
  return result.content[0].text;
}
async function originalOf(result) {
  const path = textOf(result).match(/^Original response: (.+)$/m)?.[1];
  assert.ok(path, textOf(result));
  return JSON.parse(await readFile(path, "utf8"));
}

test("a real kernel returns readable output by default and archives the full response", { timeout: 40_000 }, async () => {
  const result = await client.callTool({ name, arguments: { code: normalCode } });
  const text = textOf(result);
  assert.notEqual(result.isError, true);
  assert.ok(text.includes("4"), text);
  assert.doesNotMatch(JSON.stringify(result), /Sha256|[a-f0-9]{64}|Mathematica code executed/);
  assert.ok(text.length <= 4096);
  const original = await originalOf(result);
  const rawPath = text.match(/^Original response: (.+)$/m)[1];
  const request = JSON.parse(await readFile(join(dirname(rawPath), "request.json"), "utf8"));
  assert.equal(request.tool, name);
  assert.equal(request.arguments.code, normalCode);
  if (kind === "mathematica") {
    assert.match(original.content[0].text, /Mathematica code executed/);
    assert.match(original.content[0].text, /actual kernel output/);
    assert.match(text, /actual kernel output/);
  } else {
    assert.deepEqual(result.structuredContent, { ok: true });
    assert.equal(original.structuredContent.result, "4");
    assert.match(original.structuredContent.resultSha256, /^[0-9a-f]{64}$/);
  }
});

test("a real failure remains an error in the readable response and its original data is available", { timeout: 40_000 }, async () => {
  const result = await client.callTool({ name, arguments: { code: failureCode } });
  const text = textOf(result);
  assert.equal(result.isError, true, text);
  assert.doesNotMatch(JSON.stringify(result), /Sha256|[a-f0-9]{64}/);
  const original = await originalOf(result);
  if (kind === "sage") {
    assert.match(text, /ZeroDivisionError/);
    assert.match(text, /before failure/);
    assert.equal(original.structuredContent.ok, false);
  } else if (kind === "xact") {
    assert.match(text, /Part/);
    assert.equal(original.structuredContent.ok, false);
  } else {
    assert.match(text, /before process exit/);
    assert.match(text, /code 3/);
    assert.equal(original.isError, true);
  }
});

test("rawOutput explicitly retains the previous machine-readable response", { timeout: 40_000 }, async () => {
  const result = await client.callTool({ name, arguments: { code: normalCode, rawOutput: true } });
  if (kind === "mathematica") {
    assert.match(textOf(result), /Mathematica code executed/);
  } else {
    assert.deepEqual(result.content, []);
    assert.equal(result.structuredContent.result, "4");
    assert.match(result.structuredContent.resultSha256, /^[0-9a-f]{64}$/);
  }
});
