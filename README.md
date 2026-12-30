# Adaptive Lytekit 2.0 · Milestone 3

Adaptive Lytekit helps a coding agent choose a method, continue interrupted work and show which requirements it verified. It runs as three independent [Agent Skills](https://agentskills.io/specification) for Codex CLI, Claude Code and Google Antigravity CLI (`agy`). The original skill names and root router layout still work. The optional local tools and evaluation use Python 3 standard library only. No server or database setup is needed.

**Try it locally.** From this checkout run `python3 -B -m unittest discover -s tests -v`. A disposable CSV importer crashes after writing a row. A second process reads its checkpoint, tests a repaired copy and verifies the actual stored rows. The tests also check that a faulty repair which discards valid duplicate values fails. See [how to reproduce the experiment](TESTING.md#adaptive-lytekit-20--milestone-1).

| Skill | Question it answers |
| --- | --- |
| [Adaptive Agent Orchestrator](skills/adaptive-agent-orchestrator/SKILL.md) | Who owns the change, which debugging method fits and who protects the acceptance checks? |
| [Adaptive Execution Controller](skills/adaptive-execution-controller/SKILL.md) | How far should the agent go, what evidence counts and what does a fresh session need? |
| [Adaptive Model Router](SKILL.md) | Which available client, model, effort and speed suit the work, considering comparable past outcomes? |

## From Control Room to CLI

A Control Room prepares a substantial handoff for an external coding CLI. Ordinary chat and direct ChatGPT Work stay outside all three policies, including implementation, file edits, GitHub operations and asset uploads. You control Work's model and execution. In a coding CLI, explicitly request the skills you want.

```mermaid
flowchart TD
    A{"What did the user request?"} -->|Chat or direct Work| B["Stay outside the toolkit"]
    A -->|Mechanical operation| C["Give the command and check"]
    A -->|Substantial handoff or explicit CLI use| D["Agree on outcome and acceptance checks"]
    D --> E["Orchestrator selects owner and method"]
    E --> F["Controller defines checks, mode and stops"]
    F --> G["Router checks access, relevant experience and model fit"]
    G --> H["Reconcile once if access or limits change the plan"]
    H --> I["One handoff with prompt and verification"]
    I --> J["Parent checks evidence against the tested revision"]
    J -->|Interrupted| K["Private checkpoint for the next session"]
    J -->|Verified| L["Report results and preserve useful lessons"]
```

In a coding CLI, reuse the approved plan, configuration and checks. Read the task restrictions before discovery and skip Git on exports. Reopen decisions only when material constraints change. Skip missing skills, share context and check availability once. Name a client to keep the work there, or leave it open to compare all three. You choose settings and start the work. A handoff includes the primary configuration, any justified workers, one prompt, acceptance checks, stop rules and approval boundaries.

### Lytekit Progress View

For substantial Control Room handoffs and explicitly activated CLI work, the primary agent shares one short workflow. The orchestrator contributes ownership and strategy, the controller tracks stages and verification, and the router supplies the selected configuration. Planning-only handoffs label all stages as planned.

Use an existing plan display or structured Markdown in graphical ChatGPT or Codex Desktop when supported. Use plain text for Codex CLI, Claude Code and Antigravity CLI or as a fallback. If intermediate messages are unavailable, give a plan where possible and summarize actual results at the end.

Skip the workflow for trivial or deterministic work. Honor quiet requests and use the host's existing progress display when it already covers the work. Keep updates to meaningful transitions, findings, blockers and verified results. Claim completion only with evidence. This convention uses ordinary messages and requires no extra calls, polling or rendering.

### From a failure to a verified repair

1. For an uncertain or recurring regression, the orchestrator may open the [repair playbook](skills/adaptive-agent-orchestrator/references/repair.md). Reproduce the problem through the normal entry point. Use one available debugging method and the project's own tools. Keep the grader independent of implementation edits. For routine work, skip the playbook.
2. Match verification to risk. Use the nearest meaningful check for a clear small change, focused and affected regression checks for behavior changes, and a protected acceptance matrix with environment-specific evidence for consequential work. For consequential claims, demonstrate that the check rejects the original failure or a deliberately faulty copy for the right reason. A build, a browser check and a human decision answer different questions. The [evidence guide](skills/adaptive-execution-controller/references/evidence.md) covers all eight levels.
3. For unfinished work that needs another session, save a private [task record](skills/adaptive-execution-controller/references/task.json) outside Git. Capture decisions, failed probes, changed paths, checks, blockers and the next action. Keep durable rules in the project's instructions. On resume, verify those instructions and the current snapshot, including uncommitted changes. Rerun affected checks after edits. A native session resume can supplement the record.
4. When prior experience could change a decision, use [selective recall](references/experience.md). Filter by task category, read the closest recent match and verify that tools, versions and constraints still apply. Capture successes, failures and measured effort with the [experience example](references/recovery-example.json). Use null for unknown metrics. Review a hypothesis with a comparison before proposing a versioned policy change.

For completed work, report results and limits directly, even if independent grading is pending. Separate observations from source findings and hypotheses. If a command was denied, attribute any later confirmation to the check that actually ran.

Keep real records and trial logs private. Exclude transcripts, credentials, account details and personal paths. Share only with explicit approval. Skip record keeping for trivial work. The [LyteBot weekly brief and report template](docs/lytebot-weekly.md) can review approved evidence and changes since the last review. It permits one proposed experiment or no change. It is a standalone document with no schedule or connection.

### Context and tool selection

For routine work, use native navigation. For uncertain work, start with the current instructions, affected entry point and closest check. Follow a caller or dependency when it can answer an open question. Prefer scoped search and bounded output. Use the tool that can verify the claim and keep any fallback within the original scope. Carry concise source references and verified findings into an unfinished handoff. See the [M3A evaluation](evaluation/milestone-3a.md).

### Full-stack changes

Start with the affected user journey and trace only the contracts that can change its outcome. Open the [full-stack guide](skills/adaptive-agent-orchestrator/references/full-stack.md) when an affected boundary needs more detail. Pick checks for the actual risk, such as a real API round trip, browser interaction, reload or denied write. Report what the check exercised and which browser, service or deployment checks remain open.

### Frontend and visual changes

Keep routine fixes local. When layout, interaction or accessibility needs more guidance, use the [visual engineering guide](skills/adaptive-agent-orchestrator/references/visual-engineering.md) for the affected screen and states. Reuse the design system and an existing browser or design method. Report the render or interaction actually inspected and leave subjective approval and unavailable checks open.

### Infrastructure and security changes

Use the project runbook and read the [infrastructure and security guide](skills/adaptive-agent-orchestrator/references/infrastructure-security.md) only for unresolved consequential work. Keep static checks and simulated effects separate from live observations. Track authorized permissions, secret handling, recovery and causal repair evidence for the affected artifact.

### Optional local checks

Standalone skill exports omit `tools/records.py`. Only a producer handing off a portable checkpoint needs the task validator. Check the specified location once. If absent, report the limitation and keep the draft private and unvalidated. Otherwise validate before transfer and revalidate after each of at most two evidence-backed corrections.

Run from the repository root. The first two commands validate synthetic examples. In the remaining examples replace uppercase placeholders with private files and independently observed values.

```bash
python3 tools/records.py task skills/adaptive-execution-controller/references/task.json
python3 tools/records.py experience references/recovery-example.json
python3 tools/records.py verify RESULT.json --plan ORIGINAL.json --revision REVISION --snapshot SNAPSHOT
python3 tools/records.py recall PRIVATE_DIRECTORY recovery
```

A valid checkpoint can include failures. Verification requires all planned evidence to be present, executed, successful and current. Supply the original plan to detect changes to the approved matrix. The helper checks structure, counts, signals and provenance. Review the raw evidence separately. The helper cannot tell whether an agent invented output or selected a weak check. Recall reads up to three recent matching records named `category-YYYYMMDD-short-id.json`.

### Choose the mode

Use normal execution for a direct fix. Plan interactively if the outcome needs judgment. A goal helps when an agent must investigate, test and correct a clear, measurable result over several turns and the autonomy is worth the usage. Split at real decisions or verification gates. Monitoring is for repeated checks over time.

Only claim completion with evidence for every required check. Preserve failing tests and report unverified work. If access, progress, scope or budget runs out, return a checkpoint with paths, results, failed attempts and the next safe action. On cancellation stop work. Reassess a changed objective before continuing. A goal grants no extra permissions.

| CLI | Goal and stop controls | Limits to check before starting |
| --- | --- | --- |
| [Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) | Start with `/goal <objective>`. Inspect with `/goal`. Use `/goal pause`, `/goal edit`, `/goal resume` or `/goal clear` in the thread. Clearing leaves edits intact. | 4,000 characters. Link a longer acceptance matrix in the checkout. The [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference) defines `goals.max_goal_token_budget` as the default and maximum budget a goal can request. Omission leaves it unset. [Desktop Persistent mode](https://learn.chatgpt.com/docs/long-running-work) can fix effort and use different controls. |
| [Claude Code](https://code.claude.com/docs/en/goal) | `/goal <condition>` starts or replaces one session goal. `/goal` shows status and `/goal clear` removes it. An active goal can return on session resume with counters reset. | 4,000 characters. A model evaluates the transcript, including any time or turn clause. Show test results. Check workspace trust and [hook rules](https://code.claude.com/docs/en/hooks). Errors may clear, pause or retry. The documented [`--max-turns`](https://code.claude.com/docs/en/cli-reference) applies only in print mode. Verify installed support. |
| [Antigravity](https://antigravity.google/docs/commands/goal/) | `/goal <objective>` prompts the agent to keep checking until it verifies completion. Tell it “Stop the current goal” to cancel. A new goal cancels the previous one. | No documented iteration cap, character limit or dedicated pause/resume pair. Avoid unattended use when intervention might be needed to stop. |

For example, where supported, `codex -c goals.max_goal_token_budget=40000` starts a session with an illustrative token budget for new goals. Use an approved amount and check support first. The [Codex CLI 0.180.0 trial](evaluation/milestone-2b.md) exceeded its configured token budget. Use supervised goals only when overruns are acceptable. This setting does not specify elapsed time, turns or subscription spend. Interrupting a turn can leave the goal active. To cancel, interrupt active work, clear the goal and verify both an empty goal and an idle thread. Instructions to stop after two attempts are advisory. For strict limits, use bounded normal execution only when the required limit can be enforced. Check that a stopped goal or job is actually inactive.

### Examples

| Request | Suggested response |
| --- | --- |
| Show the branch | Run `git branch --show-current`. No model comparison. |
| Fix mobile overflow | Use one normal prompt. “Fix the CSS rule, check 375 px and desktop widths, and report the diff and results.” |
| Repair duplicate imports across crash points | Use the example goal below if the session supports its controls. |
| Migrate storage and consumers | First verify dual reads and rollback on fixtures. Then migrate consumers and run contract tests. Require a cutover decision before removing the old format. Give each ready milestone a separate budget. |
| Monitor one CI run | With approval, check run 42 read-only every 10 minutes until it ends or 16:00 UTC today, whichever comes first. Report once here, cancel and verify removal. No rerun or deployment. |
| Review a consequential change across providers | Have the user carry an approved, sanitized diff and base revision from Codex to Claude Code for read-only review. The Codex owner resolves findings and reruns integration tests. |
| Staging credentials are missing | Pause or cancel using the client's controls. Report the blocked staging check, local results and required access. Resume only after authorized provisioning. |
| “Make checkout feel premium” | Agree on mockups and obtain human visual review. Keep this interactive until there are measurable criteria. |

**Example handoff.** Suppose the Codex picker confirms a suitable current model and effort, standard speed and the approved 40,000-token setting above. Keep those settings and one owner. Inspect `/goal` before starting. Pause with `/goal pause` if intervention is needed.

```text
/goal Fix duplicate imports after restart in src/import only. Preserve the v1 API and data format. Require zero duplicates at all 40 crash points in the frozen replay suite and a passing regression suite. Do not weaken checks. Reproduce, correct and retest within the configured budget, reserving room for verification. Stop incomplete on missing access, dependency, design decision, scope change, budget exhaustion or two unproductive attempts. Do not repeat an unchanged failure. No workers, publishing or deployment. Report revision, paths and commands with results per criterion. If blocked, include attempts, remaining checks and next safe action.
```

For authorized monitoring, Claude Code supports [`/loop 10m <check>`](https://code.claude.com/docs/en/scheduled-tasks). Ask Claude to cancel a fixed loop and list remaining tasks. Escape alone will not cancel it. Antigravity supports [`/schedule <when> <check>`](https://antigravity.google/docs/commands/schedule/) in the conversation. Select the job in `/tasks` and press `k` to cancel. Verify scheduler support separately elsewhere. A deadline written in a prompt requires follow-up if the scheduler cannot enforce it. Never assume permission to start a timer, hook or background job.

### Models and workers

Check the actual account and session. ChatGPT Pro, Claude Pro and Google AI Pro have separate allowances. No plan guarantees a particular model, remaining quota or lower total usage. Compare repeated reasoning, context growth, evaluators, workers, integration and rework. A stronger debugger may need fewer attempts. Keep an efficient setup when it meets the same checks. Avoid switches with little work left. Never enable paid overage automatically.

- [Codex](https://learn.chatgpt.com/docs/models) offers `/model` for available models and effort. Check [worker overrides and inherited settings](https://learn.chatgpt.com/docs/agent-configuration/subagents).
- [Claude Code](https://code.claude.com/docs/en/model-config) offers `/model` and `/effort`. Verify backend, Fast mode cost and [subagent settings](https://code.claude.com/docs/en/sub-agents) separately.
- [Antigravity](https://antigravity.google/docs/models/) lists IDs with `agy models`. Check quota groups and reset windows with [`agy usage`](https://antigravity.google/docs/cli/commands/usage/). A listed ID may have no allowance left. For a standalone model use `/model` or `agy --model <listed-id>` and only its supported effort. Native **Orchestrator** pairs a planner and executor in one conversation. Use Tab in `/model` to inspect both roles and efforts. Standalone effort flags do not configure this pair. Confirming a selection can persist it.

The parent owns continuation and final verification. Give authorized workers a base revision, dependencies, paths, finite deliverable and checks. Use separate writers or isolated worktrees and reconcile changes. Avoid stacking goals, native Orchestrator and [independent agents](https://antigravity.google/docs/subagents/?tab=cli) without a reason for each. Review at consequential boundaries. You launch external clients and transfer only approved context unless you authorize a supported alternative. Never transfer credentials.

## Install or update

This checkout identifies the local **2.0.0-m3** candidate. See the [M3 release notes](docs/release-2.0.0-m3.md) for evidence, practical evaluations and manual updates. [lytekit.json](lytekit.json) lists each package's source directory and SHA-256 for every required file. Use a trusted checkout of the intended revision. With no arguments the inspector verifies source files against the manifest. With directories supplied it compares direct entries to the reviewed manifest without reading the source packages. For example, check the shared and Claude locations separately.

```bash
python3 tools/inspect_install.py
python3 tools/inspect_install.py "$HOME/.agents/skills"
python3 tools/inspect_install.py "$HOME/.claude/skills"
```

Exit 0 means the requested content matched, 1 flags installation findings and 2 indicates a source mismatch or invalid arguments. Pass multiple roots together only for overlapping discovery locations in one client. A missing direct entry can still be discovered through the root checkout. The inspector checks standard names and simple frontmatter aliases. It reports directory links separately from ordinary directories, which could be copies or checkouts. An intentional local customization also appears as drift. Inaccessible locations are unknown. Extra files, client precedence, recursive discovery, effective activation and remotely uploaded ChatGPT packages are outside this check.

Stage standalone copies or Control Room uploads in a new directory outside the checkout and client skill roots.

```bash
python3 tools/inspect_install.py --stage /tmp/lytekit-release
python3 tools/inspect_install.py /tmp/lytekit-release
```

Staging copies only the files listed in the manifest. Package or upload each named subdirectory separately. Keep private records outside Git and outside the manifest. Each exported skill has its own references, including synthetic examples where applicable. For standalone utilities, copy `lytekit.json` and the two Python tools while preserving the `tools/` directory. Installation inspection with a target directory and all record commands then work without the source checkout.

### Personal links on Linux

Check the client's skill list first. Omit names already discovered elsewhere. For Claude, configure manual use below before linking. Run the desired lines from the reviewed checkout in Bash with GNU `ln`. The function skips existing files, directories and symlinks, including broken links. Inspect skipped entries if they point elsewhere.

```bash
skill_source="$(pwd -P)"
link_adaptive_skills() {
  local destination="$1" name source_dir
  shift
  mkdir -p "$destination" || return 1
  for name in "$@"; do
    source_dir="$skill_source/skills/$name"
    if [[ "$name" == adaptive-model-router ]]; then
      source_dir="$skill_source"
    fi
    [[ -f "$source_dir/SKILL.md" ]] || return 1
    if [[ -e "$destination/$name" || -L "$destination/$name" ]]; then
      printf 'Already present: %s\n' "$destination/$name"
      continue
    fi
    ln -sT "$source_dir" "$destination/$name" || return 1
  done
}
skills=(adaptive-model-router adaptive-agent-orchestrator adaptive-execution-controller)
# Shared by Codex and local Antigravity
link_adaptive_skills "$HOME/.agents/skills" "${skills[@]}"
# Optional Claude Code installation, after configuring manual use below
link_adaptive_skills "$HOME/.claude/skills" "${skills[@]}"
```

**Existing Codex users may already have the controller.** In a disposable home, Codex 0.180.0 discovered both nested packages through the root checkout link alone. Adding sibling links to the same targets still produced one entry each. Check each client's list separately. [Antigravity scans one level deep](https://antigravity.google/docs/customization-discovery/), so give it direct links for missing names. To expose only the router in Codex, use a separate named folder containing every router file in the manifest instead of linking the whole checkout.

To add only the controller, replace `"${skills[@]}"` with `adaptive-execution-controller` in the desired call. Keep the checkout in place. Links follow local edits immediately. For an existing Git checkout at `~/.agents/skills/adaptive-model-router`, keep it there and link missing siblings from that checkout. After publication and review, a clean checkout with the intended upstream can update with `git pull --ff-only`. Reload the clients after updates.

For existing copies, compare all files with the intended package. For example, `diff -ru "$HOME/.claude/skills/adaptive-model-router/references" references` checks the router resources. Preserve customizations and backups outside discovery roots. After review refresh the complete package, inspect again and reload the client. Updating only `SKILL.md` leaves older copies incomplete.

### Explicit invocation and discovery

| Client | Structure | Execution | Routing |
| --- | --- | --- | --- |
| Codex CLI | `$adaptive-agent-orchestrator` | `$adaptive-execution-controller` | `$adaptive-model-router` |
| Claude Code | `/adaptive-agent-orchestrator` | `/adaptive-execution-controller` | `/adaptive-model-router` |
| Antigravity CLI | `/adaptive-agent-orchestrator` | `/adaptive-execution-controller` | `/adaptive-model-router` |

**[Codex](https://learn.chatgpt.com/docs/build-skills).** All three packages set `allow_implicit_invocation: false`. Check `/skills` or the `$` picker and restart if needed. For example, type `$adaptive-agent-orchestrator $adaptive-execution-controller $adaptive-model-router Prepare a handoff for the import repair.`

**[Claude Code](https://code.claude.com/docs/en/skills).** Merge the following entries into the existing `skillOverrides` object in `~/.claude/settings.json`. Preserve other settings. Alternatively select `user-only` in the project’s `/skills` menu. On older versions add `disable-model-invocation: true` to Claude-only copies. Keep shared files portable.

```json
{
  "skillOverrides": {
    "adaptive-model-router": "user-invocable-only",
    "adaptive-agent-orchestrator": "user-invocable-only",
    "adaptive-execution-controller": "user-invocable-only"
  }
}
```

Check `/skills` and use `/reload-skills` or restart. Supported interactive terminals can stack the three slash names at the start of one message. Print mode and SDK calls expand only the first. Submit a proposed native goal separately after review.

**[Antigravity CLI](https://antigravity.google/docs/cli/reference/).** Reuse the shared links. Check `/skills` and run `/skills reload` after changes. Invoke a skill by its slash name. Do not assume Claude-style stacking. For a combined handoff you can supply the three reviewed instructions explicitly in one request.

Antigravity can [discover skills automatically](https://antigravity.google/docs/skills/). Explicit use here is an instruction, without a documented manual-only switch. `disable-slash-command` hides manual invocation while leaving discovery active. Neither Codex nor Claude settings protect this client. To hide the entries in a workspace, merge this top-level [exclusion](https://antigravity.google/docs/customization-discovery/) into `.agents/skills.json`. Check legacy locations for overrides, reload and confirm the entries disappeared. This also hides slash commands. Supply the reviewed instructions manually when needed.

```json
{
  "exclude": ["adaptive-model-router", "adaptive-agent-orchestrator", "adaptive-execution-controller"]
}
```

## Evidence and roadmap

M3B produced two correct notice-cache repairs. The revised policy loaded fewer optional references and returned less tool output, while elapsed time increased. Historical findings, including the unfavorable M2D comparison, remain in [TESTING.md](TESTING.md).

Evaluate the new engineering guides during authorized project work with the project's own checks. Start with one user journey or operational change and record verification quality, rework and whole-task effort. See the [practical evaluation options](docs/release-2.0.0-m3.md#practical-evaluation).
