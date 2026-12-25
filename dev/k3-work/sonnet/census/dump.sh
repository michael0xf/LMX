set -e
rm -rf /tmp/k3-sonnet-census-tree2 /tmp/k3-haiku-census-sonnet2
cp -a /tmp/k3-sonnet-census-tree /tmp/k3-sonnet-census-tree2
sh /mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/8270bbe9-b963-4602-8e14-d1b0ec0459f2/scratchpad/s23/census/l1/census_build.sh sonnet2 /tmp/k3-sonnet-census-tree2
mkdir -p /tmp/k3-sonnet-census-l1
n=0
for d in /tmp/k3-sonnet-census-corpus/*/; do
    c=$(basename $d); case $c in kernel_*) continue ;; esac
    [ -f $d/aug.lm2 ] || continue
    n=$((n + 1)); [ $((n % 4)) = 1 ] || continue
    (cd $d && LMX_CENSUS_PROGRAM=$d/aug.lm2 LMX_CENSUS_L1=1 timeout 300 /tmp/k3-haiku-census-sonnet2/product/lmx > /tmp/k3-sonnet-census-l1/$c.l1 2>/dev/null) || echo "$c exit $?"
done
echo "dumped $(ls /tmp/k3-sonnet-census-l1 | wc -l)"
