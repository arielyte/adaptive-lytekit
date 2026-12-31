# Adaptive Lytekit 2.0.0-m6.1

**Local prerelease candidate · proposed tag `v2.0.0-m6.1`**

Lytekit now prefers the coding client's native resume when the original history, workspace and necessary context remain available. Interrupted work alone calls for no portable record or validator. Add a short note when it supplies information the resumed session would otherwise lack.

Use a private, producer-validated checkpoint for cross-provider transfers, unavailable history, explicit portability and other material recovery gaps. Source fingerprints, evidence checks and successor verification remain part of that path. The three skill names, explicit activation, Progress View and package layout carry forward from M6.

## Evidence

M7 tied on correctness and verification. Neither workflow met its predefined efficiency threshold. In M7B-R, ordinary Codex and M6 both recovered all five scored facts and passed 14/14 protected checks. Ordinary Codex used 53.6% fewer total tokens and finished 30.1% faster. M6 produced and consumed a valid checkpoint, with no observed recovery gain in that same-thread pair. The comparison used one B-first pair and included the whole Lytekit workflow. The correction has deterministic validation only. Its effect on agent behavior, time and token use remains unmeasured. See the source repository’s evaluation summary.

## License

The portable bundle and all three standalone skill packages include the [MIT License](../LICENSE).

## Local update

Extract the portable archive to a fresh directory and verify its contents. Preview and then apply an update to a managed Codex installation if the plan is correct.

```bash
sha256sum -c SHA256SUMS
unzip adaptive-lytekit-2.0.0-m6.1.zip -d lytekit-m6.1
cd lytekit-m6.1/adaptive-lytekit-2.0.0-m6.1
sha256sum -c SHA256SUMS
python3 -B tools/install_lytekit.py update codex
python3 -B tools/install_lytekit.py update codex --apply
python3 -B tools/install_lytekit.py status codex
```

See the [installation guide](install.md) for managed updates, existing unmanaged installs and standalone uploads. Use the standalone ZIPs for manual installation.
