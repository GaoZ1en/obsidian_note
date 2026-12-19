import assert from "node:assert/strict";
import { after, before, test } from "node:test";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";

let client;
let transport;

before(async () => {
  transport = new StdioClientTransport({
    command: process.execPath,
    args: [new URL("../build/index.js", import.meta.url).pathname],
    cwd: new URL("..", import.meta.url).pathname,
    stderr: "pipe",
  });
  client = new Client({ name: "sage-v2-integration-test", version: "1.0.0" });
  await client.connect(transport);
});

after(async () => { await client.close(); });

async function call(name, args, options) {
  return client.callTool({ name, arguments: { ...args, rawOutput: true } }, undefined, options);
}

test("exposes only the two v2 structured tools", async () => {
  const listed = await client.listTools();
  assert.deepEqual(listed.tools.map((tool) => tool.name), ["sage_run", "sage_verify_checks"]);
  assert.ok(listed.tools.every((tool) => tool.outputSchema));
  const result = await call("sage_run", { code: "1 + 1" });
  assert.deepEqual(result.content, []);
  assert.equal(result.structuredContent.ok, true);
  assert.equal(result.structuredContent.result, "2");
  assert.match(result.structuredContent.codeSha256, /^[0-9a-f]{64}$/);
  assert.match(result.structuredContent.sageVersion, /^SageMath version/);
});

test("preserves Sage preparsing and returns the last expression", async () => {
  const result = await call("sage_run", { code: "x = 2\nx^5" });
  assert.equal(result.structuredContent.ok, true);
  assert.equal(result.structuredContent.result, "32");
  assert.match(result.structuredContent.resultType, /Integer/);
});

test("classifies exact booleans, symbolic relations, and per-check errors", async () => {
  const result = await call("sage_verify_checks", {
    setup: "x = polygen(QQ, 'x')\ny = SR.var('y')",
    checks: [
      { label: "polynomial identity", condition: "x^2 - 1 == (x - 1)*(x + 1)" },
      { label: "false identity", condition: "x^2 == x" },
      { label: "symbolic relation", condition: "y == 0" },
      { label: "undefined name", condition: "missing_object == 0" },
    ],
  });
  assert.deepEqual(result.structuredContent.checks.map((check) => [check.label, check.status]), [
    ["polynomial identity", "passed"],
    ["false identity", "failed"],
    ["symbolic relation", "non_boolean"],
    ["undefined name", "error"],
  ]);
  assert.equal(result.structuredContent.allPassed, false);
  assert.equal(result.structuredContent.ok, false);
});

test("verifies real Weyl character, Schur, and finite-group calculations", async () => {
  const result = await call("sage_verify_checks", {
    setup: "W = WeylCharacterRing('B2')\ns = SymmetricFunctions(QQ).schur()\nG = SymmetricGroup(3)",
    checks: [
      { label: "B2 tensor product", condition: "W(1,0)^2 == W(0,0) + W(1,1) + W(2,0)" },
      { label: "Littlewood-Richardson product", condition: "s[2]*s[1] == s[3] + s[2,1]" },
      { label: "S3 conjugacy classes", condition: "len(G.conjugacy_classes()) == 3" },
    ],
  });
  assert.equal(result.structuredContent.ok, true);
  assert.equal(result.structuredContent.allPassed, true);
  assert.ok(result.structuredContent.checks.every((check) => check.status === "passed"));
});

test("reports setup failures without losing labels", async () => {
  const result = await call("sage_verify_checks", {
    setup: "DefinitelyMissingConstructor()",
    checks: [{ label: "first", condition: "True" }, { label: "second", condition: "False" }],
  });
  assert.equal(result.structuredContent.ok, false);
  assert.match(result.structuredContent.setupError.message, /NameError/);
  assert.deepEqual(result.structuredContent.checks.map((check) => [check.label, check.status]), [["first", "error"], ["second", "error"]]);
});

test("captures warnings and print output separately", async () => {
  const result = await call("sage_run", { code: "import warnings\nwarnings.warn('careful')\nprint('visible')\n7" });
  assert.equal(result.structuredContent.result, "7");
  assert.equal(result.structuredContent.stdout, "visible\n");
  assert.equal(result.structuredContent.stderr, "");
  assert.ok(result.structuredContent.warnings.some((warning) => warning.message === "careful"));
});

test("truncates large values and streams explicitly", async () => {
  const result = await call("sage_run", { code: "print('y' * 5000)\n'x' * 5000", maxOutputChars: 64 });
  assert.equal(result.structuredContent.truncated, true);
  assert.equal(result.structuredContent.result.length, 64);
  assert.equal(result.structuredContent.stdoutTruncated, true);
  assert.equal(result.structuredContent.stdout.length, 64);
  assert.match(result.structuredContent.resultSha256, /^[0-9a-f]{64}$/);
});

test("runs without the user's dot-sage directory", async () => {
  const result = await call("sage_run", { code: "str(DOT_SAGE)" });
  assert.equal(result.structuredContent.ok, true);
  assert.match(result.structuredContent.result, /\/tmp\/dotsage/);
  assert.doesNotMatch(result.structuredContent.result, /\/Users\/koishi\/\.sage/);
});

test("times out after a real Weyl character calculation", async () => {
  const result = await call("sage_run", {
    code: "import time\nW = WeylCharacterRing('B2')\nW(1,0)^2\ntime.sleep(10)\n0",
    timeoutMs: 1000,
  }, { timeout: 10_000 });
  assert.equal(result.isError, true);
  assert.equal(result.structuredContent.ok, false);
  assert.match(result.structuredContent.error, /timed out/i);
});

test("cancels after a real Weyl character calculation", async () => {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 500);
  try {
    await assert.rejects(
      call("sage_run", {
        code: "import time\nW = WeylCharacterRing('B2')\nW(1,0)^2\ntime.sleep(10)\n0",
        timeoutMs: 20_000,
      }, { signal: controller.signal, timeout: 10_000 }),
      /abort/i,
    );
  } finally {
    clearTimeout(timer);
  }
});
