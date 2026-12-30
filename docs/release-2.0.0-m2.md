# Adaptive Lytekit 2.0.0-m2

## Changes

- Use a validated checkpoint for unfinished work that needs another session. The producer checks the optional validator once, then validates before handoff if the helper is available. Completed tasks use a concise evidence report, including when independent grading remains.
- Reuse approved settings, stops and verification requirements in the implementing client. Load references for a specific need, read scope before discovery, and distinguish observed results from source findings and hypotheses.
- Use supervised Codex native goals only when overruns are acceptable. Use bounded normal execution with enforceable controls for strict resource limits.

## Evaluation evidence

| Milestone | Observed outcome |
| --- | --- |
| M2A and M2A.1 | Both original Codex successors passed 7/7 after parent normalization. A later investigator produced a valid first draft independently. Its immediate successor check was deterministic. |
| M2B | A fresh native Codex goal consumed the untouched draft and passed 7/7. The trials exercised completion, pause, resume and interrupt followed by clear. A 1,000-token setting recorded 19,690 goal tokens on CLI 0.180.0 with GPT-6.2 Sol at medium effort. The blocker trial remains pending. |
| M2C | One Antigravity successor consumed the original checkpoint and passed 7/7. Claude Code continuation remains deferred for unavailable subscription access. |
| M2D | Both repairs passed 12/12. The Lytekit arm took 49.0% longer and used 125.6% more uncached input. Both missed the same no-Git restriction without observed repository impact. |
| M2E | Both policy revisions passed 20/20 on the held-out preview task and detected the same two injected faults. The selective arm took 67.155 s versus 92.464 s and reported 10,217 uncached input tokens versus 13,710, reductions of 27.4% and 25.5%. It opened zero optional references versus three. |

M2E is one A-first comparison of the pre-release policy revisions. Cache effects and unverified backend settings limit attribution. General productivity gains and subscription savings remain unestablished. See [TESTING.md](../TESTING.md) and the [held-out comparison](../evaluation/milestone-2e.md#completed-pair--arm-b-and-comparison).

## Manual update

Use a reviewed M2 checkout or a complete staged export. The existing skill identifiers and locations still apply. Run these checks from the reviewed checkout.

```bash
python3 -B tools/inspect_install.py
python3 -B tools/inspect_install.py "$HOME/.agents/skills"
python3 -B tools/inspect_install.py "$HOME/.claude/skills"
```

- **Linked installs.** Existing links into the reviewed checkout already see the new bytes. Keep the links and reload the client. If they target another checkout, update that checkout to the reviewed source after approval, then inspect the links again.
- **Copied installs.** Stage fresh packages as shown below. Back up the old package outside skill discovery roots and update the entire named directory after review. Preserve any intentional local customizations. Inspect and reload the client afterward.
- **Uploaded skills.** Update each package with its full named directory. Verify the uploaded version in the client. The local inspector only checks local files.
- **Invocation.** Continue using the existing skill names and manual activation settings. See the [client-specific instructions](../README.md#explicit-invocation-and-discovery).

```bash
release_dir=$(mktemp -d)
python3 -B tools/inspect_install.py --stage "$release_dir/skills"
python3 -B tools/inspect_install.py "$release_dir/skills"
```

Archive manifests under evaluation describe the original benchmark inputs. For digest checks after the version bump, use the archived manifest in place of the root manifest entry in each historical freeze list. The stage command uses the live root manifest.
