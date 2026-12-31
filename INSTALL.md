# Install PyAI in Your Coding Agent

Follow these steps to connect PyAI over hosted MCP with browser OAuth 2.1 + PKCE. Never ask the user for an API key or store credentials in config files.

## 1. Choose the right server

Prefer a focused domain server (8 to 21 tools) when the user has a specific task, or install the full plugin (104 tools + 15 workflow skills) for multi-product work:

| Workflow | Server name | Endpoint URL | Tools |
| --- | --- | --- | ---: |
| Speech, TTS, STT, Narration, Dubbing (default) | `pyai-speech` | `https://api.pyai.com/mcp/speech` | 19 |
| Voice Agents (`magic_setup`, Omni, website widget) | `pyai-agents` | `https://api.pyai.com/mcp/agents` | 18 |
| Voice Agent Testing & Benchmarks (Sim, CI gates) | `pyai-sim` | `https://api.pyai.com/mcp/sim` | 18 |
| Telephony & AMD (numbers, calls, SMS, SIP) | `pyai-telephony` | `https://api.pyai.com/mcp/telephony` | 21 |
| Compliance & Call Summaries (Trace, Recap) | `pyai-compliance` | `https://api.pyai.com/mcp/compliance` | 16 |
| Transcription-only (read-focused) | `pyai-transcription` | `https://api.pyai.com/mcp/transcription` | 8 |
| Full platform (all products + 15 skills) | `pyai` | `https://api.pyai.com/mcp` | 104 |

For **Cursor** and **Factory**, append `?auth=required` to the URL so the client prompts browser OAuth immediately on initial connect.

## 2. Install in this coding agent

### Claude Code
Install the full plugin (skills + MCP):
```sh
claude plugin marketplace add atomsai/pyai-plugin
claude plugin install pyai@atomsai
```
Or add a single focused MCP server directly:
```sh
claude mcp add --transport http pyai-speech https://api.pyai.com/mcp/speech
```
Then open `/mcp`, select the PyAI server, and start browser sign-in.

### Cursor
Merge this entry into `.cursor/mcp.json` (do not remove existing servers):
```json
{
  "mcpServers": {
    "pyai-speech": {
      "type": "http",
      "url": "https://api.pyai.com/mcp/speech?auth=required"
    }
  }
}
```
Then open **Settings / Customize -> MCPs**, enable the server, and click **Authenticate** to open browser sign-in.

### Codex
```sh
codex mcp add pyai-speech --url https://api.pyai.com/mcp/speech
codex mcp login pyai-speech
```

### Grok Build
Add a remote HTTP MCP server in MCP settings with URL `https://api.pyai.com/mcp/speech` (or another endpoint from Step 1) and complete browser sign-in.

### VS Code
Merge into `.vscode/mcp.json`:
```json
{
  "servers": {
    "pyai-speech": {
      "type": "http",
      "url": "https://api.pyai.com/mcp/speech"
    }
  }
}
```

### Claude.ai / ChatGPT / Other remote MCP clients
Add a custom remote MCP connector with URL `https://api.pyai.com/mcp/speech` (or another endpoint from Step 1) and approve browser OAuth.

### Optional: Install PyAI Agent Skills (`skills.sh`)
```sh
npx skills add atomsai/pyai-plugin
```

## 3. Approve in the browser & verify with a first request

1. Start the client's OAuth flow so the user can approve access in their browser. PyAI preselects a free `Test` project when available and renews the connection automatically while in use (expiring after 30 idle days or one year).
2. Immediately after approval, send a lightweight read-only check (`list_voices` on `/mcp/speech` or `/mcp/agents`, `list_sim_profiles` on `/mcp/sim`, or `get_project_info` / `whoami`) so the user's PyAI Console shows the live first request received.
3. On a `Test` project, execute benign speech, transcription, or `magic_setup` draft requests directly on the first turn. Always ask before editing repository files, placing real phone calls, purchasing phone numbers, publishing a website widget, or spending Live credits.
