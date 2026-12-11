# SocialBatchAPI

English | [简体中文](README.zh-CN.md)

SocialBatchAPI ([socialbatchapi.com](https://socialbatchapi.com)) is a read-only REST API and Streamable HTTP MCP server for public data across 16 global and Chinese social media platforms.

This repository holds the official open-source clients: a Python client, a JavaScript client with a stdio MCP bridge, copy-paste MCP configs for common agents, and an agent skill. The API runs at [socialbatchapi.com](https://socialbatchapi.com); create an API key in the console to fetch data.

## Facts at a glance

- **What it returns:** public posts, creator profiles, comments, keyword search results, and optional video transcripts in one compact JSON or Markdown schema.
- **Platforms (16):**
  - **Global (8):** TikTok (`tiktok`), Instagram (`instagram`), YouTube (`youtube`), Threads (`threads`), Facebook (`facebook`), X (`x`), Reddit (`reddit`), LinkedIn (`linkedin`).
  - **Chinese (8):** Douyin (`douyin`), Xiaohongshu (`xiaohongshu`, search temporarily paused), Bilibili (`bilibili`), Weibo (`weibo`), WeChat Channels (`wechat_channels`), WeChat Official Account (`wechat_mp`, temporarily paused), Kuaishou (`kuaishou`), Zhihu (`zhihu`).
  - Full credit table and accepted link formats: [docs/platforms.md](docs/platforms.md).
- **Batch-first:** up to 1,000 post links per request; failed items in an accepted batch cost `0 credits` and never stop healthy items in the same batch.
- **Credit pricing (`$1 = 10,000 credits`, `1 credit = $0.0001`):**
  - X post or profile-only: `3 credits` (`$0.0003`)
  - YouTube, Instagram, Facebook, or Reddit search or post: from `5 credits` (`$0.0005`)
  - TikTok, Douyin, or Bilibili post: `10 credits` (`$0.0010`)
  - List endpoints (profile + recent posts, comments, search): billed per page of 20 items (`ceil(limit / 20)` pages reserved; only delivered pages are charged, minimum 1 page on success)
  - Free trial: eligible new accounts signing in with Google receive `2,000 credits` (`$0.20`), no card required
  - Prepaid top-ups: `$10` (`100,000 credits`, `0%` bonus), `$50` (`515,000 credits`, `+3%` bonus), `$200` (`2,160,000 credits`, `+8%` bonus), `$1,000` (`11,200,000 credits`, `+12%` bonus). Prepaid balance never expires; top-ups are non-refundable except where required by law
  - Live price sheet: `GET https://socialbatchapi.com/v1/pricing` (no key needed)
- **Transcripts:** optional `include_transcript=true` on posts adds `+5` to `+50 credits` per video when native captions exist (by platform), or `50 credits/min` when speech-to-text fallback runs.
- **MCP server:** Streamable HTTP at `https://socialbatchapi.com/mcp` with 6 tools (`batch_posts`, `batch_profiles`, `batch_comments`, `batch_search`, `batch_status`, `account_balance`). Clients can connect and list tools without a key; calling a tool requires an API key or OAuth sign-in. Setup guides for Claude Code, Codex, Cursor, VS Code, Gemini CLI, Claude Desktop, Devin Desktop (Windsurf), and Antigravity: [mcp/README.md](mcp/README.md).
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
