# who calls the named methods in one turn of the store loop, over 216: a run of 1010 turns less one of 10
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/157713184807/scratchpad; I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; M=/tmp/k3-speed-216
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288; G=/home/mtk/k3-tool; cat $G/COMMIT
rm -rf "${M:?}"; mkdir -p $M/tree/dev/k3-work/texts/own-count; tar -x -C $M/tree -f $S/t216.tar || exit 1; cp $S/own_count.py $M/tree/dev/k3-work/texts/own-count/; K=$M/tree/lmx-dev/kernel-3
for turns in 10 1010; do c=calls_store_$turns; D=$M/$turns; mkdir -p $D/o
  printf '%s\n' 'include: "<stddef.h>"' 'include: "<stdlib.h>"' '' 'StepBox:' '    a :int 0' 'CallsLoop:' '    return: int' '    run:' '        i :size_t 0U' '        kept :int 0' "        while: i < ${turns}U" '            StepBox\a := 1' '            i := i + 1U' '        if: kept < 0' '            return: 1' '        return: 0' 'end: CallsLoop' > $K/tests/$c.lm2
  printf '%s\t%s.lm2\t%s\t0\t\n' $c $c 'CallsLoop\run' >> $M/tree/tools/lmx_dev/acceptance_cases.tsv
  made=$(python3 -I $M/tree/dev/k3-work/texts/own-count/own_count.py $K/tests $c 2>&1 | tail -1); E=$(printf '%s\n' "$made" | grep "^own_$c.lm2 " | sed 's/.* //; s/.run$//')
  LMX_CASE_WAY=short sh $M/tree/tools/lmx_dev/prepare_case.sh $K $D/s $K/tests/own_$c.lm2 "$E\\run" >$D/p 2>&1 && cd $D/o && $G/lmx ../s/recipe.lm2 ../s ../s/program.lm2 . >../t 2>&1 || { echo "not built: $made"; tail -2 $D/p $D/t; exit 1; }
  for f in Printer_arena_name_word_equals Records_value_type_of Types_arena_to_ref_lmx_characters Types_arena_to_ref_lmx_structure; do
    python3 -I $I/intern.py $D/o/lmx.c $D/o/$f.c $f 2>/dev/null && $CC -o $D/o/$f $D/o/$f.c $A -lm >$D/cc 2>&1 && cp $D/o/lmx.lmx $D/o/$f.lmx && (cd $M/tree && $D/o/$f > /dev/null 2>$D/$f.err) || echo "failed $turns $f"
  done
  rm -f $K/tests/own_$c.lm2 $K/tests/$c.lm2
done
for f in Printer_arena_name_word_equals Records_value_type_of Types_arena_to_ref_lmx_characters Types_arena_to_ref_lmx_structure; do
  echo "== callers of $f, per turn"; grep ^intern $M/10/$f.err | awk '{print $3, $2}' | sort > $M/a; grep ^intern $M/1010/$f.err | awk '{print $3, $2}' | sort > $M/b
  join -a2 -e0 -o 0,1.2,2.2 $M/a $M/b | awk '{d=($3-$2)/1000; if (d>=3) printf "%.0f %s\n", d, $1}' | sort -rn | head -14
done
