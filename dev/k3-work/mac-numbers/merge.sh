# three-way merge of my files (but walk.lm2 and my own tests) from BASE to HEAD, into build/mac-numbers/merge/out; my folder is not touched
B=$(head -n 1 dev/k3-work/mac-numbers/BASE); W=dev/k3-work/mac-numbers/kernel-3; M=build/mac-numbers/merge; rm -rf $M; mkdir -p $M/out
for f in $(cd $W && find . -name '*.lm2' | sed 's#^\./##' | sort); do
  git cat-file -e "${B}:lmx-dev/kernel-3/$f" 2>/dev/null || continue
  [ "$f" = kernel/walk.lm2 ] && continue
  if git diff --quiet "$B" HEAD -- "lmx-dev/kernel-3/$f"; then continue; fi
  mkdir -p "$M/out/$(dirname $f)"
  git show "${B}:lmx-dev/kernel-3/$f" > $M/base
  git show "HEAD:lmx-dev/kernel-3/$f" > $M/theirs
  cp $W/$f $M/out/$f
  git merge-file -L mine -L base -L main $M/out/$f $M/base $M/theirs; n=$?
  echo "$f: moved on main, conflicts $n"
done
