---
name: pyai-text-to-speech
description: "Generate natural speech, voiceovers or spoken prompts from text using PyAI Speak text-to-speech (TTS)."
---

# Text To Speech

Use the connected PyAI tool schemas as the source of truth; clients may prefix tool IDs with the server name. If PyAI is disconnected, direct the user to the host's browser sign-in. Keep credentials out of chat and respect the selected project.

Tools: `whoami`, `list_voices`, `synthesize_speech`, `get_audio_job`
Tools (speech): `get_project_info`, `list_voices`, `synthesize_speech`

When the user asks to synthesize speech, call `synthesize_speech` directly on the first turn. If no voice is specified, omit `voice_id` to use the default voice; call `list_voices` when the user asks to pick a voice, accent, or language. For requests over 300 characters, pass a fresh `async_job_id` and poll `get_audio_job` until done or error. Only call `whoami` (or `get_project_info` on `/mcp/speech`) before generating on a Live project, after a `401`/`402`/`403` error, or when the user asks for project limits.

Generation consumes project usage; a request for working code alone is not a request to synthesize audio. On the hosted MCP connection, present the returned playable audio or download link and do not supply a local `output_path`.

Do not automatically repeat synthesis after an uncertain timeout. State what is known about the result and avoid duplicate charges. Always return the actual media produced by PyAI, never a fabricated file or URL.
