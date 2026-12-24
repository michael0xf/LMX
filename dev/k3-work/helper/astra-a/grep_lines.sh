#!/bin/sh
# Read-only search of the archived tree of main dc29fac81 (own extraction, helper astra-a, 24 December 2026).
cd /tmp/k3-helper-astra-a/tree || exit 2
echo dc29fac816175f00ca031c12dc2e91a237c1efc8 > .k3-work
echo "== .k3-work: $(cat .k3-work)"
echo "== review files present"
ls -l lmx-dev/review/astra/24-Dec-2026/replay.py lmx-dev/review/astra/23-Dec-2026/replay.py tools/lmx_dev/catalogue.py tools/lmx_dev/room_wsl_q.sh
echo "== index_text_to_int anywhere under lmx-dev/kernel-3"
grep -rnF 'index_text_to_int' lmx-dev/kernel-3
echo "== told in catalogue.lm2 and tool.lm2"
grep -nE '(^|[^a-z_])told([^a-z_]|$)' lmx-dev/kernel-3/kernel/catalogue.lm2 lmx-dev/kernel-3/kernel/tool.lm2
echo "== line counts"
wc -l lmx-dev/kernel-3/kernel/tool.lm2 lmx-dev/kernel-3/kernel/catalogue.lm2
