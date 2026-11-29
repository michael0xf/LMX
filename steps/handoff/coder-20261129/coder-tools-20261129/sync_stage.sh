#!/bin/bash
# coder: bring a private stage's input listing and tests to the tree's state (inputs.list, inputs.sha256,
# tests/full-suite.tsv, every file of tests/graph and tests/dyn), then verify the stage against the tree's manifest by
# the stage's own tool. Nothing is removed from the stage.
#   bash sync_stage.sh STAGE TAG
CF=C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01
T=C:/Nyasha_Planet/LMX/selfbuild
S=$1; TAG=$2
TOOL=$S/$TAG-tool01/lmxtool-tool.exe
mkdir -p $S/tests/graph $S/tests/dyn
for rel in inputs.list inputs.sha256 tests/full-suite.tsv; do
    if ! cmp -s $T/$rel $S/$rel; then cp $T/$rel $S/$rel; echo "put $rel"; fi
done
put=0
for f in $T/tests/graph/* $T/tests/dyn/*; do
    rel=${f#$T/}
    if [ -f "$f" ]; then
        if ! cmp -s "$f" "$S/$rel"; then cp "$f" "$S/$rel"; put=$((put+1)); fi
    fi
done
echo "test files put: $put"
( cd $S && "$TOOL" 0 entry 0 -- verify $T/inputs.sha256 $S > $S/sync-verify.log 2>&1; echo "verify stage against the tree manifest: exit $? | $(tail -n 1 $S/sync-verify.log | cut -c1-160)" )
