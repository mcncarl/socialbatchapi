# Platforms, prices and accepted inputs

Prices are in USD, copied from `GET https://socialbatchapi.com/v1/pricing` on 2026-12-08.
That endpoint is the source of truth and needs no API key; check it before relying on a number here.
Failed items cost $0.00. Optional transcripts add $0.005 per video when captions exist; otherwise speech-to-text is $0.005 per minute.
Post and Profile only are priced per item. Profile + recent posts, Comments and Search are priced per call (default `limit=20`, max 50);
`limit` is an upper bound, and a platform may return fewer items than requested.

| Platform | Status | Post | Profile + recent posts | Profile only | Comments (per call) | Search (per call) | Guide |
|---|---|---|---|---|---|---|---|
| TikTok (`tiktok`) | live | $0.005 | $0.005 | $0.005 | $0.005 | $0.005 | [tiktok-api](https://socialbatchapi.com/tiktok-api) |
| Instagram (`instagram`) | live | $0.005 | $0.01 | $0.005 | $0.005 | $0.005 | [instagram-api](https://socialbatchapi.com/instagram-api) |
| YouTube (`youtube`) | live | $0.005 | $0.005 | $0.005 | $0.005 | $0.005 | [youtube-api](https://socialbatchapi.com/youtube-api) |
| Facebook (`facebook`) | live | $0.005 | $0.01 | $0.005 | $0.01 | $0.01 | [facebook-api](https://socialbatchapi.com/facebook-api) |
| X (Twitter) (`x`) | live | $0.005 | $0.005 | $0.005 | $0.005 | $0.005 | [x-twitter-api](https://socialbatchapi.com/x-twitter-api) |
| RedNote (Xiaohongshu) (`xiaohongshu`) | live | $0.035 | $0.06 | $0.025 | $0.035 | $0.035 | [rednote-xiaohongshu-api](https://socialbatchapi.com/rednote-xiaohongshu-api) |
| Bilibili (`bilibili`) | live | $0.005 | $0.005 | $0.005 | $0.005 | $0.005 | [bilibili-api](https://socialbatchapi.com/bilibili-api) |
| Douyin (`douyin`) | live | $0.005 | $0.005 | $0.005 | $0.005 | $0.03 | [douyin-api](https://socialbatchapi.com/douyin-api) |
| WeChat Channels (`wechat_channels`) | live | $0.03 | $0.07 | $0.035 | $0.035 | $0.035 | [wechat-channels-api](https://socialbatchapi.com/wechat-channels-api) |
| WeChat Official Account (`wechat_mp`) | paused | $0.03 | $0.06 | $0.035 | $0.03 | $0.03 | [wechat-mp-api](https://socialbatchapi.com/wechat-mp-api) |
| Weibo (`weibo`) | live | $0.005 | $0.005 | $0.005 | $0.005 | $0.005 | [weibo-api](https://socialbatchapi.com/weibo-api) |

## Accepted URL formats

### TikTok

- `https://www.tiktok.com/@handle/video/742891034819201`
- https://vm.tiktok.com/ZM.../ (short share links resolved automatically)
- https://www.tiktok.com/@handle or tiktok:@handle (profile + recent 20 videos)

### Instagram

- `https://www.instagram.com/reel/<shortcode>/`
- `https://www.instagram.com/p/<shortcode>/`
- https://www.instagram.com/<username>/ or instagram:@username

### YouTube

- `https://www.youtube.com/watch?v=<video_id>`
- https://youtu.be/<video_id> & https://www.youtube.com/shorts/<video_id>
- https://www.youtube.com/@handle or youtube:@handle

### Facebook

- `https://www.facebook.com/reel/<reel_id>`
- `https://www.facebook.com/watch/?v=<video_id>`
- https://www.facebook.com/<page_slug> or facebook:<page_slug>

### X (Twitter)

- `https://x.com/<handle>/status/<tweet_id>`
- https://twitter.com/<handle>/status/<tweet_id> (auto-normalized)
- https://x.com/<handle> or x:@handle (profile + recent timeline)

### RedNote (Xiaohongshu)

- `https://www.xiaohongshu.com/explore/<note_id>`
- https://xhslink.com/... (short share links resolved automatically)
- `https://www.xiaohongshu.com/user/profile/<user_id>`

### Bilibili

- https://www.bilibili.com/video/BV... (supports ?p=N episode selector)
- https://b23.tv/... (short redirect links resolved automatically)
- https://space.bilibili.com/<mid> or bilibili:<mid>

### Douyin

- `https://www.douyin.com/video/<aweme_id>`
- https://v.douyin.com/.../ (mobile share short links resolved automatically)
- https://www.douyin.com/user/<sec_uid> or douyin:<sec_uid>

### WeChat Channels

- https://weixin.qq.com/sph/<code> (WeChat Channels share link)
- wechat_channels:<finder_username> (creator profile + recent videos)
- POST /v1/search with platform="wechat_channels" and keyword query

### WeChat Official Account

Temporarily paused: requests for this platform are rejected until it is turned back on.

- https://mp.weixin.qq.com/s/<article_token> (full article text + metadata)
- `https://mp.weixin.qq.com/mp/profile_ext?action=home&__biz=<biz_id>`
- wechat_mp:gh_<account_id> or wechat_mp:<account_alias> (profile + recent articles)

### Weibo

- https://weibo.com/<uid>/<bid> & https://m.weibo.cn/detail/<mid>
- https://weibo.com/u/<uid> or weibo:<uid> (profile + recent posts)
- POST /v1/search with platform="weibo" and keyword query

## Limits per request

| Action | REST endpoint | MCP tool | Items per request |
|---|---|---|---|
| Posts and videos | `POST /v1/posts` | `batch_posts` | 1–1,000 URLs |
| Profiles | `POST /v1/profiles` | `batch_profiles` | 1–100 profile URLs or `platform:@handle` |
| Comments | `POST /v1/comments` | `batch_comments` | 1–200 post URLs |
| Keyword search | `POST /v1/search` | `batch_search` | 1–50 `{platform, query}` pairs |
| Batch status and results | `GET /v1/batches/{id}` | `batch_status` | paginated |
| Balance and price sheet | `GET /v1/account` | `account_balance` | — |

Full API reference: https://socialbatchapi.com/docs (Markdown: https://socialbatchapi.com/docs.md).
