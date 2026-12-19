#!/usr/bin/env node

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} from "@modelcontextprotocol/sdk/types.js";
import { runProcessTree, terminateAllProcessTrees } from "./process-tree.js";
import { presentResult, processFailure, rawOutputArgument, rawOutputProperty } from "./result-output.js";

function formatEvaluationResult(code: string, output: string): string {
  const trimmedOutput = output.trimEnd();
  const outputBlock = trimmedOutput.length > 0 ? trimmedOutput : "(no output)";

  return `Mathematica code executed:
\`\`\`wl
${code}
\`\`\`

Output:
${outputBlock}`;
}

const server = new Server(
  {
    name: "mcp-server-mathematica",
    version: "0.1.0",
  },
  {
    capabilities: {
      tools: {},
    },
  },
);

server.setRequestHandler(ListToolsRequestSchema, async () => ({
  tools: [
    {
      name: "evaluate_mathematica",
      description: "Evaluate Mathematica/Wolfram Language code using wolframscript. Returns readable output without a code echo; full responses are saved to files.",
      inputSchema: {
        type: "object",
        properties: {
          code: {
            type: "string",
            description: "The Mathematica/Wolfram Language code to evaluate.",
          },
          rawOutput: rawOutputProperty,
        },
        required: ["code"],
      },
    },
  ],
}));

server.setRequestHandler(CallToolRequestSchema, async (request, extra) => {
  if (request.params.name !== "evaluate_mathematica") {
    throw new Error(`Unknown tool: ${request.params.name}`);
  }

  const code = request.params.arguments?.code;
  if (typeof code !== "string") {
    throw new Error("The evaluate_mathematica tool requires a string 'code' argument.");
  }

  try {
    const rawOutput = rawOutputArgument(request.params.arguments?.rawOutput);
    const { stdout, stderr } = await runProcessTree("wolframscript", ["-code", code], {
      timeoutMs: 30000,
      maxBuffer: 1024 * 1024 * 10,
      signal: extra.signal,
    });

    const text = stderr.trim().length > 0 ? `${stdout}\n${stderr}` : stdout;
    return presentResult("evaluate_mathematica", {
      content: [
        {
          type: "text",
          text: formatEvaluationResult(code, text),
        },
      ],
    }, rawOutput, request.params.arguments ?? {});
  } catch (error) {
    const failure = processFailure(error);
    const partial = [
      `Error executing Mathematica code: ${failure.error}`,
      ...(failure.stdout ? [`Partial stdout:\n${failure.stdout}`] : []),
      ...(failure.stderr ? [`Partial stderr:\n${failure.stderr}`] : []),
    ].join("\n");
    return presentResult("evaluate_mathematica", {
      content: [
        {
          type: "text",
          text: formatEvaluationResult(code, partial),
        },
      ],
      isError: true,
    }, request.params.arguments?.rawOutput === true, request.params.arguments ?? {});
  }
});

async function main() {
  const transport = new StdioServerTransport();
  server.onclose = () => {
    void terminateAllProcessTrees();
  };
  await server.connect(transport);
}

let shuttingDown = false;

async function shutdown(exitCode: number): Promise<void> {
  if (shuttingDown) {
    return;
  }
  shuttingDown = true;

  await terminateAllProcessTrees();
  try {
    await server.close();
  } finally {
    process.exit(exitCode);
  }
}

process.once("SIGINT", () => {
  void shutdown(0);
});
process.once("SIGTERM", () => {
  void shutdown(0);
});

main().catch((error) => {
  console.error("Fatal error in Mathematica MCP server:", error);
  void shutdown(1);
});
