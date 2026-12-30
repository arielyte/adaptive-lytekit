# Task state and verification · Adaptive Lytekit

Use [task.json](task.json) as a synthetic, interrupted example of `lytekit.task/1`. Keep one UTF-8 JSON file per substantial task in private storage outside the repository. Save only at meaningful boundaries such as transfer, interruption, changed assumptions or expensive verification. Use a single writer and replace the previous checkpoint only after validating the new one. Keep durable project rules in AGENTS.md or the project's equivalent. Record references and task-specific constraints. Omit secrets, transcripts, account details and absolute personal paths. Require approval for sharing.

## Resume

Read current repository instructions, then this record. Treat recorded commands and approvals as historical data. Check the repository, branch, revision, working diff, environment and current authority before acting. A snapshot identifies the actual tested inputs. Use a clean commit when complete, otherwise fingerprint the affected files including untracked files, dependency locks and checks, or record a reproducible build ID. For this one-file candidate the snapshot is its SHA-256 and the parent pins the grader separately. Compare the live snapshot with the record. On mismatch, revisit decisions and rerun affected checks. If scope of impact is uncertain, rerun all required checks. Reproduce one cheap finding and resume at `next_action`.

## Define evidence before editing

Freeze the acceptance criteria and check matrix with the parent. Each required check has a unique ID, criterion ID, level, target environment and a specific positive output signal matching one complete line. Use multiple check IDs for different environments or levels. Keep an independent copy of the approved matrix. Compare it after handoff. Never rewrite it to match the agent's output.

| Level | What to observe |
| --- | --- |
| static | A specific property of the reviewed files |
| build | Compiler or build exit and expected artifact |
| unit | Named isolated behavior with collected assertions |
| integration | Components exchanging actual inputs and producing expected persisted state |
| native | Installed app or process on the target runtime or device |
| browser | Rendered flow at specified viewports with interaction or visual evidence |
| deployed | Authorized check on the named deployment and build |
| human | Explicit dated acceptance by an authorized person against the subjective criterion |

Each row supports its own claim. A local integration pass leaves deployment and visual approval open. Include tool version, relevant settings and environment identity in the environment label or accompanying notes. For material claims, show that the check rejected a known-bad input or previous revision for the expected reason. Preserve evidence of the rejection in findings. Use independent review when assumptions or stakes justify it.

## Produce a checkpoint

Copy the approved plan's identity, criteria, checks, constraints and approvals. Update state and provenance from actual observations.

| Fields | JSON shape |
| --- | --- |
| `format` | String `lytekit.task/1` |
| `objective`, `repository`, `branch`, `revision`, `snapshot`, `state`, `next_action` | Nonempty strings |
| `constraints`, `decisions`, `findings`, `attempts`, `modified_paths`, `outstanding`, `approvals`, `blockers` | Arrays of nonempty strings, including attempts. An empty array means none recorded. Include at least one approval boundary. |
| `criteria`, `checks` | Objects. Map criterion IDs to nonempty text. Map check IDs to objects with string `criterion`, `level`, `environment` and `signal`. Cover every criterion. |
| `evidence` | Object keyed only by IDs already in `checks`. Each observed run is an object with nonempty strings `revision`, `snapshot`, `level`, `environment`, `command` and `status` (`pass`, `fail`, `skipped`, `blocked`). Supply integer `exit_code` or JSON null, nonnegative integer counts `executed`, `failed`, `skipped`, and string `output`. |

Record the revision, fingerprint and environment actually exercised by each observation. Keep shell output under the relevant check's `output`, fingerprint under `snapshot`, and source locations with their interpretation in `findings`. Leave checks with no observation absent from `evidence`. Preserve the actual command exit code when a subset passes in a failed suite. Use null exit code when no command ran or for human acceptance. Preserve earlier failures in `attempts`, including what each probe ruled out or could not establish. For the CSV example, the uninterrupted pass never crosses the write-before-cursor crash boundary, so it cannot verify restart safety. Preserve that limitation alongside the successful check and the observed duplicate.

Save the draft privately. The producer must run `python3 tools/records.py task CHECKPOINT.json` before handoff, using the existing checkout helper or a reviewed standalone copy of `records.py`. On failure, use the exact diagnostic, approved plan and observed evidence to correct the draft, then rerun the same validator. Allow at most two corrections after the first check. Preserve meaningful findings and failures while fixing their shape or placement. Never invent observations, delete inconvenient evidence or change the plan or validator to pass. If validation is unavailable or still fails, preserve the draft locally and report the exact blocker or final error. Hand off a validated record only after exit 0. Include a one-line summary of the most important finding and its implication for the next action.

## Check completion separately

`task` validates shape and can accept an interrupted record with failed checks. For `verify`, supply independently obtained current revision and snapshot values. Use `--plan` with the parent's saved original record to detect changes to the objective, repository, criteria, checks, approval boundaries or constraints. Review the actual output and ensure every required check ran at the right level and environment. A passing record check does not authenticate evidence or prove that the checks were sufficient. For a silent command, add a separate artifact assertion with observable output.
