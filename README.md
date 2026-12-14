<p align="center"><img src="assets/logo.svg" width="88" height="88" alt="PyAI logo"></p>

# PyAI (pyai.com): Voice AI API, MCP Server and Agent Skills

PyAI (`pyai.com`) is a Voice AI API and platform for speech-to-text (Hear), text-to-speech (Speak), realtime voice agents (Omni), managed telephony, call compliance (Trace), call summaries (Recap), voice agent testing (Sim), dubbing and narration. Add an interruptible voice assistant to a website, transcribe a noisy Hindi-English call with speaker labels, test a voice agent before release, or turn a welcome script into audio.

For a visitor who clicks a button and talks on the page, start with the [website voice widget embed](skills/pyai-voice-agents/references/widget-embedding.md). You can inspect the HTML and recorded example before signing in.

To manage your own project, connect with browser OAuth. [Choose one focused server](#focused-domain-mcp-endpoints) for a single workflow, or install the full plugin for workflows that use several products.

The official MCP Registry lists [com.pyai/mcp](https://registry.modelcontextprotocol.io/v0.1/servers/com.pyai%2Fmcp/versions/latest) for both hosted OAuth access and local installation via `@pyai/mcp` (stdio). [Add PyAI to VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522pyai%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fapi.pyai.com%252Fmcp%2522%257D) to review and install the hosted connection directly.

[Setup guide](https://pyai.com/mcp) · [API docs](https://docs.pyai.com) · [PyAI](https://pyai.com)

## What you can do

| Capability | Example request | Skill |
| --- | --- | --- |
| Discover tools | “Show me what PyAI can do for this project.” | `pyai-get-started` |
| Phone calls | “Prepare a call to this number and show me the details before dialing.” | `pyai-calling` |
| Voice agents | “Add a voice assistant to my website that visitors can interrupt.” | `pyai-voice-agents` |
| Text-to-speech (TTS) | “Read this welcome message in a warm voice.” | `pyai-text-to-speech` |
| Speech-to-text (STT) | “Transcribe this Hindi-English call in Latin letters with speaker labels.” | `pyai-transcription` |
| Voice agent testing (Sim) | “Generate a noisy-call simulation suite for this agent and check the CI gate.” | `pyai-sim` |
| Call compliance | “Find missing recording disclosures and show the evidence.” | `pyai-call-compliance` |
| Call summaries | “Summarize this call and extract next steps.” | `pyai-call-summaries` |
| Dubbing | “Dub this recording into a supported target language.” | `pyai-dubbing` |
| Narration | “Turn this script into expressive narration with pauses.” | `pyai-narration` |

Language, voice and rendering availability come from live capabilities. MCP can place explicitly authorized phone calls through managed telephony. Calls require an eligible project, telephony permissions, an owned caller number, an agent and sufficient credits. Creating an agent profile does not start a call. Live Sim suite and benchmark runs consume `sim.minutes` for completed calls; read-only profile discovery, suite generation and CI gate checks do not place calls. For website conversations, use the managed widget or build a custom interface with the realtime SDK.

## Install Agent Skills (`skills.sh`)

Install the PyAI workflow skills into Cursor, Claude Code, Codex, Windsurf or any compatible coding agent with the `skills` CLI:

```sh
npx skills add atomsai/pyai-plugin
```

To inspect available skills without installing or to install a single workflow:

```sh
npx skills add atomsai/pyai-plugin --list
npx skills add atomsai/pyai-plugin --skill pyai-text-to-speech pyai-transcription pyai-sim
```

Installing the Agent Skills supplies workflow instructions and guardrails; connect the hosted MCP server (`https://api.pyai.com/mcp`) below to execute PyAI tools through browser OAuth. A PyAI account and authorized project are required, and generation, calls and live simulation runs consume project usage.

## Connect

Claude Code, Cursor and Factory use the same hosted MCP server and workflow skills. Claude Code can install directly from the AtomsAI marketplace below. Availability in each client’s default directory depends on that directory’s review.

For a direct MCP connection today, add this remote server in your client's MCP settings:

```json
{
  "mcpServers": {
    "pyai": {
      "type": "http",
      "url": "https://api.pyai.com/mcp"
    }
  }
}
```

For **Cursor** (direct `.cursor/mcp.json` or this plugin's `mcp.json`), use `"url": "https://api.pyai.com/mcp?auth=required"` so Cursor initiates 1-click browser OAuth during initial connection rather than connecting unauthenticated (the OAuth resource remains `https://api.pyai.com/mcp`).

Choose Connect/Sign in and complete browser OAuth. Select the intended PyAI project and review the requested scopes. No API key, client secret, local Node runtime or startup script is required for this hosted connection. A PyAI account and authorized project are required; generation consumes project usage.

A marketplace installation supplies the same hosted connection. In Grok Bot, connected apps appear under Settings → Plugins and can be attached with `@`; availability depends on the host's marketplace and account policy. A direct MCP connection loads server tools; installing this plugin also supplies the workflow skills.

## Focused Domain MCP Endpoints

For a smaller tool list and narrower permissions, connect **one** server instead of loading the full plugin alongside it. Each endpoint has its own OAuth audience. Review the project and permissions when you sign in.

For transcribing authorized recordings or reading existing call records, choose `https://api.pyai.com/mcp/transcription`. It uses `whoami` for project information. Do not use this connector for personal health information. The other focused servers below use `get_project_info`. Always inspect the connected tool names and inputs; some differ from the full plugin's skills.

To generate a single connection from this checkout, run **one** of these examples:

```sh
python3 scripts/mcp_config.py transcription --client cursor
python3 scripts/mcp_config.py agents --client vscode
python3 scripts/mcp_config.py speech --client codex
python3 scripts/mcp_config.py sim --client claude --require-login
```

Choose `transcription`, `speech`, `agents`, `telephony`, `sim`, `compliance` or `full`. The command prints a snippet, never edits settings or stores credentials. Merge its entry into the client's existing MCP configuration (TOML for Codex, JSON for Cursor, Claude Code, VS Code and Factory). Use `--require-login` if your client needs an OAuth challenge at connection time. Cursor and Factory use that setting by default.

| Connector | Endpoint | Tools | Focus | Listings |
| --- | --- | ---: | --- | --- |
| **PyAI Speech & Media** (`com.pyai/speech`) | `https://api.pyai.com/mcp/speech` | 19 | Speak TTS, Hear STT, Cast narration and Dubbing | [Glama](https://glama.ai/mcp/connectors/com.pyai/speech) · [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/com.pyai%2Fspeech/versions/latest) |
| **PyAI Telephony** (`com.pyai/telephony`) | `https://api.pyai.com/mcp/telephony` | 19 | Phone numbers, outbound calls, live call control, SMS/MMS, SIP trunks and AMD | [Glama](https://glama.ai/mcp/connectors/com.pyai/telephony) · [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/com.pyai%2Ftelephony/versions/latest) |
| **PyAI Sim** (`com.pyai/sim`) | `https://api.pyai.com/mcp/sim` | 18 | Voice agent simulation suites, benchmarks, load campaigns and CI gates | [Glama](https://glama.ai/mcp/connectors/com.pyai/sim) · [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/com.pyai%2Fsim/versions/latest) |
| **PyAI Voice Agents** (`com.pyai/agents`) | `https://api.pyai.com/mcp/agents` | 17 | Voice agent profiles, website voice widgets and Omni call records | [Glama](https://glama.ai/mcp/connectors/com.pyai/agents) · [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/com.pyai%2Fagents/versions/latest) |
| **PyAI Compliance & Recap** (`com.pyai/compliance`) | `https://api.pyai.com/mcp/compliance` | 16 | Trace call-compliance rules, findings, violations and Recap summaries | [Glama](https://glama.ai/mcp/connectors/com.pyai/compliance) · [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/com.pyai%2Fcompliance/versions/latest) |

To connect a single domain server directly, replace the URL in the `mcpServers` block above with any endpoint from the table (for example, `"url": "https://api.pyai.com/mcp/speech"`).

## More installation options

For Cline, follow [llms-install.md](llms-install.md) for the hosted Streamable HTTP configuration, browser sign-in and a discovery-only check. The Cline marketplace submission is separate from direct installation.

### PyAI Voice & Speech for OpenClaw

Give your assistant a voice, ears and the ability to make approved phone calls. These focused skills use the official PyAI CLI; each can be installed independently and does not automatically install an MCP connection.

| Skill | Ask your assistant | Requirements |
| --- | --- | --- |
| [Hear](openclaw/pyai-hear/SKILL.md) | “Transcribe this voice note.” | Supplied audio; `hear:transcribe`, or `transcribe:jobs` for URL jobs |
| [Speak](openclaw/pyai-speak/SKILL.md) | “Make an audio version of this briefing.” | Requested text; `speak:synthesize` |
| [Recap](openclaw/pyai-recap/SKILL.md) | “Summarize this customer conversation and show its action items.” | Existing recap ID or timed customer/agent utterances; `recap:read` and Recap enabled |
| [Calling](openclaw/pyai-calling/SKILL.md) | “Prepare a call and show me the details before dialing.” | Explicit call authorization, eligible project, `telephony:manage`, owned number, agent and credits |

Hear, Speak and Recap do not require a phone number or telephony permission. Sign in with `pyai login`; processing uses the selected project's credits and permissions. Use only the input the user selected for the task. Generated audio and summaries can be returned to the user; sending them to someone else needs separate authorization.

Each folder under `openclaw/` is a standalone skill package. Hear, Speak and Recap 1.0.0 are publicly available on ClawHub. Install the specific skill with `clawhub install @atomsai/pyai-hear`, `clawhub install @atomsai/pyai-speak`, or `clawhub install @atomsai/pyai-recap`. Repository changes and later versions are not automatically published to ClawHub. The existing calling submission is separate and unchanged; do not bypass its review hold.

For a reproducible OpenClaw test, use an isolated workspace and an explicit skill reference, for example `openclaw agent --local --agent main --message '$pyai-hear Transcribe the audio file /absolute/path/clip.wav'`. Confirm the agent actually reads the installed `SKILL.md`: a successful CLI command alone does not prove that the skill was loaded. Skill names such as `pyai-hear` are not shell commands. The commands are `pyai transcribe`, `pyai speak`, and `pyai recap get` / `pyai request`. Keep the normal host tool and permission controls in place.

The first Voice & Speech release covers Hear, Speak and Recap. Cast, Dub, Trace and realtime Omni are not included in these three skills. For a live conversation on a website, see the managed widget example above.

The [validation record](openclaw/validation.json) identifies the tested skill hashes, live synthetic CLI results, OpenClaw host runs, recovery fixtures and complete static/semantic scans. It distinguishes direct CLI success from actual skill loading and records failures and corrections. Physical speaker playback has not been verified.

[![PyAI Voice AI MCP connector](https://glama.ai/mcp/connectors/com.pyai/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.pyai/mcp)

For engineers and terminal-based agents, install the CLI through the [official Homebrew tap](https://github.com/atomsai/homebrew-tap):

```sh
brew install atomsai/tap/pyai
pyai login
pyai speak "Hello from PyAI" -o hello.wav
```

The speech command consumes project usage. The tap checks for new stable SDK/CLI releases every six hours; run `brew update && brew upgrade pyai` to update an installed copy. See the [CLI guide](https://pyai.com/cli) for npm installation, JSON output and automation.

## Check the connection

An anonymous client can initialize the hosted server and list tools. Choose the intended organization and project when signing in. Before generating media or changing a resource, ask “Use PyAI `whoami` to show the project ID, environment, scopes and billing or usage limits. Stop here.” Confirm the project and resolve any unclear limits before continuing.

To check routing, ask “Use `discover_tools` for a website voice assistant that visitors can interrupt. Show the next step and stop before creating anything.”

## Install in Claude Code

Run these commands in a terminal:

```sh
claude plugin marketplace add atomsai/pyai-plugin
claude plugin install pyai@atomsai
```

Start a fresh Claude Code session. Open `/mcp`, choose the plugin’s PyAI server and sign in to the intended project. Run the identity check above. Use `claude plugin details pyai@atomsai` for the ten skills and one MCP server. Use `claude mcp list` to check the connection. The plugin supplies the hosted connection, so you only need one PyAI entry for this installation.

## Local plugin preview in Cursor

Clone this repository, then open Customize → Plugins → Add → From Local Repository and select the checkout. The included marketplace manifest points to the plugin at the repository root, and `mcp.json` connects to `https://api.pyai.com/mcp?auth=required` so Cursor prompts for browser OAuth on initial connect. Follow [Cursor's current plugin instructions](https://cursor.com/docs/reference/plugins). Grok Bot marketplace installation is a separate path; a local Cursor preview does not establish Grok Bot availability.

## Install in Factory Droid

With [Droid installed](https://docs.factory.ai/droid-cli/quickstart), register this public repository and install the plugin:

```sh
droid plugin marketplace add atomsai/pyai-plugin
droid plugin marketplace list
droid plugin install pyai@pyai-plugin --scope user
```

Droid derives the registered marketplace name from the repository name. If you pin a tag or commit, read the name from `marketplace list` and use it after `pyai@`. Restart Droid, open `/mcp`, and complete PyAI OAuth for the intended project. Begin with the non-generating connection check above. Use `/plugins` to inspect the installed package and its skills.

For MCP tools alone, use `droid mcp add pyai https://api.pyai.com/mcp --type http` instead. Avoid configuring the endpoint twice. Factory's managed connector catalog has a separate review process; installing from this repository does not establish catalog approval. See [Factory's plugin documentation](https://docs.factory.ai/harness/plugins).

## Emergent custom MCP

In Emergent, open **Advanced controls → Select MCP Tools → New MCP Server**. Name it PyAI and paste the hosted HTTP JSON from Connect, then choose **Verify and Save**. On September 20, 2026, Emergent accepted this configuration, but enabling it required a paid plan. Authentication and tool execution in Emergent remain unverified; a saved configuration alone does not prove that OAuth works. See [Emergent's MCP instructions](https://help.emergent.sh/mcp-model-context-protocol).

## Data and permissions

The package contains connection metadata, skills and a logo. It contains no backend implementation or credentials. Requests are processed by the hosted PyAI service within the project access you approve. Client tool permissions and PyAI project scopes both apply. Disconnect/revoke access through the host and PyAI account controls when no longer needed.

Trace/Recap configuration reads may require configure scopes that also allow writes. The skills distinguish reading results from changing configuration. Audio generation and other paid operations are performed for the user's task, not as automatic onboarding tests. Pending jobs retain their IDs to avoid duplicate submissions.

## Troubleshooting

- **Not connected:** complete OAuth in the host. Do not paste credentials into chat.
- **Missing scope:** review project consent for the requested operation. Retrying does not add permission.
- **Usage/credit error:** resolve project billing or limits before retrying.
- **Old labels or missing tools:** refresh the connector's tools list.
- **Pending media job:** retain its ID and poll the status tool rather than submitting again.

## Maintain and validate

Run `python3 scripts/validate.py` for package checks, and `python3 scripts/validate.py --live` to check public OAuth metadata, anonymous initialization and tool listing, and the sign-in challenge for project identity. Neither command creates credentials or consumes generation usage.

The plugin version tracks changes to these files. The hosted MCP service updates independently; clients may need to refresh their tool catalog. This package does not vendor a fixed API schema. See [CONTRIBUTING.md](CONTRIBUTING.md) for maintenance and [SUBMISSION.md](SUBMISSION.md) for marketplace form details.

## Support

Use [GitHub issues](https://github.com/atomsai/pyai-plugin/issues) for plugin packaging and workflow guidance. Do not include tokens, private transcripts or customer recordings in public issues. Account help and product documentation are available through [PyAI](https://pyai.com).

## License

MIT for the integration files. The PyAI name and logo identify the service; the software license does not grant trademark rights or rights to user content.
