#!/bin/sh
# Reviewer check (not the trial's own driver): re-hashes the raw outputs of the trial that the helper kept in WSL,
# compares them with RESULTS-OLD.tsv and RESULTS-NEW.tsv, re-derives the old-versus-new comparison, and prints the
# exact words, exit codes and main's state of every row of the old-script pass.
set -u
TAB=$(printf '\t')
W=/tmp/share-trial-helper/final
S=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/share
R=/tmp/share-trial-review
mkdir -p "$R"
echo "product sha256 (16): $(sha256sum /tmp/share-trial-helper/cases/share2/product/lmx | cut -c1-16)  recorded: baef5fbada72"
echo "share.lm2 sha256 (12): $(sha256sum "$S/share.lm2" | cut -c1-12)  recorded: d17346635ceb"
for WHICH in old new; do
  bad=0; n=0
  while IFS="$TAB" read -r id of ef; do
    [ "$of" = "n/a" ] && continue
    n=$((n+1))
    so=$(sha256sum < "$of" | cut -c1-64); se=$(sha256sum < "$ef" | cut -c1-64)
    row=$(awk -F'\t' -v k="$id" '$1==k' "$S/RESULTS-$(echo "$WHICH" | tr a-z A-Z).tsv")
    rso=$(printf '%s\n' "$row" | cut -f2); rse=$(printf '%s\n' "$row" | cut -f3)
    if [ "$so" != "$rso" ] || [ "$se" != "$rse" ]; then bad=$((bad+1)); echo "MISMATCH $WHICH $id"; fi
  done < "$W/index-$WHICH.tsv"
  echo "$WHICH pass: $n rows re-hashed from raw files, $bad mismatches with RESULTS"
done
echo "--- reviewer comparison, row by row (whole row: hashes, exit, tree, author, main after)"
awk -F'\t' 'FNR==1{f++} f==1{o[$1]=$0; order[++m]=$1; next} f==2{n[$1]=$0} END{s=0; d=0; for(i=1;i<=m;i++){id=order[i]; if(!(id in n)){print id, "no NEW row"; d++; continue} if(o[id]==n[id]){s++} else {print id, "DIFFERENT"; d++}} print "same rows:", s, "different rows:", d}' "$S/RESULTS-OLD.tsv" "$S/RESULTS-NEW.tsv"
echo "--- old-script words, one row each (stdout | stderr; CR shown as ^M)"
tail -n +2 "$S/RESULTS-OLD.tsv" | while IFS="$TAB" read -r id so se rc tree author main; do
  ix=$(awk -F'\t' -v k="$id" '$1==k' "$W/index-old.tsv")
  of=$(printf '%s\n' "$ix" | cut -f2); ef=$(printf '%s\n' "$ix" | cut -f3)
  o=$( [ -f "$of" ] && sed 's/\r/^M/g' "$of" | tr '\n' '|' ); e=$( [ -f "$ef" ] && sed 's/\r/^M/g' "$ef" | tr '\n' '|' )
  printf '%s exit=%s author=%s | OUT[%s] | ERR[%s] | MAIN[%s]\n' "$id" "$rc" "$author" "$o" "$e" "$main"
done
