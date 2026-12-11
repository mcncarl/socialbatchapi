# SocialBatchAPI

[English](README.md) | 简体中文

SocialBatchAPI（官网 [socialbatchapi.com](https://socialbatchapi.com)）是面向 16 大海内外社交媒体平台公开数据的只读 REST API 与 Streamable HTTP MCP 服务。

本仓库存放官方开源客户端：Python 客户端、JavaScript 客户端（附 stdio MCP 桥）、主流 Agent 的 MCP 服务配置示例，以及一份 Agent Skill。接口运行在 [socialbatchapi.com](https://socialbatchapi.com)，获取数据需在控制台申请 API 密钥。

## 一眼看懂

- **能获取什么：** 公开帖子、创作者主页、评论、关键词搜索结果与可选的视频文字稿，统一为一套精简的 JSON 或 Markdown 字段。
- **平台（16 个）：**
  - **海外（8 个）：** TikTok（`tiktok`）、Instagram（`instagram`）、YouTube（`youtube`）、Threads（`threads`）、Facebook（`facebook`）、X（`x`）、Reddit（`reddit`）、LinkedIn（`linkedin`）。
  - **国内（8 个）：** 抖音（`douyin`）、小红书（`xiaohongshu`，搜索暂停中）、B站（`bilibili`）、微博（`weibo`）、微信视频号（`wechat_channels`）、微信公众号（`wechat_mp`，暂停中）、快手（`kuaishou`）、知乎（`zhihu`）。
  - 各平台万分制积分价目表与支持链接格式见 [docs/platforms.md](docs/platforms.md)。
- **批量优先：** 单次请求最多 1,000 条帖子链接；已受理批次中的失败项计 `0 credits`（`0 积分`），且不影响同批其余健康条目。
- **万分制积分计费（`$1 = 10,000 credits`，`1 credit = $0.0001`）：**
  - X 帖子或仅主页：`3 credits`（`$0.0003`）
  - YouTube、Instagram、Facebook、Reddit 搜索或帖子：`5 credits`（`$0.0005`）起
  - TikTok、抖音、B站帖子：`10 credits`（`$0.0010`）
  - 列表类接口（主页含近期作品、评论、搜索）：按每页 20 条计费（请求时按 `ceil(limit / 20)` 预留页数，仅按实际交付页数扣费，成功项最少计 1 页）
  - 免费试用：符合条件的新用户通过 Google 验证首登赠 `2,000 credits`（`$0.20`），无需绑卡
  - 预付充值：`$10`（`100,000 credits`，`0%` 加赠）、`$50`（`515,000 credits`，`+3%` 加赠）、`$200`（`2,160,000 credits`，`+8%` 加赠）、`$1,000`（`11,200,000 credits`，`+12%` 加赠）；预付余额永不过期，充值不退款（法律强制除外）
  - 实时价目表：`GET https://socialbatchapi.com/v1/pricing`（无需密钥）
- **文字稿：** 帖子请求开启 `include_transcript=true` 时，有原生字幕按平台加收 `+5` 至 `+50 credits`；无原生字幕启用语音转写时按 `50 credits/分钟` 计费。
- **MCP 服务：** Streamable HTTP 地址 `https://socialbatchapi.com/mcp`，提供 6 个工具（`batch_posts`、`batch_profiles`、`batch_comments`、`batch_search`、`batch_status`、`account_balance`）。客户端不带密钥也能连接并列出工具，调用工具需 API 密钥或 OAuth 登录。Claude Code、Codex、Cursor、VS Code、Gemini CLI、Claude Desktop、Devin Desktop（Windsurf）、Antigravity 的接入方式见 [mcp/README.md](mcp/README.md)。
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
