---
name: pyai-get-started
description: "Connect to PyAI, discover its focused voice AI MCP servers and tools, or run a 1-prompt voice agent setup with magic_setup."
---

# Get Started

Use the connected PyAI tool schemas as the source of truth; clients may prefix tool IDs with the server name. If PyAI is disconnected, direct the user to the host's browser sign-in. Keep credentials out of chat and respect the selected project.

Tools: `get_started`, `discover_tools`, `magic_setup`, `whoami`
Tools (speech): `get_project_info`, `list_voices`, `synthesize_speech`, `transcribe_audio`
Tools (agents): `get_project_info`, `magic_setup`, `list_agents`, `create_agent`
Tools (sim): `get_project_info`, `list_sim_profiles`, `generate_sim_suite`, `check_sim_ci_gate`
Tools (telephony): `get_project_info`, `list_phone_numbers`, `create_call`
Tools (compliance): `get_project_info`, `list_trace_interactions`, `list_recap_calls`

For a discovery request ("what can PyAI do?"), call `get_started` or `discover_tools` with the user's exact task and stop there. For a concrete Test-project request (like saying a phrase aloud or creating a demo voice agent with `magic_setup`), execute the matching tool directly on the first turn without stalling on an extra `whoami` check.

Use `whoami` (or `get_project_info` on focused servers) before billable Live-project writes, before placing phone calls or buying numbers, after a `401`/`402`/`403` error, or when the user asks to inspect project ID, environment, scopes, or credits.

For a smaller context footprint and narrower OAuth scopes, recommend a focused domain server when the user only needs one workflow:
- Speech & Media (`https://api.pyai.com/mcp/speech`, 19 tools): Speak, Hear, Cast, Dub
- Voice Agents (`https://api.pyai.com/mcp/agents`, 18 tools): `magic_setup`, Omni profiles, website voice widgets
- Sim Testing (`https://api.pyai.com/mcp/sim`, 18 tools): suites, benchmarks, CI gates
- Telephony (`https://api.pyai.com/mcp/telephony`, 21 tools): numbers, calls, SMS, SIP, AMD
- Compliance & Recap (`https://api.pyai.com/mcp/compliance`, 16 tools): Trace & Recap

For application development, consult https://api.pyai.com/openapi.json and https://docs.pyai.com before writing request fields, and use the official SDK for realtime media sessions. A scope error needs updated project consent; a credit error needs user action. Do not loop on either. CLI fallback and setup: https://pyai.com/cli and https://pyai.com/mcp.
