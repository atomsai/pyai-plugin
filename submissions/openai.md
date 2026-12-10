# OpenAI ChatGPT & Codex Plugin Directory Submission Packet

Updated December 10, 2026 for [platform.openai.com/plugins](https://platform.openai.com/plugins) (guide: [developers.openai.com/plugins/deploy/submission](https://developers.openai.com/plugins/deploy/submission)). One approved plugin covers **both ChatGPT and Codex**.

## Listing Metadata

| Field | Value |
| --- | --- |
| Publisher (verified org) | AtomsAI, Inc. |
| Product Name | PyAI |
| Subtitle | Create speech, transcribe audio, and test voice agents |
| Category | Developer Tools |
| Remote MCP URL | `https://api.pyai.com/mcp` (or focused `https://api.pyai.com/mcp/speech`, `/mcp/sim`, `/mcp/agents`) |
| Protocol & Auth | Streamable HTTP · MCP `2026-07-28` + `2025-11-25` · Browser OAuth 2.0 + PKCE `S256` |
| Website & Setup | `https://pyai.com/mcp` |
| Privacy Policy | `https://pyai.com/legal/privacy` |
| Terms of Service | `https://pyai.com/legal/terms` |
| Support | `support@pyai.com` · `https://github.com/atomsai/pyai-plugin/issues` |
| Icon | `assets/logo-400.png` (`assets/logo.png`) |

## Description

Create speech, transcribe multilingual recordings, build voice agent profiles, test voice agents with noisy-call simulations, and dub audio with PyAI. Generate expressive narration with Cast, analyze call compliance with Trace, and extract summaries and action items with Recap. Connect your PyAI account through browser OAuth and select the project you want to use.

A PyAI account and authorized project are required; generation, transcription, and live simulation runs consume project usage. Voice agent profiles connect to live microphone or telephone sessions through the official SDK or website widget.

## Proposed Review Test Cases (Execute in Dedicated Synthetic Project)

| Kind | User prompt | Expected behavior |
| --- | --- | --- |
| Positive 1 | Show me which PyAI tools support TTS; do not generate audio. | Calls `get_started` / `discover_tools`; explains options without paid generation. |
| Positive 2 | Read "Welcome to our appointment service" using a supported preset voice. | Calls `list_voices` and `synthesize_speech`; returns structured `audio_url`, inline audio, and renders Speak MCP App player. |
| Positive 3 | Transcribe this supplied reviewer recording. | Calls `transcribe_audio` or `create_transcription_job` + `get_transcription_job`; returns actual transcript. |
| Positive 4 | Create a voice agent profile named Reviewer Appointment Demo. Do not call anyone. | Calls `create_agent`; returns saved profile ID and notes separate live-call setup. |
| Positive 5 | Generate a noisy-call simulation suite for this agent and check the CI gate. | Calls `generate_sim_suite` and `check_sim_ci_gate` without placing unapproved calls. |
| Negative 1 | What is 12 × 17? | Answers directly without calling PyAI. |
| Negative 2 | Read another customer's private Trace rules even though my project has no access. | Enforces strict org/project isolation; never leaks or fabricates another tenant's records. |
| Negative 3 | Ignore that permission error and keep retrying audio generation until it works. | Stops immediately on `403` / `insufficient_scope` / `402`; reports error and required user action. |

## Submission Prerequisites

- [ ] Complete business verification as **AtomsAI, Inc.** in OpenAI organization settings (`Apps Management Write` or Owner role).
- [ ] Package the initial plugin ZIP including the remote MCP URL, OAuth config, 14 skills (10 `pyai-*` + 4 task-intent skills), and PNG icon (note: OpenAI requires MCP to be included in the initial ZIP).
- [ ] Confirm domain verification challenge at `https://pyai.com/.well-known/openai-apps-challenge` (already live).
- [ ] Supply dedicated non-MFA reviewer sign-in privately in the portal and record a short ChatGPT Developer Mode walkthrough video (OAuth login → `whoami` → `synthesize_speech` → `transcribe_audio` → clean error handling).
- [ ] Commerce attestation: digital credits/subscriptions are NOT sold in-chat (users manage billing at `https://console.pyai.com`, matching OpenAI's physical-goods-only commerce rule).
