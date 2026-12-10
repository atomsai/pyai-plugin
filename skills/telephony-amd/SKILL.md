---
name: telephony-amd
description: "Configure and audit real-time answering-machine detection (AMD) for outbound calls to distinguish live humans, voicemail beeps, IVR trees, iPhone/Google Call Screen, and dead numbers."
---

# Telephony Answering-Machine Detection (AMD)

Use this skill when setting up or diagnosing answering-machine detection (AMD) for outbound dialers, Twilio/Plivo Media Streams, or voice-agent campaigns. Connect the hosted PyAI Telephony MCP server (`https://api.pyai.com/mcp/telephony` or `https://api.pyai.com/mcp`) via browser OAuth.

Tools: `whoami`, `get_amd_config`, `configure_amd`, `list_amd_calls`, `get_amd_call`

Start with `whoami` to verify the active project, environment, and scopes (`amd:read`, `amd:configure`). Inspect the existing configuration with `get_amd_config` before proposing or saving any threshold changes.

When tuning AMD with `configure_amd`, confirm exact thresholds, webhook URLs, and screening behavior (human vs voicemail vs IVR vs iPhone Live Voicemail / Google Call Screen) with the user before applying persistent changes. Never invent or embed webhook signing secrets in chat.

To investigate misclassification or latency on recent outbound calls, list recent evaluations with `list_amd_calls` and inspect individual verdict reasons, confidence scores, and decision timings via `get_amd_call`. Report exact observed verdicts and timing fields without guessing unmeasured network or carrier delays.

For live bidirectional call audio streaming (`wss://api.pyai.com/v1/amd/stream`, drop-in compatible with Twilio Media Streams), guide the user to the official SDK and docs at https://docs.pyai.com rather than attempting to stream live audio over MCP.
