"""Round-trip unparsed UTF-8, exact byte replacements and checkpoint recovery."""
import os
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from check_collaboration import session, tree, same
from test_keys import system_env


def check(exe, folder):
    keys, data = folder / 'keys', folder / 'data'
    if os.name != 'nt':
        for item in keys, data:
            item.mkdir(mode=0o700)
    journal = dict(LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data),
                   LMX_TREE_COMPACT='4')
    run([exe], env=dict(system_env(), LMX_TREE_MODE='journal-init', **journal),
        check=True, timeout=30)
    texts = ('', '\n', '\r\n', '\ufeff# Hello\r\n  \tЯ😀\n\n',
             'q :[]char "недописано\r\n\t  ', 'a :int 7\n', 'x' * 32763)
    paths = []
    with session(exe, **journal) as owner:
        for text in texts:
            doc = owner.request('root', 'create', profile='text', text=text)
            assert doc['profile'] == 'text' and doc['cells'] == [text], doc
            paths.append(doc['path'])
        source = texts[3]
        owner.path = paths[3]
        cursor = owner.request('bob', 'open', path=owner.path)['cursor']
        owner.cursors['bob'] = cursor
        expected = source.replace('Hello', 'Olá')
        changed = owner.edit('bob', 0, source, 'Hello', 'Olá')
        same(changed, expected, 1)
        assert changed['cells'] == [expected]
        same(owner.editor('bob', 'undo', baseRevision=1), source, 2)
        same(owner.editor('bob', 'redo', baseRevision=2), expected, 3)
    with session(exe, **journal) as resumed:
        resumed.serial = owner.serial
        for i, path in enumerate(paths):
            text = expected if i == 3 else texts[i]
            doc = resumed.request('root', 'snapshot', path=path)
            assert doc['profile'] == 'text' and doc['cells'] == [text]
            assert doc['cells'][0].encode() == text.encode()
        print('PASS plain text, BOM, LF, CRLF, spaces, empty and 32763 bytes, edit, undo, redo, restart')


if __name__ == '__main__':
    with TemporaryDirectory() as temp:
        check(tree(), Path(temp))
