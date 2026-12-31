---
name: website-voice-widget
description: "Publish a click-to-talk HTML script tag voice widget on a website with strict HTTPS origin allowlists, daily session caps, and zero exposed API keys."
---

# Website Voice Assistant Widget

Use this skill specifically to embed or manage a click-to-talk browser voice widget (`<script>` tag) on a website without building a custom WebRTC or WebSocket backend. Connect the focused PyAI Voice Agents server (`https://api.pyai.com/mcp/agents`) or `https://api.pyai.com/mcp` via browser OAuth.

Tools: `whoami`, `list_agents`, `create_agent`, `list_published_website_widgets`, `draft_website_widget`, `preview_website_widget`, `publish_website_widget`
Tools (agents): `get_project_info`, `list_agents`, `create_agent`, `list_website_widgets`, `draft_website_widget`, `preview_website_widget`, `publish_website_widget`

Read-only lookups (`list_published_website_widgets`, `list_agents`), `draft_website_widget`, and `preview_website_widget` do not expose a live widget and can run directly on the first turn. Call `whoami` (or `get_project_info` on `/mcp/agents`) before publishing on a Live project or when troubleshooting permissions (`omni:read`, `omni:session`, `widgets:read`, `widgets:manage`).

To retrieve an existing embed snippet without creating a new widget, call `list_published_website_widgets` and return the matching saved snippet.

To publish a new website voice widget:
1. Select an existing saved agent via `list_agents` or create a new receptionist profile via `create_agent` (creating a profile does not start a call or publish a widget).
2. Call `draft_website_widget` with the exact HTTPS website origin(s) and explicit daily session limits (total and per-IP). Never use wildcard origins or embed long-lived API keys in browser HTML.
3. Call `preview_website_widget` and show the user the exact allowed origins, daily session limits, revision, and embed snippet.
4. Only after explicit user approval, call `publish_website_widget` with `approved: true` and the previewed revision. Visitor voice sessions consume project credits. If a write times out, call `preview_website_widget` before retrying.
