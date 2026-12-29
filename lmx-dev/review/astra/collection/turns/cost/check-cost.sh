#!/usr/bin/env bash
# Linux x86-64, GCC. Run from the repository root with one Tool or with both
# the unmodified Tool and the one under test. The two Tools must agree on
# the rest of the kernel, library choices and launch graph.
set -eu
if [[ $# -lt 1 || $# -gt 2 ]]; then
    echo "Usage: bash $0 BEFORE_TOOL [AFTER_TOOL]" >&2
    exit 2
fi
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
. tools/lmx_dev/target_row.sh
mkdir -p "$work/src/test"
cp "$here/cost.lm2" "$work/src/test/"
printf 'recipe:\n    packages: test\n    product: "lmx.c"\n    checks:\n' >"$work/src/recipe.lm2"
printf 'TurnCost.run()\n' >"$work/src/program.lm2"
gcc -O2 -c -o "$work/counter.o" "$here/counter.c"
measure() {
    local tool d
    tool=$(realpath "$1")
    d=$work/$2
    mkdir "$d"
    "$tool" "$work/src/recipe.lm2" "$work/src" "$work/src/program.lm2" "$d"
    lmx_target "$tool.build" ""
    gcc -S -O0 $CFLAGS -Ithird_party/sljit/sljit_src -o "$d/original.s" "$d/lmx.c"
    # Alias the three entry addresses. Turn on single-stepping only around
    # the driver's call. No instructions are added to a measured function.
    awk '
    /^l_Interpreter_state_slot_to_int_grouped_.*:$/ { print ".globl group_op\ngroup_op:"; ++group }
    /^l_Interpreter_state_target_value_broadcast_.*:$/ { print ".globl slice_op\nslice_op:"; ++slice }
    /^l_Interpreter_state_value_record_element_.*:$/ { print ".globl list_op\nlist_op:"; ++list }
    /^l_TurnCost_sample_measure_.*:$/ { here=1 }
    /^[[:space:]]*\.size[[:space:]]/ { here=0 }
    here && /^[[:space:]]*call[[:space:]]+l_Interpreter_arena_group_method_arguments_/ {
      print "movq $.Lcost_end,stop_at(%rip)\npushfq\norq $256, (%rsp)\npopfq"
      print
      print ".Lcost_end:"
      ++calls
      next
    }
    { print }
    END { if (calls != 1 || group != 1 || slice != 1 || list != 1) exit 86 }
    ' "$d/original.s" > "$d/count.s"
    gcc -no-pie -Wl,-z,now -o "$d/lmx" "$d/count.s" "$work/counter.o" $LIBS
    echo "$tool"
    echo 'operation calls run_steps operation_steps list_steps'
    "$d/lmx" > "$d/steps" || { cat "$d/steps"; return 1; }
    cat "$d/steps"
    grep -qx 'result 21' "$d/steps"
    grep -qx 'result 76' "$d/steps"
}
measure "$1" before
if [[ $# = 2 ]]; then
    measure "$2" after
    awk '
    $1=="group" || $1=="slice" {
        if (NF!=5 || $2!=7 || $3<=0 || $4<=0) exit 1
        for (i=3; i<=NF; i++) {
            if (i==5 && $1=="group") continue
            if (FNR==NR) { old[$1,i]=$i; continue }
            start=old[$1,i]
            if (start<=0 || $i<=0) exit 1
            label=i==3?"run":(i==4?"operation":"list")
            printf "%s %s %d -> %d (%+.4f%%)\n",$1,label,start,$i,100*($i-start)/start
            if (10*$i>11*start) bad=1
            seen++
        }
    }
    END { if (bad || seen!=5) exit 1 }
    ' "$work/before/steps" "$work/after/steps"
fi
