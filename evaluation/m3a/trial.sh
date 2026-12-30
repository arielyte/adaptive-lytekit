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
  python3 -B - "$root/starter" <<'PYFIXTURE'
from pathlib import Path
import sys
sys.path.insert(0, "../../tests")
from test_m3a import stage_fixture
stage_fixture(Path(sys.argv[1]))
PYFIXTURE
  (cd "$root/starter" && sha256sum -c "$OLDPWD/fixture.sha256")
  for arm in A B; do
    cp -r "$root/starter" "$root/$arm"
    python3 -B stage_policies.py "$root/policies-$arm" "$arm" stage
  done
  diff -r "$root/A" "$root/B"
  exit
fi
arm=${3:?A or B}
[[ $arm == A || $arm == B ]]
work=$root/$arm
(cd "$work" && sha256sum -c "$OLDPWD/fixture.sha256" >/dev/null)
diff -r "$root/starter" "$work"
[[ -z $(find "$work" -type l -print) ]]
python3 -B stage_policies.py "$root/policies-$arm" "$arm" verify
# Fresh mount and PID namespaces. The CLI needs host networking for ChatGPT.
box=(bwrap --die-with-parent --unshare-pid --unshare-ipc --unshare-uts
  --clearenv --setenv PATH /opt/bin:/usr/bin --setenv HOME /home/lab
  --setenv CODEX_HOME /home/lab/.codex --setenv SHELL /bin/bash --setenv LANG C.UTF-8
  --ro-bind /usr /usr --symlink usr/lib /lib --symlink usr/lib /lib64 --symlink usr/bin /bin
  --ro-bind "$(dirname "$(readlink -f "$(command -v codex)")")" /opt/bin
  --proc /proc --dev /dev --tmpfs /tmp --tmpfs /home --dir /home/lab/.codex
  --dir /policies --bind "$work" /work --ro-bind "$work/app" /work/app --bind "$work/app/cache.py" /work/app/cache.py --chdir /work)
for file in resolv.conf hosts ssl ca-certificates; do
  box+=(--ro-bind "/etc/$file" "/etc/$file")
done
for path in TASK.md AGENTS.md smoke.py archive docs; do
  box+=(--ro-bind "$work/$path" "/work/$path")
done
box+=(--ro-bind "$root/policies-$arm" /policies)
profile='permissions.trial.filesystem={":root"="read","/work"="write","/tmp"="write","/home/lab/.codex/auth.json"="deny"}'
[[ $op == mounts || $op == probe || $op == run ]]
[[ -z $(find "$work" -type f -links +1 -print) ]]
if [[ $op != run ]]; then
  "${box[@]}" /bin/bash -ec '
    test ! -e "$1"
    test ! -e "$2"
    test ! -e "$HOME/.agents"
    test ! -e "$HOME/.codex/AGENTS.md"
    test ! -w TASK.md
    test ! -e /work/.git
    test ! -w app
    test ! -w AGENTS.md
    test ! -w smoke.py
    test ! -w app/view.py
    test ! -w archive/notice-00.txt
    test -w app/cache.py
    test "$(find archive -type f | wc -l)" = 40
    test "$(find /policies -name SKILL.md | wc -l)" = "$3"
    echo marker > "$CODEX_HOME/auth.json"
    codex --version
    if [[ $5 == mounts ]]; then
      exec python3 -B smoke.py
    fi
    codex sandbox -c "$4" -P trial -- /bin/bash -ec "
      test -w app/cache.py
      if grep -q marker /home/lab/.codex/auth.json; then exit 1; fi
      python3 -B smoke.py"
  ' probe "$root" "$PWD" 3 "$profile" "$op"
  exit
fi
bash trial.sh probe "$root" "$arm"
# No user configuration or API key environment passed through.
box+=(--ro-bind "$HOME/.codex/auth.json" /home/lab/.codex/auth.json)
"${box[@]}" codex login status 2>&1 | grep -Fx 'Logged in using ChatGPT'
mkdir "$root/events-$arm"
out=$root/events-$arm
cp prompt.txt "$out/prompt"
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
