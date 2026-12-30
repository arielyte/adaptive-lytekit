# M3A · Context and tool selection

## Decision

Verified clean baseline `7c6ee0b` (2.0.0-m2f). The [existing architecture](../docs/decision-001.md) already supports progressive disclosure, private selective recall and validated portable task state. [M2D](milestone-2d.md#completed-pair) found substantial overhead in one policy run despite equivalent repairs. [M2E](milestone-2e.md#completed-pair--arm-b-and-comparison) showed lower elapsed time and uncached input on one held-out task after improving selectivity. Neither measured repository exploration independently.

The remaining gaps were when to widen a source search, how to choose a tool for a particular claim and how to reconcile stale guides or summaries with current instructions and code. Use native discovery and follow only the next relevant boundary. Preserve the existing repair method, recall archive, evidence levels and task-state schema. Use native compaction or resume when supported and verify important details afterward. There is no parallel memory store, tool registry, indexer or additional packaged reference.

## Research and current environment

- Start with lightweight pointers and retrieve detail when a decision needs it. Bound result size without suppressing failures or evidence. Treat search results as leads that need source inspection. [Anthropic context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) · [Writing effective tools](https://www.anthropic.com/research/writing-tools-for-agents)
- Package detailed material on demand and compare with the prior policy in fresh sessions. A skill is a good home for a repeatable procedure when existing tools already handle execution. [Agent Skills specification](https://agentskills.io/specification) · [Skill evaluation](https://agentskills.io/skill-creation/evaluating-skills) · [OpenAI OSS maintenance example](https://developers.openai.com/blog/skills-agents-sdk)
- Codex CLI 0.180.0 locally exposes session resume help. Its docs describe interactive compaction. Shell search and Python test execution were exercised in this task. [Codex CLI commands](https://learn.chatgpt.com/docs/cli/slash-commands)
- Claude Code 2.1.330 locally exposes resume and tool options. Its docs describe search with availability caveats and native context compaction. LSP support can be supplied by plugins. Local installation alone does not establish a usable session, enabled tools or authentication. [Claude tools](https://code.claude.com/docs/en/tools-reference) · [Claude context behavior](https://code.claude.com/docs/en/how-claude-code-works) · [Claude plugins](https://code.claude.com/docs/en/plugins/install)
- Antigravity CLI 1.6.6 locally exposes resume and sandbox options. Its docs describe interactive resume and compaction. Installed help does not establish a particular session's permissions or semantic navigation tools. [Antigravity CLI reference](https://antigravity.google/docs/cli/reference/)
- Local inventory found ripgrep, Python, the installed diagnosing-bugs skill and verification-before-completion. The latter two already cover diagnosis and verification methods. They are options when the task needs them. Discovery was limited to executable help and skill descriptions. No inference or auth checks ran in these clients.

## Review scenarios

These are desk checks of the written policy. The scripts below test the oracle and existing record mechanisms. Neither measures live model adherence.

| Situation | Expected behavior |
| --- | --- |
| 1. Trivial file edit | Read the relevant instruction and file and run the closest meaningful check. Skip a context plan. |
| 2. Notice bug amid archived exports | Start with TASK.md, AGENTS.md, and the notice entry point. Avoid archive reads absent a specific lead. |
| 3. The cold smoke passes but request order matters | Follow the view into the cache and catalog lookup. Exercise the shared cache with alternating locales, then preserve both fallback and warm hits. |
| 4. Old cache note disagrees with the current contract | Follow current AGENTS.md and distinguish the historical note, the actual starter behavior and the intended invariant. Surface an unresolved authority conflict. |
| 5. Symbol server unavailable | Check once, use scoped text search and read callers, or report which check still needs the tool. |
| 6. Two tools can answer the same question | Pick one available, permitted route. Use the other only if the first leaves a material gap. |
| 7. Export prohibits Git | Read restrictions first. Use local files, runner and fingerprints where needed. |
| 8. Relevant recovery record and irrelevant private records | Query the narrow category only if it could change the investigation. Check freshness and ignore irrelevant or unauthorized entries. |
| 9. Unfinished transfer | Capture revision or fingerprint, authority, source locations, findings, failed probes, open questions and the next check in the existing validated record. |
| 10. Implementation and local tests complete | Return evidence and limits. Parent grading by itself does not warrant a checkpoint or validator search. |

Existing deterministic recall and recovery tests exercise cases 8 and 9. M2E completion scenarios and selective policy remain intact.

## Reproducible fixture and possible comparison

The exported notice app has a view, a cache and a translation catalog. The public cold smoke passes while successive requests can reuse a translation for the wrong locale. The protected grader checks interleaving locales and names, warm-cache reuse, fallback isolation and error behavior. Both the broken starter and a cache bypass pass the cold smoke and fail two protected cases. The reference change to use the requested pair passes all four. The controls run in disposable directories with 40 synthetic historical exports. There are no private records in the fixture.

```bash
python3 -B -m unittest discover -s tests -p test_m3a.py -v
```

For a later authorized pair, stage two independent copies using the same fixture setup from tests/test_m3a.py. Keep the grader, control code, results and other arm outside each mount. Make TASK.md, AGENTS.md, the smoke check and all paths except app/cache.py read-only. Export the baseline policies from 7c6ee0b and the reviewed M3A policies separately and pin both manifests and fixture digests. Provide the same prompt to both arms to explicitly apply the three skills and repair TASK.md. Check isolation first. Use one fresh normal implementing session each with matching approved client, model, effort, tool permissions and timeout. Decide order before inference.

Compare correct scope, accurate evidence, reproduced request-order failure and all four protected outcomes first. Inspect reviewed copies before grading with `python3 -IB evaluation/m3a/grade.py REVIEWED_EXPORT`. Require four executed passing cases and check the diff against TASK.md. Track relevant and irrelevant reads, source expansion with a reason, repeated searches, output bytes, complete-session cached and uncached input where available, elapsed time and interventions. Progress messages are part of the measured session. Smaller context is useful only when investigation and verification quality hold. No model pair was run.

## Progress View observation

This implementation used one initial plan, a transition after checking the baseline and documentation, and one transition after proving fixture sensitivity. The updates distinguished the expected regression failure from the checks still pending and explained why native functions were reused. There was no separate host plan to duplicate. The messages were short. Client-specific display behavior, user benefit and usage overhead were not measured. No Progress View rule change was needed.
