# the two counts for Mix and the Commander (existing C): the whole file, then the program's own methods alone (l_lm_program__ and l_lmx_library_)
D=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/speed/path-step
for pair in "Kernel /tmp/k3-coder-fast-jm232/generations/b/3/lmx.c" "Mix /tmp/k3-speed-mixq.kKWt/out/lmx.c" "Commander /tmp/k3-coder-haiku-cmd-after2-231/out/lmx.c"; do set -- $pair
  echo "=== $1"; python3 -I $D/shares.py $2; python3 -I $D/climbs.py $2 | sed -n '/^[0-9]*$/,$p' | tail -5 | cut -c1-140; python3 -I $D/graphuse.py $2 | head -7
  echo "--- program and library methods alone"; python3 -I $D/graphuse_own.py $2 | head -7; done
