# socialbatchapi (JavaScript)

JavaScript client and stdio MCP bridge for [SocialBatchAPI](https://socialbatchapi.com): batch public posts, creator profiles, comments, keyword search, and optional video transcripts across 16 global and Chinese social media platforms. Node 18+, zero dependencies, ES modules.

## Supported platforms (16)

- **Global (8):** `tiktok`, `instagram`, `youtube`, `threads`, `facebook`, `x`, `reddit`, `linkedin`
- **Chinese (8):** `douyin`, `xiaohongshu`, `bilibili`, `weibo`, `wechat_channels`, `wechat_mp`, `kuaishou`, `zhihu`

## Credit pricing (`$1 = 10,000 credits`, `1 credit = $0.0001`)

- Check the [platform rates](https://github.com/mcncarl/socialbatchapi/blob/main/docs/platforms.md) before starting a new batch. Previously accepted batches retain their original prices.
- Posts and profile-only lookups are billed per item. Use `pricing()` for current platform rates and `quote()` for a free estimate.
- WeChat Official Accounts support article content (275 credits), engagement metrics (260) and top-level comments (315) per article. Only delivered products are charged. Empty comments are free. Nested replies are excluded. Use [REST](https://socialbatchapi.com/docs/wechat-mp/profiles) with `products` to include discovery and automatic paging for 4–100 articles per account.
- Except for WeChat article products and comments, profiles with recent posts, comments and search use pages of 20. Platform caps apply before rounding up the number of pages to reserve. Charges cover the pages delivered, with a minimum of one page for every successful item, including empty results.
- Captions and ready-made provider transcripts use a flat platform add-on. Audio transcription by SocialBatchAPI costs 50 credits per started minute. For Xiaohongshu audio transcription, add 260 credits once per video for media retrieval.
- Failed items in an accepted batch cost `0 credits`
- Free trial: eligible new accounts receive `5,000 credits` (`$0.50`), no card required. The [sign-up page](https://socialbatchapi.com/console) shows which sign-in options qualify
- See [live prices](https://socialbatchapi.com/v1/pricing), [top-up options](https://socialbatchapi.com/pricing) and [platform status](https://socialbatchapi.com/v1/status). Prepaid credits never expire. Top-ups are non-refundable except where required by law.

## Install

```bash
npm install socialbatchapi
```

```js
import { PLATFORMS, SocialBatchAPI, SocialBatchAPIError } from "socialbatchapi";
```

Get an API key at [socialbatchapi.com/console](https://socialbatchapi.com/console) and save it as `SOCIALBATCH_API_KEY`.

## Use

```js
const sb = new SocialBatchAPI(); // reads SOCIALBATCH_API_KEY; or new SocialBatchAPI({ apiKey: "sb_live_..." })

// Free: live 16-platform credit price sheet and zero-cost batch quote (no key needed)
const priceSheet = await sb.pricing();
const estimate = await sb.quote("post", { urls: ["https://www.youtube.com/watch?v=M7lc1UVf-VE"] });
console.log(estimate.estimated_total_credits);

// Posts and videos, 1–1,000 links, platforms can be mixed
const res = await sb.posts(
  ["https://www.tiktok.com/@creator/video/742891034819201", "https://www.youtube.com/watch?v=M7lc1UVf-VE"],
  { includeTranscript: true, fields: ["url", "title", "stats", "transcript.text"] },
);
console.log(res.batch.charged_credits);

// Profiles with recent posts, comments, keyword search
await sb.profiles(["tiktok:@creator"], { limit: 20 });
await sb.comments(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], { limit: 40, sort: "popular" });
await sb.search([{ platform: "douyin", query: "AI workflow" }], { limit: 20 });

// Markdown output for LLM context (returns a string)
console.log(await sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], { format: "markdown" }));

// Large jobs: create a batch, wait, then page through items
const created = await sb.createBatch("post", { urls: ["https://x.com/a/status/1"], webhookUrl: "https://example.com/hook" });
const batchId = created.batch.id; // starts with bat_
const summary = await sb.waitForBatch(batchId);
console.log(summary.charged_credits);
for await (const item of sb.iterBatchItems(batchId, { fields: ["url", "stats"] })) console.log(item.charged_credits, item);

// Credit balance (free)
const acct = await sb.account();
console.log(acct.available_credits);
```

Data methods accept `idempotencyKey` for safe retries; extra options are passed through to the API. Request errors throw `SocialBatchAPIError` with `status`, `code`, `message`, and `body`. Item-level failures do not throw: the item comes back with `status: "failed"` and `charged_credits: 0`.

## stdio MCP bridge

Most MCP clients can connect to `https://socialbatchapi.com/mcp` directly over Streamable HTTP (see [MCP server setup](https://github.com/mcncarl/socialbatchapi/blob/main/mcp/README.md)). For a client that can only start a local command, run the bridge. It forwards JSON-RPC from stdin to the SocialBatchAPI MCP server (`https://socialbatchapi.com/mcp`) and writes replies to stdout:

```json
{
  "mcpServers": {
    "socialbatch": {
      "command": "npx",
      "args": ["-y", "socialbatchapi"],
      "env": { "SOCIALBATCH_API_KEY": "sb_live_YOUR_API_KEY" }
    }
  }
}
```

Without a key the client can still connect and list the tools; calling a tool requires the key. `SOCIALBATCH_MCP_URL` overrides the server address.

## Test

From a clone of [the repository](https://github.com/mcncarl/socialbatchapi):

```bash
cd js && npm test
```

Set `SOCIALBATCH_TEST_URL` and `SOCIALBATCH_TEST_KEY` to also run live verification against an account you control.

## License

MIT. See [LICENSE](https://github.com/mcncarl/socialbatchapi/blob/main/LICENSE). Source, MCP server configs, and agent skill: https://github.com/mcncarl/socialbatchapi
