# SocialBatchAPI（Social Batch API）

[English](README.md) | 简体中文

SocialBatchAPI（也写作 Social Batch API，官网 [socialbatchapi.com](https://socialbatchapi.com)）是一个只读的 REST API 和远程 MCP 服务，读取国内外 11 个社交平台的公开数据。

这个仓库放的是它的开源客户端：Python 客户端、JavaScript 客户端（带 stdio MCP 桥）、各家 Agent 的 MCP 配置，以及一份 Agent Skill。接口本身运行在 socialbatchapi.com，取数据需要在那里申请 API 密钥。

## 一眼看懂

- **能拿到什么：** 公开帖子、创作者主页、评论、关键词搜索结果和可选的视频文字稿，统一成一套精简的 JSON 或 Markdown 字段。
- **平台（11 个）：** 抖音、小红书（RedNote）、B站、微博、微信视频号、微信公众号（暂停中），以及 TikTok、Instagram、YouTube、Facebook、X（Twitter）。各平台价格和支持的链接格式见 [docs/platforms.md](docs/platforms.md)。
- **批量优先：** 一次最多 1,000 条帖子链接；失败的条目 $0.00，也不影响同批其他条目。
- **价格：** 按量美元计费，帖子每条 $0.005 起（多数操作 $0.005–$0.01，最高标价 $0.07）。预付余额永不过期，没有月费套餐和积分包。符合条件的新账号送 $0.20 免费额度，不用绑卡。实时价目表：`GET https://socialbatchapi.com/v1/pricing`（不用密钥）。
- **文字稿：** 有现成字幕时每条视频加 $0.005，没有字幕时语音转写每分钟 $0.005。
- **MCP：** Streamable HTTP 地址 `https://socialbatchapi.com/mcp`，6 个工具（`batch_posts`、`batch_profiles`、`batch_comments`、`batch_search`、`batch_status`、`account_balance`）。客户端不带密钥也能连上并列出工具，调用工具需要 API 密钥或 OAuth 登录。Claude Code、Codex、Cursor、VS Code、Gemini CLI、Claude Desktop、Windsurf、Antigravity 的接法见 [mcp/README.md](mcp/README.md)。
- **不做什么：** 不代发帖、不定时发布，也不读私密账号和私信。

## 快速开始

1. 在 [socialbatchapi.com/dashboard](https://socialbatchapi.com/dashboard) 申请 API 密钥，密钥以 `sb_live_` 开头。
2. 存成环境变量：

   ```bash
   export SOCIALBATCH_API_KEY="sb_live_YOUR_API_KEY"
   ```

3. 选一种接法。

### MCP（给 Agent 用）

Claude Code：

```bash
claude mcp add --transport http --scope user socialbatch https://socialbatchapi.com/mcp \
  --header "Authorization: Bearer $SOCIALBATCH_API_KEY"
```

然后直接用大白话让 Agent 干活，比如：「用 SocialBatchAPI 拿这 20 条抖音链接的文字稿，挑出播放最高的 5 条」。其他客户端见 [mcp/README.md](mcp/README.md)。

### REST

```bash
curl -X POST https://socialbatchapi.com/v1/posts \
  -H "Authorization: Bearer $SOCIALBATCH_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://www.youtube.com/watch?v=M7lc1UVf-VE"], "format": "markdown"}'
```

先免费估价（不扣余额）：

```bash
curl -X POST https://socialbatchapi.com/v1/quote \
  -H "Content-Type: application/json" \
  -d '{"action": "post", "urls": ["https://www.youtube.com/watch?v=M7lc1UVf-VE"]}'
```

### Python

已发布到 [PyPI](https://pypi.org/project/socialbatchapi/)，Python 3.9+，只用标准库：

```bash
pip install socialbatchapi
```

```python
from socialbatchapi import SocialBatchAPI

sb = SocialBatchAPI()  # 读取环境变量 SOCIALBATCH_API_KEY
print(sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], format="markdown"))
print(sb.search([{"platform": "douyin", "query": "AI workflow"}], limit=10))
```

更多用法见 [python/README.md](python/README.md)。

### JavaScript（Node 18+）

已发布到 [npm](https://www.npmjs.com/package/socialbatchapi)，没有依赖：

```bash
npm install socialbatchapi
```

```js
import { SocialBatchAPI } from "socialbatchapi";

const sb = new SocialBatchAPI(); // 读取环境变量 SOCIALBATCH_API_KEY
console.log(await sb.posts(["https://www.youtube.com/watch?v=M7lc1UVf-VE"], { format: "markdown" }));
```

更多用法和 stdio MCP 桥见 [js/README.md](js/README.md)。

## 仓库里有什么

| 路径 | 内容 |
|---|---|
| [`python/`](python/) | Python 客户端，只用标准库（Python 3.9+） |
| [`js/`](js/) | JavaScript 客户端（Node 18+，无依赖）和 `socialbatchapi-mcp`：给只能启动本地命令的 MCP 客户端用的 stdio 桥 |
| [`mcp/`](mcp/README.md) | 各家 Agent 的 MCP 接法 |
| [`skills/socialbatch/`](skills/socialbatch/SKILL.md) | Agent Skill：告诉 Agent 什么时候、怎么调用 SocialBatchAPI |
| [`docs/platforms.md`](docs/platforms.md) | 平台、价格、支持的链接格式和单次请求上限 |

## 链接

- 官网：https://socialbatchapi.com/zh/
- 接口文档：https://socialbatchapi.com/docs（Markdown 版：https://socialbatchapi.com/docs.md）
- 价格：https://socialbatchapi.com/pricing
- MCP 服务：https://socialbatchapi.com/mcp
- 给 Agent 读的说明：https://socialbatchapi.com/llms.txt

## 许可证

本仓库代码按 [MIT 许可证](LICENSE) 开源。SocialBatchAPI 这个名字和 socialbatchapi.com 上的托管服务不在许可范围内，使用服务需遵守其[服务条款](https://socialbatchapi.com/terms)。
