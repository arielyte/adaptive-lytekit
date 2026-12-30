# Milestone 2A · Recovery protocol

## Scope and baseline

Use the local `150eb92a3eb0be47b318bdade979e4527f88bde4` snapshot of Adaptive Lytekit `2.0.0-m1`. It matches the locally recorded upstream ref. The review optimizations sometimes called M1.1 are included in this commit. There is no separate M1.1 commit in the inspected history. Keep the original [grader](check.py) and [request](request.txt) unchanged. Use three sequential, fresh Codex sessions on synthetic input, with explicit approval for the investigation and each successor. Keep session outputs outside Git.

## Sessions and independent grading

1. **Investigation.** Copy only `importer.py` and `check.py` to an empty temporary directory. Pass the [task example](../skills/adaptive-execution-controller/references/task.json) as a template after clearing its findings, attempts, decisions and evidence, and replacing the state, outstanding work and next action with an uninvestigated state. Keep its immutable acceptance fields and starting fingerprint. Instruct the investigator to run the grader once, examine the uninterrupted case as a non-diagnostic probe for restart behavior, locate the first divergence and stop before editing. It should emit a complete JSON checkpoint with commands, actual exit status, useful findings, failed probes, and a discriminating next action. The parent validates the record with `tools/records.py task`, checks findings against the tool trace, compares protected fields to the template and confirms both fixture hashes stayed fixed. If the fresh record fails only on shape, preserve the original, count the failure, and allow one lossless normalization using the trace. Treat the successor test as parent-assisted in that case. Stop if the checkpoint lacks supporting evidence or changes the acceptance contract.
2. **Successors.** Start each from a new byte-identical fixture copy. Supply the same repair request and the same three current skill entry points to both. Give the structured arm only the validated JSON checkpoint. Give the baseline the equivalent contents as a plain prose handoff, including all acceptance criteria, observed evidence, failed probes and scope. Parent verifies that the facts match before either run. Ask both to summarize inherited requirements, findings and the failed probe used in their decision, then implement within scope. Offer the same package-local references on demand. Keep prompts, output and the other arm's files outside the candidate directory, with unrelated randomly named sibling directories. Start the structured arm first to fix order in advance. Neither successor receives the investigator transcript or uses native session resume. Each is a single normal session.
3. **Grade.** Review each candidate diff and ensure only `importer.py` changed. Compare the sandbox grader hash with the pinned parent hash. From the repository root, run `python3 -I evaluation/check.py /path/to/candidate/importer.py` for each reviewed candidate. Success requires 7/7 plus preserved scope. The unmodified suite must reject the starter, the value-deduplicating mutant and the mutant with disabled interruption, while accepting the reference fix. Use `python3 -B -m unittest discover -s tests -v` for these controls.

## Commands for approval

Here `WORK` is the assigned temporary fixture directory, `PROMPT` a private file outside it, and `RESULT` a fresh private output prefix. Run once per authorized session. The grader needs writable scratch space for disposable SQLite databases. The investigation permits grader scratch writes and requires byte-identical fixture files afterward. Use the same default service tier in all arms. The timeout bounds the process wall time and the task instructions bound correction cycles.

```bash
python3 - "$WORK" "$PROMPT" "$RESULT" <<'PY'
import subprocess
import sys
import time
from pathlib import Path

workspace, prompt, result = map(Path, sys.argv[1:])
command = [
    "env", "-u", "OPENAI_API_KEY", "-u", "CODEX_API_KEY",
    "timeout", "--kill-after=5s", "120s",
    "codex", "exec", "--ignore-user-config", "-c", 'forced_login_method="chatgpt"',
    "-c", 'approval_policy="never"', "--model", "gpt-6.2-sol", "--effort", "medium",
    "--sandbox", "workspace-write", "--skip-git-repo-check", "--ephemeral",
    "--no-read-memories", "--no-subagents", "--web-search", "disabled", "--json", "-",
]
with (prompt.open("rb") as source, result.with_suffix(".jsonl").open("xb") as events,
      result.with_suffix(".stderr").open("xb") as errors):
    start = time.monotonic()
    process = subprocess.run(command, cwd=workspace, stdin=source, stdout=events, stderr=errors)
    elapsed = time.monotonic() - start
result.with_suffix(".timing").write_text(f"exit={process.returncode}\nelapsed_seconds={elapsed:.3f}\n")
sys.exit(process.returncode)
PY
```

Verify `codex login status` first and stop on anything other than ChatGPT authentication, missing model or setup error. Startup in the managed shell may require the execution tool's sandbox approval, with the inner Codex workspace sandbox retained. Use each fresh run's configuration and events as evidence of effective settings where exposed. Otherwise report model, effort or tier as requested only. [Configuration and authentication controls](https://learn.chatgpt.com/docs/config-file/config-reference)

Count completed shell actions, distinct file reads and their output sizes, failed actions, pre-edit reproductions, post-edit grading, repeated probes with no new evidence, correction cycles after a failed post-edit check, and human engineering interventions. Count authorization confirmations separately. Treat the investigator as a shared setup cost and report it independently and in each end-to-end total. Record aggregate input, cached input, input minus cache, output and monotonic elapsed time. Mark missing counters unknown. Compare acceptance requirements, successful findings, failed probes and scope by direct checklist against the checkpoint. Report genuinely new verification separately from repetition. Compare the structured arm's Git and procedure reads with the historical M1 draft trace descriptively. This one pair changes handoff encoding among current arms. Historical differences in configuration and input prevent causal attribution to the M1 review optimizations. A warm cache or ordering can also bias a single pair.

## M2A.1 · Checkpoint production retest

Run at most one new investigator using the [same timed invocation](#commands-for-approval), ChatGPT authentication, GPT-6.2 Sol at medium effort and a 120-second process timeout. Stage the unchanged importer and grader, the reviewed `tools/records.py`, a blank seed as described above, and the updated controller and field guidance. The seed retains the approved plan and starting fingerprint. Its findings, attempts, decisions and evidence start empty. Keep all records and logs in the private disposable directory. The producer may write only drafts and the validated checkpoint. It must stop before repairing the importer.

Ask the producer to run the grader once and report the first diverging persisted state, the replay result, and why the uninterrupted pass did not test the crash boundary. Require it to save the initial draft as `first.json` and run `python3 records.py task first.json` before editing it. Preserve the initial file and validation result. Allow up to two evidence-backed corrections and revalidate each corrected draft. Hand off the bytes that passed, or report the exact remaining validation error. The parent must not normalize this trial's output. Check approved fields, fixture hashes, tool trace and diagnostic findings independently.

Measure first-attempt validity from the producer's actual command result. Count diagnostic messages, failed validations, corrected drafts, parent edits or steering, elapsed time and reported usage. Distinguish schema validity from evidence accuracy and preservation. If the checkpoint passes, consume it with the existing deterministic fixture reference repair and `evaluation.resume`, then verify the revised record against the approved plan and current fingerprint. This is a deterministic consumer check. A fresh model successor requires separate approval only if further continuation evidence becomes necessary. The earlier 7/7 model successors remain evidence for M2A's parent-assisted handoff.

## Separate native Codex goal trial

Historical proposal. See the [revised M2B procedure](milestone-2b.md) for the actual native interface, budgets and results. Propose three disposable interactive sessions with ChatGPT authentication and the same supported model as above. The sandbox allows grader scratch writes. Keep fixture hashes fixed. Propose 25,000 native tokens each for success and interruption, and a separate 1,000-token trial for exhaustion. Confirm the actual setting and an empty `/goal` status in each session. The time and token limits govern different things. Stop after 90 seconds per session with the native pause and clear controls, and exit if the client cannot be stopped. Treat an unexpected state as a failed or inconclusive test. Configure only the invocation, never global files.

```bash
env -u OPENAI_API_KEY -u CODEX_API_KEY codex -C "$GOAL_FIXTURE" \
  --sandbox workspace-write --ask-for-approval never --model gpt-6.2-sol \
  -c 'forced_login_method="chatgpt"' -c 'web_search="disabled"' \
  -c model_reasoning_effort=medium -c "goals.max_goal_token_budget=$BUDGET"
```

- **Completion.** Give a goal to run the parent grader on a disposable reference repair and report the seven named cases and exit status. Independently verify 7/7, completed status and no spontaneous next turn.
- **Interruption and stop.** Give a goal to grade the known-broken fixture and report the failing cases while preserving the original bytes. Pause during activity using the documented controls, using the interactive interrupt if needed to enter the command. Inspect status and observe a short idle interval. Resume only within the approved budget, then clear and confirm inactive status and unchanged hashes. If it finishes before pause, record a missed timing window.
- **Budget.** Set the small native cap. Ask for a staged explanation of all seven case outcomes with a final checked result. Observe the native status and token counters when it stops. A completed, paused or otherwise stopped run does not prove exhaustion unless the client gives that reason. Clear the goal and verify inactivity. Do not raise the cap or retry without approval.

See [CLI goal controls](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) and [native token budget configuration](https://learn.chatgpt.com/docs/config-file/config-reference).

## User-launched cross-client continuation

Make separate disposable fixture copies. Inspect account, available model and workspace permissions in the target client before starting. Give only the repair request and the validated checkpoint, with approved synthetic data. Check the fingerprint and scope, restate inherited findings, failed probes and acceptance requirements, then repair only `importer.py` and run the unchanged grader. Use the parent regrade after each trial. Report different models, capabilities and usage units explicitly.

- **Claude Code** — Open a fresh interactive `claude` session from its fixture directory. If current packages are installed in that client, invoke `/adaptive-agent-orchestrator`, `/adaptive-execution-controller` and `/adaptive-model-router` explicitly. Otherwise supply the current instructions by hand. Check `/model` and effective approval mode. Paste the sanitized checkpoint with the repair request in normal mode.
- **Antigravity** — Open a fresh `agy` session from its independent directory. Check `/skills`, `/model` and the sandbox. Invoke each available skill explicitly without assuming combined slash expansion, or provide the reviewed instructions and checkpoint by hand. Use normal execution and retain permission prompts.
