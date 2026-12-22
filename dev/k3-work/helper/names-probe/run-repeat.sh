#!/bin/sh
# run-repeat.sh (helper, 22 December 2026): repeats base and A+B, one after another, with the flags of run-names.sh and
# run-ab.sh, into out/base-2 and out/ab-2. Haiku's GO: two translations, no parallel translation, each starting with
# available memory >= 1500 MiB; the time fields are GNU time's wall, user, sys and peak (maxrss, KiB).
#   sh run-repeat.sh WORK RUN_FOLDER
W=$1
R=$2
LIMIT=1241088
TREE=$W/tree/lmx-dev/kernel-3
LOG=$W/log.txt
say() { echo "$(date +%H:%M:%S) $*" >> "$LOG"; }
avail() { free -m | awk '/Mem:/{print $7}'; }
for label in base ab; do
  if [ ! -x "$W/bin/$label" ]; then
    say "skip $label-2: no binary"
    continue
  fi
  while [ "$(avail)" -lt 1500 ]; do say "wait: available $(avail) MiB, below 1500"; sleep 10; done
  mkdir -p "$W/out/$label-2"
  say "start $label-2 load=$(cut -d' ' -f1-3 /proc/loadavg) available=$(avail) MiB"
  ( cd "$W/out" && ulimit -v $LIMIT && exec /usr/bin/time -f "%e %U %S %M %F %R %c %w" -o "$W/out/$label-2.time" timeout 900 "$W/bin/$label" "$TREE/recipe.lm2" "$TREE" "$TREE/tool-program.lm2" "$W/out/$label-2" > "$W/out/$label-2.out" 2> "$W/out/$label-2.err" )
  code=$?
  say "end $label-2 exit=$code wall user sys maxrss_KiB majflt minflt invol_cs vol_cs=[$(cat "$W/out/$label-2.time" 2>/dev/null)] C=$(wc -c < "$W/out/$label-2/lmx.c" 2>/dev/null) sha=$(sha256sum "$W/out/$label-2/lmx.c" 2>/dev/null | cut -c1-16) load=$(cut -d' ' -f1-3 /proc/loadavg)"
done
say "repeat done"
