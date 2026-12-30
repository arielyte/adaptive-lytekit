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

## Record results

Follow the example's field names. Use nonempty strings for identity, objective, state and next action. Use arrays of short strings for constraints, decisions with reasons, findings, attempts with evidence, modified paths, outstanding work, approvals and blockers. Empty arrays mean none recorded. Give at least one approval boundary. Keep evidence keyed by required check ID. Each observation carries its own revision, snapshot, level, environment, command or human review method, status (`pass`, `fail`, `skipped`, `blocked`), exit code, executed, failed and skipped counts, and a short sanitized output excerpt. Use null exit status for an unrun check or human decision. A genuine human acceptance counts as one observation. Preserve earlier failures in attempts before replacing evidence.

Where available, the optional checkout helper validates partial task structure with `task`. For `verify`, supply independently obtained current revision and snapshot values. Use `--plan` with the parent’s saved original record to detect changes to the objective, repository, criteria, checks, approval boundaries or constraints. It requires every check to report positive execution, zero failures and skips, successful exit (or human decision), the planned signal and matching provenance. It flags common empty-run summaries. For a silent command, add a separate artifact assertion with observable output. Inspect raw results and verify the target was actually exercised. A fabricated excerpt, a changed matrix, incomplete fingerprints or a lying runner can fool metadata checks. In the absence of the helper apply these checks manually.
