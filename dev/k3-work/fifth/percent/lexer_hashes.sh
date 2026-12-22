# usage: sh lexer_hashes.sh  (inside WSL): the hashes of the changed fixtures into /tmp/k3-fifth-lex/run.out
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-fifth-lex/tree
rm -rf /tmp/k3-fifth-lex /tmp/k3-coder-fifth-lex; mkdir -p $T || exit 2
git -C $R archive origin/main lmx-dev tests tools | tar -x -C $T || exit 2
cd $T && patch -p1 -s < $R/dev/k3-work/fifth/percent/fixtures.patch || exit 3
python3 -I $R/dev/k3-work/fifth/percent/lexer_print.py $T || exit 4
printf 'lexer\tlexer.lm2\tLexerCheck\\run\t0\n' > /tmp/k3-fifth-lex/table.tsv
bash $T/tools/lmx_dev/acceptance_by_tool_wsl.sh $T /home/mtk/k3-tool/lmx /tmp/k3-coder-fifth-lex --jobs 1 --table /tmp/k3-fifth-lex/table.tsv lexer 2>&1 | grep -E "lexer|==="
cat /tmp/k3-coder-fifth-lex/lexer/run.out > /tmp/k3-fifth-lex/run.out
