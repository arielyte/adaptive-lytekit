# Adaptive Lytekit 2.0.0-m6.2

**Local prerelease candidate · proposed tag `v2.0.0-m6.2`**

Use your coding agent directly for routine tasks. For larger work, a planning conversation (Control Room) can resolve open decisions and produce one self-contained prompt. Invoke a skill during implementation only for a specific remaining need. Existing identifiers and installation paths stay compatible.

Resume in the original session when it retains the workspace and necessary context. For portable recovery the producer needs `tools/records.py` from this bundle or the checkout. Standalone ZIPs omit the validator. Keep a draft private and unvalidated if the helper is missing. Review actual outputs separately from record structure and provenance.

## Evidence and limits

M7 tied on correctness and verification. In one M7B-R pair, both arms recovered all five scored facts. Ordinary Codex used 53.6% fewer total tokens and finished 30.1% faster. These trials evaluated M6. The effects of M6.1 and M6.2 on live behavior, cost and quality remain unmeasured.

The three primary instructions total 2,273 whitespace-delimited words, down from 3,343 in M6.1 including frontmatter. These are file measurements. Local demos exercise deterministic utilities and fixtures.

Live activation of this build remains unverified. Claude Code live testing was deferred for account access. Antigravity may discover skills automatically. Its explicit-use boundary relies on instructions. ChatGPT upload and reference access depend on the workspace. Codex metadata applies only to Codex. Check the installed client before relying on model availability or native controls. Earlier Codex goal budgets overran the configured amount.

## License

The portable bundle and all three standalone skill packages include the [MIT License](../LICENSE).

## Local update

Extract the portable archive to a fresh directory and verify its contents. Preview and then apply an update to a managed Codex installation if the plan is correct.

```bash
sha256sum -c SHA256SUMS
unzip adaptive-lytekit-2.0.0-m6.2.zip -d lytekit-m6.2
cd lytekit-m6.2/adaptive-lytekit-2.0.0-m6.2
sha256sum -c SHA256SUMS
python3 -B tools/install_lytekit.py update codex
python3 -B tools/install_lytekit.py update codex --apply
python3 -B tools/install_lytekit.py status codex
```

See the [installation guide](install.md) for managed updates, existing unmanaged installs and standalone uploads. Use the standalone ZIPs for manual installation.
