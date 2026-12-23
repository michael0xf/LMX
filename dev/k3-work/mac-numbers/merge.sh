# Three-way merge of my files with a new main, aside: the result goes to build/mac-numbers/merge/out, my folder is not touched.
#   bash dev/k3-work/mac-numbers/merge.sh [<commit of main; HEAD>]
# BASE: the commit of main that all my kernel files stand on. After a clean merge: copy merge/out into kernel-3/ and write the
# commit into BASE.
set -u
N=${1:-HEAD}; F=dev/k3-work/mac-numbers; W=$F/kernel-3; M=build/mac-numbers/merge; rm -rf $M; mkdir -p $M/out
B=$(sed -n 1p $F/BASE)
for f in $(cd $W && find . -name '*.lm2' | sed 's#^\./##' | sort); do
  git cat-file -e "${B}:lmx-dev/kernel-3/$f" 2>/dev/null || continue
  git diff --quiet "$B" "$N" -- "lmx-dev/kernel-3/$f" && continue
  mkdir -p "$M/out/$(dirname $f)"
  git show "${B}:lmx-dev/kernel-3/$f" > $M/base; git show "${N}:lmx-dev/kernel-3/$f" > $M/theirs; cp $W/$f $M/out/$f
  git merge-file -L mine -L base -L main $M/out/$f $M/base $M/theirs; n=$?; [ $n = 0 ] || echo "$f: conflicts $n"
done
echo "merged aside in $M/out"
