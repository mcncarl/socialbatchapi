# Platforms, credit pricing, and accepted inputs

Prices are in prepaid **credits** (`$1 = 10,000 credits`, `1 credit = $0.0001`), synced from `GET https://socialbatchapi.com/v1/pricing` on 2026-12-11.
That endpoint is the live source of truth and requires no API key; query it or `POST https://socialbatchapi.com/v1/quote` before relying on static numbers.

## Billing rules

- **Exchange rate:** `$1 = 10,000 credits` (`1 credit = $0.0001`). No monthly subscription; prepaid balance never expires.
- **Per-item vs. paged actions:**
  - **Post** and **Profile only** (`include_posts=false`) are billed per item.
  - **Profile + recent posts** (`include_posts=true`), **Comments**, and **Search** are billed **per page of 20 items**: `limit=N` (default `20`, max `50`) reserves `ceil(N / 20)` pages and charges only for the pages actually delivered (at least 1 page when the item succeeds). `limit` is an upper bound; platforms may return fewer items than requested.
- **Transcripts (`include_transcript=true` on posts):** adds the platform's flat caption add-on (`+5` to `+50 credits`) when native captions exist, or `50 credits/min` when speech-to-text fallback runs because no native caption is available.
- **Partial-failure isolation:** once a batch is accepted, failed items cost `0 credits` and do not abort healthy items.
- **Free trial & top-ups:** eligible new accounts signing in with Google receive `2,000 credits` (`$0.20`). Prepaid top-up tiers:
  - `$10` → `100,000 credits` (`0%` bonus)
  - `$50` → `515,000 credits` (`+3%` bonus, `+15,000 credits`)
  - `$200` → `2,160,000 credits` (`+8%` bonus, `+160,000 credits`)
  - `$1,000` → `11,200,000 credits` (`+12%` bonus, `+1,200,000 credits`)
  - Top-ups are non-refundable except where required by law.

## 16-platform credit table (`1 credit = $0.0001`)

| Platform | API ID | Status | Post | Profile only | Profile + posts (per 20) | Comments (per 20) | Search (per 20) | Transcript add-on | Guide |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| TikTok | `tiktok` | live | 10 | 10 | 20 | 10 | 20 | +5 | [tiktok-api](https://socialbatchapi.com/tiktok-api) |
| Instagram | `instagram` | live | 5 | 10 | 20 | 15 | 15 | +35 | [instagram-api](https://socialbatchapi.com/instagram-api) |
| YouTube | `youtube` | live | 10 | 5 | 25 | 5 | 5 | +10 | [youtube-api](https://socialbatchapi.com/youtube-api) |
| Threads | `threads` | live | 15 | 15 | 35 | 35 | 30 | +50 | [threads-api](https://socialbatchapi.com/threads-api) |
| Facebook | `facebook` | live | 5 | 15 | 45 | 35 | 35 | +35 | [facebook-api](https://socialbatchapi.com/facebook-api) |
| X (Twitter) | `x` | live | 3 | 3 | 15 | 10 | 15 | +15 | [x-twitter-api](https://socialbatchapi.com/x-twitter-api) |
| Reddit | `reddit` | live | 10 | 15 | 35 | 30 | 5 | +15 | [reddit-api](https://socialbatchapi.com/reddit-api) |
| LinkedIn | `linkedin` | live | 15 | 15 | 85 | 20 | 210 | +50 | [linkedin-api](https://socialbatchapi.com/linkedin-api) |
| Xiaohongshu | `xiaohongshu` | live (`search` paused) | 100 | 100 | 275 | 100 | 175 (paused) | +50 | [xiaohongshu-guide](https://socialbatchapi.com/rednote-xiaohongshu-api) |
| Bilibili | `bilibili` | live | 10 | 10 | 20 | 10 | 10 | +15 | [bilibili-api](https://socialbatchapi.com/bilibili-api) |
| Douyin | `douyin` | live | 10 | 20 | 20 | 10 | 175 | +10 | [douyin-api](https://socialbatchapi.com/douyin-api) |
| Kuaishou | `kuaishou` | live | 20 | 35 | 100 | 20 | 140 | +50 | [kuaishou-api](https://socialbatchapi.com/kuaishou-api) |
| WeChat Channels | `wechat_channels` | live | 120 | 175 | 350 | 175 | 175 | +50 | [wechat-channels-api](https://socialbatchapi.com/wechat-channels-api) |
| WeChat Official Account | `wechat_mp` | paused | 100 | 175 | 315 | 120 | 140 | +50 | [wechat-mp-api](https://socialbatchapi.com/wechat-mp-api) |
| Weibo | `weibo` | live | 15 | 10 | 25 | 20 | 30 | +50 | [weibo-api](https://socialbatchapi.com/weibo-api) |
| Zhihu | `zhihu` | live | 15 | 20 | 35 | 20 | 15 | +50 | [zhihu-api](https://socialbatchapi.com/zhihu-api) |

## Accepted URL and handle formats

### TikTok (`tiktok`)

- `https://www.tiktok.com/@handle/video/742891034819201`
- `https://vm.tiktok.com/ZM.../` (short share links resolved automatically)
- `https://www.tiktok.com/@handle` or `tiktok:@handle`

### Instagram (`instagram`)

- `https://www.instagram.com/reel/<shortcode>/`
- `https://www.instagram.com/p/<shortcode>/`
- `https://www.instagram.com/<username>/` or `instagram:@username`

### YouTube (`youtube`)

- `https://www.youtube.com/watch?v=<video_id>`
- `https://youtu.be/<video_id>` and `https://www.youtube.com/shorts/<video_id>`
- `https://www.youtube.com/@handle` or `youtube:@handle`

### Threads (`threads`)

- `https://www.threads.com/@<handle>/post/<shortcode>`
- `https://www.threads.net/@<handle>/post/<shortcode>` (auto-normalized)
- `https://www.threads.com/@<handle>` or `threads:@handle`

### Facebook (`facebook`)

- `https://www.facebook.com/reel/<reel_id>`
- `https://www.facebook.com/watch/?v=<video_id>`
- `https://www.facebook.com/<page_slug>` or `facebook:<page_slug>`

### X (Twitter) (`x`)

- `https://x.com/<handle>/status/<tweet_id>`
- `https://twitter.com/<handle>/status/<tweet_id>` (auto-normalized)
- `https://x.com/<handle>` or `x:@handle`

### Reddit (`reddit`)

- `https://www.reddit.com/r/<subreddit>/comments/<post_id>/<slug>/`
- `https://redd.it/<post_id>` and `https://www.reddit.com/r/<sub>/s/<share_code>` (short share links)
- `https://www.reddit.com/user/<handle>/` or `reddit:handle`

### LinkedIn (`linkedin`)

- `https://www.linkedin.com/posts/<slug>-activity-<id>-<code>`
- `https://www.linkedin.com/feed/update/urn:li:activity:<id>/`
- `https://www.linkedin.com/in/<handle>/` or `linkedin:company/<slug>` (person or company profile)

### Xiaohongshu (`xiaohongshu`)

Keyword search is temporarily paused on `xiaohongshu` (`paused_actions: ["search"]`); posts, profiles, and comments are live.

- `https://www.xiaohongshu.com/explore/<note_id>`
- `https://xhslink.com/...` (short share links resolved automatically)
- `https://www.xiaohongshu.com/user/profile/<user_id>` or `xiaohongshu:<user_id>`
- *(Parameter compatibility: API inputs also accept alias `rednote`, normalized to `xiaohongshu`.)*

### Bilibili (`bilibili`)

- `https://www.bilibili.com/video/BV...` (supports `?p=N` episode selector)
- `https://b23.tv/...` (short redirect links resolved automatically)
- `https://space.bilibili.com/<mid>` or `bilibili:<mid>`

### Douyin (`douyin`)

- `https://www.douyin.com/video/<aweme_id>`
- `https://v.douyin.com/.../` (mobile share short links resolved automatically)
- `https://www.douyin.com/user/<sec_uid>` or `douyin:<sec_uid>`

### Kuaishou (`kuaishou`)

- `https://www.kuaishou.com/short-video/<photo_id>`
- `https://v.kuaishou.com/...` (short share links resolved automatically)
- `https://www.kuaishou.com/profile/<user_id>` or `kuaishou:<user_id>`

### WeChat Channels (`wechat_channels`)

- `https://weixin.qq.com/sph/<code>` (WeChat Channels share link)
- `wechat_channels:<finder_username>` (creator profile + recent videos)
- `POST /v1/search` with `platform="wechat_channels"` and keyword query

### WeChat Official Account (`wechat_mp`)

Temporarily paused (`available: false` in `GET /v1/pricing`): requests for this platform are rejected until it is re-enabled.

- `https://mp.weixin.qq.com/s/<article_token>`
- `https://mp.weixin.qq.com/mp/profile_ext?action=home&__biz=<biz_id>`
- `wechat_mp:gh_<account_id>` or `wechat_mp:<account_alias>`

### Weibo (`weibo`)

- `https://weibo.com/<uid>/<bid>` and `https://m.weibo.cn/detail/<mid>`
- `https://weibo.com/u/<uid>` or `weibo:<uid>`
- `POST /v1/search` with `platform="weibo"` and keyword query

### Zhihu (`zhihu`)

- `https://www.zhihu.com/question/<qid>/answer/<aid>` and `https://zhuanlan.zhihu.com/p/<article_id>`
- `https://www.zhihu.com/question/<qid>`, `/pin/<id>`, and `/zvideo/<id>`
- `https://www.zhihu.com/people/<url_token>` or `zhihu:<url_token>`

## Limits per request

| Action | REST endpoint | MCP tool | Items per request |
|---|---|---|---|
| Posts and videos | `POST /v1/posts` | `batch_posts` | 1–1,000 URLs |
| Profiles | `POST /v1/profiles` | `batch_profiles` | 1–100 profile URLs or `platform:@handle` |
| Comments | `POST /v1/comments` | `batch_comments` | 1–200 post URLs |
| Keyword search | `POST /v1/search` | `batch_search` | 1–50 `{platform, query}` pairs |
| Batch status and results | `GET /v1/batches/{id}` | `batch_status` | paginated (1–500 per page) |
| Balance and price sheet | `GET /v1/account` | `account_balance` | free |

Full API reference: https://socialbatchapi.com/docs (Markdown: https://socialbatchapi.com/docs.md).
