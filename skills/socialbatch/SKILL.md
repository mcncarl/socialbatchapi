---
name: socialbatch
description: Get public posts, creator profiles, comments, keyword search results and optional video transcripts from 11 global and Chinese social platforms (TikTok, Instagram, YouTube, Facebook, X, RedNote, Bilibili, Douyin, WeChat Channels, Weibo, WeChat Official Accounts) in batches through SocialBatchAPI's REST API or remote MCP server. Use when a task needs public social media data from many links, accounts or keywords at once.
---

# SocialBatchAPI

SocialBatchAPI (also written Social Batch API, `https://socialbatchapi.com`) is a read-only, pay-as-you-go service for public social media data. It cannot post, publish, sign in to social accounts, or read private accounts or DMs.

## Connect

- **MCP (Streamable HTTP):** `https://socialbatchapi.com/mcp`, header `Authorization: Bearer $SOCIALBATCH_API_KEY`. Setup per client: https://github.com/mcncarl/socialbatchapi/blob/main/mcp/README.md
- **REST:** base URL `https://socialbatchapi.com/v1`, header `Authorization: Bearer $SOCIALBATCH_API_KEY` (or `x-api-key`).
- **Key:** https://socialbatchapi.com/dashboard. Eligible new accounts get $0.20 free credit, no card.

## Tools and endpoints

| MCP tool | REST | Input | Per request |
|---|---|---|---|
| `batch_posts` | `POST /v1/posts` | `urls`, `include_transcript`, `fields`, `format` | 1–1,000 post or video URLs, platforms can be mixed |
| `batch_profiles` | `POST /v1/profiles` | `targets` (profile URLs or `platform:@handle`), `include_posts`, `limit` | 1–100 |
| `batch_comments` | `POST /v1/comments` | `urls`, `limit`, `sort` (`popular` or `latest`) | 1–200 post URLs |
| `batch_search` | `POST /v1/search` | `queries` = `[{platform, query}]`, `limit` | 1–50 |
| `batch_status` | `GET /v1/batches/{batch_id}` | `batch_id`, `limit`, `offset`, `format` | paginated |
| `account_balance` | `GET /v1/account` | — | free |

Free, no key needed: `GET /v1/pricing` (live USD price sheet) and `POST /v1/quote` (validates links and estimates the cost without spending balance).

## How to use it well

1. **Quote first for large jobs.** `POST /v1/quote` with the same links shows the estimated USD total and which links are invalid.
2. **Batch.** Put all links into one call instead of one call per link. Failed items cost $0.00 and do not stop the rest.
3. **Keep context small.** Use `format="markdown"` or `fields=["url","title","stats","transcript.text"]` when the result goes into a model's context.
4. **Transcripts are opt-in.** `include_transcript=true` adds $0.005 per video when captions exist, otherwise speech-to-text at $0.005 per minute.
5. **Large batches run asynchronously.** If a call returns a `batch_id`, poll `batch_status` (or `GET /v1/batches/{batch_id}`) and page through results.
6. **Check prices, don't guess.** Posts start at $0.005; RedNote and WeChat Channels cost more. The exact per-platform prices are in `GET /v1/pricing` or `account_balance`.
7. **Platforms marked `available: false` in `/v1/pricing` are paused.** Tell the user instead of retrying.

## Platforms

`tiktok`, `instagram`, `youtube`, `facebook`, `x`, `xiaohongshu` (RedNote), `bilibili`, `douyin`, `wechat_channels`, `wechat_mp` (WeChat Official Accounts, temporarily paused), `weibo`. Accepted link formats: https://github.com/mcncarl/socialbatchapi/blob/main/docs/platforms.md

## Errors

Request errors come back as `{"detail": {"error": {"code": "...", "message": "..."}}}` with an HTTP status: `400` for a bad body or too many items, `401 invalid_api_key` for a missing or wrong key, `429 rate_limited` for too many requests per minute (wait and retry). Do not retry other `4xx` errors without changing the request.

Item-level failures (a deleted post, a private account, an unsupported link) never fail the whole request: the item comes back with `status: "failed"`, an `error_code` and $0.00 cost, and the rest of the batch still runs. `insufficient_balance` on an item means the balance ran out before it started; it is not charged, and the user needs to top up. Full error list: https://socialbatchapi.com/docs
