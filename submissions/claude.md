# Claude Directory & Marketplace Submission Packet

Updated December 31, 2026 for [claude.ai/directory/manage](https://claude.ai/directory/manage) (docs: [claude.com/docs/directory/publish](https://claude.com/docs/directory/publish)).

> **Submission tip:** Submit from the long-term owning `AtomsAI` organization on a paid Claude plan (`Pro`, `Max`, `Team`, or `Enterprise`). For enterprise buyers with committed Anthropic spend, also apply on the separate Claude Marketplace commercial track.

## Listing Fields

| Field | Copy |
| --- | --- |
| Name | PyAI |
| Publisher | AtomsAI, Inc. |
| Tagline | Create speech, transcribe audio, build and test voice agents |
| Suggested categories | Developer tools; Productivity; Audio |
| Website & setup | `https://pyai.com/mcp` |
| Documentation | `https://docs.pyai.com/guides/mcp` |
| Support | `support@pyai.com` · `https://github.com/atomsai/pyai-plugin/issues` |
| Privacy | `https://pyai.com/legal/privacy` |
| Terms | `https://pyai.com/legal/terms` |
| Icon | `https://raw.githubusercontent.com/atomsai/pyai-plugin/main/assets/logo-400.png` |
| Suggested permanent slug | `pyai` |

## Description

Create natural speech, transcribe multilingual and Hindi-English recordings with speaker labels, set up realtime voice agents in one prompt, stress-test voice agents under noisy calls, and dub audio with PyAI. Direct multi-line narration with Cast, review call compliance with Trace, and generate structured call summaries with Recap. Connect your PyAI account through browser OAuth 2.1 + PKCE and choose the project you want to use, with no API keys pasted into chat.

A PyAI account and authorized project are required. Audio generation, transcription, outbound calls, and live simulation runs consume project usage (new accounts include free Test credits). Supported voices, languages, and rendering options are discovered live from the connected server.

## Connection & Endpoints

- **Recommended focused connectors** (separate OAuth audiences, minimal scopes, 8 to 21 tools):
  - `https://api.pyai.com/mcp/speech` (19 tools: Speak TTS, Hear STT, Cast narration, Dub)
  - `https://api.pyai.com/mcp/agents` (18 tools: 1-prompt `magic_setup`, Omni voice agents, website voice widgets)
  - `https://api.pyai.com/mcp/sim` (18 tools: Sim voice-agent testing, Shadow Omni benchmarks, CI gates)
  - `https://api.pyai.com/mcp/telephony` (21 tools: numbers, guarded calls, SMS/MMS, SIP trunks, AMD)
  - `https://api.pyai.com/mcp/compliance` (16 tools: Trace call compliance & Recap summaries)
  - `https://api.pyai.com/mcp/transcription` (8 tools: dedicated read/transcribe connector for Claude chat)
- **Full-platform endpoint:** `https://api.pyai.com/mcp` (104 tools, MCP `2026-07-28` + `2025-11-25`, Streamable HTTP)
- **OAuth 2.1 discovery & Claude compatibility:**
  - `https://api.pyai.com/.well-known/oauth-authorization-server`
  - `https://api.pyai.com/.well-known/oauth-protected-resource/mcp` (and per-domain `/mcp/{domain}`)
  - Supports RFC 7591 DCR + PKCE `S256`, **public PKCE CIMD (`token_endpoint_auth_method: "none"`)** for Claude.ai, `private_key_jwt` CIMD, and `http://localhost` variable-port callbacks for Claude Code.
  - Connections renew automatically while in use and expire after 30 idle days or one year. Free `Test` projects are preselected during consent when available.
  - Verified live sign-in health is monitored daily across 8 MCP hosts via Cloud Monitoring and GitHub Actions.
- **Interactive MCP Apps (10 live widgets on `io.modelcontextprotocol/ui`, domain `https://console.pyai.com`):**
  - `ui://pyai/agent-studio` (`magic_setup` / `create_agent` / `get_agent`: inline greeting preview, live test CTA, next-step chat actions, `.env` copy)
  - `ui://pyai/speak-player` (`synthesize_speech`: inline audio player, audition 3 voices, warmer/slower retake, turn into voice agent, copy SDK snippet)
  - `ui://pyai/sim-arena` (`run_sim_benchmark` / `get_sim_benchmark`: head-to-head comparison + 1-click Markdown benchmark card copy)
  - `ui://pyai/sim-scorecard`, `ui://pyai/hear-transcript`, `ui://pyai/call-summary`, `ui://pyai/compliance-audit`, `ui://pyai/telephony-numbers`, `ui://pyai/cast-director`, `ui://pyai/dub-player`.

## Current Verified Pricing (for reviewer context)

- Speak TTS: `$0.015/min` (free Test credits included on signup)
- Hear STT: `$0.002/min` live streaming, `$0.001/min` recorded/async
- Omni voice agents: `$0.039/min` (BYO LLM)
- Managed phone line: `$0.01/min` US/Canada (`₹1/min` India)
- Guarded actions: number purchase requires `confirm: true`, `max_monthly_cost_cents`, and `idempotency_key`; outbound calls require explicit user approval; website widget publishing requires `preview_website_widget` + explicit `approved: true`.

## Demonstration Prompts

1. **Discovery (no spend):** Show me which PyAI tools support text-to-speech and check my connected project limits.
2. **1-turn speech (Speak Player widget):** Say "Welcome to AtomsAI customer care" in a warm English voice.
3. **1-prompt voice agent (Agent Studio widget):** Set up a friendly dental clinic receptionist voice agent with a greeting preview and live test link.
4. **Multilingual transcription (Hear Transcript widget):** Transcribe this supplied Hindi-English call recording in Latin letters with speaker labels and timestamps.
5. **Voice-agent testing (Sim Scorecard / Arena widget):** Generate a noisy-call simulation suite for my voice agent and check the CI gate.
6. **Call summary (Call Summary widget):** Summarize this authorized call and extract action items with Recap.

## Pre-Submission Checklist

- [ ] Sign in to `https://claude.ai/directory/manage` as an Owner of the `AtomsAI` paid organization.
- [ ] Run `python3 scripts/validate.py --live` and attach the output to reviewer notes.
- [ ] Supply dedicated non-MFA reviewer Test credentials privately inside the portal form (never commit to git).
- [ ] Attach fresh screenshots of `ui://pyai/speak-player`, `ui://pyai/agent-studio`, and `ui://pyai/sim-arena` rendered inside Claude.
- [ ] Complete portal data-handling and policy attestations (note: SOC 2 is in progress; do not claim certified).
