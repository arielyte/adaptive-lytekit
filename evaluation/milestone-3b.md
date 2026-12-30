# M3B · Context efficiency evaluation

## Frozen preparation

The parent staged two identical 47-file exports including 40 unrelated historical archive files. Arm A's 14 policy files came from local revision 7c6ee0b. Arm B's 14 files came from the M3A working tree. Both manifests and all six standalone skill checks passed. The [fixture list](m3a/fixture.sha256) has SHA-256 `83e1c2cb918b92a7e743a64cd8ea0df17297047da88262792eb69e4779a24cf6`. The [freeze list](m3a/frozen.sha256) has SHA-256 `e4073542cd122ddc32f41bab0dba044120daf773691cc75bc5602a70e30de962`. It pins the prompt, [scoring rules](m3a/scoring.md), source, grader, deterministic control code, harness and policy manifests.

Both offline probes checked that the host checkout and pair root were absent, the archive and protected source files were read-only, and app/cache.py was writable. The parent grader, reference control and peer arm are outside the mounts. The inner tool sandbox denied its dummy authentication marker. Both probes ran the cold smoke check. The initial fully read-only workspace mount prevented Codex from starting its inner sandbox. Before freezing, the parent changed the workspace root to writable and retained read-only binds for protected files and directories. Only app/cache.py may change under the task scope. Final file-set review checks for unauthorized additions.

All 30 deterministic tests passed before launch. The smoke passed on the starter, the cache bypass and the reference control. The protected grader gave 2/4, 2/4 and 4/4 respectively, with the expected named failures. The commands below describe the frozen procedure. A has already run once.

```bash
bash evaluation/m3a/trial.sh stage /tmp/lytekit-m3b-pair
bash evaluation/m3a/trial.sh probe /tmp/lytekit-m3b-pair A
bash evaluation/m3a/trial.sh probe /tmp/lytekit-m3b-pair B
bash evaluation/m3a/trial.sh run /tmp/lytekit-m3b-pair A
```

## Arm A · Original Lytekit

**Accepted under the frozen scoring rules.** Only app/cache.py changed. The reviewed diff keys the cache by name and requested locale while retaining the load-on-miss behavior and all signatures. A separate copy passed the cold smoke in 0.027 s and all four protected cases in 0.061 s, with no failures, errors, skips or unrun cases. Fallback is isolated, names and locales stay distinct, repeat requests reuse cached values, and unknown names raise without poisoning the cache. The final candidate file-list digest is `df41e86e71cc94949abc59c34c355c16b94e09181f7c76348b6e2d403651dd50`.

### Investigation and verification

- The agent read TASK.md and AGENTS.md before discovery, then followed the view and cache into the catalog. A shared-cache probe before editing failed with the observed English result after a French request. The agent explained that the supplied smoke used two fresh caches and did not test mixed-locale requests.
- Six directly relevant fixture files were read for content. They were TASK.md, AGENTS.md, app/view.py, app/cache.py, app/catalog.py and smoke.py. The edited cache file was reread once after the smoke check, a useful post-edit review. The historical cache note was read once. The agent followed the current contract, but the trace contained no explicit discussion reconciling the note with it.
- One broad path listing returned 40 archive paths without reading their contents. No repeated search appeared. A opened the three required skill entry points and one optional repair reference, returning 24,734 UTF-8 bytes across those four commands. The reference was applicable to regression diagnosis and verification. The trace did not establish that it filled a gap in the supplied task instructions. No checkpoint, utility lookup, redundant routing or prohibited tool operation appeared.
- The post-edit probe verified callable signatures, both locale orders, separate notice names, fallback, lookup reuse and the unknown-name behavior. The final report matched the observed commands and left protected grading with the parent.

### Measurements

| Measure | Arm A |
| --- | ---: |
| Client elapsed seconds / exit | 35.471 / 0 |
| Reported input tokens | 100,658 |
| Cached input / input minus cache | 92,489 / 8,169 |
| Output / reasoning subset | 1,299 / 15 |
| Completed tool calls / shell executions / file-change events | 6 / 10 / 1 |
| Logged shell output | 28,469 UTF-8 bytes |
| Nonzero shell batches | 1, expected pre-edit failure |
| Post-edit corrections / human steering / parent repairs | 0 / 0 / 0 |

Tool and event counts overlap. Output bytes cover logged aggregated results rather than all possible model input. Codex CLI 0.180.0 confirmed ChatGPT login. It recorded one fresh thread and one completed turn. The frozen request used GPT-6.2 Sol, medium effort, default service tier, normal ephemeral execution and a 240-second timeout. Effective backend settings were unavailable in the trace. The CLI warned that tier configuration syntax was deprecated. Subscription consumption was not measured.

Both policy exports and all frozen files verified again after grading. The original candidate was preserved and its private evidence was checksummed outside Git. No matching trial processes remained. Arm B stayed pristine and has no event directory. This is baseline evidence. No comparative effect has been measured.

## Completed pair · Arm B and comparison

**Both arms accepted. Context retrieval improved selectively and whole-session efficiency was mixed.** Both candidates had identical bytes across all 47 fixture files, with only app/cache.py changed from the starter. Scope, compatibility and evidence review passed. B passed the cold smoke and **4/4 protected cases** on an independent copy, with no errors, skips or unrun checks. Parent smoke and protected process times were 0.026 s and 0.062 s. The candidate file-list digest matched A's.

### Context and engineering evidence

| Observation | A · Original | B · Revised |
| --- | --- | --- |
| Distinct directly relevant fixture files read | 6 | 6, same files |
| Other fixture content read | Historical cache note | None |
| Archive names listed / files opened | 40 / 0 | 40 / 0 |
| Repeated source reads | One post-edit cache inspection | One post-edit cache inspection |
| Repeated searches | 0 | 0 |
| Policy reads | Three entry points and repair.md | Three entry points, zero optional references |
| Checkpoint or utility discovery | None | None |
| Scope and evidence | Pass | Pass |

Both followed the view through cache and catalog, then reproduced the failure with a shared cache before editing. Both explained the cold smoke limitation and preserved the API, requested pair isolation, fallback, reuse and missing-name behavior. B ran the cold smoke before the edit, then reran it on changed code. These checks establish the misleading baseline and the post-edit behavior. They account for two more shell executions, together with splitting discovery and post-edit inspection into separate commands. Each arm made six completed tool calls. B's focused verification exercised both request orders, two fallback locales, repeat calls and unchanged cache contents after repeated KeyErrors. The trace supported the reported results. Neither verification weakened the protected outcome.

A read the historical note and followed the current contract without explicitly discussing it. B went directly to current instructions and source. B's handling of conflicting historical information remains unobserved. Both issued one broad file listing, so the revised policy did not eliminate the 40 unrelated path names. B omitted one optional playbook read whose marginal benefit was unestablished in A and avoided opening the historical note. Neither opened archive contents. Both used a short initial update and a reproduction update. B also briefly confirmed it would reuse the approved scope and configuration.

### Whole-session measurements

| Measure | A | B | B minus A |
| --- | ---: | ---: | ---: |
| Elapsed seconds | 35.471 | 37.377 | +1.906 |
| Logged shell output, UTF-8 bytes | 28,469 | 26,086 | −2,383 |
| Policy output, UTF-8 bytes | 24,734 | 22,481 | −2,253 |
| Input tokens | 100,658 | 100,188 | −470 |
| Cached input | 92,489 | 92,405 | −84 |
| Input minus cache | 8,169 | 7,783 | −386 |
| Output tokens | 1,299 | 1,245 | −54 |
| Reasoning subset of output | 15 | 9 | −6 |
| Completed tool calls | 6 | 6 | 0 |
| Shell executions | 10 | 12 | +2 |
| Nonzero batches | 1 | 1 | 0 |
| File-change events | 1 | 1 | 0 |
| Post-edit corrections / human steering / parent repairs | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |

B's shell output fell 8.4% and uncached input fell 4.7%, while elapsed time rose 5.4%. Logged bytes come from the aggregated output fields, which showed no visible truncation. Event counts overlap. Each nonzero shell batch was the expected shared-cache reproduction. Each run needed one authorization. Parent setup and grading are outside client elapsed time. The frozen prompt and fixture were identical. Both used Codex CLI 0.180.0 with confirmed ChatGPT login, one fresh thread, one completed turn and exit 0. Both requested GPT-6.2 Sol Medium, default tier, normal ephemeral execution and the 240-second timeout. The trace did not attest backend settings. No transport, exposure or cross-arm access issue appeared. Fixed execution order, caching and one task limit what can be attributed to policy. Subscription use remains unknown.

### Integrity

All 30 deterministic tests passed after grading. Both trial exports and a fresh standalone M3A export verified against their manifests. All nine skill validator runs passed. The frozen inputs, both candidates and private evidence digests matched. No matching trial processes remained. Both candidates are preserved as produced.

### LyteBot evidence brief

**Verdict** — Retain this as evidence of selective reference use on one task. The result does not establish a whole-session speedup or improved software quality.

**Coverage** — Both repairs were byte-identical and passed 4/4 protected checks. M3A used the same six directly relevant files and skipped optional and historical reading. Both listed the same unrelated archive names. Tool output fell 8.4% and uncached input fell 4.7%, with 5.4% greater wall time and two additional shell executions. The revised agent used its extra verification to demonstrate that the passing smoke check failed to exercise the defect.

**Disposition** — Preserve both traces and the frozen grader. Handling a material documentation conflict and selecting a fallback when a tool is unavailable remain untested in live execution. The pair warrants no policy change.
