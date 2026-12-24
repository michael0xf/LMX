#!/bin/sh
# final check (helper, 24 December 2026): the mended script under the VM's sh, the harness's src copy against the daily's src,
# and the hashes of the evidence. Reads only; the daily folder is read, never written.
F=/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/daily-fp
DAILY=/tmp/k3-coder-daily.OAcKIA
sh -n "$F/tools/lmx_dev/daily_wsl.sh"; echo "sh -n of the mended daily_wsl.sh: exit $?"
diff -rq "$DAILY/src" "$F/harness/src" && echo "harness/src is identical to the daily's src (diff -rq: no output)"
echo "files in harness/src: $(find "$F/harness/src" -type f | wc -l); in the daily's src: $(find "$DAILY/src" -type f | wc -l)"
cmp "$DAILY/laid1/lmx.lmx" "$F/evidence/laid1/lmx.lmx" && echo "evidence laid1/lmx.lmx is identical to the daily's laid1/lmx.lmx"
cmp "$DAILY/laid2/lmx.c" "$F/evidence/laid2/lmx.c" && echo "evidence laid2/lmx.c is identical to the daily's laid2/lmx.c"
cmp "$DAILY/laid1/lmx.c" "$F/evidence/laid1/lmx.c" && echo "evidence laid1/lmx.c is identical to the daily's laid1/lmx.c"
sha256sum "$F/evidence/laid1/lmx.c" "$F/evidence/laid2/lmx.c" "$F/harness/laid3/lmx.c" "$F/harness/laid3/lmx.lmx" "$F/harness/laid2/lmx" "$F/evidence/flat-product2/lmx.c" "$F/evidence/sim-green/page.md" "$F/evidence/sim-red/page.md"
