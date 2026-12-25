# who calls the named methods in one turn of the store loop, over 216: a run of 1010 turns less one of 10
S=/mnt/c/Users/mtkra/AppData/Local/Temp/claude/s/157713184807/scratchpad; I=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/interp; M=/tmp/k3-speed-216
T=/home/mtk/.local/opt/lmx-tcc-jammy/root; CC="$T/usr/bin/tcc -B$T/usr/lib/x86_64-linux-gnu/tcc -D_GNU_SOURCE -pthread"; A=/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0; ulimit -s 524288; G=/home/mtk/k3-tool; cat $G/COMMIT
:
for turns in 10 1010; do D=$M/$turns
  for f in Printer_arena_name_word_equals Records_value_type_of Types_arena_to_ref_lmx_characters Types_arena_to_ref_lmx_structure; do
    python3 -I /mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/activity/intern.py $D/o/lmx.c $D/o/$f.c $f 2>/dev/null && $CC -o $D/o/$f $D/o/$f.c $A -lm >$D/cc 2>&1 && cp $D/o/lmx.lmx $D/o/$f.lmx && (cd $M/tree && $D/o/$f > /dev/null 2>$D/$f.err) || echo "failed $turns $f"
  done
done
for f in Printer_arena_name_word_equals Records_value_type_of Types_arena_to_ref_lmx_characters Types_arena_to_ref_lmx_structure; do
  echo "== callers of $f, per turn"; grep ^intern $M/10/$f.err | awk '{print $3, $2}' | sort > $M/a; grep ^intern $M/1010/$f.err | awk '{print $3, $2}' | sort > $M/b
  join -a2 -e0 -o 0,1.2,2.2 $M/a $M/b | awk '{d=($3-$2)/1000; if (d>=3) printf "%.0f %s\n", d, $1}' | sort -rn | head -14
done
