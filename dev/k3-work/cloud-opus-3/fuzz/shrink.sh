#!/bin/sh
# shrink.sh <door> <plain|asan> <number | file> <result file>: the text of the number (or the file) made shorter while the door does the same with it (shrink.lm2)
REPO=$(cd "$(dirname "$0")/../../../.." && pwd); D=${OUT:-$REPO/build/cloud-opus-3}
export CO3_FILES=${CO3_FILES:-$REPO/build/cloud-opus-3/files.txt} CO3_LIMIT=${CO3_LIMIT:-2000} CO3_SECONDS=${CO3_SECONDS:-5} CO3_SHRINK=$4
export ASAN_OPTIONS=symbolize=0:detect_leaks=${CO3_LEAKS:-0}:exitcode=99:allocator_may_return_null=1:hard_rss_limit_mb=3000 UBSAN_OPTIONS=symbolize=0:print_stacktrace=1:halt_on_error=1:exitcode=98
case $3 in *[!0-9]*) export CO3_TEXT=$3 ;; *) export CO3_FROM=$3 ;; esac
printf '%s: ' "$3"; exec "$D/$1/$2.d/lmx"
