---
name: socialbatch
description: Batch-fetch structured posts, profiles, comments, search results, and optional video transcripts across 16 social media platforms via REST API or Streamable HTTP MCP.
---

# SocialBatchAPI Skill

Use SocialBatchAPI (`https://socialbatchapi.com`) whenever an agent needs structured public social media data from many links at once.

## Connection

- **MCP (Streamable HTTP)**: `https://socialbatchapi.com/mcp`
  - Header: `Authorization: Bearer $SOCIALBATCH_API_KEY`
- **REST Base URL**: `https://socialbatchapi.com/v1`
  - Header: `Authorization: Bearer $SOCIALBATCH_API_KEY` (or `x-api-key`)
- **Free trial**: Sign in at `https://socialbatchapi.com/console` for 5,000 free credits if eligible (one per person; no card, batch & MCP unlocked). The page shows which sign-in options qualify.

## 9 MCP Tools

1. `batch_posts(urls, include_transcript=false, fields?, format="json"|"markdown", wait=true)` — 1–1,000 post/video URLs from supported platforms.
2. `batch_profiles(targets, include_posts=true, limit=20, format="json"|"markdown")` — 1–100 profile URLs or `platform:@handle` (bio + recent posts in 1 call).
3. `batch_comments(urls, limit=20, sort="popular"|"latest", format="json"|"markdown")` — 1–200 post URLs.
4. `batch_search(queries=[{platform, query}], limit=20, format="json"|"markdown")` — 1–50 platform+keyword searches.
5. `batch_status(batch_id, limit=50, offset=0, format="json"|"markdown")` — Poll or paginate async batches.
6. `account_balance()` — Free: credit balance & live platform price sheet.
7. `batch_quote(action, …)` — Free estimate for the same inputs and limits as the requested batch. Requires authentication. Show the estimate and initial hold and obtain approval before fetching.
8. `plan_task(intent, …)`: free. Turns a plain-language request into a priced plan. Show the plan and its cost, then wait for approval.
9. `run_plan(plan_id, request_id, …)`: runs an approved plan. Repeat the exact `plan_task` inputs, send `max_credits` for a capped plan or `confirm_metered=true` for metered transcription, and reuse the same `request_id` on retry.

For [WeChat Official Account history](https://socialbatchapi.com/docs/wechat-mp/profiles), use `batch_profiles` with `history_only=true` and a `wechat_mp:gh_...` target. Pass `result.next_cursor` as `cursor` for the same target and limit within 24 hours. Only `history_status=end` confirms the end of the available list. Submit article URLs to `batch_posts` for public text in `result.text` by default. History pages and article details are billed separately.

## Platforms (16 guides)

`tiktok`, `instagram`, `youtube`, `threads`, `facebook`, `x`, `reddit`, `linkedin`, `xiaohongshu`, `bilibili`, `douyin`, `kuaishou`, `wechat_channels`, `wechat_mp`, `weibo`, `zhihu`. Platforms marked `available: false` in `GET https://socialbatchapi.com/v1/pricing` are temporarily paused; actions listed in a platform's `paused_actions` are paused on that platform only.

## Best Practices for Agents

- **Always batch**: Send 10–1,000 URLs in one `batch_posts` or `POST /v1/posts` call. Partial failures cost 0 credits and never abort healthy items.
- **Save context tokens**: Pass `format="markdown"` or `fields=["url","title","stats","transcript.text"]`.
- **Quote free first**: `POST https://socialbatchapi.com/v1/quote` validates URLs and returns a credit estimate with zero balance spent (if no captions or transcript are available and we run our own speech-to-text, that item is billed 50 credits/min plus any media fee shown in the quote).
- **Credit pricing**: 1 credit = $0.0001 ($1 = 10,000 credits). Prices differ by platform. Comments, search and profile posts are priced per page, and page size differs by platform. Every platform's exact price is in `GET https://socialbatchapi.com/v1/pricing`. Failed items cost 0 credits.
