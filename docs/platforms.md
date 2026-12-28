# 16 个平台各认哪些链接 / Platforms and accepted links

价格会变，这里不写死。看[价格页](https://socialbatchapi.com/zh/pricing)，或者用 `POST /v1/quote` 免费估价。

Prices change, so they are not listed here. See [live prices](https://socialbatchapi.com/pricing) ([JSON](https://socialbatchapi.com/v1/pricing)) and [platform status](https://socialbatchapi.com/v1/status), or get a free estimate with `POST /v1/quote`.

| 平台 | Platform | API ID | Guide |
|---|---|---|---|
| TikTok | TikTok | `tiktok` | [tiktok-api](https://socialbatchapi.com/tiktok-api) |
| Instagram | Instagram | `instagram` | [instagram-api](https://socialbatchapi.com/instagram-api) |
| YouTube | YouTube | `youtube` | [youtube-api](https://socialbatchapi.com/youtube-api) |
| Threads | Threads | `threads` | [threads-api](https://socialbatchapi.com/threads-api) |
| Facebook | Facebook | `facebook` | [facebook-api](https://socialbatchapi.com/facebook-api) |
| X | X (Twitter) | `x` | [x-twitter-api](https://socialbatchapi.com/x-twitter-api) |
| Reddit | Reddit | `reddit` | [reddit-api](https://socialbatchapi.com/reddit-api) |
| LinkedIn | LinkedIn | `linkedin` | [linkedin-api](https://socialbatchapi.com/linkedin-api) |
| 小红书 | Xiaohongshu | `xiaohongshu` | [rednote-xiaohongshu-api](https://socialbatchapi.com/rednote-xiaohongshu-api) |
| B站 | Bilibili | `bilibili` | [bilibili-api](https://socialbatchapi.com/bilibili-api) |
| 抖音 | Douyin | `douyin` | [douyin-api](https://socialbatchapi.com/douyin-api) |
| 快手 | Kuaishou | `kuaishou` | [kuaishou-api](https://socialbatchapi.com/kuaishou-api) |
| 微信视频号 | WeChat Channels | `wechat_channels` | [wechat-channels-api](https://socialbatchapi.com/wechat-channels-api) |
| 微信公众号 | WeChat Official Account | `wechat_mp` | [wechat-mp-api](https://socialbatchapi.com/wechat-mp-api) |
| 微博 | Weibo | `weibo` | [weibo-api](https://socialbatchapi.com/weibo-api) |
| 知乎 | Zhihu | `zhihu` | [zhihu-api](https://socialbatchapi.com/zhihu-api) |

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
- `https://www.youtube.com/channel/UC…` or `youtube:UC…`

### Threads (`threads`)

- `https://www.threads.com/@<handle>/post/<shortcode>`
- `https://www.threads.net/@<handle>/post/<shortcode>` (auto-normalized)
- `https://www.threads.com/@<handle>` or `threads:@handle`

### Facebook (`facebook`)

In video search, a plain keyword returns up to 7 videos with no further pages. Search a hashtag such as `#food` to get more. Account search takes plain keywords and returns public Pages only.

- `https://www.facebook.com/reel/<reel_id>`
- `https://www.facebook.com/watch/?v=<video_id>`
- `https://www.facebook.com/<page_slug>/posts/<post_id>`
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

[Fetch comments from Xiaohongshu notes](https://socialbatchapi.com/docs/xiaohongshu/comments). Notes without comments and failed items cost zero.

- `https://www.xiaohongshu.com/explore/<note_id>`
- `https://xhslink.com/...` (short share links resolved automatically)
- `https://www.xiaohongshu.com/user/profile/<user_id>` or `xiaohongshu:<user_id>`
- *(Parameter compatibility: API inputs also accept alias `rednote`, normalized to `xiaohongshu`.)*

### Bilibili (`bilibili`)

- `https://www.bilibili.com/video/BV...` (post details cover the first part only, comments cover the whole video)
- `https://b23.tv/...` (short redirect links resolved automatically)
- `https://space.bilibili.com/<mid>` or `bilibili:<mid>`

### Douyin (`douyin`)

- `https://www.douyin.com/video/<aweme_id>`
- `https://v.douyin.com/.../` (mobile share short links resolved automatically)
- `https://www.douyin.com/user/<sec_uid>` or `douyin:<sec_uid>`

### Kuaishou (`kuaishou`)

- `https://www.kuaishou.com/short-video/<photo_id>`
- `https://v.kuaishou.com/...` (video or creator profile share links)
- `https://www.kuaishou.com/profile/<eid>` or `kuaishou:<eid>` (the ID in the profile link, starting with `3x`)

### WeChat Channels (`wechat_channels`)

- `https://weixin.qq.com/sph/<code>` (WeChat Channels share link)
- `https://channels.weixin.qq.com/web/pages/feed?objectId=<id>` (or the `?eid=…` link from search results)
- `wechat_channels:v2_…@finder` (creator profile + recent videos)
- `POST /v1/search` with `platform="wechat_channels"` and keyword query

### WeChat Official Account (`wechat_mp`)

For a free estimate, send the following JSON to `POST /v1/quote` after replacing the account ID. You pay per article for the products you choose, and only for what is delivered.

```json
{"action":"profile","target":"wechat_mp:gh_example","limit":20,"products":["content","metrics","comments"]}
```

After approval, use `POST /v1/profiles` with the same fields except `action`. For a single link use `POST /v1/posts` with `url` and `products`. Check `result.articles` for each delivery and charge. For an account, pass `result.next_cursor` as `cursor` within 24 hours using the same target, products and limit. Each continuation is a new order. Only `history_status=end` confirms the accessible feed has ended. If you only need the article list, leave out `products` and set `history_only=true`. That is billed per page of up to 30 articles.

Check current action availability in the [status feed](https://socialbatchapi.com/v1/status).

- `https://mp.weixin.qq.com/s/<article_token>`
- `https://mp.weixin.qq.com/s?__biz=<biz>&mid=<mid>&idx=<n>&sn=<sn>`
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
| Douyin Xingtu creator data | `POST /v1/xingtu` | `batch_xingtu` | 1–100 targets of one dataset |
| Xiaohongshu Pugongying creator data | `POST /v1/pugongying` | `batch_pugongying` | 1–100 targets of one dataset |
| Batch status and results | `GET /v1/batches/{id}` | `batch_status` | paginated (1–500 per page) |
| Balance and price sheet | `GET /v1/account` | `account_balance` | free |

Accounts that have never topped up can send up to 20 items per request with every endpoint, and 100 in any 60 minutes.

Full API reference: https://socialbatchapi.com/docs (Markdown: https://socialbatchapi.com/docs.md).
