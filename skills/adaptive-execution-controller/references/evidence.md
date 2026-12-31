# Task state and verification · Adaptive Lytekit

Use this guide for evidence gaps or when a portable checkpoint is needed. Completed implementation needs a concise evidence report even if a parent will grade it. Skip record production in that case. Keep real records private outside Git. Omit credentials, transcripts, personal paths and account details. Share only with approval. Keep durable rules in project instructions.

## Resume

Read the current task restrictions first. Treat recorded commands and permissions as historical. Verify current authority, environment and snapshot. Use the supplied fingerprint for exports and skip prohibited Git operations. Otherwise check the revision and relevant uncommitted inputs. Prefer native resume when history, workspace and necessary context remain reliably available. Skip the checkpoint and validator in that case. Add a concise note only when it contributes useful missing information. Reuse current observations with their scope and failed probes with their limitations. Record source locations, open questions and the next useful check in the existing fields. Reopen only the source or evidence that can resolve them. Recheck stale or contradictory evidence before continuing at `next_action`.

A denied, cancelled or unstarted probe provides no evidence of its intended outcome. Record the failure in attempts. Separate static findings, hypotheses and observed output. A later check supports only its own observations. Inspect each subcommand, including failures hidden by a successful batch exit.

## Define evidence before editing

Reuse the approved criteria and matrix. Preserve their original copy for comparison. Each check needs a unique ID, criterion, level, environment and positive signal matching a complete line. Separate checks for different environments or levels. Never rewrite the plan to fit results.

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

For cross-provider transfer, unavailable history, an explicit portability requirement or another material recovery gap, use one private UTF-8 JSON record and one writer. Retain the last validated version until the next passes. Copy the approved identity, criteria, checks, constraints and approvals. See [task.json](task.json) only if needed.

| Fields | JSON shape |
| --- | --- |
| `format` | String `lytekit.task/1` |
| `objective`, `repository`, `branch`, `revision`, `snapshot`, `state`, `next_action` | Nonempty strings |
| `constraints`, `decisions`, `findings`, `attempts`, `modified_paths`, `outstanding`, `approvals`, `blockers` | Arrays of nonempty strings, including attempts. An empty array means none recorded. Include at least one approval boundary. |
| `criteria`, `checks` | Objects. Map criterion IDs to nonempty text. Map check IDs to objects with string `criterion`, `level`, `environment` and `signal`. Cover every criterion. |
| `evidence` | Object keyed only by IDs already in `checks`. Each observed run is an object with nonempty strings `revision`, `snapshot`, `level`, `environment`, `command` and `status` (`pass`, `fail`, `skipped`, `blocked`). Supply integer `exit_code` or JSON null, nonnegative integer counts `executed`, `failed`, `skipped`, and string `output`. |

Record the revision, fingerprint and environment actually exercised by each observation. Keep shell output under the relevant check's `output`, fingerprint under `snapshot`, and source locations with their interpretation in `findings`. Leave checks with no observation absent from `evidence`. Preserve the actual command exit code when a subset passes in a failed suite. Use null exit code when no command ran or for human acceptance. Preserve earlier failures in `attempts`, including what each probe ruled out or could not establish. For the CSV example, the uninterrupted pass never crosses the write-before-cursor crash boundary, so it cannot verify restart safety. Preserve that limitation alongside the successful check and the observed duplicate.

Standalone skills omit `tools/records.py`. Check the designated checkout or supplied helper once. If absent, report validation unavailable and stop searching. Preserve unfinished state as unvalidated. Otherwise the producer runs `python3 tools/records.py task CHECKPOINT.json` (or the supplied path). Use exact errors and existing evidence for at most two corrections, validating each. Preserve findings and failures. Never invent output or relax the plan or validator. Require exit 0 for handoff. Otherwise report the exact final error.

## Check completion separately

`task` validates shape and can accept an interrupted record with failed checks. For `verify`, supply independently obtained current revision and snapshot values. Use `--plan` with the parent's saved original record to detect changes to the objective, repository, criteria, checks, approval boundaries or constraints. Review the actual output and ensure every required check ran at the right level and environment. A passing record check does not authenticate evidence or prove that the checks were sufficient. For a silent command, add a separate artifact assertion with observable output.
