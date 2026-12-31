# Adaptive Lytekit 2.0.0-m6

**Proposed GitHub prerelease · `v2.0.0-m6`**

Adaptive Lytekit is three optional skills that help coding agents scope substantial work, verify it and resume from a private checkpoint. This milestone adds a shorter landing page, reproducible demos, an evaluation summary and contribution guidance. The three skill policies have the same behavior as M5.

## Download and verify

The release bundle contains three standalone skills, individual upload ZIPs, the portable installer, the record validator, and the quick start in `docs/install.md`. Use a new extraction directory. Verify the published asset hashes from the asset directory, then verify the extracted package files.

```bash
sha256sum -c SHA256SUMS
unzip adaptive-lytekit-2.0.0-m6.zip -d lytekit-m6
cd lytekit-m6/adaptive-lytekit-2.0.0-m6
sha256sum -c SHA256SUMS
python3 -B tools/inspect_install.py
```

The source checkout also contains the demo fixtures and full evaluation history. M5 verified native Codex discovery in an isolated home. A previous trial verified Codex-to-Antigravity continuation from supplied files. Packaged activation and ChatGPT upload remain unverified, and Claude Code live testing remains deferred. The evaluations establish task-specific outcomes with mixed efficiency results. General productivity and subscription savings remain unmeasured.

Licensing terms require an owner decision before public adoption. This candidate has no declared license.
