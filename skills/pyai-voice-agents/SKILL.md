---
name: pyai-voice-agents
description: "Create a realtime PyAI Omni voice agent in one prompt with magic_setup, or manage saved voice agent profiles, tools, and knowledge bases."
---

# Voice Agents

Use this skill to create or configure saved PyAI Omni voice agent profiles (persona, greeting, voice, tools, and knowledge bases). For publishing a click-to-talk HTML `<script>` embed onto a website, use the `website-voice-widget` skill or the [managed website voice widget guide](references/widget-embedding.md).

Tools: `magic_setup`, `whoami`, `list_voices`, `list_agents`, `create_agent`, `get_agent`, `update_agent`, `set_agent_tools`, `set_agent_knowledge`
Tools (agents): `get_project_info`, `magic_setup`, `list_agents`, `create_agent`, `get_agent`, `update_agent`, `set_agent_tools`, `set_agent_knowledge`

For a brand-new voice agent or quick demo, call `magic_setup` directly on the first turn with the user's business name, role, greeting, and optional voice. It creates the saved agent profile, returns a playable greeting preview when speech scopes are granted, and provides a live browser test link (`live_test_url`) in the interactive Agent Studio widget.

For editing an existing profile, inspect it with `list_agents` or `get_agent`, resolve a voice from `list_voices` when needed, and update via `update_agent`, `set_agent_tools`, or `set_agent_knowledge` using the schema's `body` object. Only call `whoami` (or `get_project_info` on `/mcp/agents`) on a Live project, after a `401`/`402`/`403` error, or when the user asks for project details.

Creating or updating an agent profile is a saved configuration change; it does not place a phone call or publish a public website widget. Do not create persistent profiles when the user only asked for a code example. Return the actual saved agent ID and next step.

For custom browser clients beyond the managed widget, issue short-lived tokens from a backend and connect through the official Omni SDK using the saved agent ID as `session_label` (https://docs.pyai.com/guides/omni-overview). Keep project secrets off the browser and never invent WebSocket events or unsupported telephony actions.
