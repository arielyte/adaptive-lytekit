---
name: adaptive-model-router
description: Recommend a coding client, model and reasoning settings for a substantial Control Room handoff or on explicit request in Codex CLI, Claude Code or Antigravity CLI. Skip ordinary conversations and direct ChatGPT Work.
---

# Adaptive Model Router

Adaptive Lytekit · 2.0.0-m6.1

## Activation

Use this advisory policy for a substantial Control Room handoff to Codex CLI, Claude Code or Google Antigravity CLI (`agy`), or when the user explicitly invokes it in one of those CLIs. In a coding CLI, stop here unless the user explicitly requested this skill. Ordinary ChatGPT conversations and direct ChatGPT Work are outside scope, including Work implementation, file edits, GitHub operations and asset uploads. A Control Room in Work may prepare an external CLI handoff.

Respect the user's chosen client. When the user leaves the choice open, compare plausible clients from all three ecosystems. Any can be the first choice. The user selects the primary configuration. Leave authentication, billing and global settings alone. Give deterministic commands directly when they replace the handoff.

In an implementing CLI, keep the approved client, model, effort, speed, execution plan and checks. For a fixed experiment or handoff, skip discovery, recall and routing unless a material constraint changes. Stop on unavailable required settings. Read task restrictions before discovery and skip Git for exports or when prohibited.

In the Control Room, use the agreed structure, mode and verification needs. Share one discovery pass and one handoff. Never invoke skills recursively.

## Discover only what could change the decision

1. Check session metadata, the model picker, supported read-only commands or user-provided availability. Establish the client, account access, selectable identifiers and active settings as needed. When a Control Room cannot see an account, mark availability or quota as unconfirmed.
2. Check current official catalogs, controls and usage docs for plausible configurations. Include newer families, partner models, and fast, specialized or local options where supported. A public release, API identifier or displayed quota group alone does not establish client access.
3. Use relevant independent results or representative user tests only when they could resolve a consequential choice. Reuse reliable findings for up to seven days by default, recording date, client, access and usage caveats. Refresh sooner on a material version, access or task change. Treat quota readings as time-sensitive and skip them when they cannot change the decision.

| Client | Controls to verify |
| --- | --- |
| Codex CLI | Check `/model`, effort and service tier. Verify worker overrides, inherited tier and CLI goal support. Desktop Persistent mode can fix effort and has different controls. [Models](https://learn.chatgpt.com/docs/models) · [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Long-running work](https://learn.chatgpt.com/docs/long-running-work) |
| Claude Code | Check the backend, `/model`, `/effort`, and Fast mode support and cost if relevant. Consider `opusplan` when its planning/execution split fits. Verify worker overrides separately. [Models](https://code.claude.com/docs/en/model-config) · [Subagents](https://code.claude.com/docs/en/sub-agents) · [Fast mode](https://code.claude.com/docs/en/fast-mode) |
| Antigravity CLI | Check `agy --version`, `agy models` and, when relevant, `agy usage`. Use `/model` for selection and confirm model-specific effort options. [Models](https://antigravity.google/docs/models/) · [CLI reference](https://antigravity.google/docs/cli/reference/) · [Usage](https://antigravity.google/docs/cli/commands/usage/) |

Open [Antigravity controls](references/antigravity.md) only for an unresolved Antigravity choice. Use [selective recall](references/experience.md) only if comparable outcomes could change a decision. Treat anecdotes as hypotheses. Keep experience private and optional. Require review for policy changes.

## Decide and hand off

For an open choice, use the required tools and context demands from the task. Confirm decision-critical tool access in the selected session once, including any required runtime or browser. Keep the approved configuration if an allowed fallback meets the same checks. Otherwise report the missing capability or revisit the handoff. Consider how much source, tool output and verified state must carry across steps. Compare separate provider allowances and shared quota groups independently. Pro access establishes neither availability nor a reason to maximize effort. Keep rate limits, tokens, tiers, API prices and credits distinct. Avoid fixed rankings. Describe expected savings qualitatively unless measured.

Estimate remaining cost through verified completion. Include planning, context loading, duration, repeated reasoning, growing context, parent and worker calls, goal evaluation, transfer, integration, verification and likely rework. Compare a stronger debugger that may self-correct in fewer cycles with an efficient configuration that can meet the same checks. Lower effort or unit cost can increase total usage. Verify special mode compatibility, native budget units and coverage, including whether workers count. Do not assume an advisory limit will stop execution. Reserve room for final checks. If the plan cannot fit, narrow the next milestone or recommend bounded normal work without dropping criteria.

- For an eligible handoff, give the best-fit client, verified model ID, reasoning, supported speed or mode, justified worker settings and a short rationale. Include one normal or goal prompt with acceptance checks, stops and approval boundaries. Flag unconfirmed settings for picker verification. For Antigravity native Orchestrator include both confirmed role models, efforts and the selection path.
- For substantial eligible CLI work, give the primary agent the selected configuration for the shared Progress View. Label unconfirmed settings and explain consequential changes briefly. When working independently, include this in one short handoff or status update, honoring quiet requests and visible host progress. Reassess only on material changes such as lost access or repeated failures affecting substantial remaining work. Respect stops and stay with the current setup when nearly done or gains are uncertain.
- For a worthwhile switch, preserve in-flight work and give the user the supported selection path. Prefer native resume when history, workspace and necessary context carry over. Add a concise note only for useful missing information. Use a validated portable checkpoint for cross-provider switches, unavailable history, explicit portability or other material recovery gaps. If the user declines, continue with the selected setup without repeating the recommendation unless circumstances change.
- When the execution strategy justifies multiple clients for independent work or review, route each role against the same shared discovery pass. Weigh fresh perspective against data transfer, setup and verification. Supply handoffs for the user to carry out unless they explicitly authorize a supported transfer. Never automatically launch another client or share credentials or sensitive project data.
