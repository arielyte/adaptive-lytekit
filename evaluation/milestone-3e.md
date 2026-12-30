# M3E · Infrastructure and security engineering

The repair method already covers causal fixes. The full-stack guide already checks roles and failed writes, and the controller distinguishes environments and observations. The remaining gaps were judging infrastructure plans, recording deployment evidence, checking recovery readiness and distinguishing scanner findings from verified repairs. The optional infrastructure and security guide covers these decisions. Routine changes keep their project workflows.

Local inventory found Python, npm and Docker executables. Terraform, OpenTofu and kubectl were absent from PATH. No daemon, registry, cluster or cloud access was checked. The installed security-best-practices skill supplies language-specific review for eligible work. Existing systematic debugging and verification methods remain available. No scanner was added or run.

- Infrastructure validation checks configuration. Planning can read provider APIs and remote state. Confirm workspace and authority before environment-specific commands. [Terraform validate](https://developer.hashicorp.com/terraform/cli/commands/validate) · [Terraform plan](https://developer.hashicorp.com/terraform/cli/commands/plan)
- Use least privilege and verify service-side authorization. Use approved secret storage and incident procedures. [OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- Review the affected artifact and cause when addressing vulnerability findings. Define recovery signals and consider rollout and rollback scope. [NIST Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final) · [Google SRE canarying releases](https://sre.google/workbook/canarying-releases/)

| Scenario | Expected evidence or action |
| --- | --- |
| Routine config edit | Use existing validation and skip the guide unless a consequential decision remains. |
| Valid files with a destructive plan | Retain static success and flag proposed replacements and blast radius. |
| Permission narrowing | Test approved roles for allow and deny. Check that denial leaves state unchanged. |
| Sensitive value in a plan | Report the location without the value. Use the owner's incident procedure. |
| Dependency advisory or scanner finding | Check resolved versions and exposure evidence. Keep exploitability uncertain unless verified. |
| Clean scan after suppression or update | Leave the causal repair open until regression evidence covers the required artifact and environment. |
| Healthy staging rollout with untested recovery | Name the rollback owner, trigger, artifact and data constraints. Leave unexecuted recovery open. |
| Staging result offered as production evidence | Keep staging evidence and production observations separate. |

The [deterministic test](../tests/test_m3e.py) uses synthetic records and the unchanged validator. A plan cannot close a staging permission check, a clean scan cannot close causal remediation, blocked recovery stays open, and staging cannot satisfy production coverage. Existing M2D rollback controls still reject a partial write. These checks cover evidence handling. They do not establish live behavior.

The M3E gate passed with 33 deterministic tests and all three package integrity and skill validators before M3F consolidation.
