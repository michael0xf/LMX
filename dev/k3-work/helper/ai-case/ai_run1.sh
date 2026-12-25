#!/bin/sh
# helper, 24 December 2026: the acceptance case ai_message by the fixed-point tool of the scratch tree (generation 3 of the fast check, the tool
# of the acceptance). One case; the default way (long), as the daily cycle runs. Output: /tmp/k3-coder-helper-ai-run1/.
set -u
T=/tmp/k3-coder-helper-ai/tree
TOOL=/tmp/k3-coder-fast-helper-ai/generations/b/3/lmx
cd "$T" || exit 2
ls -la "$TOOL" "$TOOL.lmx" 2>&1 | cut -c1-140
bash tools/lmx_dev/acceptance_by_tool_wsl.sh "$T" "$TOOL" /tmp/k3-coder-helper-ai-run1 --jobs 1 ai_message
echo "ai case exit $?"
