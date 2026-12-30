# M2F · Lytekit Progress View

This local candidate uses a shared communication convention in the three existing skills. The primary agent publishes any progress. The orchestrator supplies strategy and ownership, the router supplies the selected configuration and material routing changes, and the controller supplies stages, verification and outcomes. Each skill can contribute without invoking the others. The workflow describes decisions already made under the existing activation and execution rules.

## Focused scenarios

These desk walkthroughs check the policy against synthetic inputs. They provide expected outputs for later observation during real work.

| Scenario | Expected visible behavior | Desk check |
| --- | --- | --- |
| Trivial CSS edit or deterministic rename command | Give the result or command directly without a workflow. | Covered |
| Control Room planning for a migration | Show the selected setup and label proposed stages planned. No execution claims. | Covered |
| Substantial normal implementation | Show one initial workflow and current stage. Update after a meaningful finding or when focused verification completes. | Covered |
| Consequential write-path verification | Mark the local test stage complete only once output confirms it. Keep environment checks open until verified. | Covered |
| Authorized parallel work | The primary explains why two independent owners help, then reports observed merges and checks in one workflow. Workers send results to the primary. | Covered |
| Interrupted work | Report the last verified stage and pending work. Identify the validated checkpoint if one exists and explain how to resume. | Covered |
| Verification blocked by missing environment access | Mark the check blocked and state the precise required intervention. Treat the attempted check as unexecuted if it never ran. | Covered |
| Completed change with deployment uncertainty | Report the confirmed local result and the deployment check still outstanding. | Covered |
| Graphical rendering unavailable | Fall back to plain stage labels, using ordinary messages. | Covered |
| User requests quiet execution | Suppress routine updates. Report the final result or an essential blocker. | Covered |
| Host already shows an equivalent plan or progress | Reuse that display. Add only consequential information it does not show, such as a failed verification or decision requiring the user. | Covered |
| Intermediate messages unavailable | Provide the plan where feasible and summarize the actual work at the end. Avoid simulated updates. | Covered |
| Ordinary chat or direct ChatGPT Work implementation | Existing activation exclusions apply. | Covered |

## Representative graphical output

Example structured Markdown for a planning-only Control Room handoff in ChatGPT or Codex Desktop.

> **Proposed setup**  
> Codex CLI · GPT-6.2 Sol · Medium · Normal execution  
> One implementing agent. The repair and regression checks use the same code path.
>
> | Planned stage | What it establishes |
> | --- | --- |
> | Reproduce | Confirm why a stale response appears on screen |
> | Repair | Keep the newer response when requests overlap |
> | Verify | Replay both arrival orders and check normal saves |
>
> All stages are planned.

## Representative CLI output

Example for a substantial explicitly activated CLI run. These excerpts represent separate messages as work advances.

```text
Codex CLI | GPT-6.2 Sol | Medium | Normal | 1 agent
[active] Reproduce -> [pending] Repair -> [pending] Verify
One agent can trace the save and reload behavior across both files.
```

```text
[complete] Reproduce. The delayed reply replaced a newer save in the test.
[active] Repair. The fix will ignore replies older than the current save.
```

```text
[complete] Local verification. All 8 tests passed, including the delayed reply.
[blocked] Staging verification. A staging login is needed to verify the deployed flow.
```

## Validation boundaries

The examples use only ordinary Markdown and text. Native plan displays and intermediate message visibility depend on the running client and interface. Live rendering, timing, adherence and token overhead await observation in a real task. No new inference was used for this review. Prior M2D and M2E evaluation records and benchmark pins continue to describe their original inputs and outcomes.
