# Marketplace Submission Overview

Updated December 31, 2026. Repository URL: `https://github.com/atomsai/pyai-plugin` (MIT, v`0.1.8`).

| Field | Value |
| --- | --- |
| Organization | AtomsAI, Inc. |
| Organization handle | `atomsai` |
| Plugin | PyAI: Voice AI |
| Website | `https://pyai.com/mcp` |
| Documentation | `https://docs.pyai.com/guides/mcp` |
| Logo (SVG) | `https://raw.githubusercontent.com/atomsai/pyai-plugin/main/assets/logo.svg` |
| Icon (PNG 400x400) | `https://raw.githubusercontent.com/atomsai/pyai-plugin/main/assets/logo-400.png` |
| Privacy & Terms | `https://pyai.com/legal/privacy`, `https://pyai.com/legal/terms` |

Use a monitored contact email controlled by the submitting owner. Select the account authorized to represent AtomsAI in each marketplace portal.

## Description

PyAI brings voice AI tools to your AI assistant. Build a realtime voice agent in one prompt with `magic_setup`, embed an interruptible website voice widget, generate natural text-to-speech (Speak), transcribe multilingual and Hindi-English recordings with speaker labels (Hear), dub audio (Dub), direct expressive narration (Cast), stress-test and CI-gate voice agents (Sim), audit call compliance (Trace), and summarize calls (Recap). Connect your PyAI project through browser OAuth 2.1 + PKCE with no API keys pasted into chat.

## Review Notes

- **Package format:** Single multi-host plugin bundling 15 Agent Skills (10 core `pyai-*` workflow skills + 5 task-intent skills), 4 OpenClaw CLI skills, and one hosted OAuth remote MCP server (`mcp.json` uses `https://api.pyai.com/mcp?auth=required` for Cursor/Factory; `.mcp.json` and `.vscode/mcp.json` use `https://api.pyai.com/mcp`). Focused single-domain connectors (8 to 21 tools) are also available via `scripts/mcp_config.py`.
- **OAuth 2.1 & session lifecycle:** Supports RFC 7591 Dynamic Client Registration + PKCE `S256`, public PKCE Client ID Metadata Documents (`token_endpoint_auth_method: "none"`, for Claude.ai), `private_key_jwt` CIMD, and `http://localhost` variable-port callbacks (for Claude Code and Codex). Connections renew automatically while in use and end after 30 idle days or one year. Free `Test` projects are preselected during consent when available.
- **Interactive MCP Apps (10 live widgets):** `ui://pyai/agent-studio` (wired to `magic_setup` with inline greeting preview, live test link, and next-step actions), `ui://pyai/speak-player` (voice audition and SDK copy), `ui://pyai/sim-arena` (head-to-head benchmark + Markdown card copy), `ui://pyai/sim-scorecard`, `ui://pyai/hear-transcript`, `ui://pyai/call-summary`, `ui://pyai/compliance-audit`, `ui://pyai/telephony-numbers`, `ui://pyai/cast-director`, and `ui://pyai/dub-player`.
- **Verification:** Run `python3 scripts/validate.py --live` from the repo root. Non-billable reviewer check: connect via browser OAuth and run `get_started` and `discover_tools` with `query: "TTS"`, or `whoami`.
- **Channel packets:** See [submissions/claude.md](submissions/claude.md) for Claude Directory (`https://claude.ai/directory/manage`) and [submissions/grok-cursor.md](submissions/grok-cursor.md) for Cursor & Grok Marketplace (`https://cursor.com/marketplace/publish` and `https://grok.com/marketplace/submit-a-plugin`).
