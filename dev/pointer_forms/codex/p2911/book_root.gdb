# Win64. On entry to lmx_graph_block, argument 7 points to the output LmxWalkValue.
# Its present, kind and number fields are at offsets 0, 4 and 24 in headers/l2src/lmx.lm1.h.
set pagination off
set confirm off
break *lmx_graph_run
run
set $parent = *(unsigned long long*)$rdx
printf "BOOK-R0 root-parent-null=%d\n", $parent == 0
delete 1
break *lmx_graph_block
continue
set $place = *(unsigned long long*)($rsp+56)
set $requested = *(int*)($rsp+48)
printf "BOOK-R0 block-from=%lld mode=%d\n", $r9, $requested
delete 2
finish
printf "BOOK-R0 block-status=%d present=%d kind=%d int=%d\n", $eax, *(int*)$place, *(int*)($place+4), *(int*)($place+24)
continue
