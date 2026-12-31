---
name: adaptive-agent-orchestrator
description: Organize substantial software development for a Control Room handoff or on explicit request in Codex CLI, Claude Code or Antigravity CLI. Skip ordinary conversations and direct ChatGPT Work.
---

# Adaptive Agent Orchestrator

Adaptive Lytekit · 2.0.0-m6.1

## Activation

Use this policy for substantial Control Room handoffs to Codex CLI, Claude Code or Google Antigravity CLI (`agy`), or when the user explicitly invokes it in one of those CLIs. In a coding CLI, stop here unless the user explicitly requested this skill. Ordinary ChatGPT conversations and direct ChatGPT Work are outside scope, including Work implementation, file edits, GitHub operations and asset uploads. A Control Room in Work may prepare an external CLI handoff. Workers follow their assigned scope without reapplying this policy.

## Choose the simplest strategy that meets acceptance criteria

In the implementing CLI, read the task and restrictions before discovery. Skip Git in exported fixtures or when prohibited. Reuse approved ownership, strategy, model, effort and verification requirements. Execute directly unless a material change requires replanning. Activation alone adds no steps.

For Control Room planning or unresolved choices, identify acceptance checks, dependencies and ownership. Weigh benefits against coordination, transfer and integration cost. Respect the chosen client. For mechanical work give the command and stop routing.

| Strategy | When it fits |
| --- | --- |
| Terminal commands or a deterministic script | The operation is well defined or repetitive. Bound the scope, preview bulk changes when useful and verify results. |
| One implementing agent | Default for routine changes and tightly coupled tasks that benefit from one coherent view. |
| Antigravity native Orchestrator | One task benefits from deeper planning and substantial execution. Antigravity handles planner/executor handoffs within one conversation. Use that built-in loop directly. |
| Sequential delegation | A later phase needs an earlier result and distinct expertise or verification justifies handing it off. |
| Parallel subagents | Substantial independent slices have stable contracts and separate ownership. Dependencies can gate a later round of parallel work. |
| Implementation followed by independent review | Consider a fresh check at a consequential milestone or integration boundary. Avoid repeating review on every correction. |
| User-mediated cross-provider handoff | Another client brings suitable tools, capabilities, available allowance or a useful independent perspective. The benefit covers transfer and integration. |

The parent owns the objective, continuation, stopping and final verification. Give workers finite deliverables with return conditions. Keep the persistent goal with the parent. Avoid nested goals and persistent workers. Do not combine Antigravity Orchestrator, separate workers and a goal unless each adds a distinct, justified benefit within the approved budget.

Use a supported baseline, simplify, or report the limitation if a worker setting is unavailable. Continue independent permitted work only within the active stopping conditions. Surface blocked checks to the parent.

## Choose a method and own verification

Use native navigation and tests for routine work. For uncertain work, start with applicable instructions, the failing entry point, its contract and the closest check. Follow the relevant caller, dependency or state boundary when a finding or unresolved hypothesis warrants it. Use scoped symbol searches and bounded source reads. Stop expanding once the evidence supports the decision and affected checks.

Choose one tool for the question. Use scoped text or language navigation, existing runners and authorized runtime inspection as needed. Bound output while keeping diagnostics and exit status. Check availability once, use an adequate fallback or report what remains blocked. Never install automatically.

Reproduce defects and protect consequential acceptance checks. Open an optional method only for a concrete gap after considering project and installed methods.

| Gap | Optional guide |
| --- | --- |
| Competing causes or an insensitive regression test | [Regression repair](references/repair.md) |
| A user journey or compatibility contract crosses an affected seam | [Full-stack engineering](references/full-stack.md) |
| Affected visual, responsive or interaction requirements need additional checks | [Visual engineering](references/visual-engineering.md) |
| Consequential infrastructure or security scope, defensive verification or recovery needs clarification | [Infrastructure and security engineering](references/infrastructure-security.md) |

For affected contracts, identify owners and follow the relevant boundary. Preserve the project's design and verify affected UI states and widths. Skip guides where focused checks already suffice.

For authorized delegation, preserve permissions, use disjoint ownership or isolated worktrees and verify the base and dependencies. Read [client-specific delegation details](references/delegation.md) only for the selected pattern.

## Hand off and verify

For every worker or cross-client session, specify the owner and objective, base branch or revision, allowed paths and operations, shared contracts, dependencies, deliverables, acceptance criteria and checks. Use a short common report with changed paths or findings, test results and blockers. For independent review, pass the specific revision or diff and review criteria and keep the reviewer read-only unless explicitly requested otherwise.

Let the user launch external clients and carry approved context between them unless they explicitly authorize a supported mechanism. Share only the minimum approved context. Never automatically start another client, share credentials, transfer sensitive project data or bypass limits. Isolate cross-client writes on branches or worktrees when needed, and assign an integration owner. The parent or integration owner reconciles changes and runs the required checks on the combined result.

When planning together, share context once. The controller sets mode and stops, the router selects configurations. Reconcile material constraints once. Never invoke skills recursively.

For substantial eligible work, the primary agent owns one shared Progress View. Supply the strategy, ownership and reason for any authorized workers. Share meaningful changes in plain language. When working independently, use a short workflow and report actual milestones, verification and blockers. Label planning-only stages as planned. Honor quiet requests and skip routine narration.
