# Evidence and limits

## What the comparisons establish

**The first direct comparison of M6 with ordinary Codex tied on correctness and verification.** Neither met the predefined efficiency rule requiring at least 10% lower total tokens and elapsed time together. M7 used one A-first pair. M2D tested an older Lytekit against ordinary Codex. M2E and M3B compared successive Lytekit policies on different tasks. Each percentage applies only within its pair.

M6.1 uses native resume when the original session can carry the work. The correction draws on the M7B-R result below. Its effect on agent behavior and resource use has not been measured. [M6.1 release notes](release-2.0.0-m6.1.md)

M6.2 makes skill use selective in planning and defaults to native implementation. Instruction sizes measure file structure. Behavioral effects, token use and savings remain unmeasured. [M6.2 candidate](release-2.0.0-m6.2.md)

## Observed engineering trials

| Trial | Observed result | Scope |
| --- | --- | --- |
| M7B-R · same-thread recovery | Both passed 14/14 and retained all five scored facts. Ordinary Codex used 53.6% fewer total tokens and 30.1% less process time, meeting the frozen efficiency threshold. | One B-first pair with native history intact. M6 successfully produced and consumed its checkpoint. [Replacement results](../evaluation/milestone-7b-replacement.md) |
| M7B · same-thread continuity | Inconclusive. M6 produced a valid checkpoint and passed 4/4 interruption checks. The CLI rejected a fresh-session flag on resume before any model turn. | The sequence stopped before ordinary Codex ran. Neither recovery path was evaluated. [Incomplete result](../evaluation/milestone-7b.md) |
| M7 · ordinary Codex vs M6 | Both passed 15/15 and scored 6/6 on verification. M6 used 8.1% fewer total tokens and finished 4.9% faster. Uncached input rose 43.5%. | One daily export task. Both repairs handled a supplemental offset omitted by the reference. [Results and limitations](../evaluation/milestone-7-results.md) |
| M2D · ordinary Codex vs earlier Lytekit | Both repairs passed 12/12. The Lytekit arm took 49.0% longer and used 125.6% more uncached input tokens. | One controlled task. [Comparison](../evaluation/milestone-2d.md) |
| M2E · original vs selective Lytekit | Both policies passed 20/20. The revised selective policy took 27.4% less time and used 25.5% fewer uncached input tokens than the original Lytekit policy. | One held-out task with fixed order and no independent attestation of effective backend settings. [Comparison](../evaluation/milestone-2e.md) |
| M3B · M2F vs M3A Lytekit | Repairs were byte-identical and passed 4/4. The revised arm returned 8.4% less logged shell output and used 4.7% fewer uncached input tokens, while taking 5.4% longer. | One notice-cache task. [Comparison](../evaluation/milestone-3b.md) |
| M2B native goal | Codex completed a checkpoint continuation with 7/7, and trials exercised interruption, pause, resume and clear. A 1,000-token setting recorded 19,690 goal tokens. | Codex CLI 0.180.0, one tested configuration. The blocker trial remains pending. Use supervised goals only if overruns are acceptable. [Native goal record](../evaluation/milestone-2b.md) |
| M2C cross-provider recovery | Antigravity consumed the original validated Codex checkpoint without parent normalization, preserved the restart diagnosis and passed 7/7 after independent grading. | One synthetic defect. Claude Code remained deferred. [Continuation record](../evaluation/milestone-2c.md) |
| M4 practical adoption | A compiled application startup and recovery smoke passed 25 independent checks against disposable data in about 20 seconds. The implementation session timed out and complete agent usage was unavailable. | One project. Live cloud database and deployment behavior were outside the check. [Sanitized observation](release-2.0.0-m5.md#m4-adoption-observation) |

These trials support task-specific observations. They leave general productivity, subscription savings and comparative provider rankings unestablished. Report elapsed time, cached and uncached token counters, and subscription consumption separately.

## Deterministic checks

The local suite covers installer lifecycle, manifest integrity, checkpoint validation, continuation and sensitivity to known faults. These checks establish behavior of the fixture, utility or artifact under test. The [demos](demos.md) run those mechanisms without a coding-agent session. The full [validation history](../TESTING.md) records setup, limitations and older failures.

## Client compatibility

| Client | Evidence |
| --- | --- |
| Codex CLI | M5 verified all three managed skills appeared through the native local skills API in 0.180.0. M7 confirmed explicit reading of all three M6 skills from supplied files. Native picker activation of the staged bundle remains unverified. |
| Claude Code | The skill folders and settings procedure are documented. Live testing was deferred because account access was unavailable. |
| Google Antigravity CLI | M2C verified continuation from supplied files. Native discovery and slash activation of the packaged distribution remain unverified. |
| Manual ChatGPT uploads | Local archives matched the manifest. Upload and activation in an eligible workspace remain unverified. |

The [installation guide](install.md) gives the documented steps and client-specific activation boundaries.
