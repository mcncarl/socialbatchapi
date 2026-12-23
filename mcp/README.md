# Connect an agent to the SocialBatchAPI MCP server

- Endpoint: `https://socialbatchapi.com/mcp` (Streamable HTTP)
- Auth header: `Authorization: Bearer sb_live_YOUR_API_KEY`
- Get a key: https://socialbatchapi.com/console (eligible new accounts receive 5,000 free credits, worth $0.50; the page shows which sign-in options qualify)
- Tools: `batch_quote`, `batch_posts`, `batch_profiles`, `batch_comments`, `batch_search`, `batch_status`, `account_balance`
- Use `batch_quote` to check the estimated charge and initial hold before a paid batch. The tool requires authentication and costs zero credits. See the [MCP guide](https://socialbatchapi.com/docs/mcp).
- Check the [platform rates](https://github.com/mcncarl/socialbatchapi/blob/main/docs/platforms.md) before starting a new batch. Previously accepted batches retain their original prices.
- Across 16 platforms, $1 buys 10,000 credits. Failed items cost zero. See [live prices](https://socialbatchapi.com/v1/pricing), [top-up options](https://socialbatchapi.com/pricing) and [platform status](https://socialbatchapi.com/v1/status).

Without a key, a client can still connect and list the tools; calling a tool requires a key (or OAuth sign-in in clients that support it). The snippets below match the step-by-step guides on the website as of 2026-12-11. Agent apps update their config formats periodically, so if a snippet stops working, check the linked guide.

Replace `sb_live_YOUR_API_KEY` with your key, or set `SOCIALBATCH_API_KEY` where the snippet uses it.

## Claude Code

```bash
claude mcp add --transport http --scope user socialbatch https://socialbatchapi.com/mcp \
  --header "Authorization: Bearer sb_live_YOUR_API_KEY"
```

Check with `claude mcp list`. Guide: https://socialbatchapi.com/integrations/claude-code

## Codex

```bash
export SOCIALBATCH_API_KEY="sb_live_YOUR_API_KEY"
codex mcp add socialbatch --url https://socialbatchapi.com/mcp --bearer-token-env-var SOCIALBATCH_API_KEY
```

Or in `~/.codex/config.toml`:

```toml
[mcp_servers.socialbatch]
url = "https://socialbatchapi.com/mcp"
bearer_token_env_var = "SOCIALBATCH_API_KEY"
```

Guide: https://socialbatchapi.com/integrations/codex

## Cursor

`~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` (one project). Set `SOCIALBATCH_API_KEY` in your shell profile and restart Cursor.

```json
{
  "mcpServers": {
    "socialbatch": {
      "url": "https://socialbatchapi.com/mcp",
      "headers": { "Authorization": "Bearer ${env:SOCIALBATCH_API_KEY}" }
    }
  }
}
```

Guide: https://socialbatchapi.com/integrations/cursor

## VS Code (Copilot agent mode)

`~/.copilot/mcp-config.json`, or Command Palette → Chat: Open Customizations → MCP Servers → Add Server:

```json
{
  "mcpServers": {
    "socialbatch": {
      "type": "http",
      "url": "https://socialbatchapi.com/mcp",
      "headers": { "Authorization": "Bearer ${SOCIALBATCH_API_KEY}" },
      "tools": ["*"]
    }
  }
}
```

Guide: https://socialbatchapi.com/integrations/vscode

## Gemini CLI

```bash
gemini mcp add -s user --transport http \
  --header "Authorization: Bearer sb_live_YOUR_API_KEY" socialbatch https://socialbatchapi.com/mcp
```

Or in `~/.gemini/settings.json` (use `httpUrl`; a bare `url` means the older SSE transport):

```json
{
  "mcpServers": {
    "socialbatch": {
      "httpUrl": "https://socialbatchapi.com/mcp",
      "headers": { "Authorization": "Bearer sb_live_YOUR_API_KEY" }
    }
  }
}
```

Guide: https://socialbatchapi.com/integrations/gemini-cli

## Claude Desktop and claude.ai

Customize → Connectors → Add → Add custom connector. Server URL: `https://socialbatchapi.com/mcp`. For sign-in choose API key, paste your key, and send it as `Authorization: Bearer`. If there is no API key option, choose No sign-in and add the request header `authorization: Bearer sb_live_YOUR_API_KEY`.

Fallback for older accounts in `claude_desktop_config.json` (needs Node.js 18+):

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

Guide: https://socialbatchapi.com/integrations/claude-desktop

## Devin Desktop (formerly Windsurf)

`~/.config/devin/mcp_config.json` (`%APPDATA%\devin\mcp_config.json` on Windows). On older Windsurf builds the file is `~/.codeium/windsurf/mcp_config.json` and the address field is `serverUrl`.

```json
{
  "mcpServers": {
    "socialbatch": {
      "url": "https://socialbatchapi.com/mcp",
      "headers": { "Authorization": "Bearer sb_live_YOUR_API_KEY" }
    }
  }
}
```

Guide: https://socialbatchapi.com/integrations/windsurf

## Antigravity

```bash
agy mcp add --type http -H "Authorization: Bearer sb_live_YOUR_API_KEY" socialbatch https://socialbatchapi.com/mcp
```

Or `~/.gemini/config/mcp_config.json`:

```json
{
  "mcpServers": {
    "socialbatch": {
      "serverUrl": "https://socialbatchapi.com/mcp",
      "headers": { "Authorization": "Bearer sb_live_YOUR_API_KEY" }
    }
  }
}
```

Guide: https://socialbatchapi.com/integrations/antigravity

## Clients that can only start a local command (stdio)

Use the stdio bridge from the [`socialbatchapi`](https://www.npmjs.com/package/socialbatchapi) npm package ([source](../js/bin/socialbatchapi-mcp.js)). It forwards stdio JSON-RPC to `https://socialbatchapi.com/mcp` and needs Node 18+ with zero dependencies:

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

Without npm, point the client at a local clone instead: `"command": "node"`, `"args": ["/path/to/socialbatchapi/js/bin/socialbatchapi-mcp.js"]`.

## First things to try

- "Use SocialBatchAPI to check my balance." (free)
- "Use SocialBatchAPI to get the TikTok profile @YOUR_HANDLE with its 10 latest posts, then tell me which post got the most views." (20 credits, one call)
- "Use SocialBatchAPI to search Douyin and Bilibili for 'AI workflow' and summarize the top 10 results on each."

## Remove it

Delete the `socialbatch` entry from the client config and restart the client. To revoke access across every agent at once, delete the API key in the console (`https://socialbatchapi.com/console`).
