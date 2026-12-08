// node --test test/
// Offline tests use a fake fetch. Live tests run only when SOCIALBATCH_TEST_URL and SOCIALBATCH_TEST_KEY are set
// (use a test account); they call free endpoints and the MCP bridge's account_balance tool only.
import { test } from "node:test";
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import { SocialBatchAPI, SocialBatchAPIError } from "../index.js";

function fakeFetch(reply = { status: 200, type: "application/json", body: "{\"ok\":true}" }) {
  const calls = [];
  const f = async (url, init) => {
    calls.push({ url, ...init, json: init.body ? JSON.parse(init.body) : undefined });
    return new Response(reply.body, { status: reply.status, headers: { "content-type": reply.type } });
  };
  f.calls = calls;
  return f;
}

test("posts sends body, key and idempotency key", async () => {
  const f = fakeFetch();
  const sb = new SocialBatchAPI({ apiKey: "sb_live_test", baseUrl: "http://x", fetch: f });
  assert.deepEqual(await sb.posts(["https://x.com/a/status/1"], { includeTranscript: true, fields: ["id"], idempotencyKey: "k1" }), { ok: true });
  const c = f.calls[0];
  assert.equal(c.url, "http://x/v1/posts");
  assert.equal(c.headers.Authorization, "Bearer sb_live_test");
  assert.equal(c.headers["Idempotency-Key"], "k1");
  assert.deepEqual(c.json, { urls: ["https://x.com/a/status/1"], include_transcript: true, format: "json", fields: ["id"] });
});

test("other actions build the documented bodies", async () => {
  const f = fakeFetch();
  const sb = new SocialBatchAPI({ apiKey: "sb_live_test", baseUrl: "http://x", fetch: f });
  await sb.profiles(["tiktok:@creator"], { limit: 5 });
  await sb.comments(["https://youtu.be/x"], { limit: 10, sort: "latest" });
  await sb.search([{ platform: "youtube", query: "mcp" }], { limit: 20 });
  await sb.createBatch("post", { urls: ["https://youtu.be/x"], webhookUrl: "https://example.com/hook" });
  assert.deepEqual(f.calls.map((c) => [new URL(c.url).pathname, c.json]), [
    ["/v1/profiles", { targets: ["tiktok:@creator"], include_posts: true, format: "json", limit: 5 }],
    ["/v1/comments", { urls: ["https://youtu.be/x"], format: "json", limit: 10, sort: "latest" }],
    ["/v1/search", { queries: [{ platform: "youtube", query: "mcp" }], format: "json", limit: 20 }],
    ["/v1/batches", { action: "post", urls: ["https://youtu.be/x"], webhook_url: "https://example.com/hook" }],
  ]);
});

test("markdown results come back as text", async () => {
  const f = fakeFetch({ status: 200, type: "text/markdown", body: "# results" });
  const sb = new SocialBatchAPI({ apiKey: "sb_live_test", baseUrl: "http://x", fetch: f });
  assert.equal(await sb.getBatch("bat_1", { format: "markdown", fields: ["id", "stats"], limit: 50, offset: 50 }), "# results");
  assert.equal(f.calls[0].url, "http://x/v1/batches/bat_1?format=markdown&limit=50&offset=50&fields=id%2Cstats");
});

test("free endpoints send no key; paid ones refuse to run without a key", async () => {
  const f = fakeFetch();
  const sb = new SocialBatchAPI({ apiKey: "", baseUrl: "http://x", fetch: f });
  await sb.pricing();
  await sb.quote("post", { urls: ["https://youtu.be/x"] });
  assert.ok(f.calls.every((c) => !("Authorization" in c.headers)));
  await assert.rejects(sb.posts(["https://youtu.be/x"]), (e) => e instanceof SocialBatchAPIError && e.code === "missing_api_key");
  assert.equal(f.calls.length, 2);
});

test("API errors are parsed", async () => {
  const f = fakeFetch({ status: 402, type: "application/json", body: "{\"detail\":{\"error\":{\"code\":\"insufficient_balance\",\"message\":\"Top up first.\"}}}" });
  const sb = new SocialBatchAPI({ apiKey: "sb_live_test", baseUrl: "http://x", fetch: f });
  await assert.rejects(sb.account(), (e) => e.status === 402 && e.code === "insufficient_balance" && e.message.includes("Top up first."));
});

const LIVE = process.env.SOCIALBATCH_TEST_URL && process.env.SOCIALBATCH_TEST_KEY;

test("live: pricing, quote, account, bad key", { skip: !LIVE }, async () => {
  const sb = new SocialBatchAPI({ apiKey: process.env.SOCIALBATCH_TEST_KEY, baseUrl: process.env.SOCIALBATCH_TEST_URL });
  const p = await sb.pricing();
  assert.equal(p.currency, "USD");
  assert.ok(JSON.stringify(await sb.quote("post", { urls: ["https://www.tiktok.com/@creator/video/742891034819201"] })).includes("total_usd"));
  assert.ok("balance_usd" in (await sb.account()));
  const bad = new SocialBatchAPI({ apiKey: "sb_live_" + "0".repeat(40), baseUrl: process.env.SOCIALBATCH_TEST_URL });
  await assert.rejects(bad.account(), (e) => e.status === 401 && e.code === "invalid_api_key");
});

function runBridge(env, lines) {
  return new Promise((resolve, reject) => {
    const bin = fileURLToPath(new URL("../bin/socialbatchapi-mcp.js", import.meta.url));
    const child = spawn(process.execPath, [bin], { env: { ...process.env, ...env } });
    let out = "";
    child.stdout.on("data", (d) => (out += d));
    child.on("error", reject);
    child.on("close", () => resolve(out.trim().split("\n").filter(Boolean).map((l) => JSON.parse(l))));
    child.stdin.end(lines.map((l) => (typeof l === "string" ? l : JSON.stringify(l))).join("\n") + "\n");
  });
}

test("live: stdio bridge lists tools and calls account_balance with a key", { skip: !LIVE }, async () => {
  const url = process.env.SOCIALBATCH_TEST_URL.replace(/\/+$/, "") + "/mcp";
  const msgs = [
    { jsonrpc: "2.0", id: 1, method: "initialize", params: { protocolVersion: "2025-06-18", capabilities: {}, clientInfo: { name: "t", version: "1" } } },
    { jsonrpc: "2.0", method: "notifications/initialized" },
    { jsonrpc: "2.0", id: 2, method: "tools/list" },
    { jsonrpc: "2.0", id: 3, method: "tools/call", params: { name: "account_balance", arguments: {} } },
    "not json",
  ];
  const withKey = await runBridge({ SOCIALBATCH_MCP_URL: url, SOCIALBATCH_API_KEY: process.env.SOCIALBATCH_TEST_KEY }, msgs);
  assert.deepEqual(withKey.map((m) => m.id), [1, 2, 3, null]);
  assert.equal(withKey[1].result.tools.length, 6);
  assert.ok(withKey[2].result && !withKey[2].result.isError, JSON.stringify(withKey[2]));
  assert.equal(withKey[3].error.code, -32700);
  const noKey = await runBridge({ SOCIALBATCH_MCP_URL: url, SOCIALBATCH_API_KEY: "" }, msgs.slice(0, 4));
  assert.equal(noKey[1].result.tools.length, 6);
  assert.match(noKey[2].error.message, /401/);
});
