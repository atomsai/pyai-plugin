---
name: telephony-amd
description: "Configure and audit real-time answering-machine detection (AMD) for outbound calls to distinguish live humans, voicemail beeps, IVR trees, iPhone/Google Call Screen, and dead numbers."
---

# Telephony Answering-Machine Detection (AMD)

Use this skill when setting up or diagnosing answering-machine detection (AMD) for outbound dialers, Twilio or Plivo Media Streams, or voice-agent campaigns. Connect the focused PyAI Telephony MCP server (`https://api.pyai.com/mcp/telephony`) or `https://api.pyai.com/mcp` via browser OAuth.

Tools: `whoami`, `get_amd_config`, `configure_amd`, `list_amd_calls`, `get_amd_call`
Tools (telephony): `get_project_info`, `get_amd_config`, `update_amd_config`

Read-only inspection (`get_amd_config`, `list_amd_calls`, `get_amd_call`) can run directly on the first turn without stalling on an extra check; call `whoami` (or `get_project_info` on `/mcp/telephony`) before writing changes on a Live project or when troubleshooting scopes (`amd:read`, `amd:configure`).

When tuning AMD with `configure_amd`, inspect existing settings via `get_amd_config` first and confirm exact thresholds, webhook URLs, and screening behavior (human, voicemail, IVR, iPhone Live Voicemail, Google Call Screen) with the user before applying persistent changes. Never invent or embed webhook signing secrets in chat.

To investigate misclassification or latency on recent outbound calls, list recent evaluations with `list_amd_calls` and inspect individual verdict reasons, confidence scores, and decision timings via `get_amd_call`. Report exact observed verdicts and timing fields without guessing unmeasured network or carrier delays.

For live bidirectional call audio streaming (`wss://api.pyai.com/v1/amd/stream`, drop-in compatible with Twilio Media Streams), guide the user to the official SDK and docs at https://docs.pyai.com rather than attempting to stream live audio over MCP.
