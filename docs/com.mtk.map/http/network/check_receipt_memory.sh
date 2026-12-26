#!/bin/sh
# Simulate a failure of the last allocation after both larger indexes exist.
# Only this temporary owner sees the replacement. Production has no fault switch.
set -eu
[ "$#" = 1 ] || { echo 'Usage: sh check_receipt_memory.sh TOOL' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd -P)
secure=$here/../shared/secure
source=$here/../../../../lmx-dev/libraries/wwm/checkpoint.lm2
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
# The first growth leaves flags null. The identical retry can allocate again.
sed -e '/^    Policy:$/a\
        failedOnce :int 0' \
    -e '/^                flags := .*c\.calloc(n 1U)/c\
                if: Policy\\failedOnce\
                    flags := (cast: (@byte) c.calloc(n 1U))\
                else:\
                    Policy\\failedOnce := 1' "$source" > "$out/checkpoint.lm2"
sh "$secure/build.sh" "$1" "$out/tree" "$here/program.lm2" "$here/tree.lm2" \
    "$here/channel.lm2" "$here/port.lm2" "$here/journal.lm2" "$here/share/policy.lm2" \
    "$secure/guard.lm2" "$secure/registry.lm2" "$secure/shared.lm2" \
    "$secure/vault.lm2" "$secure/keys.lm2" "$secure/link.lm2" "$out/checkpoint.lm2"
cd "$here"
python3 -B - "$out/tree/product/lmx" <<'PY'
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from check_collaboration import session, tree

exe = tree()
with TemporaryDirectory() as work:
    keys, data = Path(work)/'keys', Path(work)/'data'
    for directory in (keys, data):
        directory.mkdir(mode=0o700)
    journal = dict(LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data))
    run([exe], env=dict(journal, LMX_TREE_MODE='journal-init'), check=True, timeout=30)
    with session(exe, **journal) as s:
        doc = s.request('root', 'create', cells=['first'], request_id='old')
        before = s.request('root', 'receiptStatus')
        grow = dict(slots=8192, request_id='more')
        failure = s.request('root', 'reserveReceipts', error='receiptMemory', **grow)
        assert 'memory' in failure['message']
        assert before == s.request('root', 'receiptStatus')
        assert s.request('root', 'create', cells=['first'], request_id='old') == doc
        assert s.request('root', 'reserveReceipts', **grow)['slots'] == 8192
        assert s.request('root', 'receiptStatus')['used'] == 2
        assert s.request('root', 'create', cells=['second'], request_id='new')['path'] == '1'
        print('PASS failed index allocation kept all receipts, same owner accepted exact retry')
PY
