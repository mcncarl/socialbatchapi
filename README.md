# SocialBatchAPI (Social Batch API)

English | [简体中文](README.zh-CN.md)

SocialBatchAPI (Social Batch API, [socialbatchapi.com](https://socialbatchapi.com)) is one read-only REST API and remote MCP server for public data from 11 global and Chinese social platforms.

This repository holds the open-source clients for it: a Python client, a JavaScript client with a stdio MCP bridge, copy-paste MCP configs for common agents, and an agent skill. The API itself runs at socialbatchapi.com; you need an API key from there to fetch data.

## Facts at a glance

- **What it returns:** public posts, creator profiles, comments, keyword search results and optional video transcripts, in one compact JSON or Markdown schema.
- **Platforms (11):** TikTok, Instagram, YouTube, Facebook, X (Twitter), RedNote (Xiaohongshu), Bilibili, Douyin, WeChat Channels, Weibo, WeChat Official Accounts (temporarily paused). Prices and accepted links per platform: [docs/platforms.md](docs/platforms.md).
- **Batch-first:** up to 1,000 post links per request; failed items cost $0.00 and do not stop the rest of the batch.
- **Pricing:** pay-as-you-go USD from $0.005 per post (most actions $0.005–$0.01, highest listed $0.07). Prepaid balance never expires; no monthly plans or credit packs. Eligible new accounts get $0.20 free credit, no credit card. Live price sheet: `GET https://socialbatchapi.com/v1/pricing` (no key needed).
- **Transcripts:** +$0.005 per video when captions exist, otherwise $0.005 per minute of speech-to-text.
- **MCP:** Streamable HTTP at `https://socialbatchapi.com/mcp` with 6 tools (`batch_posts`, `batch_profiles`, `batch_comments`, `batch_search`, `batch_status`, `account_balance`). Clients can connect and list tools without a key; calling a tool needs an API key or OAuth sign-in. Setup for Claude Code, Codex, Cursor, VS Code, Gemini CLI, Claude Desktop, Windsurf and Antigravity: [mcp/README.md](mcp/README.md).
- **What it does not do:** it does not post, schedule or publish to social accounts, and does not read private accounts or DMs.

## Quick start

1. Get an API key at [socialbatchapi.com/dashboard](https://socialbatchapi.com/dashboard). Keys start with `sb_live_`.
2. Save it as an environment variable:

   ```bash
   export SOCIALBATCH_API_KEY="sb_live_YOUR_API_KEY"
   ```

3. Pick one way in.

### MCP (agents)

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

Get a free price estimate first (no balance spent):

```bash
curl -X POST https://socialbatchapi.com/v1/quote \
  -H "Content-Type: application/json" \
  -d '{"action": "post", "urls": ["https://www.youtube.com/watch?v=M7lc1UVf-VE"]}'
```

### Python

Not on PyPI yet. Install from this repository:

```bash
pip install "socialbatchapi @ git+https://github.com/mcncarl/socialbatchapi#subdirectory=python"
```

```python
from socialbatchapi import SocialBatchAPI

sb = SocialBatchAPI()  # reads SOCIALBATCH_API_KEY
print(sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], format="markdown"))
print(sb.search([{"platform": "douyin", "query": "AI workflow"}], limit=10))
```

More: [python/README.md](python/README.md).

### JavaScript (Node 18+)

Not on npm yet. Clone this repository and import `js/index.js` (no dependencies):

```js
import { SocialBatchAPI } from "./socialbatchapi/js/index.js";

const sb = new SocialBatchAPI(); // reads SOCIALBATCH_API_KEY
console.log(await sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], { format: "markdown" }));
```

More, including the stdio MCP bridge: [js/README.md](js/README.md).

## What is in this repository

| Path | What it is |
|---|---|
| [`python/`](python/) | Python client, standard library only (Python 3.9+) |
| [`js/`](js/) | JavaScript client (Node 18+, no dependencies) and `socialbatchapi-mcp`, a stdio bridge for MCP clients that cannot connect to a remote server |
| [`mcp/`](mcp/README.md) | MCP setup for each supported agent |
| [`skills/socialbatch/`](skills/socialbatch/SKILL.md) | Agent skill that tells an agent when and how to call SocialBatchAPI |
| [`docs/platforms.md`](docs/platforms.md) | Platforms, prices, accepted link formats and per-request limits |

## Links

- Website: https://socialbatchapi.com
- API reference: https://socialbatchapi.com/docs (Markdown: https://socialbatchapi.com/docs.md)
- Pricing: https://socialbatchapi.com/pricing
- MCP server: https://socialbatchapi.com/mcp
- For agents: https://socialbatchapi.com/llms.txt

## License

The code in this repository is released under the [MIT License](LICENSE). The SocialBatchAPI name and the hosted service at socialbatchapi.com are not covered by this license; using the service is subject to its [terms](https://socialbatchapi.com/terms).
