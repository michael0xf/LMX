# inside WSL: reader_check over main + my folder; prints the own cases that differ
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-fifth-tree; A=/tmp/k3-coder-fifth-rc
rm -rf $A; [ -d $T/tests ] || git -C $R archive $(head -1 $R/dev/k3-work/fifth/BASE | tr -d '\r') tests | tar -x -C $T
printf 'reader_check\treader_check.lm2\tReaderCheck\\run\t0\n' > /tmp/k3-fifth-rc.tsv
bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /home/mtk/k3-tool/lmx $A --jobs 1 --table /tmp/k3-fifth-rc.tsv reader_check 2>&1 | grep -E "reader_check|==="
grep -a "wrong\|equal" $A/reader_check/run.out | tail -6 | cut -c1-150
