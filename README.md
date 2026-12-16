# SocialBatchAPI

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-mcncarl-socialbatchapi-9c31066b/badge.svg)](https://www.tensorblock.co/mcp/servers/github-mcncarl-socialbatchapi-9c31066b)

English | [简体中文](README.zh-CN.md)

SocialBatchAPI ([socialbatchapi.com](https://socialbatchapi.com)) is a read-only REST API and Streamable HTTP MCP server for public data across 16 global and Chinese social media platforms.

This repository holds the official open-source clients: a Python client, a JavaScript client with a stdio MCP bridge, copy-paste MCP configs for common agents, and an agent skill. The API runs at [socialbatchapi.com](https://socialbatchapi.com); create an API key in the console to fetch data.

**Quickstarts** [CLI](https://socialbatchapi.com/docs/cli) · [API](https://socialbatchapi.com/docs/api) · [Skill](https://socialbatchapi.com/docs/skill) · [MCP](https://socialbatchapi.com/docs/mcp)

The CLI and Yichen Research Skill share one download. You can also connect to the hosted MCP server directly. For [WeChat Official Account history](https://socialbatchapi.com/docs/wechat-mp/profiles), use `history_only=true` and pass `result.next_cursor` as `cursor` for the next page. Submit article URLs to `/v1/posts` to get public article text in `result.text` by default. List pages and articles are billed separately.

**Try a small batch.** [Export the first page of comments from five Xiaohongshu posts to CSV](https://socialbatchapi.com/answers/export-xiaohongshu-note-comments-to-excel). At 500 credits per page, five notes cost 2,500 credits. With a full 2,000-credit trial, start with four notes. Get a free quote first. Successful empty pages are billed. Failed items cost zero.

## Facts at a glance

- **What it returns:** public posts, creator profiles, comments, keyword search results, and optional video transcripts in one compact JSON or Markdown schema.
- **Platforms (16):**
  - **Global (8):** TikTok (`tiktok`), Instagram (`instagram`), YouTube (`youtube`), Threads (`threads`), Facebook (`facebook`), X (`x`), Reddit (`reddit`), LinkedIn (`linkedin`).
  - **Chinese (8):** Douyin (`douyin`), Xiaohongshu (`xiaohongshu`), Bilibili (`bilibili`), Weibo (`weibo`), WeChat Channels (`wechat_channels`), WeChat Official Account (`wechat_mp`), Kuaishou (`kuaishou`), Zhihu (`zhihu`).
  - Full credit table and accepted link formats: [docs/platforms.md](docs/platforms.md).
- **Batch-first:** up to 1,000 post links per request; failed items in an accepted batch cost `0 credits` and never stop healthy items in the same batch.
- **Prepaid credits.** $1 buys 10,000 credits. Posts and profile-only requests are billed per item. Get a free estimate with `POST /v1/quote` before running a batch.
  - WeChat Official Accounts support article content (275 credits), engagement metrics (260) and top-level comments (315) per article. Only delivered products are charged. Empty comments are free. Nested replies are excluded. Use [REST](https://socialbatchapi.com/docs/wechat-mp/profiles) with `products` to include discovery and automatic paging for 4–100 articles per account.
  - Except for WeChat article products and comments, profiles with recent posts, comments and search use pages of 20 items. Platform caps apply before the reserved page count is rounded up. Charges cover the pages delivered, with a minimum of one page for every successful item, including empty results.
  - Free trial: eligible new accounts signing in with Google receive `2,000 credits` (`$0.20`), no card required
  - Check the current bonus and total credits before paying. Prepaid credits never expire. Top-ups are non-refundable except where required by law.
  - See [live prices](https://socialbatchapi.com/v1/pricing), [top-up options](https://socialbatchapi.com/pricing) and [platform status](https://socialbatchapi.com/v1/status).
- **Transcripts.** Captions and ready-made provider transcripts use a flat platform add-on. Audio transcription by SocialBatchAPI costs 50 credits per started minute. For Xiaohongshu audio transcription, add 260 credits once per video for media retrieval.
- **MCP server:** Streamable HTTP at `https://socialbatchapi.com/mcp` with 7 tools (`batch_quote`, `batch_posts`, `batch_profiles`, `batch_comments`, `batch_search`, `batch_status`, `account_balance`). Clients can connect and list tools without a key; calling a tool requires an API key or OAuth sign-in. Setup guides for Claude Code, Codex, Cursor, VS Code, Gemini CLI, Claude Desktop, Devin Desktop (Windsurf), and Antigravity: [mcp/README.md](mcp/README.md).
- **What it does not do:** it does not post, schedule, or publish to social accounts, and does not read private accounts or DMs.

## Quick start

1. Get an API key at [socialbatchapi.com/console](https://socialbatchapi.com/console). Keys start with `sb_live_`.
2. Save it as an environment variable:

   ```bash
   export SOCIALBATCH_API_KEY="sb_live_YOUR_API_KEY"
   ```

3. Pick one way in.

### MCP server (agents)

Claude Code:

```bash
claude mcp add --transport http --scope user socialbatch https://socialbatchapi.com/mcp \
  --header "Authorization: Bearer $SOCIALBATCH_API_KEY"
```

Then ask your agent in plain words, for example: *"Use SocialBatchAPI to get these 20 TikTok links with transcripts and list the five most-viewed."* Other clients: [mcp/README.md](mcp/README.md).

### REST

```bash
curl -X POST https://socialbatchapi.com/v1/posts \
  -H "Authorization: Bearer $SOCIALBATCH_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://www.youtube.com/watch?v=M7lc1UVf-VE"], "format": "markdown"}'
```

Get a free credit estimate first (zero balance spent):

```bash
curl -X POST https://socialbatchapi.com/v1/quote \
  -H "Content-Type: application/json" \
  -d '{"action": "post", "urls": ["https://www.youtube.com/watch?v=M7lc1UVf-VE"]}'
```

### Python

[PyPI](https://pypi.org/project/socialbatchapi/), Python 3.9+, standard library only:

```bash
pip install socialbatchapi
```

```python
from socialbatchapi import SocialBatchAPI

sb = SocialBatchAPI()  # reads SOCIALBATCH_API_KEY
print(sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], format="markdown"))
print(sb.search([{"platform": "douyin", "query": "AI workflow"}], limit=20))
```

More: [python/README.md](python/README.md).

### JavaScript (Node 18+)

[npm](https://www.npmjs.com/package/socialbatchapi), no dependencies:

```bash
npm install socialbatchapi
```

```js
import { SocialBatchAPI } from "socialbatchapi";

const sb = new SocialBatchAPI(); // reads SOCIALBATCH_API_KEY
console.log(await sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], { format: "markdown" }));
```

More, including the stdio MCP bridge: [js/README.md](js/README.md).

## What is in this repository

| Path | What it is |
|---|---|
| [`python/`](python/) | Python client, standard library only (Python 3.9+) |
| [`js/`](js/) | JavaScript client (Node 18+, no dependencies) and `socialbatchapi-mcp`, a stdio bridge for MCP clients that only start local commands |
| [`mcp/`](mcp/README.md) | MCP server setup for each supported agent |
| [`skills/socialbatch/`](skills/socialbatch/SKILL.md) | Agent skill that tells an agent when and how to call SocialBatchAPI |
| [`docs/platforms.md`](docs/platforms.md) | All 16 platforms, credit rates, accepted link formats, and per-request limits |

## Links

- Website: https://socialbatchapi.com
- Console & API keys: https://socialbatchapi.com/console
- API reference: https://socialbatchapi.com/docs (Markdown: https://socialbatchapi.com/docs.md)
- Pricing: https://socialbatchapi.com/pricing (JSON: https://socialbatchapi.com/v1/pricing)
- MCP server: https://socialbatchapi.com/mcp
- For agents: https://socialbatchapi.com/llms.txt
- Support: support@socialbatchapi.com

## License

The code in this repository is released under the [MIT License](LICENSE). The SocialBatchAPI name and the hosted service at socialbatchapi.com are not covered by this license; using the service is subject to its [terms](https://socialbatchapi.com/terms).
