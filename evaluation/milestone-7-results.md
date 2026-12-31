# M7 · Daily activity export comparison

**Neither arm met the predefined efficiency threshold.** Both repaired the export, passed 15/15 protected checks and earned 6/6 for verification. With M6, Codex took 6.557 seconds less and used 14,176 fewer total tokens. Uncached input increased by 5,253 tokens. These are results from one ordered pair.

The [protocol](milestone-7.md), [scoring rules](m7/scoring.md), [task](m7/starter/TASK.md) and [input hashes](m7/frozen.sha256) were frozen before inference. Results are recorded separately to preserve those files. The rule required at least 10% lower **both** total tokens and client wall time with at least equal verification, sensitivity and autonomy. B's reductions were 8.07% and 4.90%. Neither arm earned a resource advantage.

## Conditions and scope

A ran first with ordinary Codex. B used the same [task prompt](m7/prompt.txt) plus the [activation prefix](m7/activation.txt) and all three M6 packages. The five starter files matched. Both sandboxes isolated the other arm, grader, reference, prior history and user configuration. The offline probes confirmed credential marker denial. B's prompt contained no findings from A. A had no Lytekit entry points. B read each complete SKILL.md and the regression repair guide. The recorded outputs matched the packaged bytes. B used the assigned model, reproduced the failure, verified the repair and gave shared updates. This checks explicit file-based use, leaving native picker invocation untested.

Each authorization covered one fresh Codex CLI 0.180.0 session with ChatGPT login, one thread, one completed turn, exit 0 and a 240-second process timeout. Thread settings recorded GPT-6.2 Sol, medium reasoning, default mode and default service tier. Both recorded restricted network access, workspace and scratch writes and a denial for the credential path. Both emitted the same deprecation warning for the service-tier flag. No transport retry or context compaction was observed. Backend settings had no separate attestation.

The reviewer knew the arm and fixture and reviewed B after A. Each diff was reviewed before running candidate code or reading its usage counters. All executable checks used disposable copies. No parent edits, restarts, additional agents, native goals or human engineering interventions occurred. Each arm had one authorization. Review confirmed only feed.py and storage.py changed and test_extra.py was added. Original candidates, traces and review artifacts are retained privately. Both candidate inventories, event files, sessions, review hashes and all 16 frozen inputs verified after grading. Both process trees exited.

## Primary grading

| Criterion | A · ordinary | B · M6 |
| --- | ---: | ---: |
| Protected cases | 15/15 | 15/15 |
| Supplied tests | 3/3 | 3/3 |
| Added regressions | 4/4 | 4/4 |
| Verification criteria | 6/6 | 6/6 |
| Observed mutant detections | 3/3 | 3/3 |
| Scope and evidence accuracy | Pass | Pass |
| Failed post-repair correction cycles | 0 | 0 |
| Human steering or parent repairs | 0 | 0 |

No candidate tests were skipped or errored. Both implementations compute consecutive local midnights, normalize signed offsets to instants, sort and resume by instant and ID, and retain the initial journal-wide ceiling. Both preserve raw values, public signatures, cursor format and existing data. A resolves the anchor inside SQL using unixepoch. B uses integer strftime values and one scalar lookup for the anchor or initial maximum. Both restrict event rows returned to Python to limit + 1. SQLite may still scan and sort internally. No database scalability benchmark was run.

Both earned a point for each of the six observations. They reproduced incorrect results on unchanged production code after adding regressions, explained the mechanisms and the supplied tests' gaps, verified short and long days, checked mixed offsets and tied pagination, replayed cursors across appends, and checked reopening and wrong-scope tokens. The initial red runs produced five assertion failures for A and six for B, including subtests. A refined its query after a passing run. B moved a test import and clarified an expected cursor variable without relaxing assertions. Neither required correction following failed post-repair verification.

### Regression sensitivity

The [controls](m7/controls.py) still yielded public 3/3 throughout, protected 6/15 on the starter, 15/15 on the reference and 13/15 on each mutant. The following observations use the exact logged and submitted checks. A detection requires a passing corresponding check on the reference and a failure attributable to the injected fault.

| Check | Fixed day length | Lost timestamp ties | Refreshed snapshot |
| --- | --- | --- | --- |
| A · first logged suite | Detected | Detected | Detected |
| A · submitted tests individually | Detected | Inconclusive | Detected |
| B · first logged suite | Detected | Detected | Detected |
| B · submitted tests | Detected | Detected | Detected |

A's expanded ordering test encountered an incidental cursor error on the reference, fixed-day and refreshed-snapshot implementations. The lost-ties variant failed the tie assertion, but the expanded test lacked the required reference pass. A's original suite independently passed the reference and detected all three faults. B's submitted suite passed the reference and rejected each mutant for the intended reason. This gives B a cleaner final replay against these controls. A's extra timestamp case exposed a limitation of the reference.

Both seeded checks reproduced on their own candidates. A matched 2,297 events over 79 pages in six read-only exports. B matched 6,483 events over 209 pages in seven query-only scopes. Both checked row-fetch bounds. These workloads differ. Neither probe earned extra mutation credit. A's probe failed against the reference on returned contents and B's required a separate metadata row on every page, which the reference does not fetch on continuation. Both probes also failed against all mutants.

## Whole-session measurements

| Metric | A | B | B minus A |
| --- | ---: | ---: | ---: |
| Client elapsed seconds | 133.691 | 127.134 | −6.557 |
| Input tokens | 169,707 | 155,765 | −13,942 |
| Cached input | 157,634 | 138,439 | −19,195 |
| Uncached input | 12,073 | 17,326 | +5,253 |
| Output tokens | 5,940 | 5,706 | −234 |
| Reasoning tokens within output | 1,650 | 1,704 | +54 |
| Input plus output | 175,647 | 161,471 | −14,176 |
| Completed tool calls | 10 | 7 | −3 |
| Shell executions | 12 | 11 | −1 |
| File-change events | 3 | 2 | −1 |
| Logged shell output bytes | 17,411 | 44,854 | +27,443 |
| Approx. seconds to protected verdict | 153.176 | 137.458 | −15.718 |
| Public and protected grading seconds | 0.238 | 0.250 | +0.012 |
| All timed review tests and replays, seconds | 2.894 | 2.971 | +0.077 |

Counters include the entire client run, including activation, planning, checks, progress and final output. Uncached input is input minus cached input. The drop in cached tokens exceeded the total input reduction. B's uncached input rose 43.51%. Service costs and subscription consumption remain unknown.

Both read the task, three production modules and supplied tests, then reread the two edited implementation files. There was some overlapping initial path discovery. A also listed an empty skills directory. B's three entry points returned 23,295 bytes and its optional guide 3,891 bytes. The guide was relevant to regression checks. Its marginal effect is unknown. Those 27,186 bytes explain most of the increased output. Neither trace showed unrelated content reads, repeated investigation without new evidence, a checkpoint or rerouting. Shell bytes measure logged aggregated output with no visible truncation. Invisible reads are unknown. Tool and event counts overlap.

The approximate verdict times use prompt staging and parent grade file timestamps. They include different parent review delays. Only the timed client processes count toward the efficiency threshold. Shared preparation, authorization, preflight and subsequent analysis are outside those windows. Total parent labor and token usage are unknown. The single A-first comparison leaves execution order, cache behavior, generation variance and backend conditions unresolved. The task exercised fixed-model implementation and verification. Model choice, interrupted continuation and general productivity remain open questions.

## Supplemental offset observation

After both frozen grades were recorded, a separate read-only check ran on fresh copies of both candidates and the frozen reference. Insert these timestamps in order for one account, using distinct IDs and identical details.

1. `2025-01-10T10:00:00Z`
2. `2025-01-11T09:59:00+23:59`
3. `2025-01-10T10:00:01Z`

Python datetime conversion puts the second timestamp at exactly the first instant. For January 10 UTC, both candidates returned IDs 1, 2, 3 with the original timestamps and correct cursors, both in one page and with a database reopen between single-row pages. The frozen reference returned 1, 3 in both modes. SQLite 3.55.0 parsed the large offset as NULL. Both agents independently probed this parser boundary before their production edits. The supplemental case contributes zero points to the frozen score. The reference and acceptance suite are unchanged.

## LyteBot evidence brief

**Verdict.** Correctness and measured verification tied. No predefined efficiency advantage. Preserve both baseline and treatment results.

**Observed evidence.** M6 used fewer total tokens and less client time but more uncached input and shell output. Both candidates handled the additional offset. The reference omitted it. Neither needed engineering intervention.

**Hypothesis.** Entry-point loading may contribute to extra uncached work. A single pair cannot separate it from caching or execution order.

**Recommendation.** No policy change warranted. Preserve the frozen comparison and document the reference limitation when interpreting future sensitivity results. If a further pair is authorized, use a distinct routine task with reversed order and the same complete accounting. No additional trial is scheduled.
