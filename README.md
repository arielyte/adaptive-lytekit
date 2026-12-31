# Adaptive Lytekit

**A lightweight toolkit for working with AI coding agents.**

Choose the right model, plan the work, verify the result and pick up where you left off — without adding unnecessary process.

Designed for Codex CLI, Claude Code and Google Antigravity CLI. No server or paid API required by Lytekit itself.

[Download prerelease](https://github.com/arielyte/adaptive-model-router/releases/tag/v2.0.0-m6.1) · [Install guide](docs/install.md) · [Examples](docs/demos.md) · [Evidence](docs/evidence.md)

## How it works

```mermaid
flowchart LR
    A[Your task] --> B[Lytekit]
    B --> C[Coding agent]
    C --> D[Verified result]
```

Lytekit is three optional skills, not a new AI model.

| Skill | What it helps decide |
| --- | --- |
| [Orchestrator](skills/adaptive-agent-orchestrator/SKILL.md) | How to approach the task, which tools to use and whether more than one agent is needed. |
| [Execution Controller](skills/adaptive-execution-controller/SKILL.md) | How to run the work, what to test and when to stop or resume. |
| [Model Router](SKILL.md) | Which client, model, thinking level and speed fit the task. |

Use the skills individually or together. You choose the configuration and start the agent.

## What using it looks like

For a difficult bug, Lytekit helps the agent make a focused plan and report meaningful progress:

```text
[✓] Investigate → [>] Repair → [ ] Verify
Now: Fixing the cause of duplicate records.
```

Progress View uses the client's existing plan display or short text updates. This is an example, not a live dashboard.

If work is interrupted, resume the original session when possible. A validated private checkpoint is useful when moving to another provider or when session history is missing.

**Use Lytekit for substantial work.** For a small edit or a known terminal command, use the agent's normal workflow. Ordinary chat and direct ChatGPT Work are outside its activation scope.

## Install or update

Download and extract the [portable bundle](https://github.com/arielyte/adaptive-model-router/releases/tag/v2.0.0-m6.1). From its top-level directory, on POSIX with Python 3.10+:

```bash
python3 -B tools/install_lytekit.py install codex
python3 -B tools/install_lytekit.py install codex --apply
python3 -B tools/install_lytekit.py status codex
```

The first command previews changes; the second applies them after review. Existing unmanaged installations are not overwritten.

For Claude Code, Antigravity, manual ChatGPT uploads, updates and recovery, see the [installation guide](docs/install.md). Restart or reload your client and confirm the installed version.

### Explicit invocation and discovery

In a fresh Codex session, try:

```text
$adaptive-agent-orchestrator $adaptive-execution-controller $adaptive-model-router
Investigate this regression and verify a focused repair.
```

Other clients use their own activation controls. See [client instructions](docs/install.md#quick-start) and [tested compatibility](docs/evidence.md#client-compatibility).

## What is proven?

The M6.1 release reports 49 passing deterministic tests. Cross-provider recovery has succeeded on a controlled task, but comparisons with ordinary Codex have shown mixed efficiency. Native resume outperformed checkpoint-assisted recovery with intact history; M6.1 now prefers native resume. The correction has not yet been measured in an inference run.

Lytekit is an experimental prerelease, not a guarantee of faster coding or lower subscription usage.

[Engineering workflows](docs/workflows.md) · [Runnable demos](docs/demos.md) · [Full evidence and limits](docs/evidence.md) · [Testing history](TESTING.md) · [Release notes](docs/release-2.0.0-m6.1.md)

[MIT License](LICENSE) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)
