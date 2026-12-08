# socialbatchapi (JavaScript)

JavaScript client and stdio MCP bridge for [SocialBatchAPI](https://socialbatchapi.com) (Social Batch API): public posts, creator profiles, comments, keyword search and optional transcripts from 11 global and Chinese social platforms. Node 18+, no dependencies, ES modules.

## Install

Not on npm yet. Clone the repository and import the file directly:

```bash
git clone https://github.com/mcncarl/socialbatchapi.git
```

```js
import { SocialBatchAPI, SocialBatchAPIError } from "./socialbatchapi/js/index.js";
```

## Use

```js
const sb = new SocialBatchAPI(); // reads SOCIALBATCH_API_KEY; or new SocialBatchAPI({ apiKey: "sb_live_..." })

// Free: price sheet and cost estimate (no key needed)
await sb.pricing();
await sb.quote("post", { urls: ["https://www.youtube.com/watch?v=M7lc1UVf-VE"] });

// Posts and videos, 1–1,000 links, platforms can be mixed
const res = await sb.posts(
  ["https://www.tiktok.com/@creator/video/742891034819201", "https://www.youtube.com/watch?v=M7lc1UVf-VE"],
  { includeTranscript: true, fields: ["url", "title", "stats", "transcript.text"] },
);

// Profiles with recent posts, comments, keyword search
await sb.profiles(["tiktok:@creator"], { limit: 10 });
await sb.comments(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], { limit: 50, sort: "popular" });
await sb.search([{ platform: "douyin", query: "AI workflow" }], { limit: 20 });

// Markdown output for LLM context (returns a string)
console.log(await sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], { format: "markdown" }));

// Large jobs: create a batch, wait, then page through items
const created = await sb.createBatch("post", { urls: [/* ... */], webhookUrl: "https://example.com/hook" });
const batchId = created.batch.id; // starts with bat_
await sb.waitForBatch(batchId);
for await (const item of sb.iterBatchItems(batchId, { fields: ["url", "stats"] })) console.log(item);

// Balance
await sb.account();
```

Data methods accept `idempotencyKey` for safe retries; extra options are passed through to the API. Request errors throw `SocialBatchAPIError` with `status`, `code`, `message` and `body`. Item-level failures do not throw: the item comes back with `status: "failed"` and costs $0.00.

## stdio MCP bridge

Most MCP clients can connect to `https://socialbatchapi.com/mcp` directly (see [../mcp/README.md](../mcp/README.md)). For a client that can only start a local command, run the bridge. It forwards JSON-RPC from stdin to the remote server and writes replies to stdout:

```json
{
  "mcpServers": {
    "socialbatch": {
      "command": "node",
      "args": ["/path/to/socialbatchapi/js/bin/socialbatchapi-mcp.js"],
      "env": { "SOCIALBATCH_API_KEY": "sb_live_YOUR_API_KEY" }
    }
  }
}
```

Without a key the client can still connect and list the tools; calling a tool needs the key. `SOCIALBATCH_MCP_URL` overrides the server address.

## Test

```bash
cd js && npm test
```

Set `SOCIALBATCH_TEST_URL` and `SOCIALBATCH_TEST_KEY` to also run the live tests against a server you control.

## License

MIT. See [LICENSE](LICENSE).
