# s53l_gate.sh: one batch translation of the entry ReaderCheck\run of a clean tree for the LINUX data model (lp64, target linux), with the gate of the tree (sha, clean) and of the machine lock, so that the C can be built on WSL under AddressSanitizer and UBSan; copy of the scratch script of S53L (16 Dec 23:49); the paths S and WT are those of that day, change them.
#!/bin/bash
# window S53L: ONE translation, for the LINUX data model (lp64, target linux), of the reader_check entry of the tree, so that it can be built on WSL under AddressSanitizer and UBSan (Opus's order); no natives of mine
# usage: s53l_gate.sh WANT_SHA ; output s53l.log, s53l_batch.json
S=C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/8270bbe9-b963-4602-8e14-d1b0ec0459f2/scratchpad
WT=C:/Nyasha_Planet/worktrees/k3-reader11; PYX=C:/Nyasha_Planet/LMX/.venv/lmx-dev/Scripts/python.exe
LOCK=C:/Nyasha_Planet/LMX/build/lmx_dev/machine.lock.d
SPEC='reader_check=ReaderCheck\run'
cd $WT
WANT=$1
if [ -z "$WANT" ] || [ "$(git log -1 --format=%H | cut -c1-${#WANT})" != "$WANT" ] || [ -n "$(git status --short)" ]; then echo "TREE IS NOT $WANT OR NOT CLEAN: nothing started: $(git log -1 --format=%h) [$(git status --short | wc -l) changes]" > $S/s23/s53l.log; exit 9; fi
echo "tree ok $(git log -1 --format=%h) ($(date +%H:%M:%S))" > $S/s23/s53l.log
for try in $(seq 1 200); do
  until [ ! -d "$LOCK" ]; do sleep 4; done
  LMX_TARGET_MODEL=lp64 LMX_TARGET_OS=linux BATCH_TIMEOUT=3000 $PYX -u $S/s23/batch_net_t.py $WT s53l $S/s23/s53l_batch.json $SPEC > $S/s23/s53l_batch.log 2>&1
  rc=$?
  if grep -q "Pipeline busy" $S/s23/s53l_batch.log; then sleep 3; continue; fi
  break
done
echo "translate exit $rc ($(date +%H:%M:%S))" >> $S/s23/s53l.log
tail -8 $S/s23/s53l_batch.log | cut -c1-220 >> $S/s23/s53l.log
