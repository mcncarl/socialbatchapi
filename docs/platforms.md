# Platforms, credit pricing, and accepted inputs

This snapshot uses prepaid credits ($1 = 10,000 credits) and was checked against [pricing](https://socialbatchapi.com/v1/pricing) and [status](https://socialbatchapi.com/v1/status) on 2026-12-12.
The public price sheet needs no key. Get a fresh estimate with `POST /v1/quote` before running a batch.

## Billing rules

- **Exchange rate:** `$1 = 10,000 credits` (`1 credit = $0.0001`). No monthly subscription; prepaid balance never expires.
- **Per-item vs. paged actions:**
  - **Post** and **Profile only** (`include_posts=false`) are billed per item.
  - **Profiles with recent posts, comments and search** use pages of 20 items. Apply platform caps before rounding up the number of pages to reserve. Charges cover the pages delivered, with a minimum of one page for every successful item, including empty results. A platform may return fewer items than the requested limit.
- **Transcripts.** Captions and ready-made provider transcripts use a flat platform add-on. Audio transcription by SocialBatchAPI costs 50 credits per started minute. For Xiaohongshu audio transcription, add 260 credits once per video for media retrieval. The estimate for this audio option includes retrieval and the first minute.
- **Partial-failure isolation:** once a batch is accepted, failed items cost `0 credits` and do not abort healthy items.
- **Free trial & top-ups:** eligible new accounts signing in with Google receive `2,000 credits` (`$0.20`). Prepaid top-up tiers:
  - $10 → 100,000 credits (0% bonus, 0 bonus credits)
  - $50 → 515,000 credits (3% bonus, 15,000 bonus credits)
  - $200 → 2,100,000 credits (5% bonus, 100,000 bonus credits)
  - $1,000 → 10,700,000 credits (7% bonus, 700,000 bonus credits)
  - Top-ups are non-refundable except where required by law.

## 16-platform credit table (`1 credit = $0.0001`)

| Platform | API ID | Status | Post | Profile only | Profile + posts (per 20) | Comments (per 20) | Search (per 20) | Transcript add-on | Guide |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| TikTok | `tiktok` | live | 30 | 30 | 60 | 35 | 55 | +10 | [tiktok-api](https://socialbatchapi.com/tiktok-api) |
| Instagram | `instagram` | live | 10 | 30 | 55 | 40 | 30 | +90 | [instagram-api](https://socialbatchapi.com/instagram-api) |
| YouTube | `youtube` | live | 30 | 10 | 60 | 10 | 75 | +30 | [youtube-api](https://socialbatchapi.com/youtube-api) |
| Threads | `threads` | live | 30 | 30 | 80 | 55 | 75 | +50 | [threads-api](https://socialbatchapi.com/threads-api) |
| Facebook | `facebook` | live | 10 | 30 | 115 | 90 | 90 | +90 | [facebook-api](https://socialbatchapi.com/facebook-api) |
| X (Twitter) | `x` | live | 5 | 10 | 60 | 30 | 50 | +45 | [x-twitter-api](https://socialbatchapi.com/x-twitter-api) |
| Reddit | `reddit` | live | 30 | 40 | 85 | 75 | 10 | +40 | [reddit-api](https://socialbatchapi.com/reddit-api) |
| LinkedIn | `linkedin` | live | 40 | 40 | 225 | 30 | 560 | +50 | [linkedin-api](https://socialbatchapi.com/linkedin-api) |
| Xiaohongshu | `xiaohongshu` | live | 260 | 260 | 725 | 260 | 465 | +310 | [xiaohongshu-guide](https://socialbatchapi.com/rednote-xiaohongshu-api) |
| Bilibili | `bilibili` | live | 30 | 30 | 55 | 30 | 30 | +40 | [bilibili-api](https://socialbatchapi.com/bilibili-api) |
| Douyin | `douyin` | live | 30 | 75 | 75 | 30 | 465 | +30 | [douyin-api](https://socialbatchapi.com/douyin-api) |
| Kuaishou | `kuaishou` | live | 50 | 95 | 140 | 50 | 375 | +50 | [kuaishou-api](https://socialbatchapi.com/kuaishou-api) |
| WeChat Channels | `wechat_channels` | live | 320 | 465 | 465 | 465 | 465 | +50 | [wechat-channels-api](https://socialbatchapi.com/wechat-channels-api) |
| WeChat Official Account | `wechat_mp` | live | 260 | 465 | 840 | 315 | 465 | +50 | [wechat-mp-api](https://socialbatchapi.com/wechat-mp-api) |
| Weibo | `weibo` | live | 40 | 30 | 65 | 55 | 75 | +50 | [weibo-api](https://socialbatchapi.com/weibo-api) |
| Zhihu | `zhihu` | live | 50 | 50 | 85 | 50 | 40 | +50 | [zhihu-api](https://socialbatchapi.com/zhihu-api) |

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

[Export comments from five notes to CSV](https://socialbatchapi.com/answers/export-xiaohongshu-note-comments-to-excel). With one successful page per note the sample costs 5 × 260 = 1,300 credits at the rates in this snapshot. Successful empty pages count. Failed items cost zero.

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

Check current action availability in the [status feed](https://socialbatchapi.com/v1/status).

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
