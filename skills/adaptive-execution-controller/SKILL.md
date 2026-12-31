---
name: adaptive-execution-controller
description: Choose execution mode, verification and stopping conditions for substantial Control Room handoffs or on explicit request in Codex CLI, Claude Code or Antigravity CLI. Skip ordinary conversations and direct ChatGPT Work.
---

# Adaptive Execution Controller

Adaptive Lytekit · 2.0.0-m6.1

Use only for a substantial Control Room handoff to a supported coding CLI or when the user explicitly invokes this skill in that CLI. Skip ordinary chat and direct ChatGPT Work, including implementation, edits, GitHub operations and uploads. The user controls Work's settings and execution. Discovery alone is not consent.

In a coding CLI, read the task restrictions before discovery. Skip Git for exports or where prohibited. Reuse the approved plan, model, effort, checks and stops unless circumstances materially change. Use native tools. Skip mode selection for a fixed assignment.

In the Control Room, use the agreed structure, share mode and checks with the router and return one handoff. Work independently if needed. Never invoke skills recursively. Recommendations grant no authority to launch goals, change permissions or enable persistence.

## Progress View

For substantial eligible work, the primary agent shares one short workflow with the selected configuration, execution strategy, justified agent count and major stages as relevant. Use an existing plan display or structured Markdown in graphical ChatGPT or Codex Desktop when available. Use a short text workflow in Codex CLI, Claude Code and Antigravity CLI, or when graphical rendering is unavailable. Label stages planned in planning-only handoffs.

Show pending, active, completed and blocked stages as they matter. Update in one or two short sentences at significant transitions, findings, plan changes, verification results or blockers that need the user. Give a plain-English reason for consequential decisions. Distinguish a plan, an attempt, an executed check and a verified result. Mark completion only with evidence. Report final outcomes and uncertainty. Keep private reasoning private and avoid unobserved progress, measurements or worker activity.

Skip the workflow for trivial tasks and deterministic commands. Honor quiet requests, reuse visible host progress and avoid tool narration, redraws and extra calls, polling or research for updates. Use ordinary messages. If intermediate updates are unavailable, give a plan where possible and a concise final summary. Never simulate streaming or assume live diagram updates.

## Choose the simplest sufficient mode

- Honor the selected client. Give the direct command or a scoped, previewable script for deterministic work. Verify its result.
- Default to one normal task for a known change and its checks. Use interactive planning or implementation for unclear outcomes, architectural choices or subjective review. Ask only for the decision that matters.
- Recommend a native goal only when the outcome is clear and objectively testable, investigation and correction need iteration, and reduced human intervention justifies usage and risk. Size and Pro access alone never qualify.
- For Codex, recommend supervised native goals only when the user accepts possible budget overruns. For strict resource limits, use bounded normal execution with a verified control for the required limit. If no control can enforce it, stop before starting.
- Split at dependency, architecture or verification boundaries. Give each milestone its own checks and budget. Start only the ready slice. Gate the next on verified prerequisites and any required decision.
- Reserve recurring checks for changes over time. Stop or return control when done, blocked or outside authority.

Check the installed client, session and any active goal before proposing native controls. Never replace an existing goal without approval. If unavailable, uncertain or unable to honor a required stop, use a smaller independently safe milestone or give a **normal prompt** such as “Implement [scoped change]. Run [checks]. Make one evidence-backed correction if useful, rerun and return results or blockers. Do not continue automatically.” Keep all original criteria and approvals. Never simulate persistence.

## Write the goal as an execution contract

Give one pasteable prompt with the following details, scaled to the task. Include critical limits in the prompt itself.

1. State the outcome, deliverables, relevant baseline, allowed paths and operations, architecture and compatibility constraints. Name protected areas and decisions reserved for the user.
2. Define success with observable thresholds and required checks. Require a final mapping from each criterion to commands, results and artifacts, including failures and unrun checks. Effort, changed files and a client completion message prove nothing alone. Never weaken tests, hide failures, change criteria or silently drop scope.
3. Give the approved native budget if configured and an advisory correction bound appropriate to the work. Reserve capacity for final verification. Count progress only for new evidence, a narrowed cause or a passing check. Retry with a changed hypothesis. For example, stop after two unproductive attempts, sooner for an identical failure with no new evidence, and report the next useful action.
4. End on verified success. Otherwise stop incomplete at the approved limit, stalled progress, missing access or dependencies, a required decision, or the edge of authorized scope. Never bypass permissions or request secrets in chat. Require specific approval to publish or deploy. Identify the missing prerequisite and safe next action. Preserve valid partial results.
5. Stop immediately on cancellation. Reassess changed goals. Resume unfinished work only after checking authority, state and remaining budget.

A prompt clause is advisory. Distinguish native token, time and turn controls by unit and scope. Never infer exact cost, remaining quota or a hard cutoff. If the client can keep retrying, include its actual stop action for the user. Verify inactive state before claiming it stopped. Never mark blocked work successful to break a loop.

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
