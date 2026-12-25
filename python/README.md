# SocialBatchAPI Python 包：批量读取抖音、小红书、公众号、TikTok、YouTube 等 16 个平台的公开数据

中文说明在前面。The English version follows below.

SocialBatchAPI 提供全球 16 个社交媒体平台的公开数据。装上这个包，就能批量读取作品、评论、账号、搜索结果和视频文字稿。不用登录你自己的社媒账号，先免费估价再取，失败的不收费。

- **国内平台**：抖音、小红书、B站、微博、快手、知乎、微信视频号、微信公众号
- **海外平台**：TikTok、Instagram、YouTube、X、Threads、Facebook、Reddit、LinkedIn

## 可以拿它办这些事

| 要办的事 | 怎么取 |
|---|---|
| 每周找同行最近的爆款，排一周选题 | 搜关键词（`search`），或者看一批账号最近发了什么（`profile`） |
| 把一批作品的评论导成表格，看大家在抱怨什么、问什么 | 取评论（`comments`），导出成一行一条评论的表格 |
| 批量看达人最近作品的互动 | 取账号和最近作品（`profile`）。小红书、快手这类平台的作品列表里数字不全，再拿作品链接取一次（`post`） |
| 投放以后每天回收点赞、评论这些数，做结案表 | 取作品（`post`） |
| 把视频批量转成文字，攒脚本库或知识库 | 取作品（`post`），带上文字稿 |
| 把几十个公众号最近的文章汇总成一页 | 先取文章清单，再取正文，见[公众号文档](https://socialbatchapi.com/zh/docs/wechat-mp/profiles) |
| 每天看谁提到了你的品牌 | 让脚本或 AI 助手定时搜品牌名（`search`） |
| 从小红书、X、Reddit 找大家反复抱怨的需求 | 搜关键词（`search`），可以跨平台 |

一次最多提交 1,000 条作品链接、100 个账号、200 条要取评论的作品，或者 50 组关键词。

## 安装

```bash
pip install socialbatchapi
```

支持 Python 3.9 以上，不依赖别的包。到[控制台](https://socialbatchapi.com/zh/console)建一把密钥，存成环境变量 `SOCIALBATCH_API_KEY`。

## 先估价，再取数据

```python
from socialbatchapi import SocialBatchAPI

sb = SocialBatchAPI()  # 读取环境变量 SOCIALBATCH_API_KEY

keywords = [
    {"platform": "douyin", "query": "露营"},
    {"platform": "xiaohongshu", "query": "露营"},
    {"platform": "bilibili", "query": "露营"},
]

# 估价免费，也不用密钥
price = sb.quote("search", queries=keywords, limit=10)
print("最多扣", price["reserved_total_credits"], "积分")

# 看过价格再往下走，从这一步开始扣积分
batch_id = sb.create_batch("search", queries=keywords, limit=10)["batch"]["id"]
sb.wait_for_batch(batch_id)

for item in sb.iter_batch_items(batch_id):
    for work in (item.get("result") or {}).get("items", []):
        print(item["platform"], work.get("title"), work.get("stats", {}).get("likes"), work["url"])
```

换成别的事，写法一样：取账号用 `"profile"`，账号放进 `targets`；取作品用 `"post"`，取评论用 `"comments"`，链接都放进 `urls`。

不超过 20 条时，也可以直接用 `sb.search()`、`sb.profiles()`、`sb.posts()`、`sb.comments()`，一次等到结果。超过 20 条，这几个方法只返回批次号，任务照常在跑，也照常扣积分，别重发，用上面的写法去取。没充值过的账户，同时最多排 200 条。

## 把评论导成表格

```python
links = [
    "https://www.douyin.com/video/7412345678901234567",
    "https://www.bilibili.com/video/BV1xx411c7mD",
]  # 换成你的作品链接，不同平台可以放在一起

batch_id = sb.create_batch("comments", urls=links, limit=20)["batch"]["id"]  # 每条作品最多取 20 条评论
sb.wait_for_batch(batch_id)

with open("comments.csv", "w", encoding="utf-8-sig", newline="") as f:
    f.write(sb.get_batch(batch_id, format="csv_items", limit=200))
```

评论的编号很长，双击打开时 Excel 会把它改成约数。用 Excel 的「数据 → 从文本/CSV」导入，把编号那一列设成文本就不会。

## 把视频转成文字

```python
videos = ["https://www.bilibili.com/video/BV1xx411c7mD"]  # 换成你的视频链接

batch_id = sb.create_batch(
    "post",
    urls=videos,
    include_transcript=True,
    transcript_budget_credits=600,  # 每条视频最多花 600 积分，不够就不做，也不收费
)["batch"]["id"]
sb.wait_for_batch(batch_id)

for item in sb.iter_batch_items(batch_id):
    result = item.get("result") or {}
    print(result.get("title"), (result.get("transcript") or {}).get("text"))
```

不想写代码，可以直接用网页上的[评论导出工具](https://socialbatchapi.com/zh/tools/social-media-comment-exporter)和[视频转文字工具](https://socialbatchapi.com/zh/tools/video-transcript-generator)。

## 接进 AI 助手

ChatGPT、Claude、Codex、WorkBuddy、Cursor 这类 AI 助手，接上 `https://socialbatchapi.com/mcp` 以后，直接说要办的事就行。比如「把这条作品的评论导成表格，挑出大家最常问的问题」。每一款的接法看[接入教程](https://socialbatchapi.com/zh/integrations)。

## 花多少钱

- 1 美元换 10,000 积分，10 美元起充。没有月费，积分不过期。除法律另有要求外，充值后不退款。
- 单价取决于平台和要办的事，看[价格页](https://socialbatchapi.com/zh/pricing)。提交前先估价，估价免费。
- 失败的不收费，没有评论的作品也不收费。
- 搜索没有结果，也按一页收费，X 和快手除外。一页多少条，各平台不同。
- 要文字稿的话，有现成字幕的，在作品价之外另加一笔固定费用，看平台。没有字幕的由我们转写，每分钟 50 积分，不足一分钟按一分钟算，小红书视频每条还要加一次取视频的费用。转写按实际时长收费，最后扣的可能比估价高，想封顶就填上面例子里的 `transcript_budget_credits`。没充值过的账户，每条视频最多转写 15 分钟。
- 新账户用 Google、GitHub、Gmail、QQ 邮箱或 Outlook 注册，符合条件的送 5,000 积分，不用绑卡，每人一次。

## 常见问题

**WorkBuddy、Claude、Codex 能直接看小红书和抖音吗？**
它们自己常常打不开，多半只看到登录页，或者只有半截内容。接上 SocialBatchAPI 以后，就能读公开的作品、评论和账号。每一款怎么接，看[接入教程](https://socialbatchapi.com/zh/integrations)。

**要不要登录我的抖音、小红书这些账号，或者交 Cookie？**
不用。只要注册一个 SocialBatchAPI 账号。

**数据能核对吗？**
能。作品和评论都带原作品的链接和取数时间，可以点回去看。

**能每天、每周自动跑吗？**
能，定时由你的脚本或 AI 助手来跑。每跑一次都重新取数，也重新收费，跑之前可以先免费估价。

**哪些事做不到？**
不能代发内容，不能下载视频和图片文件，也读不了私密账号和私信。没有达人报价、粉丝画像，也没有完播率这类只有账号主人才看得到的数据。

## 出错怎么办

接口拒绝请求时会抛出 `SocialBatchAPIError`，里面有状态码和原因。断网和超时抛的是 Python 自带的 `OSError` 一类异常，要另外接。一批里某一条失败不会抛错，那一条标成 `failed`，扣 0 积分，其余照常返回。

想放心重试，第一次提交就带上 `idempotency_key`。24 小时内用同一个键、同样的参数重发，拿回的是同一单，不会重复扣费。

全部参数看[中文接口文档](https://socialbatchapi.com/zh/docs)。

---

# English

Python client for [SocialBatchAPI](https://socialbatchapi.com): public data from 16 social platforms worldwide. Fetch posts, comments, creator profiles, keyword search results and video transcripts in batches. Standard library only, Python 3.9+.

**Platforms:** `tiktok`, `instagram`, `youtube`, `threads`, `facebook`, `x`, `reddit`, `linkedin`, `douyin`, `xiaohongshu`, `bilibili`, `weibo`, `wechat_channels`, `wechat_mp`, `kuaishou`, `zhihu`

## What people use it for

| Job | How |
|---|---|
| Find what worked for similar accounts this week | `search` by keyword, or `profile` for up to 100 accounts |
| Export comments to a spreadsheet and read what people ask | `comments`, with `csv_items` for one row per comment |
| Collect likes and comments for sponsored posts every day | `post`, up to 1,000 links per request |
| Turn videos into text | `post` with `include_transcript=True` |

## Install

```bash
pip install socialbatchapi
```

Get an API key at [socialbatchapi.com/console](https://socialbatchapi.com/console) and save it as `SOCIALBATCH_API_KEY`.

## Use

```python
from socialbatchapi import PLATFORMS, SocialBatchAPI, SocialBatchAPIError

sb = SocialBatchAPI()  # reads SOCIALBATCH_API_KEY; or SocialBatchAPI("sb_live_...")

# Free: live prices and a quote for your batch (no key needed)
price_sheet = sb.pricing()
estimate = sb.quote("post", urls=["https://www.youtube.com/watch?v=M7lc1UVf-VE"])
print(estimate["estimated_total_credits"])

# Posts and videos, 1–1,000 links, platforms can be mixed
res = sb.posts(
    ["https://www.tiktok.com/@creator/video/742891034819201", "https://www.youtube.com/watch?v=M7lc1UVf-VE"],
    include_transcript=True,
    fields=["url", "title", "stats", "transcript.text"],
)
print(res["batch"]["charged_credits"])

# Profiles with recent posts, comments, keyword search
sb.profiles(["tiktok:@creator", "https://www.douyin.com/user/MS4wLjABAAAAexample"], limit=20)
sb.comments(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], limit=40, sort="popular")
sb.search([{"platform": "bilibili", "query": "AI workflow"}, {"platform": "x", "query": "MCP"}], limit=20)

# Markdown output for LLM context
print(sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], format="markdown"))

# Large jobs: create a batch, wait, then page through items
created = sb.create_batch("post", urls=["https://x.com/a/status/1"], webhook_url="https://example.com/hook")
batch_id = created["batch"]["id"]  # starts with bat_
summary = sb.wait_for_batch(batch_id)
print(summary["charged_credits"])
for item in sb.iter_batch_items(batch_id, fields=["url", "stats"]):
    print(item["charged_credits"], item)

# Credit balance (free)
acct = sb.account()
print(acct["available_credits"])
```

`posts()`, `profiles()`, `comments()` and `search()` wait for results when you send up to 20 items. Above 20 they return only a batch ID while the job runs and is billed. Do not send it again: use `create_batch()`, `wait_for_batch()` and `iter_batch_items()` as shown above. Accounts that have never topped up can queue 200 items at a time.

Every data method accepts `idempotency_key=` and passes any extra keyword arguments through to the API. To retry safely, send the key with the first request and repeat the same request within 24 hours.

## Pricing

- $1 buys 10,000 credits. There is no monthly fee and prepaid credits never expire. Top-ups are non-refundable except where required by law.
- Prices differ by platform and task. See [live prices](https://socialbatchapi.com/pricing), or call `pricing()`. Use `quote()` for a free estimate before you run a batch.
- Failed items cost `0 credits`, and so do posts without comments. A keyword search that finds nothing costs one page, except on X and Kuaishou.
- Captions or a ready-made transcript add a flat fee that differs by platform. Otherwise we transcribe the audio at 50 credits per started minute, plus a one-time media fee for each Xiaohongshu video. This is billed by actual length, so the final charge can exceed the quote. Set `transcript_budget_credits` to cap each video. Accounts that have never topped up are limited to 15 minutes per video.
- Eligible new accounts receive `5,000 credits` (`$0.50`), no card required. The [sign-up page](https://socialbatchapi.com/console) shows which sign-in options qualify.

## Errors

When the API rejects a request, the client raises `SocialBatchAPIError` with `.status`, `.code`, `.message`, and the raw `.body`. Network failures and timeouts raise the standard `OSError` family. Calling a paid method without a key raises before any request is sent. Item-level failures do not raise: the item comes back with `status: "failed"` and `charged_credits: 0`.

## Test

From a clone of [the repository](https://github.com/mcncarl/socialbatchapi):

```bash
cd python && python -m unittest discover -s tests -v
```

The offline tests use a local recorder server. Set `SOCIALBATCH_TEST_URL` and `SOCIALBATCH_TEST_KEY` to also run live verification against an account you control.

## License

MIT. See [LICENSE](https://github.com/mcncarl/socialbatchapi/blob/main/LICENSE). Source, MCP server configs, and agent skill: https://github.com/mcncarl/socialbatchapi
