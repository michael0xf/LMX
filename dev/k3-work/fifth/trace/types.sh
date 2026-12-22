#!/bin/bash
# inside WSL: the TYPEs cases and the parallel parsers over main + my folder; then the same products with LMX_POISON_FREED and under tcc -b
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-fifth-tree; A=/tmp/k3-coder-fifth-types
rm -rf $A /tmp/k3-fifth-bc; mkdir -p $A.tsv.d
printf 'types_arenas\ttypes_arenas.lm2\tTypesArenas\\run\t0\n' > $A.tsv.d/table.tsv
printf 'parser_parallel\tparser_parallel.lm2\tParserParallel\\run\t0\n' >> $A.tsv.d/table.tsv
printf 'parser_service\tparser_service.lm2\tParserServiceCheck\\run\t0\n' >> $A.tsv.d/table.tsv
grep -P '^(ownership|thread|collect_current|array_commit|mail|running_message)\t' $T/tools/lmx_dev/acceptance_cases.tsv >> $A.tsv.d/table.tsv
[ -f $R/dev/k3-work/fifth/trace/parser_parallel_reader.lm2 ] && cp $R/dev/k3-work/fifth/trace/parser_parallel_reader.lm2 $T/lmx-dev/kernel-3/tests/parser_parallel.lm2
bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /home/mtk/k3-tool/lmx $A --jobs 2 --table $A.tsv.d/table.tsv 2>&1 | grep -E "\||==="
M=$(cd $T && ls lmx-dev/kernel-3/kernel/*.lm2 lmx-dev/kernel-3/tests/*.lm2 | tr '\n' ';' | sed 's/;$//')
(cd $T && LMX_POISON_FREED=1 LMX_KERNEL_TEST_ROOT=$T LMX_KERNEL_TEST_MODULES="$M" LMX_KERNEL_TEST_CASE=types_arenas timeout 300 $A/types_arenas/product/lmx >/dev/null 2>&1; echo "poisoned types_arenas exit $?")
[ "$1" = nobc ] || bash $R/tools/lmx_dev/bounds_check_wsl.sh $T $A /tmp/k3-fifth-bc types_arenas parser_parallel parser_service ownership 2>&1 | tail -8
