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

# The same []char result, first with a []char input, then with @char.
# Both runs exercise direct, local mailbox and peer mailbox calls.
mkdir "$2/control-src"
cp "$D/program-array.lm2" "$2/control-src/"
sed 's/^        x :@char$/        x :[]char/' "$D/array_reply.lm2" > "$2/control-src/array_reply.lm2"
APPLICATION_ROOT=$(cd "$2/control-src" && pwd) MODULES=array_reply.lm2 PROGRAM=program-array.lm2 \
    sh "$build" "$1" "$2/control"
(cd "$2/control" && ./product/lmx)
echo "[]char to []char: direct, local and peer replies match"

MODULES="$D/array_reply.lm2" PROGRAM="$D/program-array.lm2" sh "$build" "$1" "$2/array"
status=0
(cd "$2/array" && ./product/lmx) > "$2/array.log" 2>&1 || status=$?
[ "$status" = 2 ] || { echo "expected both array replies to be undelivered on 218, got $status" >&2; exit 1; }
reason='it was made, but a value of its TYPE is not carried by a letter yet'
[ "$(grep -Fc "$reason" "$2/array.log")" = 2 ] || { cat "$2/array.log" >&2; exit 1; }
echo "@char to []char: direct call succeeds, both replies refused on 218"
