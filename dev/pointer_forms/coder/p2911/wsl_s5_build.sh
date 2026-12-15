#!/bin/bash
# coder, 5 December 2026. A quick s5 build of the pulled HEAD on WSL with the kernel self-tests, launched by coder.
#   bash wsl_s5_build.sh LABEL [FULL_LABEL]
# Run inside WSL (from the Windows checkout through /mnt/c). The clone is pulled fast-forward only, then
# start_pf_s5.sh LABEL --quick FULL_LABEL (the default reference is linux-s5-05, the completed full build of the
# line), then lw_selftests.sh LABEL. A file on purpose: no `$var` or `$(...)` inline in wsl.exe.
set -u
L=$1
F=${2:-linux-s5-05}
cd /opt/apps/LMX || exit 2
git pull --ff-only 2>&1 | tail -n 2
git log --oneline -1 | cut -c1-90
bash dev/leaf_writer/opus/l1/start_pf_s5.sh "$L" --quick "$F" > /dev/null 2>&1
rc=$?
echo "start_pf_s5 exit $rc"
grep -E "exit [0-9]+ \||^LW-|^rt02|^graph02|^feh01|^rt01|^plan:" "build2/opus-lw/$L-build.out" | cut -c1-150
if [ "$rc" = 0 ]; then
  bash dev/leaf_writer/opus/l1/lw_selftests.sh "$L" > "build2/opus-lw/$L-selftests.out" 2>&1
  echo "selftests exit $?"
  tail -n 2 "build2/opus-lw/$L-selftests.out" | cut -c1-150
fi
exit $rc
