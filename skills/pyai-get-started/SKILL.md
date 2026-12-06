---
name: pyai-get-started
description: "Connect to PyAI, discover its voice AI tools, or choose between user-approved phone calls, speech, transcription, voice agents, Trace, Recap, Sim testing, dubbing and narration."
---

# Get Started

Use the connected PyAI tool schemas as the source of truth; clients may prefix tool IDs with the server name. If PyAI is disconnected, direct the user to the host's browser sign-in. Keep credentials out of chat. Respect the selected project and the user's authorized task.

Tools: `get_started`, `discover_tools`, `whoami`

Call `get_started` for the current integration guide, then `discover_tools` with the user's use case. Before project operations, use `whoami` to show the project ID, environment, granted scopes and available billing or usage limits. If the project differs from the intended one or the spend is unclear, stop before submitting.

For an anonymous connection check, initialize and list tools. After sign-in, verify identity with `whoami` and use `discover_tools` with the customer’s exact task. Stop there for a discovery-only request.

For application development, consult https://api.pyai.com/openapi.json and https://docs.pyai.com before writing request fields. Use the official SDK for realtime media sessions. Prefer existing user-supplied files and IDs; do not manufacture example customer data in the connected project.

A scope error needs appropriate project consent; a credit error needs user action. Do not loop on either. CLI fallback and setup: https://pyai.com/cli and https://pyai.com/mcp.
