#!/bin/bash
# disk_by_owner.sh (haiku, 24 December 2026): one reading of WSL's disk by owner (read only). The df line; the sizes of every top-level
# entry of /tmp in MiB, grouped by the owner read from its name (k3-<owner>-…, <owner>-…); the largest entries of /opt/apps and of /home/mtk.
set -u
OUT=/tmp/k3-haiku-disk
mkdir -p "$OUT" || exit 2
echo "time $(date +%H:%M:%S)"
df -h / | tail -n 1
du -sm /tmp/* 2>/dev/null | sort -rn > "$OUT/tmp-entries.txt"
awk '{print $2 "\t" $1}' "$OUT/tmp-entries.txt" > "$OUT/tmp-entries.tsv"
echo "== /tmp by owner (MiB, entries):"
awk -F'\t' '{
    name=$1; mib=$2; sub(/^\/tmp\//, "", name); o="other";
    if (name ~ /^k3-haiku/) o="haiku";
    else if (name ~ /^k3-coder/) o="coder";
    else if (name ~ /fifth/) o="fifth";
    else if (name ~ /sonnet/) o="sonnet";
    else if (name ~ /speed/) o="speed";
    else if (name ~ /helper/) o="helper";
    else if (name ~ /finder/) o="finder";
    else if (name ~ /opus/) o="opus";
    else if (name ~ /^k3-/) o="k3-other";
    s[o] += mib; n[o]++ }
  END { for (k in s) printf "%s\t%d MiB\t%d entries\n", k, s[k], n[k] }' "$OUT/tmp-entries.tsv" | sort -t$'\t' -k2 -rn
echo "== largest /tmp entries (MiB, name):"; head -n 15 "$OUT/tmp-entries.txt"
echo "== /opt/apps (MiB, name):"; du -sm /opt/apps/* 2>/dev/null | sort -rn | head -n 8
echo "== /home/mtk (MiB, name):"; du -sm /home/mtk/* /home/mtk/.[!.]* 2>/dev/null | sort -rn | head -n 8
echo "DISK-END $(date +%H:%M:%S)"
