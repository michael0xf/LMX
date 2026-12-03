# Inspect the pure DATA immediately before its first dump. Leave execution to graph check.
set pagination off
set confirm off
break *lmx_graph_dump_marked
run
set $graph = (void *)$rcx
set $file = (void *)$rdx
set $data = (void*)lmx_graph_get_in($graph,$file,(unsigned long long)0)
set $empty = (void*)lmx_graph_get_in($graph,$data,(unsigned long long)0)
set $zero = (void*)lmx_graph_get_in($graph,$data,(unsigned long long)1)
set $seven = (void*)lmx_graph_get_in($graph,$data,(unsigned long long)2)
set $const_rec = (void*)lmx_graph_get_in($graph,$data,(unsigned long long)3)
set $fixed = (void*)lmx_graph_get_in($graph,$const_rec,(unsigned long long)0)
printf "BOOK-PURE data_kind=%d const_kind=%d leaf_kinds=%d,%d,%d,%d\n", (int)lmx_graph_kind($graph,$data), (int)lmx_graph_kind($graph,$const_rec), (int)lmx_graph_kind($graph,$empty), (int)lmx_graph_kind($graph,$zero), (int)lmx_graph_kind($graph,$seven), (int)lmx_graph_kind($graph,$fixed)
set $temp = (void**)calloc(8,8)
set $s0 = (int)lmx_graph_leaf_read($graph,$empty,$temp,$temp+1)
set $s1 = (int)lmx_graph_leaf_read($graph,$zero,$temp+2,$temp+3)
set $s2 = (int)lmx_graph_leaf_read($graph,$seven,$temp+4,$temp+5)
set $s3 = (int)lmx_graph_leaf_read($graph,$fixed,$temp+6,$temp+7)
printf "BOOK-PURE reads=%d,%d,%d,%d widths=%llu,%llu,%llu,%llu\n", $s0,$s1,$s2,$s3,$temp[1],$temp[3],$temp[5],$temp[7]
set $base = (void*)lmx_types_absent_of($temp[0])
printf "BOOK-PURE distinct=%d matching_uninit_base=%d one_value_type=%d payloads=%d,%d,%d\n", $temp[0] != $temp[2], $base == $temp[2], $temp[2] == $temp[4] && $temp[4] == $temp[6], *(int*)$zero,*(int*)$seven,*(int*)$fixed
call (void)free($temp)
delete 1
continue
