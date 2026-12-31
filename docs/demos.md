# Try Lytekit with local fixtures

Run the shell blocks from the source checkout. They run Python and Git locally with disposable data and managed skill roots. They use shipped fixtures and reference repairs. These demos test utility and fixture behavior. Live agent performance requires separate evidence.

## Substantial task with selective execution

**Illustrative handoff.** Use the document preview fixture's [task contract](../evaluation/m2e/starter/TASK.md). A reasonable handoff uses one coding agent in the already selected client, with the existing model and normal execution. Start at the download handler and its public tests. Read the relevant request and byte-range contract. Expand only if a failure points to another boundary. Reproduce Unicode range and stale validator cases, repair the handler, and independently grade compatibility. Return the evidence directly when complete. Resume the original session if its history and workspace retain the context. Use a portable checkpoint only when the handoff or recovery needs it.

The [previously measured M2E comparison](../evaluation/milestone-2e.md) compared two Lytekit revisions on this task. Both scored 20/20. The earlier [ordinary Codex comparison](../evaluation/milestone-2d.md) tied on correctness and favored ordinary Codex on time and uncached input for a different task. The next demo exercises the test coverage with known controls.

## A passing suite can miss a regression

**Deterministic.** Copy the fixture, use the correct reference, then simulate a partial repair that ignores stale If-Range validators. The three public checks still pass. The separate grader must reject cases 11 and 12 and exit 1.

```bash
(
  set -eu
  demo=$(mktemp -d)
  cp evaluation/m2e/starter/test_download.py "$demo/"
  cp evaluation/m2e/reference.py "$demo/download.py"
  python3 -IB evaluation/m2e/grade.py "$demo"
  python3 -B - "$demo/download.py" <<'PY'
from pathlib import Path
import sys
path = Path(sys.argv[1])
code = path.read_text()
condition = "if_range is not None and if_range != etag"
assert code.count(condition) == 1
path.write_text(code.replace(condition, "False"))
PY
  (cd "$demo" && python3 -B -m unittest -v)
  result=0
  python3 -IB evaluation/m2e/grade.py "$demo" || result=$?
  test "$result" -eq 1
)
```

Expected independent grades are **20/20** for the reference and **18/20** for the partial repair. The public checks exercise other behavior. Their success alone cannot establish stale-validator handling.

## Continue from a validated checkpoint

**Deterministic.** The synthetic CSV importer passes uninterrupted execution but duplicates rows after some restart points. The first process records a 4/7 grade and outstanding checks. Validate that record, apply the shipped repair to the disposable copy, then run a fresh process with the saved checkpoint. Verify the completed record against the original plan and the new fingerprint.

```bash
(
  set -eu
  demo=$(mktemp -d)
  cp evaluation/importer.py "$demo/importer.py"
  result=0
  python3 -B -m evaluation.resume "$demo/importer.py" > "$demo/checkpoint.json" || result=$?
  test "$result" -eq 1
  python3 -B tools/records.py task "$demo/checkpoint.json"
  python3 -B - "$demo/importer.py" <<'PY'
from pathlib import Path
import json, runpy, sys
path = Path(sys.argv[1])
record = json.loads(path.with_name("checkpoint.json").read_text())
assert record["state"] == "4/7 passed"
assert record["outstanding"] == ["written", "recovery", "last"]
print(record["state"], record["outstanding"])
repair = runpy.run_path("tests/test_recovery.py")["reference"]
path.write_text(repair(path.read_text()))
PY
  python3 -B -m evaluation.resume "$demo/importer.py" --checkpoint "$demo/checkpoint.json" > "$demo/result.json"
  snapshot=$(sha256sum "$demo/importer.py" | cut -d ' ' -f 1)
  python3 -B tools/records.py verify "$demo/result.json" \
    --plan skills/adaptive-execution-controller/references/task.json \
    --revision fixture-v1 --snapshot "$snapshot"
)
```

The resumed fixture passes **7/7**. In a real handoff, the successor checks the workspace fingerprint before editing and carries forward the recorded diagnosis and its limits. Real checkpoints stay private. See the [observed Codex-to-Antigravity trial](../evaluation/milestone-2c.md) for a model-based handoff.

## Progress View

**Illustrative text display.** Each example represents a meaningful transition in the CSV workflow. The markers depend on the checks that actually ran. An interrupted handoff leaves recovery verification pending.

- **Active — reproduce. Pending — repair and verify.** Check the restart path because the uninterrupted import can succeed.
- **Complete — reproduce. Active — repair.** The grader found duplicate rows after a restart. Keep the row and cursor in one transaction.
- **Verified — local acceptance.** All seven SQLite cases passed. Evidence covers this disposable fixture.

## Preview, inspect and safely update

**Deterministic.** From a checkout with the M5 baseline commit, install its managed packages into a disposable skill root. Preview the M6.2 update, apply it to that root, then check the new version.

```bash
(
  set -eu
  demo=$(mktemp -d)
  mkdir "$demo/m5"
  git archive 3207460 | tar -x -C "$demo/m5"
  python3 -B "$demo/m5/tools/install_lytekit.py" install codex --root "$demo/skills"
  python3 -B "$demo/m5/tools/install_lytekit.py" install codex --root "$demo/skills" --apply
  python3 -B "$demo/m5/tools/install_lytekit.py" status codex --root "$demo/skills"
  python3 -B tools/install_lytekit.py update codex --root "$demo/skills"
  python3 -B tools/install_lytekit.py update codex --root "$demo/skills" --apply
  python3 -B tools/install_lytekit.py status codex --root "$demo/skills"
)
```

The final status reports three current 2.0.0-m6.2 copies. The earlier revision is saved beside the discovery root. For recovery commands and preserving manual installs, see the [installation guide](install.md#update-uninstall-or-recover).
