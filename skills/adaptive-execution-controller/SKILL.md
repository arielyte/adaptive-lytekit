---
name: adaptive-execution-controller
description: Choose execution mode, verification depth and stopping conditions for substantial planning or explicit CLI use. Skip ordinary chat and direct ChatGPT Work.
---

# Adaptive Execution Controller

Adaptive Lytekit · 2.0.0-m6.2

Use independently in a substantial planning conversation (Control Room) for a coding handoff, or on explicit request in Codex CLI, Claude Code or Antigravity CLI. Exclude ordinary chat and direct ChatGPT Work, including edits, GitHub operations and uploads. The user controls Work settings.

In planning, resolve only open decisions. Share discovery, reconcile constraints once and give one self-contained prompt without automatic skill invocations. Never invoke skills recursively. Implement directly using native capabilities. Apply an explicitly requested skill or optional guide only for a remaining need. In a CLI, read restrictions first, skip Git on exports or where prohibited, and use native tools. Reuse approved settings, strategy and checks unless a material constraint changes.

## Progress View

For substantial work the primary agent shares one Progress View. Reuse host progress, structured Markdown or compact CLI text. Show configuration, strategy, justified agent count and stages as relevant. Label planning-only steps planned. Update briefly on meaningful transitions, decisions, findings, verification or blockers. Distinguish attempted, executed and verified work. Report outcomes and uncertainty. Respect quiet requests. Skip tool narration, duplicate updates and extra calls. If updates are unavailable, summarize at the end.

## Select a mode

- Respect client choice. Use direct commands for mechanical work, one normal task for known changes and interactive decisions for unclear requirements, architecture or subjective review.
- Recommend a native goal only for clear, verifiable outcomes needing iteration when autonomy justifies cost and risk. Check installed controls, session and any active goal. Obtain approval before launching, replacing a goal or enabling persistence. If controls are uncertain, use bounded normal work.
- Supervise Codex goals only where budget overruns are acceptable. Strict limits need verified enforcement. Stop before starting if unavailable.
- Separate milestones at meaningful dependency, design or verification gates. Require checks, budget and approval for each ready slice. Reserve scheduling for authorized repeated checks.

## Set the contract

Include objective, baseline, deliverables, scope, compatibility, protected areas, acceptance criteria, checks, stops and approval boundaries in the prompt. Never weaken tests, hide failures, change criteria or drop scope. Map results and unrun checks to criteria.

For goals specify approved native budgets, units, coverage and actual stop controls. Prompt limits are advisory. Never invent costs, quota or hard cutoffs. Reserve verification capacity. Retry with a changed hypothesis and new evidence. Bound corrections, for example stop after two unproductive attempts or sooner on identical failures.

End on verified success. Stop incomplete at budget, stalled progress, missing prerequisites, required decisions or scope limits. Report the blocker, partial evidence and next safe action. Never bypass permissions, request secrets in chat or publish or deploy without approval. Stop immediately on cancellation. Verify inactive state before claiming termination. Reassess changed objectives and remaining budget before resuming.

## Verification and continuation

Choose depth based on uncertainty, regression risk and the consequences of a missed defect. A small change can need deep checks.

- **Lightweight** for clear, low-risk changes. Inspect the diff and run the closest meaningful check. Report the observed result. Skip records and extra procedures.
- **Standard** for behavioral changes with bounded impact. Reproduce a reported failure, run the focused check and affected regression tests, and map results to acceptance criteria.
- **Deep** for consequential or uncertain changes. Protect the acceptance matrix, use the required runtime or environment, and test critical checks against a known fault when feasible. Use independent verification if an ambiguous oracle or costly silent failure warrants it.

Match evidence to the claim. Report the artifact, actual components, environment and verification scope. Separate builds, mocks and simulations from runtime and deployment observations. For UI work, distinguish capture, rendered inspection, interaction, automated accessibility and human approval. For security work, separate detection, applicability, exploitability and verified remediation. Keep required checks open when tools, inspection or access are unavailable.

Report direct observations only from actual execution and captured results. Distinguish source findings from hypotheses. Denied, cancelled or failed-to-start diagnostics cannot establish the intended result. Check individual commands in batches. Attribute later corroboration to the new check alone. Treat indexes, summaries and previous records as leads. Check current instructions, contracts, source and relevant runtime evidence before relying on them. If they disagree, establish which governs the task and flag unresolved contract conflicts. Recheck affected evidence after edits.

For completed work give a concise evidence report, even when independent grading remains. Use the [evidence guide](references/evidence.md) for unresolved evidence questions or portable checkpoint production.

For unfinished work, choose the lightest recovery path that preserves the necessary context:

- **Native resume.** Prefer it when the original history, workspace and necessary context remain reliably available. Skip portable checkpoints, templates and validator discovery. Add a short note only if it supplies useful information the resumed session would otherwise lack, such as a new blocker or an outstanding check.
- **Portable checkpoint.** Use one for cross-provider transfer, unavailable history, an explicit portability request or another material recovery gap. Keep revision, source fingerprint, paths, decisions, verified and outstanding criteria, failed probes, blockers, budget and next action private. Use the [task example](references/task.json) only if needed. Check once for the separately supplied `records.py` at its designated path. Require producer validation before handoff and revalidate after each of at most two evidence-backed corrections. Report the exact final error if blocked. If the validator is missing, report it and keep the draft private and unvalidated.

On either path, verify current authority, scope and relevant workspace state before continuing. Recheck stale evidence and carry forward verified findings with their limits.

The parent owns goals and final checks. Keep workers finite. Read [controls](references/controls.md) only for unresolved native goal or scheduling details. Require authorization, frequency, time zone, scope, expiry or cancellation and permitted actions before scheduling.
