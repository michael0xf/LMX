"""C3. A real Commander imports local files and exports owner snapshots."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from machine_console import ENTER, Terminal
from check_editor import TREE, ESC, F2, F4, F5, press
from check_restart import call, owner
from test_keys import commander_client, system_env


F3, BACK, CLEAR = '\033OR', '\x7f', '\025'
KEY = 'A' * 24


def conflict(term, path, source):
    # While the choice is open a second external edit invalidates the
    # first decision. Neither a refusal nor a stale confirmation may write.
    path.write_bytes(b'external-one\r\n')
    press(term, F5, 'Save Mix document')
    view = press(term, ENTER, 'D Keep disk')
    assert 'external-one' in view and 'Shared document' in view, view
    press(term, 'd', 'Kept disk')
    assert path.read_bytes() == b'external-one\r\n'
    press(term, F5, 'Save Mix document')
    press(term, ENTER, 'D Keep disk')
    path.write_bytes(b'external-two\n')
    press(term, 'm', 'external-two')
    assert path.read_bytes() == b'external-two\n'
    press(term, 'm', 'Saved to file')
    assert path.read_bytes() == source
    print('PASS external edit, keep both, repeat comparison and explicit write')


def check(exe, tree, terminal=Terminal):
    env = dict(system_env(), LMX_WWM_LOCAL='1', LMX_TREE_MODE='node', LMX_WWM_TREE='1',
               LMX_WWM_SERVICE='root', LMX_WWM_TOKEN=KEY)
    with TemporaryDirectory() as temp, owner(tree, env) as port:
        root = Path(temp)
        folder = root / 'Left'
        folder.mkdir()
        (root / 'Right').mkdir()
        (folder / 'empty.txt').touch()
        (folder / 'bad.txt').write_bytes(b'file\0tail')
        (folder / 'quotes.txt').write_bytes(b'"' * 18000)
        value = 'a :int 1\nb :int 2'
        doc = call(port, KEY, 'initial', 'create', profile='lmx', text=value, pageBytes=32)
        assert doc['ok'], doc
        term = terminal(exe, root, LMX_WWM_LOCAL='1', LMX_TREE_CLIENT=commander_client(tree),
                        LMX_TREE_TOKEN=KEY, LMX_TREE_PORT=str(port), LMX_TREE_IP='127.0.0.1')
        try:
            term.wait('empty.txt', timeout=45)
            press(term, TREE, '0   [document]')
            press(term, F5, 'Save Mix document')
            press(term, 'copy.lmx' + ENTER, 'Saved to file')
            target = folder / 'copy.lmx'
            assert target.read_bytes() == value.encode()
            conflict(term, target, value.encode())
            press(term, F3, 'Open local file')
            press(term, 'bad.txt' + ENTER, 'without NUL')
            press(term, ESC, '0   [document]')
            print('PASS canonical export and invalid input refused')
            cases = [
                ('mixed.lmx', b'\xef\xbb\xbf' + 'ветка:\r\n\tимя: "чай"  \r\n\r\n'.encode()),
                ('quotes.txt', b'"' * 18000),
                ('notes.txt', ' строка  \n\tпоследняя'.encode()),
                ('empty.txt', b''),
            ]
            for number, (name, data) in enumerate(cases, 1):
                (folder / name).write_bytes(data)
                press(term, F3, 'Open local file')
                press(term, name + ENTER, f'Edit Mix {number}')
                remote = call(port, KEY, f'peek{number}', 'snapshot', path=str(number))
                assert remote['profile'] == 'text', remote
                if remote.get('large'):
                    assert remote['bytes'] == len(data) and remote['beginByte'] == 0
                    assert remote['cells'][0].encode() == data[:remote['endByte']]
                else:
                    assert remote['cells'] == [data.decode()], remote
                press(term, ESC, 'F4 Edit document')
                press(term, F5, 'Save Mix document')
                press(term, CLEAR + 'new-' + name + ENTER, 'Saved to file')
                out = folder / ('new-' + name)
                assert out.read_bytes() == data and (folder / name).read_bytes() == data
                if not data:
                    press(term, F4, 'Edit Mix')
                    press(term, 'new text', 'new text')
                    press(term, F2, 'Saved')
                    press(term, ESC, 'F4 Edit document')
                    press(term, F5, 'Save Mix document')
                    press(term, ENTER, 'Saved to file')
                    assert out.read_bytes() == b'new text'
                    assert not (folder / name).read_bytes()
                press(term, BACK, '0   [document]')
            assert not list(folder.glob('.lmx-part-*'))
            press(term, ESC, 'empty.txt')
            print('PASS F3/F5 byte-for-byte UTF-8, BOM, LF, CRLF, trailing blanks, empty and edited text')
        finally:
            term.close()


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        raise SystemExit('usage: python3 -B tests/live_files.py COMMANDER TREE')
    check(*[Path(p).resolve() for p in sys.argv[1:]])
