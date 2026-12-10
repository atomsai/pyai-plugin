---
name: website-voice-widget
description: "Embed an interruptible browser voice assistant widget on a website with one script tag, strict HTTPS origin allowlists, daily session limits, and zero exposed API keys."
---

# Website Voice Assistant Widget

Use this skill when adding a click-to-talk AI receptionist, product concierge, or support voice widget to a website without building a custom WebRTC/WebSocket backend. Connect the hosted PyAI Voice Agents MCP server (`https://api.pyai.com/mcp/agents` or `https://api.pyai.com/mcp`) via browser OAuth.

Tools: `whoami`, `list_agents`, `create_agent`, `list_published_website_widgets`, `draft_website_widget`, `preview_website_widget`, `publish_website_widget`

Start with `whoami` to verify `org_id`, `project_id`, `env`, billing posture, and scopes (`omni:read`, `omni:session`, `widgets:read`, `widgets:manage`). Visitor voice sessions consume project credits, so confirm the intended project first.

To retrieve an existing embed snippet without creating a new widget, call `list_published_website_widgets` and return the matching saved snippet.

To publish a new website voice widget:
1. Select an existing saved agent via `list_agents` or create a new receptionist profile via `create_agent` (creating a profile does not start a call or publish a widget).
2. Call `draft_website_widget` with the exact HTTPS website origin(s) and explicit daily session limits (total and per-IP). Never use wildcard origins or embed long-lived API keys in browser HTML.
3. Call `preview_website_widget` and show the user the exact allowed origins, daily session limits, revision, and embed snippet.
4. Only after explicit user approval, call `publish_website_widget` with `approved: true` and the previewed revision. If a write times out, call `preview_website_widget` before retrying.
