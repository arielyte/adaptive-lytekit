# Adaptive Lytekit 2.0.0-m5

This candidate adds a local installer, a shared quick start and complete standalone exports. The three existing skill names, activation policies and root router layout are unchanged. Installation previews are read-only. Applying changes manages only pristine copies previously installed by the utility. Existing links and manual copies remain supported through the legacy inspector and manual updates.

- Use `install`, `status`, `update` and `uninstall` for local managed copies. Recovery and rollback use backups outside discovery.
- Install any one of the three independently with `--skill NAME`. Export complete directories or individual ZIPs with `export`. Keep the manifest, `skills/` and `tools/` together when using the portable installer distribution.
- See the [M5 quick start](install.md) for client paths, activation, updates and recovery. See `TESTING.md` in the source checkout for detailed evidence and prior evaluations.

## Validation and limits

All 45 deterministic tests passed, including 12 new installer lifecycle tests. All three standalone packages and their ZIP contents matched the manifest. Codex CLI 0.180.0 listed the three managed installations using its local skills API in an isolated home with no network or model turn. Slash or prompt invocation, Claude Code and Antigravity native discovery of M5, and ChatGPT uploads remain unverified. Claude Code live testing is deferred due to unavailable account access.

The unfavorable M2D result and the single-task M2E and M3B results remain in the source validation history. M5 establishes local distribution behavior. Engineering performance and subscription savings remain unmeasured for M5.

## M4 adoption observation

One project added a repeatable smoke test for startup, authentication, persistence and recovery of its compiled application against disposable data. An independent local run passed 25 checks in about 20 seconds after the implementation run timed out. Live cloud database and deployment behavior were outside that check. Complete agent usage was unavailable. One adoption task does not justify a change to the engineering policies. Private handoffs, logs and task records stay outside this distribution.
