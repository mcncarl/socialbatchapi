#!/usr/bin/env node
// stdio bridge to the SocialBatchAPI MCP server (https://socialbatchapi.com/mcp), for MCP clients
// that can only start a local command. Clients that support Streamable HTTP MCP servers should
// connect to https://socialbatchapi.com/mcp directly instead.
//
// Reads newline-delimited JSON-RPC messages on stdin, forwards each one to the MCP server with your
// API key, and writes the replies to stdout (one JSON message per line). Logs go to stderr only.
//
//   SOCIALBATCH_API_KEY=sb_live_... npx -y socialbatchapi
//
// Without a key the client can still connect and list the tools; calling a tool needs the key.

import { createInterface } from "node:readline";

const URL_ = (process.env.SOCIALBATCH_MCP_URL || "https://socialbatchapi.com/mcp").trim();
const KEY = (process.env.SOCIALBATCH_API_KEY || "").trim();
const VERSION = "0.2.0";

let sessionId = null;
let queue = Promise.resolve();

function log(...args) {
  process.stderr.write(`[socialbatchapi-mcp] ${args.join(" ")}\n`);
}

function write(msg) {
  process.stdout.write(JSON.stringify(msg) + "\n");
}

function errorReply(id, code, message) {
  if (id === undefined || id === null) return;
  write({ jsonrpc: "2.0", id, error: { code, message } });
}

function idsOf(msg) {
  const list = Array.isArray(msg) ? msg : [msg];
  return list.filter((m) => m && typeof m === "object" && m.id !== undefined && m.id !== null).map((m) => m.id);
}

function parseSSE(text) {
  const out = [];
  for (const event of text.split(/\r?\n\r?\n/)) {
    const data = event.split(/\r?\n/).filter((l) => l.startsWith("data:")).map((l) => l.slice(5).trimStart()).join("\n");
    if (data) {
      try {
        out.push(JSON.parse(data));
      } catch {
        /* ignore keep-alive or partial events */
      }
    }
  }
  return out;
}

async function forward(msg) {
  const headers = {
    "Content-Type": "application/json",
    Accept: "application/json, text/event-stream",
    "User-Agent": `socialbatchapi-mcp/${VERSION}`,
  };
  if (KEY) headers.Authorization = `Bearer ${KEY}`;
  if (sessionId) headers["Mcp-Session-Id"] = sessionId;
  let res;
  try {
    res = await fetch(URL_, { method: "POST", headers, body: JSON.stringify(msg) });
  } catch (e) {
    for (const id of idsOf(msg)) errorReply(id, -32603, `Cannot reach ${URL_}: ${e.message}`);
    return;
  }
  const sid = res.headers.get("mcp-session-id");
  if (sid) sessionId = sid;
  const text = await res.text();
  if (res.status === 202 || (!text && res.ok)) return;
  if (!res.ok) {
    let detail = text.slice(0, 300);
    try {
      const body = JSON.parse(text);
      const err = body?.detail?.error ?? body?.error;
      if (err?.message) detail = `${err.code ?? res.status}: ${err.message}`;
      if (body?.jsonrpc) {
        write(body);
        return;
      }
    } catch {
      /* not JSON */
    }
    if (res.status === 401) {
      detail += KEY ? " (check that SOCIALBATCH_API_KEY is valid)" : " (set SOCIALBATCH_API_KEY; get a key at https://socialbatchapi.com/console)";
    }
    for (const id of idsOf(msg)) errorReply(id, -32001, `HTTP ${res.status} ${detail}`);
    return;
  }
  const ctype = res.headers.get("content-type") || "";
  const replies = ctype.includes("text/event-stream") ? parseSSE(text) : [JSON.parse(text)];
  for (const r of replies) write(r);
}

const rl = createInterface({ input: process.stdin, crlfDelay: Infinity });
rl.on("line", (line) => {
  const s = line.trim();
  if (!s) return;
  let msg;
  try {
    msg = JSON.parse(s);
  } catch {
    queue = queue.then(() => write({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "Parse error" } }));
    return;
  }
  // keep replies in the order requests arrived
  queue = queue.then(() => forward(msg)).catch((e) => log("error:", e.message));
});
rl.on("close", () => {
  queue.finally(() => process.exit(0));
});
if (!KEY) log("no SOCIALBATCH_API_KEY set: tools can be listed, calling them will fail until you set one");
