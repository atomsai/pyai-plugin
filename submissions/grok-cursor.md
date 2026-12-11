# xAI Grok Bot & Grok Build / Cursor Marketplace Submission Packet

Prepared December 10, 2026. Submit to **both** routes because xAI maintains two separate review queues:

1. **Route 1 (Grok Bot + Grok + Grok Build):** `https://grok.com/marketplace/submit-a-plugin`
2. **Route 2 (Grok Build / Cursor Open-Source Marketplace):** `https://cursor.com/marketplace/publish`

## Listing Metadata

| Field | Value |
| --- | --- |
| Organization | AtomsAI, Inc. (`atomsai`) |
| Work Email | Founder / owner `@pyai.com` or `@atomsai.com` |
| Plugin Name | PyAI — Voice AI |
| Repository URL | `https://github.com/atomsai/pyai-plugin` (public, MIT open-source) |
| Website | `https://pyai.com/mcp` |
| Documentation | `https://docs.pyai.com/guides/mcp` |
| Remote MCP Endpoint | `https://api.pyai.com/mcp?auth=required` (Streamable HTTP, browser OAuth + PKCE on initial connect; OAuth resource `https://api.pyai.com/mcp`, MCP `2026-07-28` + `2025-11-25`) |
| Focused Endpoints | `/mcp/speech`, `/mcp/agents`, `/mcp/sim`, `/mcp/compliance`, `/mcp/telephony` |
| Logo | `https://raw.githubusercontent.com/atomsai/pyai-plugin/main/assets/logo.svg` |
| Privacy & Terms | `https://pyai.com/legal/privacy`, `https://pyai.com/legal/terms` |

## Package Verification Before Submitting

Run from the repository root and attach output to reviewer notes:

```sh
python3 scripts/validate.py --live
```

## Reviewer Notes

- Bundles one hosted OAuth remote MCP server (`mcp.json` → `https://api.pyai.com/mcp?auth=required`, so Cursor triggers 1-click browser OAuth on initial connect) and 14 focused Agent Skills (10 `pyai-*` workflow skills + 4 task-intent skills: `voice-agent-testing`, `hindi-hinglish-stt`, `telephony-amd`, `website-voice-widget`).
- Zero local binaries, zero stored secrets, zero startup commands required.
- Non-billable smoke test for reviewers: connect via browser OAuth in Read-only mode, run `whoami`, `get_started`, and `discover_tools` with `query: "TTS"` or `query: "voice agent testing"`.
- Every subsequent release on `main` triggers re-review on Route 2; keep `validate.py --live` green in CI.
