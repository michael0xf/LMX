#!/bin/sh
# From the repository root: sh docs/runtime_server/agent/b2-check/check.sh TOOL NEW_DIRECTORY
set -eu
[ "$#" = 2 ] && [ ! -e "$2" ] || { echo "usage: check.sh TOOL NEW_DIRECTORY" >&2; exit 2; }
D=docs/runtime_server/agent/b2-check
build=docs/com.mtk.map/http/app/check/build.sh
mkdir -p "$2"
MODULES="$D/typed_mail.lm2" PROGRAM="$D/program-mail.lm2" sh "$build" "$1" "$2/mail"
(cd "$2/mail" && ./product/lmx)
MODULES="$D/text_reply.lm2" PROGRAM="$D/program-text.lm2" sh "$build" "$1" "$2/text"
(cd "$2/text" && ./product/lmx) > "$2/text.log" 2>&1
grep -F 'its result is an address, which is nothing in another Thread' "$2/text.log"
echo "typed mail: seven replies or exits, and the pointer-result refusal"
