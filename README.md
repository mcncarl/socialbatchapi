# SocialBatchAPI：让 AI 助手和你的程序读到抖音、小红书、公众号、TikTok、YouTube 等 16 个平台的公开数据

[中文说明](#中文说明) | [English](#english)

## 中文说明

SocialBatchAPI 提供全球 16 个社交媒体平台的公开数据。接进 Claude、ChatGPT、Codex、WorkBuddy 这类 AI 助手，或者接进你自己的程序，就能批量读取作品、评论、账号、搜索结果和视频文字稿。不用登录你自己的社媒账号，先免费估价再取，失败的不收费。

- **国内平台**：抖音、小红书、B站、微博、快手、知乎、微信视频号、微信公众号
- **海外平台**：TikTok、Instagram、YouTube、X、Threads、Facebook、Reddit、LinkedIn

不想装东西，打开[控制台](https://socialbatchapi.com/zh/console/playground)贴链接或搜关键词就能用，先看报价，点运行才扣积分。官网是 [socialbatchapi.com](https://socialbatchapi.com/zh)。

### 可以拿它办这些事

| 要办的事 | 可以这样跟 AI 助手说 |
|---|---|
| 每周找同行最近的爆款，排一周选题 | 在抖音、小红书和 B站搜「露营」，找近一周点赞最高的作品，列出标题、链接和点赞数 |
| 看大家在抱怨什么、问什么 | 把这条作品的评论导成表格，挑出最常问的 10 个问题 |
| 批量看达人最近作品的互动 | 看看这 30 个账号最近发了什么，把每条作品的点赞和评论取回来，算出平均，排个序 |
| 投放以后每天回收数据，做结案表 | 把这 40 条链接今天的点赞和评论取回来，跟昨天的表比一比 |
| 把视频批量转成文字，攒脚本库或知识库 | 把这几条视频转成文字，拆出开头、中间和结尾各讲了什么 |
| 从小红书、X、Reddit 找大家反复抱怨的需求 | 从小红书、X 和 Reddit 找大家对「记账 App」反复抱怨的地方 |

取回来的是文字、数字和原作品链接，不下载视频和图片文件。写稿、挑选和总结，由你的 AI 助手接着做。

### 花多少钱

- 1 美元换 10,000 积分，10 美元起充。没有月费，积分不过期。除法律另有要求外，充值后不退款。
- 单价取决于平台和要办的事，看[价格页](https://socialbatchapi.com/zh/pricing)。提交前先估价，估价免费。
- 举个例子，按 2026 年 12 月 25 日的价：一条作品详情 25 到 540 积分，看平台。30 个账号各看最近 20 条作品，抖音 3,000 积分（0.3 美元），小红书 21,750 积分（约 2.2 美元）。
- 失败的不收费，没有评论的作品也不收费。
- 搜索没有结果，也按一页收费，X 和快手除外。一页多少条，各平台不同。
- 要文字稿的话，有现成字幕的，在作品价之外另加一笔固定费用，看平台。没有字幕的由我们转写，每分钟 50 积分，不足一分钟按一分钟算，小红书视频每条还要加一次取视频的费用。转写按实际时长收费，最后扣的可能比估价高，可以给每条视频设花费上限。没充值过的账户，每条视频最多转写 15 分钟。
- 新账户用 Google、GitHub、Gmail、QQ 邮箱或 Outlook 注册，符合条件的送 5,000 积分，不用绑卡，每人一次。

### 接进 AI 助手

1. 到[控制台](https://socialbatchapi.com/zh/console)注册。
2. 在 AI 助手里添加这个地址：`https://socialbatchapi.com/mcp`。ChatGPT、Claude、Gemini 的网页版按提示登录授权，不用密钥。Claude Code、Codex、WorkBuddy、Cursor 要填密钥，在控制台的「API 密钥」里建。
3. 直接说要办的事，让它先报价，你同意了再取。

Claude Code（2.1.119 以上）。第一行运行后，粘贴密钥再按回车，屏幕上不会显示：

```bash
read -rs SOCIALBATCH_API_KEY && export SOCIALBATCH_API_KEY
claude mcp add --transport http --scope user socialbatch https://socialbatchapi.com/mcp --header 'Authorization: Bearer ${SOCIALBATCH_API_KEY}'
```

Codex：

```bash
read -rs SOCIALBATCH_API_KEY && export SOCIALBATCH_API_KEY
codex mcp add socialbatch --url https://socialbatchapi.com/mcp --bearer-token-env-var SOCIALBATCH_API_KEY
```

其他每一款的步骤，看[接入教程](https://socialbatchapi.com/zh/integrations)。豆包、元宝、千问和 DeepSeek 不能直接连，先在控制台把结果下载成表格，再贴进对话。

想让 AI 助手直接做调研、出报告，可以另外装 [Yichen Research Skill](https://socialbatchapi.com/zh/docs/skill)。

### 接进你自己的程序

先把密钥存成环境变量 `SOCIALBATCH_API_KEY`。

Python 3.9 以上，[PyPI 页面](https://pypi.org/project/socialbatchapi/)：

```bash
pip install socialbatchapi
```

```python
from socialbatchapi import SocialBatchAPI

sb = SocialBatchAPI()  # 读取环境变量 SOCIALBATCH_API_KEY

keywords = [{"platform": "douyin", "query": "露营"}, {"platform": "bilibili", "query": "露营"}]
print("最多扣", sb.quote("search", queries=keywords, limit=10)["reserved_total_credits"], "积分")  # 估价免费

found = sb.search(keywords, limit=10)  # 从这一步开始扣积分
```

Node 18 以上，[npm 页面](https://www.npmjs.com/package/socialbatchapi)：

```bash
npm install socialbatchapi
```

```js
import { SocialBatchAPI } from "socialbatchapi";

const sb = new SocialBatchAPI(); // 读取环境变量 SOCIALBATCH_API_KEY

const keywords = [{ platform: "douyin", query: "露营" }, { platform: "bilibili", query: "露营" }];
const price = await sb.quote("search", { queries: keywords, limit: 10 }); // 估价免费
console.log("最多扣", price.reserved_total_credits, "积分");

const found = await sb.search(keywords, { limit: 10 }); // 从这一步开始扣积分
```

也可以直接调接口。先估价，不用密钥：

```bash
curl -X POST https://socialbatchapi.com/v1/quote \
  -H "Content-Type: application/json" \
  -d '{"action": "post", "urls": ["https://www.youtube.com/watch?v=M7lc1UVf-VE"]}'
```

一次超过 20 条怎么取、怎么导表格、怎么转文字，完整例子在 [python/README.md](python/README.md) 和 [js/README.md](js/README.md)。全部参数看[中文接口文档](https://socialbatchapi.com/zh/docs)。

### 常见问题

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

### 仓库里有什么

| 位置 | 内容 |
|---|---|
| [`python/`](python/) | Python 包 |
| [`js/`](js/) | JavaScript 包，里面还有一个转接程序，给只能启动本地命令的 AI 客户端用 |
| [`mcp/`](mcp/README.md) | 接进 AI 助手的命令 |
| [`skills/socialbatch/`](skills/socialbatch/SKILL.md) | 给 AI 助手看的使用说明 |
| [`docs/platforms.md`](docs/platforms.md) | 16 个平台各认哪些链接 |

有问题发邮件到 support@socialbatchapi.com。

---

## English

SocialBatchAPI ([socialbatchapi.com](https://socialbatchapi.com)) gives AI assistants and your own code public data from 16 social platforms worldwide: posts, comments, creator profiles, keyword search results and video transcripts. It is read-only and works through MCP, a REST API, Python and JavaScript.

This repository holds the official open-source clients: a Python client, a JavaScript client with a stdio MCP bridge, copy-paste MCP configs for common agents, and an agent skill.

**Quickstarts:** [MCP](https://socialbatchapi.com/docs/mcp) · [API](https://socialbatchapi.com/docs/api) · [Skill](https://socialbatchapi.com/docs/skill) · [CLI](https://socialbatchapi.com/docs/cli)

### Facts at a glance

- **Platforms (16):** TikTok (`tiktok`), Instagram (`instagram`), YouTube (`youtube`), Threads (`threads`), Facebook (`facebook`), X (`x`), Reddit (`reddit`), LinkedIn (`linkedin`), Douyin (`douyin`), Xiaohongshu (`xiaohongshu`), Bilibili (`bilibili`), Weibo (`weibo`), WeChat Channels (`wechat_channels`), WeChat Official Accounts (`wechat_mp`), Kuaishou (`kuaishou`), Zhihu (`zhihu`). Accepted links: [docs/platforms.md](docs/platforms.md).
- **Batches:** up to 1,000 post links per request. Failed items cost `0 credits` and never stop the rest of the batch. Above 20 items a request returns a batch ID first and you collect the results when it finishes.
- **Prices:** $1 buys 10,000 credits. No monthly fee, and prepaid credits never expire. Prices differ by platform and task, so check [live prices](https://socialbatchapi.com/pricing) and get a free estimate with `POST /v1/quote` first.
- **Empty results:** posts without comments cost nothing. A keyword search that finds nothing costs one page, except on X and Kuaishou.
- **Transcripts:** captions or a ready-made transcript add a flat fee that differs by platform. Otherwise we transcribe the audio at 50 credits per started minute, plus a one-time media fee for each Xiaohongshu video. This is billed by actual length, so the final charge can exceed the quote.
- **Free credits:** eligible new accounts receive `5,000 credits` (`$0.50`), no card required. The [sign-up page](https://socialbatchapi.com/console) shows which sign-in options qualify. Top-ups are non-refundable except where required by law.
- **MCP server:** `https://socialbatchapi.com/mcp` (Streamable HTTP) with 9 tools: `plan_task`, `run_plan`, `batch_quote`, `batch_posts`, `batch_profiles`, `batch_comments`, `batch_search`, `batch_status`, `account_balance`. Clients can connect and list tools without a key. Calling a tool requires an API key or OAuth sign-in.
- **What it does not do:** it does not post, schedule, or publish, and does not read private accounts or DMs.

### Quick start

1. Get an API key at [socialbatchapi.com/console](https://socialbatchapi.com/console). Keys start with `sb_live_`.
2. Save it as an environment variable:

   ```bash
   export SOCIALBATCH_API_KEY="sb_live_YOUR_API_KEY"
   ```

3. Pick one way in.

**An AI assistant.** For Claude Code:

```bash
claude mcp add --transport http --scope user socialbatch https://socialbatchapi.com/mcp --header 'Authorization: Bearer ${SOCIALBATCH_API_KEY}'
```

Then ask in plain words, for example: *"Get the comments on this video as a table and list the ten most common questions."* ChatGPT, Claude and Gemini on the web sign in with OAuth and need no key. Every client has a [step-by-step guide](https://socialbatchapi.com/integrations).

**Python** ([PyPI](https://pypi.org/project/socialbatchapi/), Python 3.9+, standard library only):

```bash
pip install socialbatchapi
```

```python
from socialbatchapi import SocialBatchAPI

sb = SocialBatchAPI()  # reads SOCIALBATCH_API_KEY
print(sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], format="markdown"))
print(sb.search([{"platform": "youtube", "query": "AI workflow"}], limit=20))
```

More: [python/README.md](python/README.md).

**JavaScript** ([npm](https://www.npmjs.com/package/socialbatchapi), Node 18+, no dependencies):

```bash
npm install socialbatchapi
```

```js
import { SocialBatchAPI } from "socialbatchapi";

const sb = new SocialBatchAPI(); // reads SOCIALBATCH_API_KEY
console.log(await sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], { format: "markdown" }));
```

More, including the stdio MCP bridge: [js/README.md](js/README.md).

**REST:**

```bash
curl -X POST https://socialbatchapi.com/v1/posts \
  -H "Authorization: Bearer $SOCIALBATCH_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://www.youtube.com/watch?v=M7lc1UVf-VE"], "format": "markdown"}'
```

### Links

- Console and API keys: https://socialbatchapi.com/console
- API reference: https://socialbatchapi.com/docs (Markdown: https://socialbatchapi.com/docs.md)
- Pricing: https://socialbatchapi.com/pricing (JSON: https://socialbatchapi.com/v1/pricing)
- For agents: https://socialbatchapi.com/llms.txt
- Support: support@socialbatchapi.com

## License

本仓库的代码按 [MIT 许可证](LICENSE)开源。SocialBatchAPI 这个名称和 socialbatchapi.com 上的服务不在许可范围内，使用服务要遵守[服务条款](https://socialbatchapi.com/zh/terms)。

The code in this repository is released under the [MIT License](LICENSE). The SocialBatchAPI name and the hosted service at socialbatchapi.com are not covered by this license; using the service is subject to its [terms](https://socialbatchapi.com/terms).
