# 接进 AI 助手 / Connect an AI assistant

地址 / Endpoint: `https://socialbatchapi.com/mcp` (Streamable HTTP)

## 中文

- ChatGPT、Claude、Gemini 的网页版，还有 DeepSeek Harness：添加这个地址，按提示登录授权，不用密钥。
- Claude Code、Codex、WorkBuddy、Cursor 这些：要填密钥，在[控制台](https://socialbatchapi.com/zh/console)的「API 密钥」里建。
- 每一款的图文步骤都在[接入教程](https://socialbatchapi.com/zh/integrations)，客户端改版后以那里为准。
- 没填密钥也能连上、能看到工具，但一用就会提示要授权。

## English

- ChatGPT, Claude and Gemini on the web, and DeepSeek Harness: add the endpoint and sign in when asked. No key needed.
- Claude Code, Codex, WorkBuddy, Cursor and similar apps: use an API key from the [console](https://socialbatchapi.com/console).
- Step-by-step guides for every client: https://socialbatchapi.com/integrations. Client apps change often, so the guides are the reference.
- A client can connect and list the tools without a key. Calling a tool requires a key or OAuth sign-in.

## Claude Code (2.1.119 or later)

第一行运行后粘贴密钥，按回车，屏幕上不会显示。Paste your key after the first line. It stays hidden.

```bash
read -rs SOCIALBATCH_API_KEY && export SOCIALBATCH_API_KEY
claude mcp add --transport http --scope user socialbatch https://socialbatchapi.com/mcp --header 'Authorization: Bearer ${SOCIALBATCH_API_KEY}'
```

## Codex

```bash
read -rs SOCIALBATCH_API_KEY && export SOCIALBATCH_API_KEY
codex mcp add socialbatch --url https://socialbatchapi.com/mcp --bearer-token-env-var SOCIALBATCH_API_KEY
```

## 只能启动本地命令的客户端 / Clients that only start a local command

Node 18+：

```json
{
  "mcpServers": {
    "socialbatch": {
      "command": "npx",
      "args": ["-y", "socialbatchapi"],
      "env": { "SOCIALBATCH_API_KEY": "sb_live_YOUR_API_KEY" }
    }
  }
}
```

## 工具 / Tools

| Tool | 用途 | What it does |
|---|---|---|
| `plan_task` | 用大白话说要办的事，返回带报价的计划，免费 | Turns a plain-language request into a priced plan, free |
| `run_plan` | 你同意以后，执行这份计划 | Runs the plan after you approve |
| `batch_quote` | 免费估价 | Free estimate |
| `batch_posts` | 取作品，可以带文字稿 | Posts, with optional transcripts |
| `batch_profiles` | 取账号和最近作品 | Profiles with recent posts |
| `batch_comments` | 取评论 | Comments |
| `batch_search` | 搜关键词 | Keyword search |
| `creator_datasets` | 列出星图和蒲公英有哪些达人数据和单价，免费 | Lists the Xingtu and Pugongying creator data with prices, free |
| `batch_xingtu` | 取抖音达人的星图报价、画像和商单作品 | Douyin creators' rates, audience and sponsored videos from Xingtu |
| `batch_pugongying` | 取小红书博主的蒲公英报价、画像和笔记表现 | Xiaohongshu creators' rates, audience and note figures from Pugongying |
| `batch_status` | 查进度，取结果 | Progress and results |
| `account_balance` | 查余额，免费 | Balance, free |
