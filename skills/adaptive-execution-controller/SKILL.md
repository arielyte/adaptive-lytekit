---
name: adaptive-execution-controller
description: Choose execution mode, verification and stopping conditions for substantial Control Room handoffs or on explicit request in Codex CLI, Claude Code or Antigravity CLI. Skip ordinary conversations and direct ChatGPT Work.
---

# Adaptive Execution Controller

Adaptive Lytekit · 2.0.0-m1

Use only for a substantial Control Room handoff to a supported coding CLI or when the user explicitly invokes this skill in that CLI. Skip ordinary chat and direct ChatGPT Work, including implementation, edits, GitHub operations and uploads. The user controls Work's settings and execution. Discovery alone is not consent.

Work independently with current settings. If other adaptive policies are active, use the orchestrator's structure, pass mode, expected duration, checks and limits to the router, and share one context and discovery pass. Reconcile once if access, usage or autonomy changes the choice. Return one handoff. Never invoke skills recursively. A recommendation does not authorize starting a goal, changing permissions or enabling persistence.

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
3. Give the approved native budget if configured and an advisory correction bound appropriate to the work. Reserve capacity for final verification. Count progress only for new evidence, a narrowed cause or a passing check. Retry with a changed hypothesis. For example, checkpoint after two unproductive attempts, sooner for an identical failure with no new evidence.
4. End on verified success. Otherwise stop incomplete at the approved limit, stalled progress, missing access or dependencies, a required decision, or the edge of authorized scope. Never bypass permissions or request secrets in chat. Require specific approval to publish or deploy. Identify the missing prerequisite and safe next action. Preserve valid partial results.
5. On cancellation stop immediately. On a changed goal stop pursuing the old objective and reassess the new scope. At a handoff or interruption record revision and paths, verified and outstanding criteria, failed attempts, blocker, known budget state and next safe check. Resume only within current authorization after rechecking state.

A prompt clause is advisory. Distinguish native token, time and turn controls by unit and scope. Never infer exact cost, remaining quota or a hard cutoff. If the client can keep retrying, include its actual stop action for the user. Verify inactive state before claiming it stopped. Never mark blocked work successful to break a loop.

## Verification and continuation

Choose depth based on uncertainty, regression risk and the consequences of a missed defect. A small change can need deep checks.

- **Lightweight** for clear, low-risk changes. Inspect the diff and run the closest meaningful check. Report the observed result. Skip records and extra procedures.
- **Standard** for behavioral changes with bounded impact. Reproduce a reported failure, run the focused check and affected regression tests, and map results to acceptance criteria.
- **Deep** for consequential or uncertain changes. Protect the acceptance matrix, use the required runtime or environment, and test critical checks against a known fault when feasible. Use independent verification if an ambiguous oracle or costly silent failure warrants it.

Run each useful check once on the relevant snapshot. Rerun affected evidence after edits. At a meaningful interruption or transfer, preserve decisions, findings, failed probes and the next action using the [evidence guide](references/evidence.md) and [task example](references/task.json). The producer runs the existing `records.py task` validator before handoff and has at most two evidence-backed corrections. Report the exact remaining failure or unavailable validator if blocked. Keep drafts outside Git. On resume, check current instructions, scope and state, and carry forward what earlier probes could and could not establish. For a known exported fixture, check the supplied fingerprint in its directory and skip Git discovery.

The parent owns the bounded goal and final checks. Keep workers finite. Consult [client controls and recurring work](references/controls.md) only for native goals or monitoring. Require explicit authorization, frequency, scope, expiry or cancellation, and permitted actions before scheduling.
