#!/bin/sh
# The seven i386 acceptance tests (six machine-computed, and the turns test), on the base product, 64 bits. From the repository root.
S=/private/tmp/claude-501/s/431164140249/scratchpad
K=build/mac-haiku/join221a/plain/root/lmx-dev/kernel-3
T=build/mac-haiku/join221a/plain/gen/b/3/lmx
SRC=$S/six-plus-leak/tests
run_one() {
    out=build/mac-haiku/i386-tests/out-$1
    python3 -B dev/k3-work/mac-haiku/block-l2/run_case_long.py "$K" "$T" "$SRC/$1.lm2" "$2" "$out" > "$out.log" 2>&1
    echo "$1: $(grep -E 'program exit|refus|rror|REFUS' "$out.log" | tail -n 2 | tr '\n' ' ' | cut -c1-200)"
}
run_one sizeof_pointed 'SizeofPointed\run'
run_one interpreter_sizeof 'InterpreterSizeof\run'
run_one interpreter_check 'InterpreterCheck\run'
run_one memory 'MemoryCheck\run'
run_one ownership 'OwnershipCheck\run'
run_one stack_left 'StackLeftCheck\check\run'
run_one interpreter_turns_hold 'TurnsHold\run'
