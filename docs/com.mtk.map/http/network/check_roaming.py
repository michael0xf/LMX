"""Keep one panel running while a journalled owner moves from IPv4 to IPv6."""
import json
from pathlib import Path
import shutil
import socket
from subprocess import PIPE, Popen, run
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep

from check import Secure
from check_restart import owner


def check(exe, tmp):
    families = {entry[0] for entry in socket.getaddrinfo('localhost', 0, 0, socket.SOCK_STREAM)}
    assert {socket.AF_INET, socket.AF_INET6} <= families, 'localhost must resolve to IPv4 and IPv6'
    journal, data, node, user = (tmp/n for n in ('journal', 'data', 'node', 'user'))
    for folder in (journal, data, node, user):
        folder.mkdir(mode=0o700)
    for keys in (node, user):
        run([exe], env=dict(LMX_MIX_MODE='keygen', LMX_MIX_KEYS=str(keys)), check=True, timeout=45)
    shutil.copy(node/'public', node/'1.pub')
    shutil.copy(user/'public', node/'2.pub')
    shutil.copy(node/'public', user/'1.pub')
    env = dict(LMX_WWM_SERVICE='desk', LMX_TREE_MODE='node', LMX_WWM_TREE='1',
               LMX_TREE_CHANNEL=str(node), LMX_TREE_ROLES='ow---',
               LMX_TREE_JOURNAL_KEYS=str(journal), LMX_TREE_JOURNAL_DATA=str(data))
    run([exe], env=dict(env, LMX_TREE_MODE='journal-init'), check=True, timeout=45)
    client = None
    try:
        with owner(exe, dict(env, LMX_WWM_BIND='127.0.0.1')) as port:
            client = Popen([exe], env=dict(LMX_TREE_MODE='panel', LMX_TREE_CHANNEL=str(user),
                                           LMX_TREE_IP='localhost', LMX_TREE_PORT=str(port)),
                           stdin=PIPE, stdout=PIPE)
            # Same byte-for-byte edit, same process and cursor throughout.
            opened = send(client, dict(id='first', op='open'))
            patch = dict(id='edit', op='edit', cursor=opened['cursor'],
                         baseRevision=0, cells=['one'], remove=0)
            receipt = send(client, patch)
            assert receipt['ok'] and receipt['revision'] == 1, receipt
        started = monotonic()
        assert not send(client, patch)['ok']
        print('IPv4 owner offline, waiting one minute', flush=True)
        sleep(max(0, 60 - (monotonic() - started)))
        assert not send(client, patch)['ok']
        with owner(exe, dict(env, LMX_WWM_BIND='::1', LMX_WWM_PORT=str(port))) as rebound:
            assert rebound == port and send(client, patch) == receipt
            assert send(client, dict(patch, cells=['two']))['error'] == 'idConflict'
            view = send(client, dict(id='view', op='snapshot', cursor=opened['cursor']))
            assert view['revision'] == 1 and view['cells'] == ['one'] and view['position'] == 1, view
            print('PASS localhost, IPv4 to IPv6 after 60 seconds, live panel and exactly one edit')
    finally:
        Secure.stop(client)


def send(client, message):
    client.stdin.write(json.dumps(message, separators=(',', ':')).encode() + b'\n')
    client.stdin.flush()
    return json.loads(Secure.line(client))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    with TemporaryDirectory() as folder:
        check(Path(sys.argv[1]).resolve(), Path(folder))
