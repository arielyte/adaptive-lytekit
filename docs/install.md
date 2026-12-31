# Install Adaptive Lytekit

Use a reviewed checkout or an extracted release bundle. Run the commands from its top-level directory. The optional installer uses Python 3.10 or later and changes files only on POSIX systems. You can also copy the three standalone skill folders manually. Each folder works on its own and includes the MIT License.

## Quick start

### Codex CLI

Preview, apply, then inspect the default personal installation.

```bash
python3 -B tools/install_lytekit.py install codex
python3 -B tools/install_lytekit.py install codex --apply
python3 -B tools/install_lytekit.py status codex
```

Start a fresh session after installation or update. Confirm the skills appear in the `$` picker, then invoke one by name, for example `$adaptive-execution-controller`. All three packages ship with `allow_implicit_invocation: false` in their Codex metadata. Check for copies in your project and other discovery roots before installing. [Codex skill locations and activation](https://learn.chatgpt.com/docs/build-skills).

### Claude Code

Before installing, configure user-only activation by merging these entries into your existing `skillOverrides` settings. The installer leaves settings untouched.

```json
{
  "skillOverrides": {
    "adaptive-agent-orchestrator": "user-invocable-only",
    "adaptive-execution-controller": "user-invocable-only",
    "adaptive-model-router": "user-invocable-only"
  }
}
```

Use the Codex commands with `claude` in place of `codex`. The default is `~/.claude/skills`. Older clients that lack overrides can use `disable-model-invocation: true` in manually maintained Claude-only copies, if their release supports it. For managed copies, keep the package bytes intact and use the settings override with a supporting client. Use `/reload-skills` or restart, check `/skills`, then invoke `/adaptive-execution-controller` or another skill by its slash name. Live testing is deferred due to unavailable account access. [Claude Code skills and overrides](https://code.claude.com/docs/en/skills).

### Antigravity CLI

Use the same commands with `antigravity` in place of `codex`. Its default here is the same `~/.agents/skills` directory that Codex uses. If the skills are already there, begin with `status antigravity`. Check `/skills` and use `/skills reload` after changes, then invoke a skill by its slash name. For a combined handoff, explicitly request the other skills by name in the same task and confirm they are available.

The CLI can discover skills automatically. Lytekit's explicit-use boundary is an instruction in this client. `disable-slash-command` disables manual slash access. To hide the skills completely in a workspace, use the supported `.agents/skills.json` exclusions and verify that legacy locations do not override them. Then provide the reviewed instructions manually when needed. Native Antigravity discovery and invocation of this candidate remain unverified. [Antigravity skills](https://antigravity.google/docs/skills/), [discovery and precedence](https://antigravity.google/docs/customization-discovery/), [slash commands](https://antigravity.google/docs/slash-commands/).

### Manual ChatGPT uploads

```bash
python3 -B tools/install_lytekit.py export /tmp/lytekit-uploads --zip
python3 -B tools/install_lytekit.py export /tmp/lytekit-uploads --zip --apply
```

Choose a new directory. The export produces one archive per skill, each with its named directory and all listed resources. Omit `--zip` for the unpacked directories. Where your ChatGPT workspace offers skill uploads, use **Plugins → Skills → Add → Upload from your computer** and submit one complete skill at a time. Use the available upload format and confirm the saved skill in that workspace. ChatGPT can automatically select installed skills. The Codex setting applies to Codex. Lytekit's ordinary chat and direct Work exclusions remain instructions. This utility checks local files, and actual ChatGPT upload and activation remain unverified. [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

For an existing ChatGPT upload, back up any customizations privately. Use the workspace’s edit or replacement controls for the same skill name and supply the complete new ZIP from `uploads/`. If replacement is unavailable, keep a recoverable copy before removing the old upload. Check for duplicates and verify the version and needed references in a fresh conversation. Local updates cannot refresh an uploaded copy.

## Update, uninstall or recover

Run the current tool from the release you intend to install. These examples use the Codex root. Use the same client and any custom roots on preview, apply and recovery.

```bash
python3 -B tools/install_lytekit.py update codex
python3 -B tools/install_lytekit.py update codex --apply
python3 -B tools/install_lytekit.py status codex
python3 -B tools/install_lytekit.py uninstall codex --skill adaptive-model-router
```

- Add `--apply` only after reviewing the action. For an update or uninstall of one skill, add its canonical name with `--skill`. Omitting that flag selects all three. Repeating a current install makes no changes.
- Use `--root /path/to/skills` to select a dedicated directory and `--also-root /path/to/other/skills` to check additional direct discovery roots in the same client. With an explicit root, list any other roots you want checked. Default shared installations check known alternate personal roots. Use the client's own list for project, plugin and recursively discovered skills. The installer checks direct entries and simple frontmatter aliases. It treats inaccessible roots as unknown. Status exits 1 when it finds issues such as missing, stale, linked, unmanaged or duplicate entries.
- For symlinks, inspect the targets and back up edits outside discovery. Update the linked checkout to the reviewed revision manually or repoint the links to the new extracted skill folders. In a source checkout the controller and orchestrator live under `skills/`. The root router link still targets the checkout itself. Keep all manifest resources together when manually replacing an older copy. Back up customizations outside discovery first, then inspect and reload. You can use `python3 -B tools/inspect_install.py /path/to/skills` to compare both linked and copied installations to the reviewed manifest. A match means the listed files match. To switch an older manual install to managed copies, move the full original package out of discovery after review, then preview and apply a clean install.
- Managed changes keep a private sibling directory, for example `~/.agents/.lytekit-skills`. Keep it outside all discovery roots and on the same filesystem. Pause concurrent manual edits and use a trusted local filesystem. Preview recovery with `python3 -B tools/install_lytekit.py recover codex`, then repeat with `--apply` to restore the pre-operation state. For a completed operation, use `rollback codex saved-TRANSACTION_ID` with the ID printed at apply, first as a preview and then with `--apply`. Rollback verifies that the current files still match the transaction. It retains both revisions and can reverse a clean uninstall as well as an upgrade.
- If recovery stops on a conflict, keep the backup and journal intact. Back up the conflicting live content separately and compare it with the transaction's `before` and `after` directories before attempting recovery again. An interruption during staging can leave `prepare-*` in backup state with no `pending` journal. Staging finishes before any live package moves. Keep those scratch files until you confirm the installed state. Backups may remain after uninstall. Recovery covers interrupted local operations, with power-loss durability and externally concurrent changes outside its guarantees.

## Three ways to use it

1. **Routine work.** Ask the coding client to correct one CSS overflow rule and check the affected view. Use its normal navigation and tests.
2. **Substantial planning.** In a planning conversation, request only the skills needed to prepare one import-recovery prompt. Send the prompt directly to the agent. Use the project's own recovery test, compatibility checks and approval rules. Keep one owner unless there is a concrete role for a worker.
3. **Interrupted continuation.** Resume the original session if its history, workspace and necessary context are available. Add a short note only for useful missing information. For a transfer or recovery gap, ask the producer for a private task record with verified facts, failed probes and the next action. The producer validates it with `python3 -B tools/records.py task PATH_TO_PRIVATE_RECORD` before handoff. In the authorized successor session, explicitly invoke the Execution Controller and give it the approved record and workspace. Keep records and logs outside skill folders and uploads.

The checkout and portable bundle include `tools/records.py`. Standalone ZIPs omit it. If unavailable, report the missing validator and keep the draft private and unvalidated. A successful validation checks format and required provenance, leaving the actual claims for independent verification.
