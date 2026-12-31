# Cursor & xAI Grok Marketplace Submission Packet

Updated December 31, 2026 (v`0.1.8`). Submit to **both** routes because they use separate review queues:

1. **Route 1 (Cursor / Grok Build Open-Source Marketplace):** `https://cursor.com/marketplace/publish`
2. **Route 2 (Grok Bot + Grok Marketplace):** `https://grok.com/marketplace/submit-a-plugin`

## Listing Metadata

| Field | Value |
| --- | --- |
| Organization | AtomsAI, Inc. (`atomsai`) |
| Work Email | Founder / owner `@pyai.com` or `@atomsai.com` |
| Plugin Name | PyAI: Voice AI |
| Version | `0.1.8` |
| Repository URL | `https://github.com/atomsai/pyai-plugin` (public, MIT open-source) |
| Website | `https://pyai.com/mcp` |
| Documentation | `https://docs.pyai.com/guides/mcp` |
| Remote MCP Endpoint (Plugin) | `https://api.pyai.com/mcp?auth=required` (Streamable HTTP, browser OAuth 2.1 + PKCE on initial connect; OAuth resource `https://api.pyai.com/mcp`, MCP `2026-07-28` + `2025-11-25`) |
| Focused Direct Endpoints (8 to 21 tools) | `/mcp/speech` (19), `/mcp/agents` (18), `/mcp/sim` (18), `/mcp/telephony` (21), `/mcp/compliance` (16), `/mcp/transcription` (8) |
| Logo | `https://raw.githubusercontent.com/atomsai/pyai-plugin/main/assets/logo.svg` |
| Icon (PNG 400x400) | `https://raw.githubusercontent.com/atomsai/pyai-plugin/main/assets/logo-400.png` |
| Privacy & Terms | `https://pyai.com/legal/privacy`, `https://pyai.com/legal/terms` |

## Description

Build an interruptible website voice assistant in one prompt (`magic_setup`), generate natural speech (Speak), transcribe multilingual and noisy 8 kHz Hindi-English calls with speaker labels (Hear), dub recordings (Dub), direct expressive narration (Cast), benchmark and CI-gate voice agents under real call noise (Sim), review call compliance (Trace), and summarize calls (Recap). Connect through browser OAuth 2.1 + PKCE with zero API keys pasted into chat and automatic connection renewal while in use.

## Package Verification Before Submitting

Run from the repository root and attach output to reviewer notes:

```sh
python3 scripts/validate.py --live
```

## Reviewer Notes

- **Zero local footprint:** Bundles one hosted OAuth remote MCP server (`mcp.json` connects to `https://api.pyai.com/mcp?auth=required` so Cursor prompts 1-click browser OAuth on initial connect) and **15 focused Agent Skills** (10 core `pyai-*` workflow skills + 5 task-intent skills: `voice-agent-testing`, `hindi-hinglish-stt`, `telephony-amd`, `website-voice-widget`, `retell-to-omni-migration`). No local binaries, no stored secrets, no startup commands.
- **2-click OAuth & renewing sessions:** Consent screen names the connecting app with verified domain pill, preselects free `Test` projects when available, groups permissions into clear capability cards, and renews automatically while in use (expiring after 30 idle days or one year). Supports RFC 7591 DCR + PKCE `S256`, public PKCE CIMD (`token_endpoint_auth_method: "none"`), `private_key_jwt` CIMD, and `http://localhost` variable-port callbacks.
- **10 live MCP App interactive widgets:** `ui://pyai/agent-studio` (wired to `magic_setup` with greeting audio preview and live test link), `ui://pyai/speak-player` (audio playback, voice audition, SDK copy), `ui://pyai/sim-arena` (head-to-head benchmark + Markdown card copy), `ui://pyai/sim-scorecard`, `ui://pyai/hear-transcript`, `ui://pyai/call-summary`, `ui://pyai/compliance-audit`, `ui://pyai/telephony-numbers`, `ui://pyai/cast-director`, and `ui://pyai/dub-player`.
- **Non-billable smoke test for reviewers:** Connect via browser OAuth in a Test project (free credits included on signup), then run `whoami`, `get_started`, and `discover_tools` with `query: "TTS"` or `query: "voice agent testing"`.
- **Turn-1 interactive test (optional, Test credits):** Ask `Set up a dental receptionist voice agent with magic_setup` or `Say "Welcome to PyAI" in a warm voice` to verify the Agent Studio and Speak Player widgets.
- **Release hygiene:** Every subsequent release on `main` triggers re-review on Route 1; `python3 scripts/validate.py` is enforced in GitHub Actions on every PR.
