# Adaptive Lytekit

**A lightweight toolkit for working with AI coding agents.**

Choose the right model, plan the work, verify the result and pick up where you left off — without adding unnecessary process.

Designed for Codex CLI, Claude Code and Google Antigravity CLI. No server or paid API required by Lytekit itself.

[Download prerelease](https://github.com/arielyte/adaptive-lytekit/releases) · [Install guide](docs/install.md) · [Examples](docs/demos.md) · [Evidence](docs/evidence.md)

## When to use it

A **Control Room** is simply a planning conversation. Use the skills that help with open decisions. The coding agent can work from the resulting prompt alone.

| Situation | What to do |
| --- | --- |
| Routine work | Ask your coding agent directly to fix the CSS overflow and check the affected view. |
| Substantial planning | Choose settings, ownership, verification and limits with relevant skills. Send one self-contained prompt to the coding client. |
| Consequential work or cross-provider recovery | Request the specific capability you need, such as the Execution Controller for rollback checks or a validated private handoff. |

```mermaid
flowchart LR
    T[Task] -->|Routine| C[Coding agent]
    T -->|Open decisions| P[Planning conversation]
    P -->|One focused prompt| C
    C --> V[Checks and evidence]
```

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

Download and extract the [portable bundle](https://github.com/arielyte/adaptive-lytekit/releases). From its top-level directory, on POSIX with Python 3.10+:

```bash
python3 -B tools/install_lytekit.py install codex
python3 -B tools/install_lytekit.py install codex --apply
python3 -B tools/install_lytekit.py status codex
```

The first command previews changes; the second applies them after review. Existing unmanaged installations are not overwritten.

For Claude Code, Antigravity, manual ChatGPT uploads, updates and recovery, see the [installation guide](docs/install.md). Restart or reload your client and confirm the installed version.

### Explicit invocation and discovery

For planning in Codex, request only the skill you need.

```text
$adaptive-execution-controller
Plan verification and stop conditions for a crash-recovery repair.
Keep my current client and settings. Give me a single implementation prompt.
```

The coding agent can then work from a prompt like this.

```text
Repair duplicate CSV imports after restart in importer.py. Preserve order,
legitimate duplicates and CLI behavior. Use one agent in normal mode.
Reproduce an interrupted import with disposable data. Verify restart,
completed-job retry and uninterrupted import against the same expected rows.
Keep existing tests intact. Stop on missing access or scope changes.
Report changed paths, results and unknowns. Do not publish or deploy.
```

Other clients use their own activation controls. See [client instructions](docs/install.md#quick-start) and [tested compatibility](docs/evidence.md#client-compatibility).

## Evidence and limits

M7 tied on protected correctness. In M7B-R both workflows recovered all five scored facts, and ordinary Codex used 53.6% fewer total tokens and finished 30.1% faster. Each comparison covered one task. The effects of M6.1 native-first recovery and M6.2 selective activation on agent performance remain unmeasured.

The deterministic demos exercise local utilities and fixtures. Record validation checks structure and required provenance. Verify reported results independently against the actual source and output. The portable bundle and checkout supply `tools/records.py`. Standalone skill uploads omit it.

[Engineering workflows](docs/workflows.md) · [Runnable demos](docs/demos.md) · [Full evidence and limits](docs/evidence.md) · [Testing history](TESTING.md) · [Release notes](docs/release-2.0.0-m6.2.md)

[MIT License](LICENSE) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)
