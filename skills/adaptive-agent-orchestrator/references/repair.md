# Regression repair · Adaptive Lytekit

Use when a previously supported behavior fails or a bug needs a regression test. The parent owns the acceptance check and the fix. Give the implementation owner write access only to the agreed scope. If available and allowed, use one diagnostic method such as Superpowers systematic-debugging, then verification-before-completion for the final rerun. Skip overlapping procedures. The following decisions connect those methods to the task's evidence.

Only claim observed results for checks that actually ran. Label source deductions and hypotheses. A later check cannot supply observations for a denied probe.

1. **Freeze the failure.** Identify the failing entry point, revision, environment, smallest safe input and exact command. Capture expected behavior from a contract or known-good result independent of the implementation. Write down the observation that would distinguish failure from success.
2. **Reproduce before editing.** Run the ordinary path and the triggering variant on disposable state. Compare saved output, side effects and return status. If only a different failure occurs, classify it before continuing.
3. **Find the first divergence.** Change one variable or move the observation point across one boundary at a time. Write a prediction that would disprove the current hypothesis. Record failed predictions so a fresh session can skip them.
4. **Choose the repair.** Name the invariant and the operation violating it. Choose the smallest change that restores the invariant across retries and existing data. Stop at a required schema or compatibility decision. Keep the original check under separate ownership when its author could relax it to fit the fix.
5. **Prove sensitivity.** Run the same check on the broken and repaired revisions. For important claims inject one plausible fault into a disposable copy. Require rejection for the intended reason. If the check passes both, inspect its inputs, assertions and discovery. An unrelated exception supplies no evidence about sensitivity.
6. **Verify the neighborhood.** Rerun the original trigger from clean state, a normal case, a boundary case, a repeated operation and the affected regression suite. Invalidate affected results after edits. Escalate to independent review for a disputed oracle, destructive change or costly silent failure.
7. **Return evidence.** Map criteria to observed results, paths, snapshot and environment. Include the negative control, residual risks and any outstanding decision. If progress stalls, report the last distinguishing observation and next useful probe. Preserve the native session when it can carry the work.

| Signal | Likely category and next discriminator |
| --- | --- |
| Same approach repeats after a contrary trace | Reasoning failure. Write a competing explanation and a test yielding different predictions. |
| Permission denied or required credential unavailable | Access. Record the blocked operation and request the minimum authorized prerequisite. |
| Known-good revision fails before the target code runs | Environment. Compare dependency versions, input, working directory and service readiness. |
| Expected result conflicts with an approved contract | Invalid assumption. Resolve the intended behavior before editing assertions. |
| Check passes with a deliberately omitted write | Weak test. Confirm collection, target and oracle independently. |
| Same inputs and environment, first wrong state follows a specific operation | Implementation defect. Repair that operation and recheck the invariant. |

**CSV example.** Two equal values can represent different source rows. On restart compare ordered rows with multiplicity and the stored cursor against the committed prefix, then replay to completion. Counting distinct values would conceal data loss. A crash after a row write and before the progress update distinguishes an atomic change from two durable writes.
