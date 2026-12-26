#!/bin/sh
# run.sh <door> <plain|asan> <first number> <how many> [<jobs>]: the texts of these numbers through a door, in <jobs> processes; a process that ends by a signal or by a
# sanitizer is written down with its number and started again from the next one. The output: build/cloud-opus-3/<door>/<variant>-<first>/ — bad.txt (every BAD line
# and every END line: `END <number> <exit> <the first frames>`), counts.txt. CO3_FILES, CO3_LIMIT and CO3_SECONDS go through. MEM: the greatest address space of a plain run, KiB.
set -u
REPO=$(cd "$(dirname "$0")/../../../.." && pwd)
D=${OUT:-$REPO/build/cloud-opus-3}/$1; BIN=$D/$2.d/lmx; W=$D/$2-$3
JOBS=${5:-$(nproc)}
export CO3_FILES=${CO3_FILES:-$REPO/build/cloud-opus-3/files.txt} CO3_LIMIT=${CO3_LIMIT:-2000} CO3_SECONDS=${CO3_SECONDS:-10}
[ -x "$BIN" ] || { echo "not built: $BIN"; exit 2; }
rm -rf "$W"; mkdir -p "$W"
export ASAN_OPTIONS=${ASAN_OPTIONS:-detect_leaks=0:abort_on_error=0:exitcode=99:allocator_may_return_null=1:hard_rss_limit_mb=3000} UBSAN_OPTIONS=print_stacktrace=1:halt_on_error=1:exitcode=98
one() { # <shard> <from> <count>
    from=$2; end=$(($2 + $3))
    while [ "$from" -lt "$end" ]; do
        [ "$V" = plain ] && ulimit -v "${MEM:-3000000}"
        CO3_AT=$W/at.$1 CO3_FROM=$from CO3_COUNT=$((end - from)) "$BIN" > "$W/out.$1" 2> "$W/err.$1"
        rc=$?
        grep -a '^BAD' "$W/out.$1" >> "$W/bad.$1"; grep -a '^COUNT' "$W/out.$1" >> "$W/counts.$1"
        [ $rc -le 1 ] && break
        [ -s "$W/at.$1" ] || { echo "the program did not start: $rc"; cat "$W/err.$1"; break; }
        at=$(head -1 "$W/at.$1")
        frames=$(grep -a -E '^    #[0-9]+ ' "$W/err.$1" | sed 's/^ *#[0-9]* 0x[0-9a-f]* in //; s/ .*//' | grep '^l_' | head -4 | tr '\n' ' ')
        what=$(grep -a -m1 -E 'ERROR: AddressSanitizer|runtime error|hard rss' "$W/err.$1" | sed 's/.*ERROR: //; s/ on .*address.*//; s/.*runtime error/runtime error/' | cut -c1-120)
        printf 'END %s %s %s | %s\n' "$at" "$rc" "$what" "$frames" >> "$W/bad.$1"
        from=$((at + 1))
    done
}
V=$2; k=0; per=$((($4 + JOBS - 1) / JOBS)); began=$(date +%s)
while [ $k -lt "$JOBS" ]; do ( one $k $(($3 + k * per)) $per ) & k=$((k + 1)); done
wait
cat "$W"/bad.* > "$W/bad.txt" 2>/dev/null
cat "$W"/counts.* 2>/dev/null | awk '{ n[$2] += $3 } END { for (c in n) print c, n[c] }' | sort -n > "$W/counts.txt"
echo "$1 $2: numbers $3..$(($3 + per * JOBS - 1)), $(($(date +%s) - began)) s; bad: $(grep -c . "$W/bad.txt")"
sed 's/^BAD [0-9]* //; s/^END [0-9]* /END /' "$W/bad.txt" | sed -E 's/^slow [0-9]+/slow/; s/0x[0-9a-f]+/ADDR/g' | sort | uniq -c | sort -rn | head -${TOP:-40}
