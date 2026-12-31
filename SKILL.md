---
name: adaptive-model-router
description: Recommend a coding client, model, reasoning effort and speed for substantial planning or explicit CLI use. Skip ordinary chat and direct ChatGPT Work.
---

# Adaptive Model Router

Adaptive Lytekit · 2.0.0-m6.2

Use independently in a substantial planning conversation (Control Room) for a coding handoff, or on explicit request in Codex CLI, Claude Code or Antigravity CLI. Exclude ordinary chat and direct ChatGPT Work, including edits, GitHub operations and uploads. The user controls Work settings.

In planning, resolve only open decisions. Share discovery, reconcile constraints once and give one self-contained prompt without automatic skill invocations. Never invoke skills recursively. Implement directly using native capabilities. Apply an explicitly requested skill or optional guide only for a remaining need. In a CLI, read restrictions first, skip Git on exports or where prohibited, and use native tools. Reuse approved settings, strategy and checks unless a material constraint changes.

## Decide whether to route

Respect the approved client. For an open choice compare plausible options across all three clients. For fixed assignments, skip discovery, recall and routing. Report unavailable required settings and stop. Give direct commands for mechanical work. Leave selection, authentication, billing and global settings to the user.

## Check only what can change the choice

- Verify availability and active settings through session metadata, pickers, supported read-only commands or user evidence. Check current official catalogs and controls for suitable new, partner, local or specialized models. Mark unconfirmed access and quotas. Public listings alone cannot establish eligibility.
- Reuse dated findings for up to seven days unless access, versions or task needs change. Refresh volatile quota data when relevant. Use independent results or [private experience](references/experience.md) only to resolve material choices. Treat anecdotes as hypotheses and require review for policy changes.

| Client | Controls to verify |
| --- | --- |
| Codex CLI | Check `/model`, effort and service tier. Verify worker overrides, inherited tier and CLI goal support. Desktop Persistent mode can fix effort and has different controls. [Models](https://learn.chatgpt.com/docs/models) · [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) · [Long-running work](https://learn.chatgpt.com/docs/long-running-work) |
| Claude Code | Check the backend, `/model`, `/effort`, and Fast mode support and cost if relevant. Consider `opusplan` when its planning/execution split fits. Verify worker overrides separately. [Models](https://code.claude.com/docs/en/model-config) · [Subagents](https://code.claude.com/docs/en/sub-agents) · [Fast mode](https://code.claude.com/docs/en/fast-mode) |
| Antigravity CLI | Check `agy --version`, `agy models` and, when relevant, `agy usage`. Use `/model` for selection and confirm model-specific effort options. [Models](https://antigravity.google/docs/models/) · [CLI reference](https://antigravity.google/docs/cli/reference/) · [Usage](https://antigravity.google/docs/cli/commands/usage/) |

Consult [Antigravity details](references/antigravity.md) only for unresolved choices.

## Compare cost through verified completion

Confirm critical tools once, including required runtimes or browsers. Use an approved fallback meeting the same checks or flag the gap. Consider context size, repeated reasoning, implementation, worker calls, integration, transfer, verification and rework. A stronger debugger may save retries. An efficient model may meet the same requirements. Avoid fixed rankings, automatic premium modes and assumed savings from lower effort or larger plans.

Check special modes and native budget units, enforcement and worker coverage. Reserve verification capacity. Prefer smaller milestones or bounded normal work if needed, preserving acceptance criteria. Distinguish provider allowances, shared quotas, rate limits, credits, token counts and API prices. Quantify savings only from measurements.

## Recommend

Give the client, model ID, reasoning effort, supported speed or tier, execution mode, justified worker configurations and brief rationale. Flag settings needing picker confirmation. For Antigravity native Orchestrator include both role models, efforts and selection path. Include the objective, scope, checks, stops and approvals in the handoff.

For substantial work the primary agent reports the configuration and consequential changes in one Progress View. Reuse host progress, label planned work and honor quiet requests.

Switch only for a material quality or remaining-cost benefit. Give the supported selection path. Respect a declined switch until circumstances change. Prefer native resume with reliable history, workspace and context. Add a note only for useful gaps. Require a validated private checkpoint for cross-provider continuation, missing history or explicit portability.

For independent roles weigh transfer, setup and verification costs. Let the user launch clients and transfer approved context unless explicitly authorized otherwise. Never share credentials or sensitive project data.
