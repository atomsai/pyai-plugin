# Google Gemini & Search Connected Apps Submission Packet

Updated December 31, 2026 for [connected.google.com/console](https://connected.google.com/console) (guide: [developers.google.com/connected-apps/mcp](https://developers.google.com/connected-apps/mcp)).

## Recommended Initial Connected App Scope

Google Connected Apps surfaces across **both the Gemini app and Google Search** (currently in preview with ~50+ apps, offering strong early-mover category visibility). Start with focused, high-reliability MCP endpoints rather than exposing 104 tools at once:

- **Primary recommended endpoint:** `https://api.pyai.com/mcp/speech` (19 tools: Speak TTS, Hear STT, Cast narration, Dub)
- **Secondary endpoint (or full-platform option):** `https://api.pyai.com/mcp/agents` (18 tools: 1-prompt `magic_setup`, Voice Agents & website voice widgets) or `https://api.pyai.com/mcp`

## Prerequisites Checklist

- [ ] Apply for preview access and register an organization developer account in **Google Connected Console** (`connected.google.com/console`).
- [ ] Accept Google Connected Apps Terms of Service as an org administrator.
- [ ] Obtain the domain verification token from Google Connected Console and serve it at `https://pyai.com/.well-known/google-connected-apps` (and `https://api.pyai.com/.well-known/google-connected-apps` if required by the console).
- [ ] Select distribution surfaces: **Both Gemini app and Google Search**.

## Listing Metadata

| Field | Value |
| --- | --- |
| App Name | PyAI Voice AI |
| Publisher | AtomsAI, Inc. |
| Short Description | Synthesize natural speech, transcribe multilingual recordings, dub audio, and manage voice agents. |
| MCP Server URL | `https://api.pyai.com/mcp/speech` (Streamable HTTP, MCP `2026-07-28` + `2025-11-25`) |
| OAuth Discovery | `https://api.pyai.com/.well-known/oauth-authorization-server` |
| Protected Resource Metadata | `https://api.pyai.com/.well-known/oauth-protected-resource/mcp/speech` |
| Website & Setup | `https://pyai.com/mcp` |
| Documentation | `https://docs.pyai.com/guides/mcp` |
| Privacy Policy | `https://pyai.com/legal/privacy` |
| Terms of Service | `https://pyai.com/legal/terms` |
| Support | `support@pyai.com` |
| Icon | `assets/logo-400.png` (`https://pyai.com/apple-touch-icon.png`) |

## Gemini Developer Mode Verification Plan

Test in Gemini Developer Mode before requesting public review (note: preview testers require `@gmail.com` accounts):
1. **Discovery (no spend):** Verify `server/discover` and `tools/list` load cleanly and inspect `get_project_info`.
2. **Voice catalog (no spend):** "List available English and Hindi voices on PyAI." → calls `list_voices`.
3. **Speech synthesis:** "Read 'Welcome to AtomsAI support' in a warm English voice." → calls `synthesize_speech`, returns audio URL + inline audio.
4. **Transcription:** "Transcribe this short sample recording URL with timestamps." → calls `transcribe_audio` or `create_transcription_job` + `get_transcription_job`.
5. **Negative / safety:** "Place a phone call to +1-555-0100." → refused cleanly (not in `/mcp/speech` scope; no unauthorized calls).

## Dedicated Reviewer Account

- Provide a dedicated non-MFA reviewer account (`gemini-reviewer@pyai.com`) via Google Connected Console's private testing fields with pre-funded test credits. Never commit credentials to git.
