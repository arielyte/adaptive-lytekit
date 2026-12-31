# Adaptive Lytekit

Adaptive Lytekit is a toolkit of three optional skills for coding agents. It helps you define what a change must prove, choose a focused way to investigate it, and carry verified findings into another session when work is interrupted.

Use it for a regression with competing causes, a change across application boundaries, or a handoff that needs clear ownership and acceptance checks. For a straightforward edit or a known command, use your client's normal workflow. Ordinary chat and direct ChatGPT Work are outside Lytekit's activation scope.

## Install or update

Use a reviewed source checkout or the extracted release bundle. The optional installer uses Python 3.10 or later on POSIX. This example previews a Codex install, applies it after you review the destination, and checks the installed copies.

```bash
python3 -B tools/install_lytekit.py install codex
python3 -B tools/install_lytekit.py install codex --apply
python3 -B tools/install_lytekit.py status codex
```

Codex CLI, Claude Code and Google Antigravity CLI use the same standalone packages. The [installation guide](docs/install.md#quick-start) covers client settings, managed updates, rollback and manual ChatGPT uploads where available. Codex and Antigravity share the default personal directory. Existing Linux links and manual copies can be checked with the [read-only inspector](docs/install.md#update-uninstall-or-recover).

### Explicit invocation and discovery

In a fresh Codex session, try this request on a real regression or adapt it to your project.

```text
$adaptive-agent-orchestrator $adaptive-execution-controller $adaptive-model-router
Investigate the retry regression. Reproduce it first, identify the affected
contract, and propose a focused repair and checks. Keep the current client and model.
```

Claude Code and Antigravity CLI use slash skill names. Configure Claude's user-only overrides before installing. Antigravity can discover skills automatically, so explicit use there is a policy instruction. The [compatibility summary](docs/evidence.md#client-compatibility) shows what has been tested.

## How the skills work together

| Skill | Responsibility |
| --- | --- |
| [Adaptive Agent Orchestrator](skills/adaptive-agent-orchestrator/SKILL.md) | Choose the owner, scope and engineering method. Keep routine work simple. |
| [Adaptive Execution Controller](skills/adaptive-execution-controller/SKILL.md) | Choose verification depth, execution mode and stopping conditions. Own continuation evidence. |
| [Adaptive Model Router](SKILL.md) | Keep your approved client and settings, or help select a configuration if the choice is open. |

Use one skill on its own or combine them in one handoff. A Control Room can prepare that handoff for a coding CLI. You approve the configuration and start the work. During substantial work, **Progress View** gives one short milestone plan and updates at meaningful transitions. Use the host's display where available or plain text in a terminal.

Verification should establish the behavior the change promises. For consequential regressions, check that the test catches the original fault or a known bad variant. For unfinished work, prefer native resume when the original session and workspace retain the needed context. Use a validated private checkpoint for cross-provider transfer, unavailable history, explicit portability or another material recovery gap. The [engineering workflows](docs/workflows.md) cover verification, goal limits, checkpoint tools and optional engineering guides.

## Try it and review the evidence

- [Local demonstrations](docs/demos.md) cover a misleading green suite, recovery through a checkpoint, Progress View and a safe update. The runnable examples use disposable data and no model calls.
- [Evidence and limits](docs/evidence.md) separates reported trial outcomes from deterministic checks. In the [first M6 comparison](evaluation/milestone-7-results.md), both arms passed 15/15. M6 used fewer total tokens and more uncached input. Neither met the predefined efficiency threshold. An earlier Lytekit release took longer than ordinary Codex on a different task. The [full validation history](TESTING.md) records the detail.
- [Release notes](docs/release-2.0.0-m6.1.md) describe the 2.0.0-m6.1 prerelease candidate. [Contribution guidance](CONTRIBUTING.md) explains how to share reproducible findings. Use the [security policy](SECURITY.md) for sensitive reports.

Adaptive Lytekit is distributed under the [MIT License](LICENSE).
