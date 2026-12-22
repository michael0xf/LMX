# inside WSL: printer, reader_check and walk_check over main + my folder
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-fifth-tree; rm -rf /tmp/k3-coder-fifth-pr
[ -d $T/tests ] || git -C $R archive $(head -1 $R/dev/k3-work/fifth/BASE | tr -d '\r') tests | tar -x -C $T
printf 'printer\tprinter.lm2\tPrinterCheck\\run\t0\nwalk_check\twalk_check.lm2\tWalkCheck\\run\t0\nreader_check\treader_check.lm2\tReaderCheck\\run\t0\n' > /tmp/k3-fifth-pr.tsv
bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /home/mtk/k3-tool/lmx /tmp/k3-coder-fifth-pr --jobs 2 --table /tmp/k3-fifth-pr.tsv printer reader_check walk_check 2>&1 | grep -E "\||==="
grep -a -v ZZZZ /tmp/k3-coder-fifth-pr/printer/run.out | grep -a -B6 -A6 "another graph" | head -20 | cut -c1-160
