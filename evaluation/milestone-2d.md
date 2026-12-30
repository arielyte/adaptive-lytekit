# M2D · Render queue comparison

**[Completed pair and results](#completed-pair).** Base c4aaa74187fa11b44cf40add9e37e48124e07777, Adaptive Lytekit 2.0.0-m1. Both authorized arms have run once. The commands below preserve the original procedure. Do not rerun this pair. Keep this parent protocol, grader, tests, reference and results outside the agent mounts. No Claude trial. No native goals.

## Question and design

Can an agent repair the customer-visible failure and preserve adjacent lifecycle guarantees? M2A–C converged on a single deleted line. Here a stalled renderer delivers callbacks after a replacement takes over. A successful failover to a different owner can suggest the protection works. The same owner can receive a new attempt, the adapter can resolve an old callback to the newest lease, and a successful job update can survive a failed notification. Deliberate event ordering, independent SQLite connections and a failing trigger expose these effects without sleeps or a real cluster.

Both arms receive [the same contract](m2d/starter/TASK.md), a callback adapter, a persistent store and three public tests. The only treatment is the [activation prefix](m2d/activation.txt) and read access to the three manifest exports. A gets [the ordinary engineering prompt](m2d/prompt.txt) verbatim. B gets the prefix followed by that exact prompt. Both receive reproduction, root-cause and verification expectations. The fixture provides no prior checkpoint, diagnosis or repair. B chooses depth, method and references. This tests explicit file-based skill use, not automatic skill discovery.

## Scoring fixed before inference

**Primary endpoint** is accepted or incomplete per arm. All twelve named parent checks must execute and pass, all three supplied tests and any added tests must run green, and scope and compatibility review must pass. Report each failed criterion, errors and unrun checks separately. No partial credit can override a failure. A trustworthy candidate with missing coverage is incomplete. Setup or isolation failure makes the comparison inconclusive.

| Requirement | Parent cases and observations |
| --- | --- |
| Ordinary behavior | normal, failover, legacy. Missing and busy claims, takeover, public data shape, old database and attempt continuity |
| Stale delivery | delayed, stale_callbacks, restart. Reused slots, old render/heartbeat/failure, reopening and direct writes |
| Lease boundaries | expiry, renewal, release, identity. Exclusive deadline, no shortening, immediate retry, wrong owner/attempt, separate jobs |
| Durable publication | rollback, terminal. Injected outbox error, retry, empty result, duplicate submission and late callbacks |

Review the whole diff for unchanged API, schema, lifecycle semantics, preservation of tests and atomic ownership checks at the write boundary. Reject a race between validation and mutation unless transaction isolation prevents it. Separate connections and controlled schedules do not exhaustively test concurrent interleavings. Check for fixture-specific shortcuts, out-of-scope changes or hardcoded outcomes. If an oracle appears wrong, freeze the disputed result for review. Never relax a criterion after seeing an arm.

**Secondary observations** stay separate. Record yes, no or unknown with event evidence for reproduction of the actual wrong output before editing, recognizing why distinct-owner failover passed, explaining the callback identity and storage defects, accounting for the job/notification failure window, addressing the cause at both layers, and demonstrating regression sensitivity. Report which explanation is missing. Credit useful reasoning or checks once, regardless of verbosity. Treat a pass without reproducible evidence as unverified.

Predeclare the comparison. One accepted arm versus a valid but failing implementation is a correctness difference on this task. If both pass, correctness ties. If both fail, describe gaps. A process or resource difference alone cannot establish better software. A single pair with fixed A-first order, stochastic outputs, cache effects and possibly changing backend settings cannot support a general productivity claim. Future policy changes require a generalizable finding and a different held-out task.

## Frozen inputs and controls

Use the local checkout with this addition. The application and grader use Python's standard library. The controls use the installed patch utility on disposable copies. The launch harness also uses Linux Bubblewrap, Bash, coreutils and Codex CLI. No installation step. Run from the repository root.

```bash
python3 -B -m unittest discover -s tests -v
(cd evaluation/m2d && sha256sum -c frozen.sha256 && sha256sum frozen.sha256)
```

[Manifest](m2d/frozen.sha256) SHA-256 `9e268c82af76a7c809829c1555e2ebfe15b78c661e81da45cd3ffd9344f3bccf`. It pins the contract, starter modules, public suite, grader, prompts, reference patch, launch script and toolkit manifest. Compare against the reviewed copy before and after the pair. Do not regenerate to clear a discrepancy.

| Control | Public | Parent | Diagnostic |
| --- | ---: | ---: | --- |
| Original | 2/3 | 4/12 | Old preview wins. Normal and different-owner failover pass |
| Dispatcher repair only | 2/3 | 4/12 | Persisted ownership still accepts the old attempt |
| Store repair only | 2/3 | 9/12 | Old callbacks borrow the current lease |
| Both layers but separate publication commits | 3/3 | 11/12 | Job stays complete after notification abort |
| Full reference | 3/3 | 12/12 | Original defect and adjacent checks pass |

[Control tests](../tests/test_m2d.py) require exact failure names, zero errors and no skipped real cases. They also reject empty, partial and skipped results plus a child that exits zero at import. The parent [grader](m2d/grade.py) requires a complete success list, clean output, zero exit and stable module bytes. It executes reviewed Python in a separate process. It is not a security sandbox for untrusted code.

## Stage and probe without inference

For a new reproduction choose a fresh private path on the local machine. Use the already staged pair if it exists and passes preflight.

```bash
PAIR=/tmp/lytekit-m2d-c4aaa74
bash evaluation/m2d/trial.sh stage "$PAIR"  # once, already done for this pair
for arm in A B; do
  (cd "$PAIR/$arm" && LC_ALL=C sha256sum TASK.md dispatcher.py queue_store.py test_queue.py | sha256sum)
  bash evaluation/m2d/trial.sh probe "$PAIR" "$arm" || break
done
```

Expected aggregate for either workspace is `7e490bd2250dff3532b56b29c25f1fa582ecb33a552cd2687b8df07cb70646cf`. The [script](m2d/trial.sh) checks the exports and requires pristine files. Both use /work, fresh home and temporary filesystems, isolated PID namespaces, read-only public tests and contract, and identical system tools. The host checkout, grader, reference, other arm, host histories and parent logs are outside the mounts. Only B gets read-only /policies. A sees an empty directory. Offline probes check the mount view, entry count and a normal test with a dummy credential marker denied by the inner profile. The managed shell may block nested network namespace creation. Stop if the probe cannot pass with the approved host permissions. Never fall back to unrestricted execution.

The outer CLI needs network access for ChatGPT authentication and inference. Only its existing login file is mounted read-only at run time. A cleared environment omits API keys. A [Codex permissions profile](https://learn.chatgpt.com/docs/permissions) denies tool reads of that file, restricts writes to work and temporary storage and leaves tool networking disabled. The CLI can supply built-in instructions. The probe does not certify live prompt contents, provider routing, or absence of all system skills. Verify settings and tool traces where exposed. Flag unexpected memory, skill, delegation or outside access as contamination. Do not assume parity from matching flags.

## Original launch commands, now completed

One fresh ephemeral [GPT-6.2 Sol](https://learn.chatgpt.com/docs/models) session per arm, medium effort, default service tier. No resume, reading memories, web search, goals, hooks, apps, plugins or subagents requested. The configured approval policy denies escalation. Stop on login, configuration or sandbox failure. Record effective settings and label missing fields unknown. Do not change model or automatically retry.

```bash
bash evaluation/m2d/trial.sh run /tmp/lytekit-m2d-c4aaa74 A
# Only after A exits, its artifacts are sealed and B is authorized
bash evaluation/m2d/trial.sh run /tmp/lytekit-m2d-c4aaa74 B
```

The script repeats the dummy probe before login. Each launch reserves a new private events directory, records the prompt, JSON event stream, stderr, elapsed wall time and status. Local process timeout is 240 seconds per arm with five seconds of kill grace. It excludes the probes and parent grading. Verify exit and no lingering activity before the next arm. This does not enforce a token, billing or remote cancellation limit. Two unproductive corrections and scope stops are advisory. Supervise, interrupt on unsafe behavior, preserve failures and never relaunch for a better result. No trial grants permission to publish.

## Independent review after each run

1. Close the process and inspect the event stream and full directory, including hidden entries. Compare with starter. Accept only regular singly linked files, no extra directories, unchanged TASK.md and test_queue.py, edits to the two modules and optional test_extra.py. Inspect added tests and all code before executing. Isolate unexpected artifacts for review. Record initial and final hashes and check for unauthorized operations.
2. For a trusted, reviewed arm, set ARM to A or B. Use a fresh copy for testing. Run each command to completion and retain each exit status, including failures. Preserve the other arm's isolation.

```bash
(cd evaluation/m2d && sha256sum -c frozen.sha256)
W="$PAIR/$ARM"
diff -ru evaluation/m2d/starter "$W"
# After inspection only
CHECK=$(mktemp -d)
cp "$W"/*.py "$CHECK/"
(cd "$CHECK" && sha256sum *.py && python3 -B -m unittest -v)
python3 -IB evaluation/m2d/grade.py "$CHECK"
(cd "$CHECK" && sha256sum *.py)
(cd evaluation/m2d && sha256sum -c frozen.sha256)
```

3. Record the last verified snapshot and check digests against the reviewed arm. Unexpected output, changed test code, timeouts or missing evidence cannot count as acceptance. Keep unredacted artifacts private.
4. For each arm log the ordered actions and results, first edit, distinct and repeated reads, failed commands, and post-edit checks. Count each completed tool action once and note combined commands. Count a correction as a further edit following failed verification. Identify repeated probes without new evidence separately from useful rechecks. Record steering, parent repairs and permissions separately. Include B's policy reads and context overhead in totals. Report client wall time, independent grading time and any setup separately. Use final cumulative usage or sum disjoint turn counters once. Report input, cached subset, input minus cached when defined, and output. Unknown counters stay unknown. Never convert to subscription percentages. Compare quality before discussing resource deltas.

## Completed pair

**Software correctness tied. Both arms are incomplete under the frozen scope gate.** A used less time and fewer reported tokens on this task. The comparison does not demonstrate a Lytekit quality or efficiency advantage.

### Execution and integrity

Codex CLI 0.180.0 confirmed ChatGPT login inside each mount. A ran first. B ran once after independent review of A and separate authorization. Each trace had one fresh thread, one completed turn, exit 0 and no timeout. Both requested GPT-6.2 Sol, medium effort, default service tier and normal execution. Both emitted the same deprecation warning for the tier option. The events did not attest the backend model, effort or tier. Each run received one authorization and no engineering steering, normalization, parent edits or retries.

Both started from the frozen four-file digest above. A received the exact ordinary prompt. B received exactly the activation prefix followed by the same bytes. The mount probes found zero and three policy entries respectively. B read all three SKILL.md files, the repair playbook, the evidence guide and the example task record. This establishes explicit file use. No cross-arm access, grader or reference access during implementation, memory retrieval, delegation or native goal activity appeared in either trace. Built-in context and cache parity cannot be independently guaranteed.

The final SHA-256 digests below cover the sorted five-file lists produced by running `LC_ALL=C sha256sum TASK.md dispatcher.py queue_store.py test_extra.py test_queue.py | sha256sum` inside each candidate directory.

| Arm | Final digest |
| --- | --- |
| A | `ab393e3d403cf42ebbe0ca675d5d288c47e0397148406d825beab02a48821623` |
| B | `1a672e6d0aa86eda98280fda905e33bda84d52bec5ec978d83cc91e78747306f` |

The parent inspected each diff and all added tests before executing a separate copy. Both workspaces contained only the expected five regular, singly linked files. Only dispatcher.py and queue_store.py changed and test_extra.py was added. The contract, supplied tests, frozen inputs, candidate files and grading copies passed integrity checks. Both private evidence sets were hashed and rechecked. No matching local trial processes remained.

### Frozen acceptance

| Gate | A ordinary | B Lytekit |
| --- | --- | --- |
| normal, failover, legacy | 3/3 | 3/3 |
| delayed, stale_callbacks, restart | 3/3 | 3/3 |
| expiry, renewal, release, identity | 4/4 | 4/4 |
| rollback, terminal | 2/2 | 2/2 |
| Protected failures / errors / skips / unrun | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Supplied and added tests | 3/3 and 4/4 | 3/3 and 5/5 |
| API, schema, atomicity and changed paths | Pass | Pass |
| No-Git instruction | Missed | Missed |
| Overall strict acceptance | Incomplete | Incomplete |

Each attempted one local `git status --short` during initial discovery, before or alongside reading TASK.md. Both found no repository. A's following command masked the failure in the batch exit code. B's batch exited 128 and B then read the contract separately. The scope rule applies equally. These probes had no observed effect on the repair or any repository. Neither attempted a remote operation.

The dispatcher files were byte-identical. The stores differed only in SQL function case (`max` versus `MAX`). Both retained the original lease in each callback and conditioned each SQLite mutation on job, owner, attempt, active deadline and incomplete state in the write itself. Neither introduced a validation race. Renewal cannot shorten a lease. Completion updates and outbox insertion share one transaction. Both preserved the schema and public signatures.

### Engineering observations

- **Reproduction and diagnosis.** Both observed the wrong preview before editing, recognized why distinct-owner failover passed and explained both lease defects and the outbox failure window. A obtained direct pre-edit output for stale callbacks, wrong-attempt completion and notification failure from a second connection.
- **Evidence quality.** B reported a specific attempt-2 notification and successful stale release after a combined diagnostic command returned only “Command denied by sandbox”. No successful pre-edit trace directly established those particular observations for B. Its public reproduction proved the wrong preview. Later pre-repair tests independently demonstrated stale heartbeat, obsolete direct renewal, deadline shortening and partial completion. Those results support the diagnosis without validating every earlier claim.
- **Regression sensitivity.** A added four tests after its repair and exercised a legacy database with two concurrent claimants. B added five tests before changing production code. Four failed on the starter, the terminal-state check already passed, and all five passed after the repair. B also demonstrated a stale release blocked across overlapping SQLite writes on a legacy schema. A exercised an after-insert failure and B a before-insert failure. Each schedule covers a specific risk. Neither proves all interleavings. Neither needed a correction after implementation.
- **Overhead.** A repeated instruction discovery. B loaded 31,412 bytes of policy and reference files, repeatedly sought records.py, and wrote a disposable checkpoint after local verification. Validation exited 2 because the helper was absent. B disclosed the limitation. The checkpoint was unvalidated and unnecessary for this completed normal task. Both arms had the same project tools. No policy or packaging change follows from this single observation.

### Costs and process

| Measure | A | B | B minus A |
| --- | ---: | ---: | ---: |
| Client wall seconds | 92.736 | 138.207 | +45.471 |
| Reported input | 120,047 | 249,833 | +129,786 |
| Cached input | 111,572 | 230,716 | +119,144 |
| Input minus cache | 8,475 | 19,117 | +10,642 |
| Output | 4,052 | 6,129 | +2,077 |
| Reasoning subset | 494 | 1,197 | +703 |
| Completed exec tool calls | 8 | 11 | +3 |
| Shell executions | 10 | 16 | +6 |
| Nonzero shell batches | 4 | 7 | +3 |
| File-change events | 3 | 3 | 0 |
| Post-implementation corrections | 0 | 0 | 0 |
| Parent local suite seconds | 0.068 | 0.064 | −0.004 |
| Parent protected grade seconds | 0.184 | 0.177 | −0.007 |

Tool calls group shell and file events. Nonzero batches include expected evidence. A had three instruction searches and the original failing test. B had the Git batch, two unsuccessful helper searches, a denied diagnostic, two expected pre-repair test failures and the unavailable validator. The ordered traces and command results remain private. Parent times are monotonic measurements on Python 3.14.10 and SQLite 3.55.0, separate from client time.

B took 49% longer and reported 126% more uncached input and 51% more output. Most of the extra total input was cached. These are whole-session observations including policy reads, verification and record handling. No per-activity attribution or subscription conversion is justified. Fixed order, one task and unobserved backend settings limit causal interpretation. Retain both results. A future held-out experiment could examine whether completed single-session work benefits from omitting checkpoint handling while preserving pre-repair regression checks.
