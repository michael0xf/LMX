set -e
rm -rf /tmp/k3-sonnet-census-tree2 /tmp/k3-haiku-census-sonnet2
mkdir -p /tmp/k3-sonnet-census-tree2 && (cd /mnt/c/Nyasha_Planet/LMX && git archive HEAD lmx-dev tools third_party/sljit third_party/lmx_c99_compact/vendor | tar -x -C /tmp/k3-sonnet-census-tree2)
sh /mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/8270bbe9-b963-4602-8e14-d1b0ec0459f2/scratchpad/s23/census/l1/census_build.sh sonnet2 /tmp/k3-sonnet-census-tree2
bash /mnt/c/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/8270bbe9-b963-4602-8e14-d1b0ec0459f2/scratchpad/s23/census/l1/again.sh
