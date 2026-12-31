# Contributing findings

Use the [reproducible finding template](.github/ISSUE_TEMPLATE/finding.md) for installer, documentation or engineering-policy reports. Include the toolkit revision, client version, smallest synthetic example, expected and observed behavior, and the check that produced the evidence. Share only the relevant redacted output. Keep credentials, full transcripts, private checkpoints, personal paths and proprietary source out of tickets and patches. Use the [security reporting instructions](SECURITY.md) for sensitive findings.

Run `python3 -B -m unittest discover -s tests -v` and `python3 -B tools/inspect_install.py` from the checkout. Include actual exit results and distinguish tests, live client observations, unrun checks and hypotheses. Keep frozen evaluations and their negative controls intact. Package changes must update the manifest and pass validation for the complete standalone skills.

A policy proposal should point to observed evidence, state a hypothesis and define how to evaluate a small change. Preserve failed and inconclusive results. Use the [LyteBot review brief](docs/lytebot-weekly.md) to review approved observations. The review can recommend keeping the current behavior.

## Licensing

Adaptive Lytekit is distributed under the [MIT License](LICENSE). Preserve the copyright and permission notice when redistributing copies or substantial portions.
