#!/bin/bash
# coder, 4 December 2026. A lead's reading tool for a stopped build-graph phase: the lines of the phase's logs that
# are not input hashes (the hash lines are long and carry no reason).
#   bash graph_phase_logs.sh STAGE/opus-LABEL-graph02 [N]
# Prints the last N (default 12) non-hash lines of every *.L2.log, primitive-profile.log and record.txt of the
# directory. Written as a file on purpose: `$var` and `$(...)` do not survive the wsl.exe quoting of an inline command.
set -u
cd "$1" || exit 2
n=${2:-12}
for f in *.L2.log primitive-profile.log record.txt; do
  [ -f "$f" ] || continue
  echo "=== $f ($(wc -l < "$f") lines)"
  grep -v -E '^[0-9a-f]{64}  ' "$f" | tail -n "$n" | cut -c1-260
done
