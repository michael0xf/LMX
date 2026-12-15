cd /opt/apps/LMX
S=seed
F="-pipe -std=c99 -O0 -fsyntax-only -Wno-unused -w --param ggc-min-heapsize=16384 --param ggc-min-expand=20"
for f in l2_libc backend driver lmxtool l2trans; do
  out=/tmp/syn_$f.err
  extra=""; [ $f = l2trans -o $f = lmxtool ] && extra="-Dmain=l2_generated_main -Dlmx_root_launch=l2_driver_root_launch -Dlmx_root_launch_tapped=l2_driver_root_launch_tapped -Dlmx_merge_owned=l2_driver_merge_owned -Dlmx_merge_profiles_owned=l2_driver_merge_profiles_owned -Dlmx_merge_used_owned=l2_driver_merge_used_owned -Dlmx_service_post=l2_driver_service_post"
  start=$(date +%s); gcc $F $extra -I $S/headers $S/c/$f.c 2> $out; rc=$?
  echo "$f rc=$rc errors=$(grep -c ' error' $out) first: $(grep -m1 ' error' $out | cut -c1-200) ($(( $(date +%s) - start )) s)"
done
gcc $F -I $S/rt0/headers $S/rt0/driver.c 2> /tmp/syn_rt0.err; echo "rt0 driver rc=$? errors=$(grep -c ' error' /tmp/syn_rt0.err) first: $(grep -m1 ' error' /tmp/syn_rt0.err | cut -c1-200)"
