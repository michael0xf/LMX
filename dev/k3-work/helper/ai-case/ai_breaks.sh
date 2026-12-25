#!/bin/sh
# helper, 24 December 2026: two deliberate breaks of the author's ai.lm2, each in a copy of the scratch tree (the scratch tree itself stays
# as it is). Break repeated: field\read stops refusing a repeated field (the last one wins); expected red at check 4 (exit 16).
# Break space: a space is allowed in the id; expected red at check 11 (exit 19). Each break must change exactly one line of ai.lm2.
set -u
S=/tmp/k3-coder-helper-ai/tree
for kind in repeated space; do
    B=/tmp/k3-coder-helper-ai-break-$kind
    rm -rf "$B"
    cp -r "$S" "$B" || exit 2
    AI="$B/lmx-dev/libraries/ai/ai.lm2"
    case $kind in
        repeated) sed -i 's/if: result != 0$/if: result != 0 \&\& result = 0/' "$AI" ;;
        space) sed -i "s/ch != '-'\$/ch != '-' \&\& ch != ' '/" "$AI" ;;
    esac
    echo "== break $kind: lines changed in ai.lm2: $(diff "$S/lmx-dev/libraries/ai/ai.lm2" "$AI" | grep -c '^>')"
    diff "$S/lmx-dev/libraries/ai/ai.lm2" "$AI" | cut -c1-200
    rm -rf "/tmp/k3-coder-helper-ai-brk-$kind"
    (cd "$B" && bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$B" /tmp/k3-coder-fast-helper-ai/generations/b/3/lmx "/tmp/k3-coder-helper-ai-brk-$kind" --jobs 1 ai_message)
    echo "break $kind done: exit $?"
done
