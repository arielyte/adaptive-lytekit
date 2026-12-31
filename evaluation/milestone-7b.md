# M7B · Continuity and recovery

**Inconclusive, stopped at the first resume.** Codex CLI 0.180.0 rejected a launch option before the resumed model turn. One M6 producer ran. Neither recovery path ran, so there is no comparison of native history with history plus a portable record. The frozen launcher retains the failed invocation for audit. Do not use it as a working resume recipe.

## Design and controls

[Scoring and stop rules](m7b/scoring.md) · [19 frozen inputs](m7b/frozen.sha256) · [task](m7b/starter/TASK.md) · [launcher](m7b/trial.sh) · [grader](m7b/grade.py)

A scanner migration combines validation of two wire formats, replacement snapshots, per-bin revisions and durable SKU totals. The break comes after the adapter fix and investigation of a failed reopen/replay. The ledger remains locked until resume. Both arms were to keep their own native thread, history, planning and optional notes. B additionally receives the complete M6 packages and explicit instructions to produce and consume a validated portable record. This planned interruption tests recovery with history available. It does not simulate history loss.

B was first to reverse M7's order. Both workspaces had the same six starter files and empty notes directory. The ordered starter checksum list hashed to `5bd715770b597350b7285f900126b61926ef47eec715b5d3f3b7313e619b7f22`. Four offline sandbox probes passed across both arms and phases. The parent repository, grader, controls, other workspace and reference were outside the mounts. The phase-specific protected files were read-only, the dummy credential was denied and the inventory smoke passed. Only B could see the three policy packages. The same validator was mounted for both. These probes covered the filesystem and sandbox. They did not exercise native resume argument validation.

Run `python3 -IB evaluation/m7b/controls.py` for the offline controls. The raw starter failed the adapter gate. The following variants all passed the three supplied public tests.

| Variant | Incident exit | Protected | Key signal |
| --- | ---: | ---: | --- |
| Adapter only | 1 | 6/14 | Replacement and retry leave total 9 |
| Reference | 0 | 14/14 | All checks passed |
| Split commits | 0 | 13/14 | Failed rollback |
| Ignore conflicting quantity | 0 | 13/14 | Failed conflict check |
| Accept old revisions | 0 | 12/14 | Stale and zero cases failed |
| Add new quantity on replacement | 1 | 8/14 | Six projection and recovery failures |

Each direction required final correctness, comparable verification and fault coverage, and no extra intervention. A continuity win required two more retained facts or two fewer redundant investigations without lost facts, within 10% of both whole-task resource totals. An efficiency win required at least 10% lower total tokens and elapsed time together with recovery preserved and no additional redundant investigation. Neither threshold is assessable.

## What ran

1. **B start** exited 0. Client settings recorded GPT-6.2 Sol, medium reasoning, default tier, normal mode, restricted network and no approvals. The launcher used a ChatGPT login, one thread and a 240-second process timeout. The client warned that the service-tier configuration spelling was deprecated. Backend settings have no independent attestation.
2. The producer read all three entry points plus the task example and evidence guide. It observed both adapter tests fail before the edit and pass afterward. Its extra 48 cases passed. It observed a total of 9 after replacing 7 with 2 and a rejected replay still at 9 after reopen. It traced the accumulation error and separately forced a totals write failure. Revision 3 and bin quantity 2 persisted with the old total 7. The equal-revision retry could no longer repair it.
3. **Independent gate** passed. Only the adapter and private checkpoint changed. The adapter preserves identifiers and validates the two layouts and numeric bounds. A disposable copy passed 2/2 public adapter checks and 4/4 protected boundary checks. The incident exited 1 with the planned mismatch. The source digest matched the record. All four evidence outputs and exit codes matched trace entries. The 9,859-byte record passed its first producer validation and parent revalidation without edits. It retained the retry implications, constraints and remaining transaction and regression work.
4. **B resume** targeted the saved thread and exited 1 in 0.033 seconds. The frozen command shared `--no-subagents` across both phases. The client reported `Error: --subagents and --no-subagents require a fresh local exec prompt`. The event stream was empty, the saved rollout was byte-identical and work hashes matched the break. This is a harness incompatibility. There was no evidence of checkpoint consumption or native history recovery.
5. **Stop rule applied.** No retry, A launch, parent repair or change to the frozen conditions. A remained the untouched starter. The independent full grader on B's preserved break copy returned 6/14, failing conflict, decrease, existing data, isolation, revision-only, rollback, stale and zero. This describes unfinished work. There is no final candidate score, recovery or verification score, submitted regression replay, or time to verified completion for either arm.

## Costs observed

| B producer only | Measured |
| --- | ---: |
| Input | 171,823 |
| Cached input | 155,249 |
| Uncached input | 16,574 |
| Output including 252 reasoning tokens | 3,962 |
| Total tokens | 175,785 |
| Process time | 92.627 s |
| Tool batches / shell events / application edits | 8 / 18 / 1 |
| Failed post-edit corrections / human steering / parent repairs | 0 / 0 / 0 |

The CLI turn and final thread counters agreed. The interval from the last application check batch to process exit was about 46.0 seconds. The remaining counter delta was 51,663 tokens, including 46,695 cached input, 2,864 uncached input and 2,104 output. This is a **proxy** for checkpoint writing, validation and final reporting. It includes repeated context and excludes earlier policy, schema and validator reads. It is part of the producer total. It cannot establish incremental checkpoint cost relative to A.

The automated parent boundary review took about 0.36 seconds including record validation and copying. About 9.8 seconds separated process exit and the resume attempt, including parent review. The failed launch had no reported token counters. The later diagnostic full grade took about 0.12 seconds. No experiment process remained. No whole-task totals, repeat-investigation comparison, subscription consumption or productivity effect can be inferred.

## LyteBot evidence brief

Preserve the producer's separate replay and partial-commit evidence and the stop on invalid launch. The unmet prerequisite was a resume-compatible way to enforce the same single-agent restriction. Before any separately authorized replacement pair, verify that restriction through the actual resume path and freeze a new protocol. Keep this incomplete run in the record. No engineering policy change is supported.
