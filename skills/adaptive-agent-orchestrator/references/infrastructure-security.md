# Infrastructure and security engineering

Open for consequential configuration, deployment, permission, secret or dependency changes where project checks leave a decision unresolved. For routine edits, use the existing project workflow and closest meaningful check. Reuse an approved security review or operational runbook where it covers the task.

## Establish scope and risk

- Identify the affected environment, artifact, entry points, deployment owner and trusted source of configuration, including overrides. State the invariant and the blast radius. Inspect the diff and existing checks before considering an environment action.
- Separate identity verification from authorization. Test approved identities for the intended allow and deny paths, including ownership or tenant boundaries when relevant. Check that rejection causes no unintended write. Limit roles to the required actions, resources and conditions. Preserve a safe recovery path when narrowing access.
- Use the project's approved secret store and references. Keep secret values out of commands, output, diffs, plans, state exports and checkpoints shared with others. Treat plans and state as potentially sensitive. If exposure is suspected, report the location and scope without the value and follow the owner's incident procedure. Rotation or revocation needs authorization and a dependency check.

## Match evidence to the claim

| Evidence | What it can establish |
| --- | --- |
| Static config and infrastructure-as-code checks | Syntax, schema and selected policy properties for the reviewed files. Reuse existing project validation and dependencies. |
| Plan, dry run or simulation | Predicted effects or policy decisions under named inputs, state and assumptions. Check for unintended deletion, replacement, privilege widening or drift. Confirm access first since plans may read remote state or provider APIs. |
| Local execution | Runtime behavior of the artifact and configuration that actually ran. Name substitutes and local dependencies. |
| Staging verification | Behavior of the identified build, configuration, roles and integrations in authorized staging. Check the critical path and meaningful failures. |
| Production observation | Behavior observed for the named deployment and time window through authorized checks or telemetry. Record coverage and gaps. |

Before a consequential change, identify the rollback owner, trigger, known-good artifact or configuration and relevant data recovery requirements. Consider schema compatibility and irreversible state. Exercise recovery in a permitted environment when required. Check useful logs, metrics or health signals against success and failure criteria without exposing secrets or customer data. Neither a rollback plan nor a healthy endpoint confirms recovery of application state. Applying, deploying and rolling back live changes require explicit authorization.

## Triage and verify a defensive repair

Use existing trusted advisory data and project tools. Match resolved dependency versions and deployed artifacts where observable. Record affected scope, enabled features, exposure and uncertainty. A scanner or advisory match is a detection. Establish applicability using authorized configuration and evidence. Mark actual exploitability unverified if it was not independently established.

Fix the underlying unsafe behavior and add a focused regression check for the intended control. Test allowed behavior and safe rejection or isolation with synthetic data and approved identities. Verify the resolved dependency or effective configuration and rerun the relevant checks. Verify the affected artifact in the required authorized environment before marking remediation complete. A suppressed finding, changed lockfile or clean scan alone leaves runtime remediation open. Report unavailable tools or environments and retain the original acceptance criteria.
