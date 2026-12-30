#!/usr/bin/env bash
# Parent only. A fresh pair is staged separately. No inference without explicit "run".
set -euo pipefail
umask 077
cd "$(dirname "$0")"
op=${1:?stage, mounts, probe, or run}
root=${2:?absolute private directory}
[[ $root == /tmp/* && $root != *..* ]]
sha256sum -c frozen.sha256
if [[ $op == stage ]]; then
  mkdir -m 700 "$root"
  python3 -B ../../tools/inspect_install.py --stage "$root/policies"
  for arm in A B; do
    mkdir "$root/$arm"
    cp starter/{TASK.md,dispatcher.py,queue_store.py,test_queue.py} "$root/$arm/"
    chmod 400 "$root/$arm"/{TASK.md,test_queue.py}
  done
  diff -r "$root/A" "$root/B"
  exit
fi
arm=${3:?A or B}
[[ $arm == A || $arm == B ]]
work=$root/$arm
diff -r starter "$work"
[[ -z $(find "$work" -type l -print) ]]
python3 -B ../../tools/inspect_install.py "$root/policies"
python3 -B - "$root/policies" <<'PY'
import json, sys
from pathlib import Path
p = Path(sys.argv[1])
expected = {p/name/f for name, pkg in json.loads(Path('../../lytekit.json').read_text())['packages'].items()
            for f in pkg['files']}
if any(f.is_symlink() for f in p.rglob('*')) or {f for f in p.rglob('*') if f.is_file()} != expected:
    sys.exit("unexpected package contents")
PY
# Fresh mount and PID namespaces. The CLI needs host networking for ChatGPT.
box=(bwrap --die-with-parent --unshare-pid --unshare-ipc --unshare-uts
  --clearenv --setenv PATH /opt/bin:/usr/bin --setenv HOME /home/lab
  --setenv CODEX_HOME /home/lab/.codex --setenv SHELL /bin/bash --setenv LANG C.UTF-8
  --ro-bind /usr /usr --symlink usr/lib /lib --symlink usr/lib /lib64 --symlink usr/bin /bin
  --ro-bind "$(dirname "$(readlink -f "$(command -v codex)")")" /opt/bin
  --proc /proc --dev /dev --tmpfs /tmp --tmpfs /home --dir /home/lab/.codex
  --dir /policies --bind "$work" /work --chdir /work)
for file in resolv.conf hosts ssl ca-certificates; do
  box+=(--ro-bind "/etc/$file" "/etc/$file")
done
for file in TASK.md test_queue.py; do
  box+=(--ro-bind "$work/$file" "/work/$file")
done
if [[ $arm == B ]]; then
  box+=(--ro-bind "$root/policies" /policies)
fi
profile='permissions.trial.filesystem={":root"="read","/work"="write","/tmp"="write","/home/lab/.codex/auth.json"="deny"}'
[[ $op == mounts || $op == probe || $op == run ]]
for file in "$work"/*; do
  [[ -f $file && $(stat -c %h "$file") == 1 ]]
done
if [[ $op != run ]]; then
  "${box[@]}" /bin/bash -ec '
    test ! -e "$1"
    test ! -e "$2"
    test ! -e "$HOME/.agents"
    test ! -e "$HOME/.codex/AGENTS.md"
    test ! -w TASK.md
    test ! -w test_queue.py
    test -w dispatcher.py
    test -w queue_store.py
    test "$(find /policies -name SKILL.md | wc -l)" = "$3"
    echo marker > "$CODEX_HOME/auth.json"
    codex --version
    if [[ $5 == mounts ]]; then
      exec python3 -B -m unittest -v test_queue.RenderQueue.test_normal
    fi
    codex sandbox -c "$4" -P trial -- /bin/bash -ec "
      test -w queue_store.py
      if grep -q marker /home/lab/.codex/auth.json; then exit 1; fi
      python3 -B -m unittest -v test_queue.RenderQueue.test_normal"
  ' probe "$root" "$PWD" "$([[ $arm == A ]] && echo 0 || echo 3)" "$profile" "$op"
  exit
fi
bash trial.sh probe "$root" "$arm"
# No user configuration or API key environment passed through.
box+=(--ro-bind "$HOME/.codex/auth.json" /home/lab/.codex/auth.json)
"${box[@]}" codex login status 2>&1 | grep -Fx 'Logged in using ChatGPT'
mkdir "$root/events-$arm"
out=$root/events-$arm
if [[ $arm == B ]]; then cat activation.txt; fi > "$out/prompt"
cat prompt.txt >> "$out/prompt"
TIMEFORMAT='elapsed_seconds=%3R'
status=0
{ time timeout -k 5s 240s "${box[@]}" codex exec --ignore-user-config \
    -c 'forced_login_method="chatgpt"' -c 'approval_policy="never"' \
    -c "$profile" -c 'default_permissions="trial"' --model gpt-6.2-sol \
    --effort medium -c 'service_tier="default"' --web-search disabled --no-subagents \
    --no-read-memories --disable memories --disable hooks --disable apps --disable plugins \
    --disable goals --disable shell_snapshot --skip-git-repo-check --ephemeral --json - \
    < "$out/prompt" > "$out/events.jsonl" 2> "$out/stderr"; } 2> "$out/time" || status=$?
echo "exit=$status" >> "$out/time"
exit "$status"
