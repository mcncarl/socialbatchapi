---
name: socialbatch
description: Batch-fetch public posts, profiles, comments, search results, video transcripts, and Douyin Xingtu and Xiaohongshu Pugongying creator data from 16 social platforms worldwide via REST API or Streamable HTTP MCP.
---

# SocialBatchAPI Skill

Use SocialBatchAPI (`https://socialbatchapi.com`) whenever an agent needs structured public social media data from many links at once.

## Connection

- **MCP (Streamable HTTP)**: `https://socialbatchapi.com/mcp`
  - Header: `Authorization: Bearer $SOCIALBATCH_API_KEY`
- **REST Base URL**: `https://socialbatchapi.com/v1`
  - Header: `Authorization: Bearer $SOCIALBATCH_API_KEY` (or `x-api-key`)
- **Free trial**: Eligible new accounts that sign up at `https://socialbatchapi.com/console` with Google, GitHub, Gmail or QQ Mail get 5,000 free credits (once per person, no card, batch & MCP included).

## 12 MCP Tools

1. `batch_posts(urls, include_transcript=false, fields?, format="json"|"markdown", wait=true)` — 1–1,000 post/video URLs from supported platforms. Accounts that have never topped up can send up to 20 items per call with any tool, and 100 in any 60 minutes.
2. `batch_profiles(targets, include_posts=true, limit?, format="json"|"markdown")` — 1–100 profile URLs or `platform:@handle` (bio + recent posts in 1 call).
3. `batch_comments(urls, limit?, sort="popular"|"latest"|"most_liked", format="json"|"markdown")` — 1–200 post URLs. `popular` works everywhere, `latest` on some platforms and `most_liked` only on Xiaohongshu. Anything else fails with `unsupported_sort` at 0 credits.
4. `batch_search(queries=[{platform, query}], limit?, format="json"|"markdown")` — 1–50 platform+keyword searches. `search_type="trending"` with `query="hot"` returns a platform's trending list and `search_type="collection"` a playlist or creator series.
   Tools 2 to 4 are billed per page, and page size differs by platform. Fewer items than a page cost the same as a full page. `batch_quote` shows the page size for free (`billing_unit_items`), so set `limit` to a full page unless the user wants a specific number. WeChat Official Account `products` are billed per article instead.
5. `batch_status(batch_id, limit=50, offset=0, format="json"|"markdown")` — Poll or paginate async batches.
6. `account_balance()` — Free: credit balance & live platform price sheet.
7. `batch_quote(action, …)` — Free estimate for the same inputs and limits as the requested batch. Requires authentication. Show the estimate and initial hold and obtain approval before fetching.
8. `plan_task(intent, …)`: free. Turns a plain-language request into a priced plan. Show the plan and its cost, then wait for approval.
9. `run_plan(plan_id, request_id, …)`: runs an approved plan. Repeat the exact `plan_task` inputs, send `max_credits` for a capped plan or `confirm_metered=true` for metered transcription, and reuse the same `request_id` on retry.
10. `creator_datasets(marketplace="xingtu"|"pugongying", dataset?)`: free. Lists the Douyin Xingtu and Xiaohongshu Pugongying creator datasets with prices, inputs and conditions.
11. `batch_xingtu(dataset, targets, params?)` — Douyin creators' rates, audience, sponsored videos and rankings. One dataset per call, up to 100 targets.
12. `batch_pugongying(dataset, targets, params?)` — Xiaohongshu creators' rates, audience and note figures. Same shape. In both, an answer that confirms there is no data is charged like any other.

For [WeChat Official Account history](https://socialbatchapi.com/docs/wechat-mp/profiles), use `batch_profiles` with `history_only=true` and a `wechat_mp:gh_...` target. Pass `result.next_cursor` as `cursor` for the same target and limit within 24 hours. Only `history_status=end` confirms the end of the available list. Submit article URLs to `batch_posts` for public text in `result.text` by default. History pages and article details are billed separately.

## Platforms (16 guides)

`tiktok`, `instagram`, `youtube`, `threads`, `facebook`, `x`, `reddit`, `linkedin`, `xiaohongshu`, `bilibili`, `douyin`, `kuaishou`, `wechat_channels`, `wechat_mp`, `weibo`, `zhihu`. Platforms marked `available: false` in `GET https://socialbatchapi.com/v1/pricing` are temporarily paused; actions listed in a platform's `paused_actions` are paused on that platform only.

## Best Practices for Agents

- **Always batch**: Send up to 1,000 URLs in one `batch_posts` or `POST /v1/posts` call after a top-up, or 20 before it. Partial failures cost 0 credits and never abort healthy items.
- **Save context tokens**: Pass `format="markdown"` or `fields=["url","title","stats","transcript.text"]`.
- **Quote free first**: `POST https://socialbatchapi.com/v1/quote` validates URLs and returns a credit estimate with zero balance spent (when we transcribe the audio ourselves, that item is billed 50 credits per started minute plus any media fee shown in the quote. Threads, LinkedIn, Xiaohongshu, Kuaishou, WeChat Channels, Weibo and Zhihu videos are always transcribed. YouTube only uses existing captions. Trial accounts can transcribe audio up to 15 minutes long, but not Bilibili videos without captions).
- **Credit pricing**: 1 credit = $0.0001 ($1 = 10,000 credits). Prices differ by platform. Comments, search and profile posts are priced per page, and page size differs by platform. Every platform's exact price is in `GET https://socialbatchapi.com/v1/pricing`. Failed items cost 0 credits.
