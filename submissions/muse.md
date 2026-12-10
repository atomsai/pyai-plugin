# Meta Muse Verified Connector Submission Packet

Prepared December 10, 2026 for [platform.muse.ai](https://platform.muse.ai) (guidelines: [platform.muse.ai/docs](https://platform.muse.ai/docs)).

> **Protocol prerequisite:** Verify `https://pyai.com/.well-known/poppy.json`, `https://pyai.com/.well-known/oauth-protected-resource`, and `https://api.pyai.com/.well-known/oauth-authorization-server` pass the official Poppy 1.0 validator (`foundation` + `interfaces`) live before submitting.

## 5.1 Connector Overview

- **Product name:** PyAI
- **Tagline:** Voice AI for speech synthesis, transcription, voice agents, simulation testing, and call compliance
- **Discovery manifest:** `https://pyai.com/.well-known/poppy.json` (Poppy v1.0)
- **Intended users:** Founders, developers, product teams, QA engineers, and operations teams who generate voiceovers, transcribe recordings, manage website voice widgets, test voice agents, or audit call compliance/summaries.
- **Supported tasks:**
  1. Synthesize natural speech (`Speak`), direct expressive narration (`Cast`), or dub audio/video (`Dub`).
  2. Transcribe audio recordings including Hindi-English code-switched calls with diarization (`Hear`).
  3. Create and manage saved realtime voice agent profiles and website voice widgets (`Omni`).
  4. Generate noisy-call simulation suites, benchmark voice agents, and check CI release gates (`Sim`).
  5. Review call compliance findings/violations (`Trace`) and extract structured call summaries (`Recap`).
  6. Configure answering-machine detection (`AMD`) and manage explicitly approved telephony resources (`Telephony`).
- **Why this connector beats browser use:** Structured OAuth scopes (`scope_hints` distinguish read-only, reversible, and irreversible operations), direct audio artifact delivery with 1-hour bearer links, asynchronous job polling without scraping, and strict project/credit boundary checks via `whoami`.
- **Account / plan restrictions:** Requires a PyAI account and owner/admin project authorization; live usage consumes project credits (graduated signup credit model). Live telephony calls require an eligible live project and owned caller number; test projects cannot place carrier calls.

## 5.2 Business Verification & Contacts

- **Registered legal entity:** AtomsAI, Inc. (Delaware corporation; formerly SaaS Labs US, Inc.)
- **Business address:** 355 Bryant Street, #403, San Francisco, CA 94107, USA
- **Website:** `https://pyai.com`
- **Connector docs:** `https://pyai.com/mcp` and `https://docs.pyai.com/guides/mcp`
- **Privacy Policy:** `https://pyai.com/legal/privacy`
- **Terms of Service:** `https://pyai.com/legal/terms`
- **Support contact:** `support@pyai.com` (and `https://github.com/atomsai/pyai-plugin/issues`)
- **Brand logo:** `https://pyai.com/apple-touch-icon.png` (and `assets/logo-400.png`)
- **Security compliance note:** SOC 2 is in progress (do **not** mark SOC 2 certified until the audit report is issued).

## 5.3 Data Processing Summary

- **Data accessed:** Only the resources within the single PyAI project approved during OAuth consent (voice agent profiles, widgets, transcripts, compliance findings, call summaries, simulation runs, and user-supplied text/audio inputs).
- **Protection:** TLS in transit, audience-bound OAuth 2.0 tokens (`15m` access TTL, rotating `30d` refresh tokens), CIMD `private_key_jwt` (`ES256`/`PS384`) client authentication, per-project isolation, and instant revocation via `https://console.pyai.com` or `POST https://api.pyai.com/auth/mcp/revoke`.
- **Retention & deletion:** Temporary hosted audio artifacts expire after 1 hour and are purged on subsequent artifact writes. Full retention, subprocessor, and deletion rules follow `https://pyai.com/legal/privacy`. Do not submit PHI, payment card numbers, government IDs, or API keys.

## 5.4 Integration Endpoints & Auth

- **Poppy 1.0 Discovery:** `https://pyai.com/.well-known/poppy.json`
- **Apex PRM (RFC 9728):** `https://pyai.com/.well-known/oauth-protected-resource`
- **OAuth Issuer (RFC 8414):** `https://api.pyai.com/.well-known/oauth-authorization-server`
  - Direct Sign-In (`authorization_code` + `S256` PKCE, omitted `resource` supported for company-wide grant)
  - Client auth: OAuth CIMD + `private_key_jwt` (`ES256`, `PS384`), `aud = "https://api.pyai.com"`, max 5m lifetime, `jti` replay protection
  - Per-server audience-bound tokens issued via `resource=<mcp_url>` on `refresh_token` / `authorization_code`
- **Focused MCP Endpoints (Streamable HTTP, MCP `2026-07-28` + `2025-11-25`):**
  - Speech & Media: `https://api.pyai.com/mcp/speech` (`speak:synthesize`, `hear:transcribe`, `transcribe:jobs`, `cast:render`, `dub:render`)
  - Voice Agents: `https://api.pyai.com/mcp/agents` (`omni:session`, `omni:read`, `widgets:read`, `widgets:manage`)
  - Sim Testing: `https://api.pyai.com/mcp/sim` (`sim:read`, `sim:write`, `sim:run`)
  - Compliance & Recap: `https://api.pyai.com/mcp/compliance` (`trace:read`, `trace:configure`, `recap:lookup`, `recap:create`, `recap:configure`)
  - Telephony & AMD: `https://api.pyai.com/mcp/telephony` (`telephony:manage`, `amd:configure`)
  - Full platform: `https://api.pyai.com/mcp`
- **OpenAPI 3.1 Contract:** `https://api.pyai.com/openapi.json`

## 5.5 Dedicated Non-MFA Test Account Checklist (Complete Privately in Portal)

Meta Muse requires a **live, permanently maintained test account with NO SMS/email OTP, magic links, or interactive MFA**:
- [ ] Provision dedicated `muse-reviewer@pyai.com` password-auth account in a sandbox/test organization (exempt from phone-OTP challenge on sign-in) with sufficient test credit balance.
- [ ] Pre-seed 1 saved Omni voice agent profile, 1 sample Trace interaction, 1 sample Recap summary, and 1 completed Sim run so read-only tools return real non-empty records immediately.
- [ ] Verify end-to-end Direct Sign-In consent screen works without OTP/MFA and keep credentials strictly inside the private Meta submission form (never commit to git).
