# leaks.sh PROGRAM…: what each built program has lost when it ends, by the macOS tool `leaks`, three times each (one measurement can meet the program in the middle of its work); then by whom, for the last
for p in "$@"; do n=$(basename "$(dirname "$(dirname "$p")")")
( cd "$(dirname "$p")" || exit; for i in 1 2 3; do echo "$n:$(leaks --atExit -- "./$(basename "$p")" 2>&1 | grep 'total leaked' | cut -d: -f2)"; done | sort | uniq -c
MallocStackLogging=1 leaks --atExit -- "./$(basename "$p")" 2>/dev/null | grep -E '^[0-9]+ +lmx' | sed -E 's/_[0-9a-f]{16}//g; s/0x[0-9a-f]+//g; s/  +/ /g' | cut -c1-90 | head -${LINES_OF:-14} )
done
