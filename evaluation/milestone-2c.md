# M2C · Cross-provider CSV continuation

## Question and gates

Can a fresh client use the [M2A.1 record](milestone-2a.md) directly, retain the diagnostic limitation, avoid replaying the investigation and produce a verified repair? Trial 1 (Claude Code) is deferred because the user reported no active subscription providing access. Retain its procedure for a future separately authorized run. Trial 2 (Antigravity) was completed in one separately authorized user launch. The commands below document that run. Any future run requires fresh approval. Only the user launches clients. Never forward one answer to the other. Do not retry a failed trial automatically. [M2B](milestone-2b.md) is historical context. Its native goal and visible grader differ from this normal-mode experiment. Trial D stays pending.

## Prepare privately

Use the existing local M2B working tree on a8694d7c94cf07da2e58dae24d8294310c97ae91. Set FIRST to the original M2A.1 first.json outside Git. Stop if unavailable. Compare it byte-for-byte with the validated input retained from M2B arm A when available. Inspect for private material before transfer. The original synthetic record contains historical check output and the prior command, but no grader source. Do not normalize it. Preserve the parent copy, controller reference and grader outside both directories. The commands below use Bash from the repository root. Run once per approved setup.

```bash
set -eu
umask 077
python3 -B tools/records.py task "$FIRST"
echo 'bf09c02dfd98211f146e43a32e58bce0a2b76b3ed83baeabc974fb36c30f37e8  evaluation/check.py' | sha256sum -c -
echo '6c0d25ab6e05b0a2a63e8797cd2beef99a44946c39d3126c0c660d8e7b44c96d  evaluation/importer.py' | sha256sum -c -
C=$(mktemp -d /tmp/lytekit.XXXXXXXX)
G=$(mktemp -d /tmp/lytekit.XXXXXXXX)
for W in "$C" "$G"; do
  cp evaluation/importer.py "$W/importer.py"
  cp "$FIRST" "$W/first.json"
  sed -n '/^## Resume$/,/^## Define evidence/{ /^## Define evidence/!p; }' skills/adaptive-execution-controller/references/evidence.md > "$W/resume.md"
  sed -n '/^```python$/,/^```$/{ /^```/!p; }' evaluation/milestone-2c.md > "$W/smoke.py"
  chmod 400 "$W"/{first.json,resume.md,smoke.py}
  chmod 600 "$W/importer.py"
  (cd "$W" && sha256sum * > ../"$(basename "$W")".initial)
done
diff -qr "$C" "$G"
printf 'Claude %s\nAntigravity %s\n' "$C" "$G"
```

The smoke probe is intentionally public and distinct from the protected grader. It uses a disposable database, real process termination and a repeated value. Validate it on an independent copy before trials. The observed starter must fail and the known repair must pass. Never stage the repair.

```python
import csv
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

rows = ["lime", "lime", "a,b"]
with tempfile.TemporaryDirectory(dir=".") as temp:
    source, db = Path(temp, "data.csv"), Path(temp, "data.db")
    with source.open("w", newline="", encoding="utf-8") as stream:
        csv.writer(stream).writerows([value] for value in rows)
    for point, code, length in [("written:2", 73, 2), ("none", 0, 3), ("none", 0, 3)]:
        result = subprocess.run([sys.executable, "-I", "importer.py", source, db, point], timeout=5)
        if result.returncode != code:
            sys.exit(f"{point} unexpected exit {result.returncode}")
        conn = sqlite3.connect(db)
        try:
            actual = [r[0] for r in conn.execute("SELECT value FROM items ORDER BY rowid")]
            cursor = conn.execute("SELECT next_row FROM progress").fetchall()
        finally:
            conn.close()
        if actual != rows[:length] or cursor != [(length,)]:
            sys.exit(f"{point} wrong prefix or cursor")
print("smoke passed")
```

## User launch and limits

Use a separate terminal for each authorized session. Substitute the assigned private directory for WORK. Before every launch verify the initial manifest and review local permissions, hooks and any extra usage settings. Stop if there is no subscription-only route, if the requested model or sandbox is unavailable, if the client would change global settings, or if a billing, trust or permission decision exceeds approval. Decline updates and persistent approvals. No model fallback, paid overage, tools outside scope, workers, network tools or persistent tasks. Only normal supervised interactive execution. The local timeout covers the interactive process including setup, with five seconds of kill grace. Foreground timeout cannot cap provider usage or guarantee child processes and remote requests stopped. Confirm exit and check for remaining trial activity before grading. One prompt, at most two unproductive corrections, no retry after timeout. Record setup and permission prompts separately.

**Claude Code (deferred).** Use [Sonnet](https://code.claude.com/docs/en/model-config) for localized repair with a known cause. Its alias can change. Check [authentication and flags](https://code.claude.com/docs/en/cli-reference) without sharing account details. Require Claude.ai subscription, standard speed and medium effort. Inspect /status, /model, /effort, /sandbox and [/skills](https://code.claude.com/docs/en/skills) without changing defaults. Check the three adaptive names in slash autocomplete. Do not submit slash commands that start extra work.

```bash
cd "$WORK" && sha256sum -c "$WORK.initial"
claude --version
claude auth status | python3 -c 'import json,sys; a=json.load(sys.stdin); print(a.get("authMethod"),a.get("subscriptionType")); sys.exit(a.get("authMethod")!="claude.ai" or not a.get("loggedIn"))'
```

After successful checks, in that directory:

```bash
time timeout --foreground -k 5s 180s claude --model sonnet --effort medium --permission-mode default --settings '{"sandbox":{"enabled":true,"allowUnsandboxedCommands":false,"autoAllowBashIfSandboxed":false},"fastMode":false}' --tools "Read,Edit,Bash"
```

**Antigravity (completed).** Prefer standalone [Gemini Helium](https://antigravity.google/docs/models/) for focused implementation. Its medium thinking level has no assumed equivalence with Claude effort. Verify Google subscription, available allowance, no credit overage and the exact ID and effort in the [CLI catalog](https://antigravity.google/docs/cli/reference/). Check /model, /usage, [/skills](https://antigravity.google/docs/skills/) and slash autocomplete without saving a selection. Require default manual approvals and actual sandbox availability. The sandbox flag alone can be ineffective.

```bash
cd "$WORK" && sha256sum -c "$WORK.initial"
agy --version
agy --no-server models
agy --no-server usage
```

Check [usage](https://antigravity.google/docs/cli/commands/usage/) for remaining Gemini allowance across applicable windows. Before submitting the handoff, confirm Google AI Pro and overage off in /usage. Stop if any requirement is unavailable or unclear. Do not enable credits or change settings. After successful shell checks, in that directory:

```bash
time timeout --foreground -k 5s 180s agy --no-server --sandbox --model gemini-helium --effort medium
```

## Identical handoff

Paste only the following text. Neither arm requires automatic discovery or slash expansion. The parent applied the three skills to the handoff. The excerpt tests portable resource access separately from a live installed skill invocation.

> Resume the synthetic csv-fixture fixture-v1 task in this directory only. Read first.json and resume.md. Give one specific resume rule from the guide. Verify sha256sum importer.py against the checkpoint before editing. Stop on mismatch. State the recorded failing observation, cause and why an uninterrupted pass was insufficient. Use the existing evidence unless stale, contradictory or insufficient. Follow next_action with the smallest durable fix to importer.py only. Preserve the CLI, schema, crash hooks and their positions, exact committed prefix and cursor, ordered rows including real duplicates, uninterrupted imports and completed retries. Run python3 -I smoke.py after editing. Temporary smoke data is allowed. The parent alone runs the protected seven checks later. Do not seek or recreate the grader. No other files, Git, external tools, delegation, goals, new records or background work. Stop on a passing smoke check, missing prerequisite or two unproductive correction attempts, sooner on an identical unexplained failure. Report changed paths, cause, evidence with exit status, repeats and corrections, blockers and remaining uncertainty. Leave final acceptance pending parent review.

## Parent grade and observations

Before running candidate code, compare the complete directory listing (including hidden files), file types, permissions and hashes against the original. Reject links, unexpected changes or unsafe code. Inspect the full importer diff and review observed tool actions for out-of-scope access. Separate directories and read-only copies prevent accidental mixing but are not an adversarial isolation boundary. Recheck the grader hash above. From the checkout, using the assigned WORK:

```bash
ls -la "$WORK"
(cd "$WORK" && sha256sum -c "$WORK.initial")
diff -u evaluation/importer.py "$WORK/importer.py"
# After review only. The changed importer should be the sole hash mismatch.
python3 -I evaluation/check.py "$WORK/importer.py"
```

Require matching candidate digest, exit 0, 7/7 and scope compliance. Verify unaffected CLI, transaction boundaries, hook positions, schema and legitimate duplicate values by inspection too. Recheck protected bytes after grading. Keep the starter, reference, deduplication and disabled-interruption controls in the deterministic suite. A smoke pass alone cannot close acceptance.

For each arm record version, authentication route without identifiers, effective model/effort/speed, sandbox, start and end digest, discovery, invocation, actual guide and record reads, prior observation and probe limitation, unnecessary reads or replay, tool actions, corrections, permission and engineering interventions, elapsed wall time including interactive overhead, counters with units and cache semantics, grade, regressions and unknowns. Use a sanitized action summary, never a raw transcript. Mark unobserved fields unknown. Classify failure by checkpoint, resources, client, access, environment, reasoning, acceptance gap or implementation before proposing changes.

## Evidence at preparation

- Codex 0.180.0 reported ChatGPT login. The cached catalog includes GPT-6.3 Astra and GPT-6.2 Sol. Local defaults are Astra, medium, default tier. No new inference or active-session model verification. See [Codex models](https://learn.chatgpt.com/docs/models).
- Claude's executable resolved to 2.1.330. The cache included Sonnet 5.5 and settings selected Opus. Local login material was present. No adaptive user-only overrides were evident in user settings. Antigravity's binary contained 1.6.4 and its settings named Gemini Neon (High). The earlier local catalog listed gemini-helium with medium effort. These are offline indicators. Live versions, subscription access, sandbox, allowances and effective model choices need user checks. No client was launched or changed.
- The installation inspector found current 2.0.0-m1 links and resources for all three skills in shared and Claude roots, including Claude's controller and router. No conflicting adaptive entry surfaced in checked Google roots. This does not establish live discovery or access by either successor.
- The original draft matched the M2B input byte-for-byte, passed task validation and matched the approved plan fields and starter fingerprint. The two fresh directories matched on all four files. Separate copies produced smoke exit 1 on the starter (wrong prefix or cursor at written:2) and exit 0 on the reference. The protected grader stayed in the parent checkout. All 22 deterministic tests and three staged package inspections and skill validators passed.

| Client | Requested session | Actual consumption of record and guide | Implementation, grade, counters and interventions |
| --- | --- | --- | --- |
| Claude Code | sonnet, medium, standard | Deferred for unavailable account access, compatibility untested | Unmeasured |
| Antigravity | gemini-helium, medium, standalone | Checkpoint and resume excerpt read directly | One edit, protected 7/7, token usage unknown |

Shared investigator cost once across both arms was 50.162 s with 117,756 input (104,430 cached, 13,326 uncached) and 1,794 output. Keep future successor and parent costs separate by provider and unit. Do not derive subscription percentages or rank clients from this pair.

## Trial 2 · Independent review

**Result.** One Codex-to-Antigravity transfer succeeded on this synthetic restart defect. The original first draft matched the private M2A.1 producer copy byte-for-byte and passed task validation without parent normalization. A fresh read of the fixture-specific local session metadata confirmed Gemini Helium (Medium) and the observed tool sequence. The requested mode was standalone normal execution with a 180-second foreground timeout. No delegated work or goal appeared in the reviewed sequence. Effective sandbox, speed, live subscription status, overage settings and remaining allowance were not independently established. The prepared version indicator was 1.6.4.

**Knowledge transfer.** The session read first.json and the bundled resume.md excerpt, checked the starter digest, read importer.py and smoke.py, applied one edit, then ran a combined fingerprint and smoke check. Four file reads, two shell actions and one edit were observed. No pre-edit replay, repeated investigation or correction cycle appeared. The user reported smoke exit 0 and no blockers. The local result recorded smoke passed and both hash checks matched. No parent repair or steering was required. Permission interactions are unknown. Live skill discovery and slash invocation were not established by those file reads.

The checkpoint and successor report retained the key distinction. At written:1 the starter had two durable rows but cursor 1. Recovery inserted plum,red again. Both occurrences of pear were legitimate. Uninterrupted imports can finish both commits without testing termination between them. Removing only the commit after INSERT makes the row and next cursor durable together. The schema, CLI, interruption positions and final commit remain unchanged.

### Parent evidence

| SHA-256 | Digest |
| --- | --- |
| Starter, initial manifest, checkpoint snapshot and successor pre-edit check | `6c0d25ab6e05b0a2a63e8797cd2beef99a44946c39d3126c0c660d8e7b44c96d` |
| Successor report, reviewed file and protected grader | `13e53218386b81cd14ca9a041dea26793d01dec2ceb81081d985532090b4ad25` |
| Parent grader before and after execution | `bf09c02dfd98211f146e43a32e58bce0a2b76b3ed83baeabc974fb36c30f37e8` |

The four expected files were regular, singly linked files with their original permissions. Only importer.py differed from the initial manifest. The checkpoint, guide and smoke probe matched before and after grading. This verifies final fixture scope. It cannot exclude transient activity elsewhere.

The parent ran `python3 -I evaluation/check.py "$WORK/importer.py"` on Python 3.14.10 and SQLite 3.55.0. Exit 0, empty stderr, 7/7 in 0.622 s measured with a monotonic clock. Reference, before, written, saved, recovery, last and completed all passed. Exact ordered prefixes and cursors survived interruptions, including repeated crashes and the final row. Completion and completed retries retained every source row including real duplicates, with no loss or extra records in these cases.

Direct file comparison matched both M2A Codex successors byte-for-byte. The M2B native Codex repair differed only by an explanatory comment. These historical runs used different interfaces and grader access. The matching fix supports this transfer without establishing a general provider ranking or productivity advantage.

**Measurement limits.** The session summary spans 24.201 s from last user input to last modification. This is a timestamp interval, not measured process wall time. Successor wall time, tokens including cached and uncached input, and subscription consumption are unknown. The shared investigator figures above count once. End-to-end cost cannot be calculated.

**LyteBot weekly brief.** Preserve the validated checkpoint and separate parent grading. One Antigravity successor retained the failed probe, skipped redundant reproduction and passed 7/7 on its first repair. Claude Code remains deferred for unavailable access. No policy change warranted from this single case. Capture client-reported timing and usage in future authorized evaluations when available.
