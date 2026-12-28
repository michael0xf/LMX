# 100 rows of every kind prepared by the TinyCC-built and by the gcc-built preparation program; the folders compared (without the work of the tool). prep100.sh
R=/mnt/c/Nyasha_Planet/LMX; T=/tmp/k3-tree-opus-j228b; W=/tmp/k3-speed-p100; rm -rf "${W:?}"; mkdir -p $W
# the program as it was (TinyCC): the old script of HEAD~; the new one from the working tree
git -c safe.directory='*' -C $R show HEAD:tools/lmx_dev/prepare_program.sh > $W/prepare_program.sh
old=$(LMX_REPO=$R LMX_PREPARE_CACHE=$W/cache-old sh $W/prepare_program.sh /home/mtk/k3-tool/lmx 2>$W/old.note) || { cat $W/old.note; exit 1; }
new=$(LMX_REPO=$R LMX_PREPARE_CACHE=$W/cache-new sh $R/tools/lmx_dev/prepare_program.sh /home/mtk/k3-tool/lmx 2>$W/new.note) || { cat $W/new.note; exit 1; }
cut -c1-150 $W/old.note $W/new.note
table=$T/tools/lmx_dev/acceptance_cases.tsv
{ grep -v '^#' $table | awk -F'\t' '$5 ~ /^packages: /' | head -25; grep -v '^#' $table | awk -F'\t' '$5 ~ /start: /' | head -10; grep -v '^#' $table | awk -F'\t' '$2 ~ /^\.\.\/programs\// || $2 ~ /programs\//' | head -25; grep -v '^#' $table | awk -F'\t' '$4 ~ /^path:/' | head -10; grep -v '^#' $table | grep . | awk -F'\t' 'NR%25==0' | head -40; } | sort -u > $W/rows
echo "rows: $(wc -l < $W/rows)"; same=0; bad=0
while IFS=$(printf '\t') read -r name file entry expected note; do
  [ "$entry" = - ] && entry=; src=$T/lmx-dev/kernel-3/tests/$file; [ -f $src ] || src=$(find $T/lmx-dev/kernel-3 -path "*${file#../}" | head -1)
  pk=; case "$note" in "packages: "*";"*) pk=${note#packages: }; pk=${pk%%;*};; esac
  for k in old new; do [ $k = old ] && p=$old || p=$new; rm -rf $W/$k; LMX_CASE_PACKAGES="$pk" LMX_PREPARE=$p sh $R/tools/lmx_dev/prepare_case.sh $T/lmx-dev/kernel-3 $W/$k "$src" "$entry" > $W/$k.out 2>&1; echo $? > $W/$k.code
    [ -f $W/$k.packages ] && cp $W/$k.packages $W/$k/.packages; done
  if [ "$(cat $W/old.code)" = "$(cat $W/new.code)" ] && diff -r <(cd $W/old 2>/dev/null && find . -type f | sort | xargs sha256sum) <(cd $W/new 2>/dev/null && find . -type f | sort | xargs sha256sum) >/dev/null && cmp -s <(sed "s#$W/old#X#g" $W/old.out) <(sed "s#$W/new#X#g" $W/new.out); then same=$((same+1)); else bad=$((bad+1)); echo "differs: $name codes $(cat $W/old.code) $(cat $W/new.code)"; fi
done < $W/rows
echo "same $same differ $bad"; rm -rf "${W:?}"
