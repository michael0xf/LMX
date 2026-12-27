#!/bin/sh
# From the checkout root. Rebuild the same C gateway with a different LMX application.
set -eu
out=$2
mkdir "$out"
out=$(cd "$out" && pwd -P)
here=$(cd "$(dirname "$0")" && pwd -P)
sed '/^PostMadeInside:/,$d' src/tests/post_made_inside.lm2 >"$out/family.lm2"
cat "$here/nested.lm2" >>"$out/family.lm2"
LMX_EMBEDDED_ACTIONS="$out/family.lm2" sh "$here/../../install/build.sh" "$1" "$out/build" sdk
cd "$out/build/product"
python3 -B - <<'PY'
import json
import time
import lmx

request = '''message:
    id: "family"
    expression:
        invoke:
            method: "tools/call"
            params:
                name: "sum"
'''
def read(ctx, name):
    with ctx.message(request.replace('"sum"', f'"{name}"')) as answer, answer["message"] as packet:
        assert packet["correlation"] == "family"
        with packet["expression"] as expr, expr["result"] as result:
            return json.loads(result["json"])["sum"]

with lmx.Context() as c:
    assert read(c, "start") == 0
    end = time.monotonic() + 10
    while True:
        time.sleep(0.01)
        value = read(c, "sum")
        if value or time.monotonic() >= end:
            break
    assert value == 116, value
print("PASS: mail on a later host turn, one worker, two grandchildren, 5 + (5 + 6) + 100")
PY
