# SocialBatchAPI

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-mcncarl-socialbatchapi-9c31066b/badge.svg)](https://www.tensorblock.co/mcp/servers/github-mcncarl-socialbatchapi-9c31066b)

[English](README.md) | 简体中文

SocialBatchAPI（官网 [socialbatchapi.com](https://socialbatchapi.com)）是面向 16 大海内外社交媒体平台公开数据的只读 REST API 与 Streamable HTTP MCP 服务。

本仓库存放官方开源客户端：Python 客户端、JavaScript 客户端（附 stdio MCP 桥）、主流 Agent 的 MCP 服务配置示例，以及一份 Agent Skill。接口运行在 [socialbatchapi.com](https://socialbatchapi.com)，获取数据需在控制台申请 API 密钥。

**接入指南**　[CLI](https://socialbatchapi.com/zh/docs/cli) · [API](https://socialbatchapi.com/zh/docs/api) · [Skill](https://socialbatchapi.com/zh/docs/skill) · [MCP](https://socialbatchapi.com/zh/docs/mcp)

CLI 和 Yichen Research Skill 共用一个下载包。使用云端 MCP 可以直接连接。抓取[公众号历史文章](https://socialbatchapi.com/zh/docs/wechat-mp/profiles)时，用 `history_only=true` 获取列表，将 `result.next_cursor` 传给下一页的 `cursor`。把文章链接交给 `/v1/posts`，默认从 `result.text` 读取公开正文。列表和文章分别计费。

**先试一次导出**　[把五篇小红书笔记的一级评论导出为 CSV](https://socialbatchapi.com/zh/answers/export-xiaohongshu-note-comments-to-excel)。每篇一页，每页 500 积分，五篇共 2,500 积分。若只用新用户的 2,000 赠分，可先试四篇。提交前先免费估价。每篇先取一页，成功空页也计费，失败项不扣费。

## 一眼看懂

- **能获取什么：** 公开帖子、创作者主页、评论、关键词搜索结果与可选的视频文字稿，统一为一套精简的 JSON 或 Markdown 字段。
- **平台（16 个）：**
  - **海外（8 个）：** TikTok（`tiktok`）、Instagram（`instagram`）、YouTube（`youtube`）、Threads（`threads`）、Facebook（`facebook`）、X（`x`）、Reddit（`reddit`）、LinkedIn（`linkedin`）。
  - **国内（8 个）：** 抖音（`douyin`）、小红书（`xiaohongshu`）、B站（`bilibili`）、微博（`weibo`）、微信视频号（`wechat_channels`）、微信公众号（`wechat_mp`）、快手（`kuaishou`）、知乎（`zhihu`）。
  - 各平台万分制积分价目表与支持链接格式见 [docs/platforms.md](docs/platforms.md)。
- **批量优先：** 单次请求最多 1,000 条帖子链接；已受理批次中的失败项计 `0 credits`（`0 积分`），且不影响同批其余健康条目。
- **预付积分**　1 美元兑换 10,000 积分。帖子和仅主页按条计费。调用前可用 `POST /v1/quote` 免费估价。
  - 微信公众号可按篇选购正文（275 积分）、互动统计（260 积分）和一级留言（315 积分）。只收成功交付的项目，空留言免费，不含楼中楼。使用 [REST 接口](https://socialbatchapi.com/zh/docs/wechat-mp/profiles)传入 `products`，按账号选购 4–100 篇已含目录和自动翻页。
  - 除公众号按篇选购和留言外，主页含作品、评论和搜索按每页 20 条计。平台上限优先，预留页数按有效条数向上取整。实际交付几页就扣几页，每个成功项至少计一页。
  - 免费试用：符合条件的新用户通过 Google 验证首登赠 `2,000 credits`（`$0.20`），无需绑卡
  - 充值前请核对当前档位与实际到账积分。预付余额永不过期。除法律另有要求外，充值不退款。
  - 查询[实时价格与加赠](https://socialbatchapi.com/zh/pricing)、[API 价目表](https://socialbatchapi.com/v1/pricing)和[各平台状态](https://socialbatchapi.com/v1/status)。
- **文字稿**　字幕和服务商现成文字稿按平台加收固定费用。由本服务进行的音频转写每开始一分钟计 50 积分。小红书音频转写另收每条视频 260 积分的媒体获取费。
- **MCP 服务：** Streamable HTTP 地址 `https://socialbatchapi.com/mcp`，提供 7 个工具（`batch_quote`、`batch_posts`、`batch_profiles`、`batch_comments`、`batch_search`、`batch_status`、`account_balance`）。客户端不带密钥也能连接并列出工具，调用工具需 API 密钥或 OAuth 登录。Claude Code、Codex、Cursor、VS Code、Gemini CLI、Claude Desktop、Devin Desktop（Windsurf）、Antigravity 的接入方式见 [mcp/README.md](mcp/README.md)。
- **不做什么：** 不代发帖、不定时发布，也不读取私密账号或私信。

## 快速开始

1. 在 [socialbatchapi.com/console](https://socialbatchapi.com/console) 申请 API 密钥，密钥以 `sb_live_` 开头。
2. 存成环境变量：

   ```bash
   export SOCIALBATCH_API_KEY="sb_live_YOUR_API_KEY"
   ```

3. 选一种接入方式。

### MCP 服务（给 Agent 用）

Claude Code：

```bash
claude mcp add --transport http --scope user socialbatch https://socialbatchapi.com/mcp \
  --header "Authorization: Bearer $SOCIALBATCH_API_KEY"
```

然后直接用自然语言让 Agent 执行任务，例如：「用 SocialBatchAPI 获取这 20 条抖音链接的文字稿，挑出播放量最高的 5 条」。其他客户端见 [mcp/README.md](mcp/README.md)。

### REST

```bash
curl -X POST https://socialbatchapi.com/v1/posts \
  -H "Authorization: Bearer $SOCIALBATCH_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://www.youtube.com/watch?v=M7lc1UVf-VE"], "format": "markdown"}'
```

先免费估价（不扣积分余额）：

```bash
curl -X POST https://socialbatchapi.com/v1/quote \
  -H "Content-Type: application/json" \
  -d '{"action": "post", "urls": ["https://www.youtube.com/watch?v=M7lc1UVf-VE"]}'
```

### Python

已发布到 [PyPI](https://pypi.org/project/socialbatchapi/)，Python 3.9+，仅使用标准库：

```bash
pip install socialbatchapi
```

```python
from socialbatchapi import SocialBatchAPI

sb = SocialBatchAPI()  # 读取环境变量 SOCIALBATCH_API_KEY
print(sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], format="markdown"))
print(sb.search([{"platform": "douyin", "query": "AI workflow"}], limit=20))
```

更多用法见 [python/README.md](python/README.md)。

### JavaScript（Node 18+）

已发布到 [npm](https://www.npmjs.com/package/socialbatchapi)，零外部依赖：

```bash
npm install socialbatchapi
```

```js
import { SocialBatchAPI } from "socialbatchapi";

const sb = new SocialBatchAPI(); // 读取环境变量 SOCIALBATCH_API_KEY
console.log(await sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], { format: "markdown" }));
```

更多用法与 stdio MCP 桥见 [js/README.md](js/README.md)。

## 仓库目录

| 路径 | 内容 |
|---|---|
| [`python/`](python/) | Python 客户端，仅依赖标准库（Python 3.9+） |
| [`js/`](js/) | JavaScript 客户端（Node 18+，零依赖）与 `socialbatchapi-mcp`：给仅支持启动本地命令的 MCP 客户端使用的 stdio 桥 |
| [`mcp/`](mcp/README.md) | 各主流 Agent 连接 MCP 服务的配置说明 |
| [`skills/socialbatch/`](skills/socialbatch/SKILL.md) | Agent Skill：指导 Agent 何时及如何调用 SocialBatchAPI |
| [`docs/platforms.md`](docs/platforms.md) | 16 大平台万分制积分价目表、支持链接格式与单次请求上限 |

## 链接

- 官网：https://socialbatchapi.com/zh/
- 控制台与密钥：https://socialbatchapi.com/console
- 接口文档：https://socialbatchapi.com/docs（Markdown 版：https://socialbatchapi.com/docs.md）
- 价格说明：https://socialbatchapi.com/pricing（JSON：https://socialbatchapi.com/v1/pricing）
- MCP 服务：https://socialbatchapi.com/mcp
- 给 Agent 读的说明：https://socialbatchapi.com/llms.txt
- 支持邮箱：support@socialbatchapi.com

## 许可证

本仓库代码按 [MIT 许可证](LICENSE) 开源。SocialBatchAPI 品牌名称及 socialbatchapi.com 上的托管服务不在该许可证范围内，使用服务需遵守其[服务条款](https://socialbatchapi.com/terms)。
