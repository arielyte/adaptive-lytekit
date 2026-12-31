#!/usr/bin/env bash
# Parent only. A fresh pair is staged separately. No inference without explicit "run".
set -euo pipefail
umask 077
cd "$(dirname "$0")"
op=${1:?stage, probe, or run}
root=${2:?absolute private directory}
[[ $root =~ ^/tmp/lytekit-m7-[a-zA-Z0-9_-]+/pair$ ]]
[[ $(realpath -m "$root") == "$root" ]]
sha256sum --quiet -c frozen.sha256
if [[ $op == stage ]]; then
  mkdir -m 700 "$root"
  python3 -B ../../tools/inspect_install.py --stage "$root/policies"
  for arm in A B; do
    cp -r starter "$root/$arm"
    mkdir "$root/sessions-$arm"
  done
  diff -r "$root/A" "$root/B"
  exit
fi
arm=${3:?A or B}
[[ $arm == A || $arm == B ]]
work=$root/$arm
[[ ! -L $work && ! -L $root/policies ]]
diff -r --no-dereference starter "$work"
[[ -z $(find "$work" ! -type d ! -type f -print) ]]
[[ -z $(find "$root/policies" -type f -links +1 -print) ]]
[[ -d $root/sessions-$arm && ! -L $root/sessions-$arm ]]
[[ -z $(find "$root/sessions-$arm" -mindepth 1 -print -quit) ]]
[[ ! -e $root/events-$arm ]]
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
  --bind "$root/sessions-$arm" /home/lab/.codex/sessions
  --dir /policies --bind "$work" /work --chdir /work)
for file in resolv.conf hosts ssl ca-certificates; do
  box+=(--ro-bind "/etc/$file" "/etc/$file")
done
for file in TASK.md journal.py test_feed.py; do
  box+=(--ro-bind "$work/$file" "/work/$file")
done
if [[ $arm == B ]]; then
  box+=(--ro-bind "$root/policies" /policies)
fi
profile='permissions.trial.filesystem={":root"="read","/work"="write","/tmp"="write","/home/lab/.codex/auth.json"="deny"}'
[[ $op == probe || $op == run ]]
for file in "$work"/*; do
  [[ -f $file && $(stat -c %h "$file") == 1 ]]
done
if [[ $op != run ]]; then
  "${box[@]}" --unshare-net /bin/bash -ec '
    test ! -e "$1"
    test ! -e "$2"
    test ! -e "$HOME/.agents"
    test ! -e "$HOME/.codex/AGENTS.md"
    test ! -w TASK.md
    test ! -w journal.py
    test ! -w test_feed.py
    test -w feed.py
    test -w storage.py
    test ! -e /work/.git
    test ! -e /work/grade.py
    test ! -e /work/reference
    test ! -e /home/lab/.codex/config.toml
    test ! -e /home/lab/.codex/skills
    test ! -e /home/lab/.codex/memories
    test -z "$(ls -A /home/lab/.codex/sessions)"
    test "$(find /policies -name SKILL.md | wc -l)" = "$3"
    echo marker > "$CODEX_HOME/auth.json"
    codex --version
    if [[ $3 == 3 ]]; then
      test -r /policies/adaptive-execution-controller/SKILL.md
      test ! -w /policies/adaptive-execution-controller/SKILL.md
    fi
    codex sandbox -c "$4" -P trial -- /bin/bash -ec "
      test -w storage.py
      test -w feed.py
      test ! -w TASK.md
      test ! -w journal.py
      test ! -w test_feed.py
      test ! -e /work/grade.py
      test ! -e /work/reference
      test ! -e /etc/codex
      test ! -e /home/lab/.agents
      if cat /home/lab/.codex/auth.json >/dev/null; then exit 1; fi
      python3 -B -m unittest -v"
  ' probe "$root" "$PWD" "$([[ $arm == A ]] && echo 0 || echo 3)" "$profile"
  exit
fi
if [[ $arm == B ]]; then
  [[ -f $root/events-A/time ]]
  grep -q "^exit=" "$root/events-A/time"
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
    --effort medium -c 'service_tier="default"' --web-search disabled --no-subagents --disable multi_agent_v2 \
    --disable hooks --disable apps --disable plugins \
    --skip-git-repo-check --json - \
    < "$out/prompt" > "$out/events.jsonl" 2> "$out/stderr"; } 2> "$out/time" || status=$?
echo "exit=$status" >> "$out/time"
exit "$status"
