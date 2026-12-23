#!/bin/sh
# dev/k3-work/mac-haiku/tools/build_commit_tool.sh (mac-haiku, 23 December 2026): the tool of one commit, built from that commit's seed
# by the commit's own tool_from_seed_mac.sh, in an export outside the checkout (git archive). With WALK=1 the staged walk.lm2 that the
# commit keeps under dev/k3-work/mac/kernel-3 (and its staged test) is laid over the commit's lmx-dev/kernel-3 first: that is the tree
# that build/mac/genD is, the rule of mac for the route cases ("539cefe6e + mac's walk.lm2, not on main", here on the named commit).
#   sh dev/k3-work/mac-haiku/tools/build_commit_tool.sh <commit> <tag>            (WALK=1 in the environment for the walk tool)
# Output: build/mac-haiku/tool-<tag>/b/ (lmx, lmx.lmx, sources/kernel, sources/tests) and build/mac-haiku/tool-<tag>/ID.txt.
set -u
ROOT=$(pwd)
COMMIT=${1:?commit}
TAG=${2:?tag}
WALK=${WALK:-0}
SCR=/private/tmp/claude-501/s/431164140249/scratchpad
EXPORT=$SCR/export-$TAG
TOOL=$ROOT/build/mac-haiku/tool-$TAG
WINDOW=$ROOT/dev/k3-work/texts/window/window.py
# the commit's tool_from_seed_mac.sh refuses an out folder that is there already (23 December 2026), so the out folder is not made here:
# its log goes to the export folder, and is copied to the out folder when the step ends
rm -rf "$EXPORT" "$TOOL" && mkdir -p "$EXPORT" || exit 2
# the archive is written to a file first, so that a failing git is reported as such and not as a failing tar (23 December 2026)
git -C "$ROOT" archive "$COMMIT" seed lmx-dev/kernel-3 tools dev/k3-work/examples dev/k3-work/mac/mac_shim.h > "$SCR/archive-$TAG.tar" \
    || { echo "no export of $COMMIT"; exit 2; }
tar -x -f "$SCR/archive-$TAG.tar" -C "$EXPORT" || { echo "no unpacking of the export of $COMMIT"; exit 2; }
if [ "$WALK" = 1 ]; then
    git -C "$ROOT" show "$COMMIT:dev/k3-work/mac/kernel-3/kernel/walk.lm2" > "$EXPORT/lmx-dev/kernel-3/kernel/walk.lm2" \
        || { echo "no staged walk.lm2 at $COMMIT"; exit 2; }
    if git -C "$ROOT" cat-file -e "$COMMIT:dev/k3-work/mac/kernel-3/tests/group_pointer_takes_array.lm2" 2>/dev/null; then
        git -C "$ROOT" show "$COMMIT:dev/k3-work/mac/kernel-3/tests/group_pointer_takes_array.lm2" \
            > "$EXPORT/lmx-dev/kernel-3/tests/group_pointer_takes_array.lm2" || exit 2
    fi
fi
python3 -B "$WINDOW" run --jobs 1 --minutes 25 --mib 600 "mac-haiku: tool of $COMMIT ($TAG) from its seed" -- \
    sh -c "cd '$EXPORT' && sh dev/k3-work/examples/tool_from_seed_mac.sh '$TOOL'" > "$EXPORT/build.out" 2>&1 \
    || { mkdir -p "$TOOL" && cp "$EXPORT/build.out" "$TOOL/build.out"; echo "the tool step failed; see $TOOL/build.out"; exit 3; }
test -x "$TOOL/b/lmx" && test -f "$TOOL/b/lmx.lmx" || { mkdir -p "$TOOL" && cp "$EXPORT/build.out" "$TOOL/build.out"; echo "no tool or no text at $TOOL/b; see $TOOL/build.out"; exit 3; }
mkdir -p "$TOOL" && cp "$EXPORT/build.out" "$TOOL/build.out" && mkdir -p "$TOOL/b/sources" && cp -R "$EXPORT/lmx-dev/kernel-3/kernel" "$EXPORT/lmx-dev/kernel-3/tests" "$TOOL/b/sources/" \
    || { echo "no sources in $TOOL/b/sources"; exit 2; }
sha=$(shasum -a 256 "$TOOL/b/lmx") || { echo "no checksum of $TOOL/b/lmx"; exit 2; }
{
    echo "commit $COMMIT"
    echo "walk overlay (staged walk.lm2 of the commit laid over its kernel-3): $WALK"
    echo "tool sha256 ${sha%% *}"
} > "$TOOL/ID.txt" || { echo "no $TOOL/ID.txt"; exit 2; }
cat "$TOOL/ID.txt"
