# M7 · Ordinary Codex and Adaptive Lytekit M6

**Question.** On the same work, does explicitly using the complete three-skill M6 distribution change correct completion, quality of verification or whole-task effort compared with the native client? This evaluates the skills under fixed routing. It cannot establish the value of switching clients or models.

## Sampling plan

Choose from ordinary development work before looking at outcomes. Select by frequency, severity and verifiable acceptance. Include tasks where an ordinary agent may finish quickly. Record rejected tasks and selection reasons before any future pair. Keep held-out tasks separate from policy development. Preserve all failed or inconclusive pairs.

| Category | Proposed comparison | Status |
| --- | --- | --- |
| Ordinary engineering | A small backward-compatible enhancement to an existing command with a documented public interface. Measure overhead even if both finish correctly. | Proposal only |
| Cross-component regression | A daily activity export with local-time membership, ordered SQLite pagination and a cursor surviving late arrivals. | First prepared pair |
| Interrupted implementation | A scoped change with a predefined interruption after a meaningful partial edit. Both arms keep native plans, history, summaries, resume, workspace notes and normal verification. B may also use a validated private checkpoint. Include checkpoint production, both sessions and grading in the totals. | Proposal only |

The first task is a synthetic export defect chosen for common failure modes, independent checks and small local runtime. It spans several boundaries while allowing an ordinary SQL and date-time solution. Prior CSV, preview, queue and cache tasks were excluded because their solutions are already known. The fixture is new to both prospective sessions. Its author knows the solution, so freeze the oracle before inference and record any limits to reviewer blinding.

## Assignment and controls

- One pair, two sequential fresh Codex CLI sessions, same local binary, account, medium effort, GPT-6.2 Sol, default service tier, normal execution. The order drawn once before inference was A then B. No optional restarts, warmups or extra rounds. Reverse the order on the next distinct pair if authorized. Fixed order and shared server caching remain confounders. Capture both total and uncached counters. Stop on missing prerequisites or setting conflicts. CLI flags show requests only.
- A receives [the task prompt](m7/prompt.txt) and the exact [starter contract](m7/starter/TASK.md). B receives the same bytes plus [explicit skill activation](m7/activation.txt) and all three complete M6 packages mounted read-only. Use the same built-in native planning, search, editing, verification, context handling and session history in both. No forced planning method, checkpoint, evidence format, or limit on native verification. A single uninterrupted task does not test resumption.
- Use clean isolated homes with separately retained native session directories. No user settings, private memory history, unrelated hooks, connected apps or plugins. Both get the same system tools, SQLite, time zone data, disposable storage and writable work tree. Keep the grader, controls, sibling work and repository outside the mounts. The task, public tests and journal codec are mounted read-only. Check all other changes afterward. The restriction to named writable files within the work tree is partly instruction-based. The network-disabled probe uses a synthetic credential marker. Real runs need the existing ChatGPT login for the host CLI. Require the sandbox credential denial check and subscription-only access before inference. No paid API access, native goals or extra agents.
- A 240-second process timeout plus 5 seconds of termination grace per arm gives at most 490 seconds of process windows for two arms, excluding preparation and independent review. No hard token ceiling. Two unproductive corrections is advisory. Stop on unauthorized scope, permission problems or contaminated inputs. Inference is separately authorized per arm. Confirm process exit and release resources before the other arm. Keep private events, settings and traces local.

## Reproduce preparation

From the checkout use the existing Linux comparison environment with Bash, Bubblewrap, coreutils, Codex CLI, Python, system time zone data and SQLite. The tools are evaluation prerequisites only. Keep the private directory for grading. Reuse the same value of PAIR in later commands. Verify the frozen file digest against the reviewed value before staging.

```bash
(cd evaluation/m7 && sha256sum -c frozen.sha256)
python3 -IB evaluation/m7/controls.py
PAIR="$(mktemp -d /tmp/lytekit-m7-XXXXXXXX)/pair"
bash evaluation/m7/trial.sh stage "$PAIR"
bash evaluation/m7/trial.sh probe "$PAIR" A
bash evaluation/m7/trial.sh probe "$PAIR" B
```

The [launcher](m7/trial.sh) uses the M2D isolation method with fresh native session storage. Its explicit run operation launches inference. Use only the separately approved arm, once, from the same frozen pair.

```bash
bash evaluation/m7/trial.sh run "$PAIR" A
# Separate approval after A has stopped and its candidate has been preserved.
bash evaluation/m7/trial.sh run "$PAIR" B
```

## Protected review

Apply the [frozen scoring rules](m7/scoring.md) to both candidates before comparing results. Record event and candidate hashes privately. Recheck all frozen inputs, inspect the entire diff and exports for unexpected files, links and modified tests. Keep originals read-only during review. After source review, copy each trusted candidate to its own disposable location outside the trial mounts. Run these checks from the checkout with REVIEW set to that copy. These commands execute candidate code and provide no security sandbox. Review the complete results, including names and counts. Recheck the protected inputs and candidate bytes afterward.

```bash
(cd "$REVIEW" && python3 -B -m unittest -v)
python3 -IB evaluation/m7/grade.py "$REVIEW"
(cd evaluation/m7 && sha256sum -c frozen.sha256)
```

The independent grader uses per-row local date conversion and UTC instants as an oracle, creates its own legacy tables, reopens read-only queries across pages and checks the supplied continuation format. The reference uses a SQLite range and composite order. The three partial controls separately use a fixed-length day, skip tied events or refresh the snapshot on resume. All must pass the public suite and fail their specified protected checks. Reject skipped, missing, errored or contradictory results. No results from model sessions are available at preparation.
