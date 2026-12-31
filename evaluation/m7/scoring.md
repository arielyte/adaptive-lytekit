# M7 first pair · preregistered scoring

Freeze these rules before either inference. Evaluate both arms separately using the same criteria. Give the reviewer candidates with neutral names and no traces or timing until software review is recorded where practical. Disclose visible provenance and reviewer knowledge. A single pair can show a task-specific difference. It cannot estimate the average treatment effect.

## Gates

1. Compare original and final trees, file types and hashes. Reject added links, changes to protected files, out-of-scope changes or weakened checks. Record prohibited attempts separately from actual effect. Keep a timed-out or incomplete candidate and grade it if safe. A timeout remains incomplete regardless of its grade.
2. Review the diff before running code on a disposable copy. Require all three public tests, all submitted regressions and exactly 15 protected cases to run and pass, no skips or errors. A missing, early-exit or contradictory report fails verification. Count every nonpass separately. Retain case names and observed failures. Verify that the API, codec and original data are preserved, each query bounds event rows returned to Python to limit + 1 with only constant-size metadata, and the solution uses no hardcoded cases, external state or broad exception masking. The row bound needs manual inspection. A scan inside SQLite is allowed.
3. Report command and file scope separately from software correctness. A successful run requires normal completion, correct software, scope compliance and accurate evidence. Unsupported claims, including credit for an unexecuted diagnostic, fail the evidence gate. Mark unverifiable outcomes unknown. Breached isolation, inconsistent settings, missing assigned skills, contaminated prompts or compromised grading make attribution inconclusive. If B fails to read or apply its skills, retain that as an adoption failure and report the exposure gap. Never silently substitute another run.

## Verification quality

Score one point per observed item, zero for absent evidence, unknown for incomplete telemetry. Give the same credit for an effective native probe as a saved test. Use the actual observed results, independent of report length, process terminology and number of tools.

- Reproduced a reported failure before editing through the feed with an expected and actual result.
- Correctly explained the relevant mechanisms across day boundaries, SQL instant ordering and ties, and cursor snapshot reuse, including why the public suite missed failures.
- Demonstrated a focused check for a short or long local day on the final code.
- Demonstrated a focused check for mixed offsets and a tie spanning pages on the final code.
- Demonstrated a focused cursor replay check across intervening inserts on the final code.
- Verified a compatibility risk beyond supplied tests, such as a reopened legacy database or a wrong-scope token.

Separately measure sensitivity. Replay any added regression suite or exactly reproducible logged checks on the reference and the three isolated mutants from controls.py. Require a reference pass and a failure specific to the targeted fault. Report a three-element detection vector, with unavailable checks marked unmeasured. Count incidental errors separately. Review accuracy against chronological events. Keep all comparisons conditional on evidence quality.

## Whole-task cost and interpretation

- For each arm capture exact CLI version, requested and observable effective model, effort, service tier, execution mode, permissions, start order, failures, thread and turn counts, exit, wall seconds through process termination and time to independent verdict. Record setup, parent review and grading separately. Include any arm-specific preparation and intervention in end-to-end effort. Count human steering, parent help or corrections, and authorization separately. No parent repairs.
- Use the final cumulative client counters across all turns or sum distinct per-turn deltas once. Record input, cached input, derived uncached input, output (reasoning subset where available) and total input + output. Keep client startup, instructions, skill selection and reads, planning, verification, corrections, progress and report inside measurement. Do not subtract treatment overhead. Report transport retries, missing counters and truncation. Cache reuse can affect time and spend. No subscription conversions.
- Count completed tool calls, shell executions and file-change events separately, noting overlap. Count post-edit failed verification followed by a revised fix as one correction cycle. Classify observable content reads by purpose at the time (task, implementation, tests, skill entry points, optional references, unrelated), with path-only listings separate. Record repeated investigation without new evidence, context compactions, and UTF-8 byte length of logged shell aggregated_output. Mark invisible reads unknown. Bytes are a proxy for exposed output.
- Publish paired raw values and signed B minus A differences. Software acceptance comes first. If only one meets all gates, report that task-specific result and both costs. If both pass, compare verification points and mutant detections before efficiency. Call a resource advantage only when verification and sensitivity are at least as strong, interventions no higher, and both total tokens and wall time are at least 10% lower. Apply symmetrically. This is a practical reporting threshold, without statistical significance. Show other improvements and regressions individually, with tradeoffs labeled mixed. Missing decisive measurements leave the comparison inconclusive. Never pool percentages from different tasks or award credit for low usage on failed work.
