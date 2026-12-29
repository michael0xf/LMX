#!/bin/bash
# release-job.sh: the release tool of d17032612 built as one window job (500 MiB); stops the master line when the tool is missing (mac-haiku)
set -u
ROOT=/Users/mtk0xf/nyahska_planet/git/LMX
cd "$ROOT" || exit 1
rc=0
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 20 --mib 500 "mac-haiku: release 233 tool from the seed of d17032612" -- sh dev/k3-work/mac-haiku/release/build-release.sh > build/mac-haiku/release-build.log 2>&1 || rc=$?
if [ -x build/mac-haiku/release-233/lmx ] && [ -f build/mac-haiku/release-233/COMMIT ]; then
  echo "release tool ready (rc $rc)" >> build/mac-haiku/release-build.log
  exit 0
fi
echo "release tool missing (rc $rc)" >> build/mac-haiku/release-build.log
exit 1
