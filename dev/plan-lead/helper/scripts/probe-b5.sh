#!/bin/bash
cd /opt/apps/LMX-s5a-probe
LOCK=/opt/apps/LMX/build/lmx_dev/machine.lock.d
mkdir -p build/kernel-draft
LOG=build/kernel-draft/probe-b5.log
echo "probe waiter started $(date -u +%FT%TZ)" >> $LOG
for i in $(seq 1 720); do
  if [ ! -d "$LOCK" ]; then break; fi
  sleep 20
done
if [ -d "$LOCK" ]; then echo "GAVE UP after 4h" >> $LOG; exit 1; fi
echo "probe run starting $(date -u +%FT%TZ)" >> $LOG
/opt/apps/LMX/.venv/lmx-dev/bin/python -B lmx-dev/bootstrap/check_kernel_draft.py --config build/lmx_dev/acceptance-source-config.json --timeout 900 --profile fast --require-compiler-family tcc --target-os linux --data-model lp64 --cc /home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc --compiler-sha256 fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89 --compiler-arg=-B/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc --atomic-library /usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0 --atomic-library-sha256 d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36 --cflag=-DLMX_USE_PTHREAD_TLS=1 --ldflag=-pthread --case binding_draft >> $LOG 2>&1
echo "probe run exited rc=$? at $(date -u +%FT%TZ)" >> $LOG
grep -E "probe_b5|problems:" $LOG > build/kernel-draft/probe-b5-summary.txt 2>/dev/null
echo "DONE $(date -u +%FT%TZ)" >> $LOG
