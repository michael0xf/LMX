# ten.sh TOOLFOLDER TREE [N]: the kernel of TREE translated N times (10) by the tool of TOOLFOLDER (a generations/b/3 folder: lmx, lmx.lmx). Every run must exit 0 and
# give the same C (opus's judge of the builder's version: a record left in the builder's released memory shows as C that differs from run to run). WSL, through
# tools/lmx_dev/room_wsl.sh; a run takes some minutes
G=$1; K=$2/lmx-dev/kernel-3; N=${3:-10}; P=/tmp/k3-ten-$$; ulimit -s 524288; mkdir -p "$P/bin"; cp "$G/lmx" "$G/lmx.lmx" "$P/bin/"
for i in $(seq 1 "$N"); do
    mkdir -p "$P/$i"
    (cd "$P/$i" && "$P/bin/lmx" "$K/recipe.lm2" "$K" "$K/tool-program.lm2" "$P/$i" > run.txt 2>&1)
    e=$?
    echo "run $i: exit $e C $(sha256sum "$P/$i/lmx.c" 2>/dev/null | cut -c1-16)"
done
echo "distinct C: $(sha256sum "$P"/*/lmx.c 2>/dev/null | awk '{print $1}' | sort -u | wc -l) of $(ls "$P"/*/lmx.c 2>/dev/null | wc -l) written"
rm -rf "${P:?}"
