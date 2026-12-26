"""End-to-end H/A/Q/R through a root with relay-only keys at each destination."""
import argparse
from contextlib import ExitStack
from pathlib import Path
import os
import shutil
import socket
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

import json
from check import Secure, line as posix_line

WINDOWS = os.name == 'nt'


def line(proc):
    if not WINDOWS:
        return posix_line(proc)
    # select on Windows handles sockets only. Bound a blocking pipe read.
    from threading import Timer
    timeout = Timer(60, proc.kill)
    timeout.start()
    try:
        data = proc.stdout.readline()
        assert data, ('process stopped or no reply', proc.args, proc.poll())
        return data
    finally:
        timeout.cancel()


def run(build, tmp, dual=False):
    exe = build / ('tree/product/lmx.exe' if WINDOWS else 'tree/product/lmx')
    client = build / 'client/lmx.exe' if WINDOWS else exe
    service = build if WINDOWS else build / 'business'
    system = {'SystemRoot': os.environ['SystemRoot']} if WINDOWS else {}
    # Plain WWM must be explicit and confined to exactly 127.0.0.1.
    for settings in [{}, dict(LMX_WWM_LOCAL='1', LMX_WWM_BIND='127.0.0.2'),
                     dict(LMX_WWM_LOCAL='1', LMX_WWM_BIND='::1'),
                     dict(LMX_WWM_LOCAL='1', LMX_WWM_BIND='localhost'),
                     dict(LMX_WWM_LOCAL='1', LMX_WWM_LINKS='other=127.0.0.2:12345/'+'x'*24)]:
        config = dict(LMX_TREE_MODE='node', LMX_WWM_SERVICE='local', LMX_WWM_TOKEN='x'*24)
        proc = sp.run([exe], env=dict(system, **config, **settings), capture_output=True, timeout=45)
        assert proc.returncode == 2 and not proc.stdout, proc
    user = ('root', 'alice', 'bob', 'reader', 'rogue')
    branches = ('desk', 'orders', 'stock')
    keys = {name: tmp / name for name in (*user, *branches)}

    def pin(who, slot, other):
        shutil.copy(keys[other]/'public', keys[who]/(str(slot)+'.pub'))

    if WINDOWS:
        # The fixture can only initialise its own new, empty working directory.
        sp.run([build/'client/test_network_keys.exe'], cwd=tmp, check=True, timeout=45)
    else:
        for folder in keys.values():
            folder.mkdir(mode=0o700)
            sp.run([exe], env=dict(LMX_MIX_MODE='keygen', LMX_MIX_KEYS=str(folder)),
                   check=True, timeout=45)
        for who in user:
            pin(who, 1, 'root')
            for name in branches:
                pin(who, 'to-'+name, name)
        for index, who in enumerate(user[1:], 2):
            pin('root', index, who)
        for name in branches:
            for index, who in enumerate((name, 'root', 'alice', 'bob', 'reader'), 1):
                pin(name, index, who)

    with ExitStack() as stack:
        def start(path, who, **config):
            proc = sp.Popen([path], cwd=tmp/who, env=dict(system, **config), stdin=sp.PIPE, stdout=sp.PIPE)
            stack.callback(Secure.stop, proc)
            return proc

        def node(name, ip, roles, **options):
            path = exe if name in ('desk', 'root') else service/name/('product/lmx.exe' if WINDOWS else 'product/lmx')
            proc = start(path, name, LMX_TREE_MODE='node', LMX_WWM_TREE='1',
                         LMX_TREE_CHANNEL=str(keys[name]), LMX_WWM_SERVICE=name,
                         LMX_TREE_ROLES=roles, LMX_WWM_BIND=ip, **options)
            return proc, int(line(proc))

        links = []
        for number, name in enumerate(branches, 2):
            ip = '127.0.0.' + str(number) if sys.platform.startswith('linux') else '127.0.0.1'
            if dual and name in ('desk', 'orders'):
                ip = '::1' if name == 'desk' else '127.0.0.1'
            _, port = node(name, ip, 'ofwwr')
            host = '[::1]' if ip == '::1' else ip
            if dual and name == 'orders':
                host = 'localhost'
            links.append(f'{name}={host}:{port}')
        address = '::1' if dual else '127.0.0.1'
        with socket.socket(socket.AF_INET6 if dual else socket.AF_INET) as reservation:
            reservation.bind((address, 0))
            reserved = str(reservation.getsockname()[1])
        root, port = node('root', address, 'owwww', LMX_WWM_LINKS=','.join(links),
                          LMX_WWM_PORT=reserved, LMX_TREE_AGENT=str(client),
                          LMX_TREE_IP=address, LMX_TREE_PORT=reserved,
                          LMX_TREE_AGENT_CHANNEL=str(keys['reader']))
        clients = {'agent': root}
        for who in user:
            clients[who] = start(client, who, LMX_TREE_MODE='admin' if who == 'root' else 'panel',
                                 LMX_TREE_IP=address, LMX_TREE_CHANNEL=str(keys[who]), LMX_TREE_PORT=str(port))

        def call(who, ident, op, *, ok=True, **params):
            p = clients[who]
            p.stdin.write(json.dumps(dict(id=ident, op=op, **params)).encode() + b"\n")
            p.stdin.flush()
            reply = json.loads(line(p))
            assert reply['ok'] is ok, (who, ident, reply)
            return reply

        for i, name in enumerate(branches):
            assert call('root', name, 'attach', target=name)['path'] == str(i)
        a = call('alice', 'open', 'open', path='0')['cursor']
        b = call('bob', 'open', 'open', path='0')['cursor']
        assert a.startswith('desk/') and b.startswith('desk/') and a != b
        patch = dict(cursor=a, remove=0, baseRevision=0, cells=['alpha'])
        first = call('alice', 'edit', 'edit', **patch)
        assert call('alice', 'edit', 'edit', **patch) == first
        assert call('bob', 'edit', 'edit', cursor=b, remove=0, baseRevision=1,
                    cells=['beta'])['cells'] == ['alpha', 'beta']
        assert call('alice', 'check', 'snapshot', cursor=a)['position'] == 2
        call('alice', 'foreign', 'snapshot', cursor=b, ok=False)
        r = call('reader', 'open', 'open', path='0')['cursor']
        denied = call('reader', 'edit', 'edit', cursor=r, baseRevision=2,
                      remove=0, cells=['discard'], ok=False)
        assert denied['error'] == 'denied'
        assert call('agent', 'readDoc', 'snapshot', path='0')['cells'] == ['alpha', 'beta']
        assert call('agent', 'tryEdit', 'edit', **patch, ok=False)['proposal']
        print('PASS child agent with its own reader keys and proposal only', flush=True)
        for who in ('root', 'rogue'):
            # The intermediary has every outgoing pin but no document rights.
            reply = call(who, 'blocked', 'snapshot', path='0', ok=False)
            assert 'cells' not in reply
        assert call('reader', 'after', 'snapshot', cursor=r)['cells'] == ['alpha', 'beta']
        print('PASS editor identities, foreign cursor, read-only client, relay-only root, stranger', flush=True)
        call('root', 'unplug', 'detach', path='0')
        call('alice', 'missing', 'snapshot', cursor=a, ok=False)
        assert call('root', 'plug', 'attach', target='desk')['path'] == '3'
        assert call('alice', 'moved', 'snapshot', cursor=a)['path'] == '3'
        assert call('bob', 'again', 'edit', cursor=b, remove=0, baseRevision=2,
                    cells=['gamma'])['cells'] == ['alpha', 'beta', 'gamma']
        for index, op in enumerate(('createOrder', 'createStock'), 1):
            row = dict(path=str(index), number='A4', sku='B7', qty=12)
            reject = call('reader', op, op, **row, ok=False)
            assert reject['error'] == 'denied', (op, reject)
            saved = call('alice', op, op, **row)
            assert saved['revision'] == 1 and call('alice', op, op, **row) == saved
            view = call('reader', 'view'+str(index), 'snapshot', path=str(index))
            assert len(view['cells']) == 1 and 'A4' in view['cells'][0]
        # A detached or misdirected neighbour must never fall back to a bearer.
        if WINDOWS:
            # Cross-slot DPAPI blobs must be refused locally.
            shutil.copyfile(keys['alice']/'to-stock.pub', keys['alice']/'to-desk.pub')
        else:
            pin('alice', 'to-desk', 'stock')
        assert not call('alice', 'wrongOwner', 'edit', cursor=a, baseRevision=3,
                        remove=0, cells=['untrusted'], ok=False)['ok']
        assert call('reader', 'unchanged', 'snapshot', cursor=r)['cells'] == ['alpha', 'beta', 'gamma']
        print('PASS detach/reattach by name, orders and stock through protected relay')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('build', type=Path)
    parser.add_argument('--dual', action='store_true', help='IPv6 root and desk, orders by host name')
    options = parser.parse_args()
    with TemporaryDirectory() as root:
        run(options.build.resolve(), Path(root), options.dual)
