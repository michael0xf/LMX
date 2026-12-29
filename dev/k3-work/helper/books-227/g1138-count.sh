#!/bin/sh
# g1138-count.sh CASE (helper, 28 December 2026; opus: "how often is type asked for the SAME node in 5 seconds"). The tool of 227 runs under gdb on one of
# the two programs; breakpoints on four forms of the walk (type, framed, advance, path of the TYPE answer) print the second argument (the node's address)
# and go on; SIGINT to gdb after 5 seconds stops it. The counts per node show how often each node is asked. The program is read, never written.
set -u
C=$1
TOOL=/home/mtk/k3-tool/lmx
F=/tmp/k3-g1138/$C
cd "$F" || exit 2
rm -rf "$F/bin" && mkdir -p "$F/bin"
cat > "$F/count.gdb" <<'GDBEOF'
set pagination off
set confirm off
handle SIGINT stop print nopass
break l_Walk_state_slot_out_to_int_type_4797803926533613
commands
silent
printf "T %lx\n", $rsi
bt 2
continue
end
break l_Walk_state_slot_out_to_int_framed_8c7b214188b0779c
commands
silent
printf "F %lx\n", $rsi
bt 2
continue
end
break l_Walk_state_step_out_to_int_advance_c0155c48be5933d5
commands
silent
printf "A %lx\n", $rsi
bt 2
continue
end
break l_Walk_state_slot_out_to_int_path_d8728b1a1b5cc43c
commands
silent
printf "P %lx\n", $rsi
bt 2
continue
end
run
GDBEOF
gdb -batch -x "$F/count.gdb" --args "$TOOL" "$F/recipe.lm2" "$F" "$F/program.lm2" "$F/bin" > "$F/count.out" 2>&1 &
GP=$!
sleep 20
kill -INT $GP 2>/dev/null
wait $GP 2>/dev/null
echo "hits by form: $(grep -c '^T ' "$F/count.out") type, $(grep -c '^F ' "$F/count.out") framed, $(grep -c '^A ' "$F/count.out") advance, $(grep -c '^P ' "$F/count.out") path"
echo "most asked nodes (form, address, times):"
grep '^[TFAP] ' "$F/count.out" | sort | uniq -c | sort -rn | head -n 12
