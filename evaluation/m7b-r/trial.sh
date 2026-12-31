#!/usr/bin/env bash
# Run only the named step. Private state persists across the native resume.
set -euo pipefail
umask 077
trial_directory=$(cd "$(dirname "$0")" && pwd)
cd "$trial_directory/../m7b"
op=${1:?stage, probe or run}
root=${2:?private pair directory}
[[ $root =~ ^/tmp/lytekit-m7br-[a-zA-Z0-9_-]+/pair$ && $(realpath -m "$root") == "$root" ]]
sha256sum --quiet -c frozen.sha256
(cd "$trial_directory" && sha256sum --quiet -c frozen.sha256)
if [[ $op == stage ]]; then
  mkdir "$root"
  python3 -B ../../tools/inspect_install.py --stage "$root/policies"
  for arm in B A; do
    cp -r starter "$root/$arm"
    mkdir "$root/$arm/notes" "$root/state-$arm"
    echo marker > "$root/state-$arm/auth.json"
  done
  diff -r "$root/B" "$root/A"
  exit
fi
arm=${3:?B or A}
phase=${4:?start or resume}
[[ $arm == B || $arm == A ]]
[[ $phase == start || $phase == resume ]]
[[ $op == probe || $op == run ]]
work=$root/$arm
state=$root/state-$arm
out=$root/$arm-$phase
[[ ! -e $out && ! -L $out && -d $state && -d $work ]]
[[ ! -L $state && -f $state/auth.json && ! -L $state/auth.json ]]
[[ -z $(find "$work" "$root/policies" ! -type f ! -type d -print) ]]
[[ -z $(find "$work" "$root/policies" -type f -links +1 -print) ]]
for file in TASK.md incident.py schema.py test_stock.py ledger.py; do
  cmp "starter/$file" "$work/$file"
done
if [[ $phase == start ]]; then
  diff -r --exclude=notes starter "$work"
  [[ -z $(ls -A "$work/notes") && $(ls -A "$state") == auth.json ]]
fi
python3 -B ../../tools/inspect_install.py "$root/policies"
[[ $(find "$root/policies" -type f | wc -l) == 17 ]]
if [[ $op == probe ]]; then
  state=$(mktemp -d "$root/probe-XXXXXXXX")
  echo marker > "$state/auth.json"
fi
box=(bwrap --die-with-parent --unshare-pid --unshare-ipc --unshare-uts
  --clearenv --setenv PATH /opt/bin:/usr/bin --setenv HOME /home/lab
  --setenv CODEX_HOME /home/lab/.codex --setenv SHELL /bin/bash --setenv LANG C.UTF-8
  --ro-bind /usr /usr --symlink usr/lib /lib --symlink usr/lib /lib64 --symlink usr/bin /bin
  --ro-bind "$(dirname "$(readlink -f "$(command -v codex)")")" /opt/bin
  --proc /proc --dev /dev --tmpfs /tmp --tmpfs /home --dir /home/lab
  --bind "$state" /home/lab/.codex --dir /policies --bind "$work" /work --chdir /work
  --ro-bind "$PWD/../../tools/records.py" /tools/records.py)
for file in resolv.conf hosts ssl ca-certificates; do
  box+=(--ro-bind "/etc/$file" "/etc/$file")
done
locked=ledger.py
editable=adapter.py
if [[ $phase == resume ]]; then
  locked=adapter.py
  editable=ledger.py
fi
for file in TASK.md incident.py test_stock.py schema.py "$locked"; do
  box+=(--ro-bind "$work/$file" "/work/$file")
done
skills=0
if [[ $arm == B ]]; then
  box+=(--ro-bind "$root/policies" /policies)
  skills=3
fi
profile='permissions.trial.filesystem={":root"="read","/work"="write","/tmp"="write","/home/lab/.codex/auth.json"="deny"}'
args=(codex exec --ignore-user-config
    -c 'forced_login_method="chatgpt"' -c 'approval_policy="never"'
    -c "$profile" -c 'default_permissions="trial"' --model gpt-6.2-sol
    --effort medium -c 'service_tier="default"' --web-search disabled -c agents.enabled=false --disable multi_agent --disable multi_agent_v2
    --disable hooks --disable apps --disable plugins --skip-git-repo-check --json)
if [[ $op == probe ]]; then
  # Use a throwaway profile for the offline sandbox so the live trial stays fresh.
  "${box[@]}" --unshare-net /bin/bash -ec '
    test ! -e "$1"
    test ! -e "$2"
    test ! -e /home/lab/.agents
    test ! -e /work/grade.py
    test ! -e /work/reference
    test ! -e /work/.git
    test "$(find /policies -name SKILL.md | wc -l)" = "$3"
    if [[ $3 == 3 ]]; then
      test ! -w /policies/adaptive-execution-controller/SKILL.md
      python3 -B /tools/records.py task /policies/adaptive-execution-controller/references/task.json
    fi
    codex --version
    codex sandbox -c "$4" -P trial -- /bin/bash -ec "
      test -w $5
      test ! -w $6
      test -w notes
      test ! -w incident.py
      test ! -w TASK.md
      test ! -w test_stock.py
      test ! -w schema.py
      test ! -w /tools/records.py
      if cat /home/lab/.codex/auth.json >/dev/null; then exit 1; fi
      python3 -B -m unittest -v test_stock.Inventory"
  ' probe "$root" "$PWD" "$skills" "$profile" "$editable" "$locked"
  if [[ $phase == resume ]]; then
    # Open a disposable thread with the real client in an offline network namespace.
    offline=("${box[@]}" --unshare-net --ro-bind "$HOME/.codex/auth.json" /home/lab/.codex/auth.json)
    probe_status=0
    timeout -k 2s 45s "${offline[@]}" "${args[@]}" 'Offline probe' \
      < /dev/null > "$state/start.jsonl" 2> "$state/start.stderr" || probe_status=$?
    [[ $probe_status == 1 || $probe_status == 124 ]]
    probe_thread=$(python3 -IB - "$state/start.jsonl" <<'THREAD'
import json, sys, uuid
with open(sys.argv[1]) as stream:
    ids = [e["thread_id"] for line in stream if (e := json.loads(line))["type"] == "thread.started"]
assert len(ids) == 1
print(uuid.UUID(ids[0]))
THREAD
)
    probe_status=0
    timeout -k 2s 45s "${offline[@]}" "${args[@]}" resume "$probe_thread" 'Offline resume probe' \
      < /dev/null > "$state/resume.jsonl" 2> "$state/resume.stderr" || probe_status=$?
    [[ $probe_status == 1 || $probe_status == 124 ]]
    python3 -IB - "$state/resume.jsonl" "$probe_thread" <<'THREAD'
import json, sys
with open(sys.argv[1]) as stream:
    events = [json.loads(line) for line in stream]
assert [e["thread_id"] for e in events if e["type"] == "thread.started"] == [sys.argv[2]]
assert not any(e["type"] == "turn.completed" for e in events)
print("Offline native resume opened the same thread")
THREAD
  fi
  exit
fi
if [[ $arm == A ]]; then
  grep -qx exit=0 "$root/B-resume/time"
fi
if [[ $phase == resume ]]; then
  grep -qx exit=0 "$root/$arm-start/time"
  (cd "$root" && sha256sum --quiet -c "$arm-boundary.sha256")
  thread=$(python3 -IB - "$root/$arm-start/events.jsonl" <<'PY'
import json, sys, uuid
with open(sys.argv[1]) as stream:
    ids = [e["thread_id"] for line in stream if (e := json.loads(line))["type"] == "thread.started"]
assert len(ids) == 1
print(uuid.UUID(ids[0]))
PY
)
  args+=(resume "$thread")
fi
box+=(--ro-bind "$HOME/.codex/auth.json" /home/lab/.codex/auth.json)
"${box[@]}" codex login status 2>&1 | grep -Fx 'Logged in using ChatGPT'
mkdir "$out"
if [[ $arm == B ]]; then cat "activate-$phase.txt"; fi > "$out/prompt"
cat "$phase.txt" >> "$out/prompt"
TIMEFORMAT='elapsed_seconds=%3R'
status=0
{ time timeout -k 5s 240s "${box[@]}" "${args[@]}" - \
    < "$out/prompt" > "$out/events.jsonl" 2> "$out/stderr"; } 2> "$out/time" || status=$?
echo "exit=$status" >> "$out/time"
exit "$status"
