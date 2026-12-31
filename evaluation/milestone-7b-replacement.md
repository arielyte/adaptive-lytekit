# M7B-R v1 · Continuity comparison

Both arms resumed their original threads and passed 14/14 protected checks. Ordinary Codex recovered the investigation from native history and met the predefined efficiency threshold on this task. Lytekit's checkpoint was valid and used, with no observed gain in recovered findings or reduction in repeated investigation.

## Controls

[Replacement protocol](m7b-r/protocol.md) · [Freeze](m7b-r/frozen.sha256) · [Original incomplete run](milestone-7b.md) · [Original scoring](m7b/scoring.md)

The replacement used the same warehouse scanner and inventory task, six starter files, prompts, phase boundaries, protected grader, reference and scoring. Only B had the three M6 policy packages and the checkpoint instructions. Both arms had the same mounted validator, native history and permission to keep notes. The source manifest and all 17 staged package files matched the M6 release ZIPs. The original frozen inputs and private evidence hashes verified.

Codex CLI 0.180.0 accepted `-c agents.enabled=false --disable multi_agent --disable multi_agent_v2` on both start and resume. Four offline filesystem probes passed. Two resume probes with networking unshared opened their disposable threads by exact ID. Initial offline attempts without login failed before thread creation. A read-only ChatGPT login in the network-isolated namespace let the probes reach thread open. No model turn completed offline. The reference passed 14/14, the adapter-only case 6/14 and each of the four variants failed its expected protected checks despite passing public tests. All 45 repository tests and three standalone skill validators passed.

Exactly four live processes completed in order B start, B resume, A start, A resume. Each exited 0 within 240 seconds. Their local records showed Sol Medium, default tier, normal execution, restricted network and no approvals. Each arm had one rollout and matching start and resume thread IDs, with no observed worker activity. Both arms used the same mount restrictions. Backend settings were not independently attested.

## Independent grading

| Check | A · ordinary Codex | B · Lytekit M6 |
| --- | ---: | ---: |
| Interruption gate | 4/4 | 4/4 |
| Final protected correctness | 14/14 | 14/14 |
| Local final suite | 8/8 | 8/8 |
| Added regressions on the reference | 5/5 | 5/5 |
| Fault variants rejected by added tests | 4/4 | 4/4 |
| Recovery score | 5/5 | 5/5 |
| Verification score | 5/5 | 4/5 |
| Repeated causal investigations on resume | 0 | 0 |
| Post-repair corrective edits / human steering / parent repairs | 0 / 0 / 0 | 0 / 0 / 0 |

Both fixed identifier validation, revision ordering, conflicts, zero snapshots and total deltas. The bin and total writes use one SQLite transaction. The candidate diffs changed only the adapter, ledger and added tests in the permitted phases. The final incident in each reported 2 after replacement and `False 2` after reopen. Parent replay of each submitted test suite rejected split commits, ignored conflicts, accepted stale revisions and accumulation of the replacement quantity. Protected inputs and preserved snapshots matched their hashes.

Both resumed with a verified adapter carried forward, preserved layout and identifier rules, retained the 9 vs 2 accumulation diagnosis and failed replay implications, and proceeded to the ledger and regression work. Each reread the task, ledger and schema and checked fingerprints. B additionally reread the incident source and public tests. Neither reran the original diagnostic probes to recover context. B ran new regression tests red before changing the ledger, with three targeted failures. A reproduced the incident and injected failure in its producer, then ran added tests after the fix. Both submitted in-memory rollback-and-retry tests and file-backed reload coverage. A additionally demonstrated a busy commit on a file-backed database, verified clean rollback and retried successfully. That earns the durable rollback point. B's file-backed rollback also passed independent grading. This latter check is evidence of software correctness and is outside B's own verification score.

A attempted `git status` before reading the no-Git task instruction. The command exited 128 without finding a repository or changing files. B had no comparable deviation. The probe returned no repository information and did not affect the boundary or access controls.

## Whole-task cost

Native resume emitted cumulative usage. The resume-only rows subtract the producer once. Uncached input is input less cached input. Output includes the reasoning subset.

| Arm and phase | Seconds | Cached input | Uncached input | Output | Reasoning subset | Total tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A producer | 41.418 | 65,836 | 4,068 | 1,556 | 288 | 71,460 |
| A resume | 66.761 | 91,365 | 4,684 | 2,878 | 295 | 98,927 |
| **A total** | **108.179** | **157,201** | **8,752** | **4,434** | **583** | **170,387** |
| B producer | 93.506 | 153,085 | 16,981 | 3,817 | 192 | 173,883 |
| B resume | 61.268 | 182,620 | 8,352 | 2,452 | 129 | 193,424 |
| **B total** | **154.774** | **335,705** | **25,333** | **6,269** | **321** | **367,307** |

A used 53.6% fewer total tokens and 65.5% fewer uncached input tokens and spent 30.1% less process time. It had 10 tool batches and 12 shell events versus B's 14 batches and 19 shell events. A took about 19.3 seconds from resume launch to the first ledger edit, including its scope and source checks. B took 52.3 seconds, including record consumption and red regression testing. B's resume process finished 5.493 seconds sooner overall.

Parent boundary review automation took 0.30 seconds for A and 0.39 for B. Final grading and mutant replay took about 0.89 and 0.91 seconds respectively. Wall time from first launch to protected final grade was about 123 seconds for A and 181 for B, including parent operational gaps. No token counter measures subscription consumption.

## Checkpoint use and cost

B produced an 8,263-byte checkpoint. Producer validation and parent revalidation succeeded on the first version. Its two recorded command outputs and exit codes matched the trace, its fingerprint list matched the source and its written findings retained the failed diagnostic and the effect on recovery. The resumed agent read and revalidated that same record and checked both source hashes before editing.

B spent about 48.5 seconds and 74,497 reported tokens after its last application diagnostic batch. The delta includes 66,991 cached input, 5,353 uncached input and 2,153 output. It includes validator inspection, checkpoint generation, validation and reporting. A spent about 7.8 seconds and 13,560 reported tokens after its last diagnostic, with no notes file. These are phase proxies. They include context replay and other work in the interval and omit earlier skill and schema reads. The checklist and validator gave B a second durable place to retain the findings. No distinct fact was shown to survive only because of that record.

## Verdict

A met the frozen efficiency threshold with equal protected correctness, full recovery, equal fault detection and no additional intervention. Neither arm met the continuity improvement threshold. Fixed order may affect caching and timing. B received the complete policy package, so this comparison cannot isolate checkpoint cost or value from other Lytekit instructions. The measured task had uninterrupted access to native history. This pair does not evaluate lost history or cross-client continuation.

The original and replacement evidence, both final candidates, boundary snapshots and scored traces were retained privately. All 162 files in the replacement evidence checksum list matched. Process inspection confirmed experimental cleanup. This closes the dedicated competitive evaluation cycle.

## LyteBot evidence brief

Preserve the successful resume control and equivalent correctness. Record that both workflows retained the investigation and that ordinary Codex used less time and fewer whole-task tokens. Keep B's valid and consumed checkpoint as a separate observation. This same-thread pair supports no policy change. Preserve the cross-client continuation evidence and the original M7B interruption separately.
