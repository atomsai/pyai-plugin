# Claude Directory & Marketplace Submission Packet

Updated December 10, 2026 for [claude.ai/directory/manage](https://claude.ai/directory/manage) (docs: [claude.com/docs/directory/publish](https://claude.com/docs/directory/publish)).

> **Submission tip:** Submit as a **Plugin bundle** (remote MCP connector + Agent Skills + MCP Apps interactive UI) from the long-term owning `AtomsAI` organization on a paid Claude plan (`Pro`, `Max`, `Team`, or `Enterprise`). For enterprise buyers with committed Anthropic spend, also apply on the separate Claude Marketplace commercial track.

## Listing Fields

| Field | Copy |
| --- | --- |
| Name | PyAI |
| Publisher | AtomsAI, Inc. |
| Tagline | Create speech, transcribe audio, test and build voice agents |
| Suggested categories | Developer tools; Productivity; Audio |
| Website & setup | `https://pyai.com/mcp` |
| Documentation | `https://docs.pyai.com/guides/mcp` |
| Support | `support@pyai.com` · `https://github.com/atomsai/pyai-plugin/issues` |
| Privacy | `https://pyai.com/legal/privacy` |
| Terms | `https://pyai.com/legal/terms` |
| Icon | `https://raw.githubusercontent.com/atomsai/pyai-plugin/main/assets/logo-400.png` |
| Suggested permanent slug | `pyai` |

## Description

Create speech, transcribe multilingual recordings, build voice agent profiles, test voice agents with noisy-call simulations, and dub audio with PyAI. Generate expressive narration with Cast, analyze call compliance with Trace, and extract structured call summaries with Recap. Connect your PyAI account through browser OAuth and choose the project you want to use.

A PyAI account and authorized project are required. Audio generation, transcription, and live simulation runs consume project usage. Supported voices, languages, and rendering options are discovered live from the connected server.

## Connection & Endpoints

- **Recommended focused connectors** (separate OAuth audiences, minimal scopes):
  - `https://api.pyai.com/mcp/speech` (19 tools — Speak, Hear, Cast, Dub)
  - `https://api.pyai.com/mcp/agents` (17 tools — Omni voice agents & website widgets)
  - `https://api.pyai.com/mcp/sim` (18 tools — Sim voice-agent testing & CI gates)
  - `https://api.pyai.com/mcp/compliance` (16 tools — Trace compliance & Recap summaries)
  - `https://api.pyai.com/mcp/transcription` (8 tools — dedicated read/transcribe connector for Claude chat)
- **Full-platform endpoint:** `https://api.pyai.com/mcp` (100 tools, MCP `2026-07-28` + `2025-11-25`, Streamable HTTP)
- **OAuth discovery:** `https://api.pyai.com/.well-known/oauth-authorization-server` & `https://api.pyai.com/.well-known/oauth-protected-resource/mcp` (supports DCR + PKCE `S256` and OAuth CIMD `private_key_jwt`).
- **Interactive UI:** Supports MCP Apps (`io.modelcontextprotocol/ui`, `ui://pyai/speak-player`, `ui://pyai/hear-transcript`, `ui://pyai/sim-scorecard` once Wave 2 deploys).

## Demonstration Prompts

1. Show me which PyAI tools support text-to-speech and check my connected project limits (no generation).
2. Read "Welcome to AtomsAI customer care" aloud using a warm English voice.
3. Transcribe this supplied Hindi-English call recording with speaker labels and timestamps.
4. Create an appointment-booking voice agent profile (do not place a call).
5. Generate a noisy-call simulation suite for my voice agent and check the CI gate.
6. Summarize this authorized call and extract next steps with Recap.

## Pre-Submission Checklist

- [ ] Sign in to `https://claude.ai/directory/manage` as an Owner of the `AtomsAI` paid organization.
- [ ] Supply dedicated non-MFA reviewer credentials privately inside the portal form (never commit to git).
- [ ] Attach screenshots of MCP Apps widgets (Speak player, Hear transcript viewer, Sim scorecard) once Wave 2 is live.
- [ ] Complete portal data-handling and policy attestations (note: SOC 2 is in progress — do not claim certified).
