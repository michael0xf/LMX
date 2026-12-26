"""R6. Inspect both old and new revisions after a restore."""
import os
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from check_collaboration import same, session, span, tree
from test_keys import system_env


def check(exe, scratch):
    keys, data = scratch / 'keys', scratch / 'data'
    if os.name != 'nt':
        for folder in (keys, data):
            folder.mkdir(mode=0o700)
    journal = dict(LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data),
                   LMX_TREE_COMPACT='5')
    run([exe], env=dict(system_env(), LMX_TREE_MODE='journal-init', **journal),
        check=True, timeout=30)
    with session(exe, **journal) as s:
        initial = 'a :[]char "утро"\nb :[]char "вечер"'
        s.create(initial)
        origin = s.editor('bob', 'version', revision=0)
        assert origin['text'] == initial and origin['author'] == '' and origin['time'] == 0, origin
        first = initial.replace('утро', 'день')
        second = first.replace('вечер', 'ночь')
        same(s.edit('alice', 0, initial, 'утро', 'день'), first, 1)
        same(s.edit('bob', 1, first, 'вечер', 'ночь'), second, 2)
        rows = s.editor('alice', 'revisions', skip=0, limit=2)['revisions']
        assert [r['revision'] for r in rows] == [2, 1], rows
        assert s.editor('bob', 'revisions', skip=1, limit=1)['revisions'] == rows[1:]
        for r, author, old, new in zip(rows, ('bob', 'alice'), ('вечер', 'утро'), ('ночь', 'день')):
            assert r['author'] == author and r['time'] > 0, r
            assert r['beginByte'] == span(first if author == 'bob' else initial, old)['beginByte'], r
            assert (r['removed'], r['added']) == (len(old.encode()), len(new.encode())), r
        assert rows[0]['time'] >= rows[1]['time']
        s.editor('alice', 'restore', baseRevision=1, revision=1, error='staleRevision')
        s.verify(second, 2)
        restore = dict(baseRevision=2, revision=1, request_id='restore')
        restored = s.editor('alice', 'restore', **restore)
        same(restored, first, 3)
        assert s.editor('alice', 'restore', **restore) == restored
        s.verify(first, 3)
        recent = s.editor('bob', 'revisions', skip=0, limit=10)['revisions']
        assert recent[1:3] == rows and recent[0]['revision'] == 3, recent
        assert len(recent) == 4 and recent[-1]['revision'] == 0, recent
        assert recent[0]['author'] == 'alice', recent
    # Reopen the compacted journal and use the original handles and receipt.
    with session(exe, **journal) as again:
        again.serial, again.cursors = s.serial, s.cursors
        assert again.editor('alice', 'restore', **restore) == restored
        assert again.editor('bob', 'revisions', skip=0, limit=10)['revisions'] == recent
        for row, expected in zip(recent, (first, second, first, initial)):
            historic = again.editor('bob', 'version', revision=row['revision'])
            assert historic['text'] == expected, historic
            assert all(historic[k] == row[k] for k in ('revision', 'author', 'time')), historic
        again.verify(first, 3)
        print('PASS R6 history pages, authors, times, byte counts, restore and restart')


def large(exe, scratch):
    """The combined deltas exceed a vault row, single statements still fit."""
    keys, data = scratch / 'keys', scratch / 'data'
    if os.name != 'nt':
        for folder in (keys, data):
            folder.mkdir(mode=0o700)
    journal = dict(LMX_TREE_JOURNAL_KEYS=str(keys), LMX_TREE_JOURNAL_DATA=str(data),
                   LMX_TREE_COMPACT='8')
    run([exe], env=dict(system_env(), LMX_TREE_MODE='journal-init', **journal),
        check=True, timeout=30)
    original = 'a :[]char "' + 'x' * 4000 + '"'
    text = original
    with session(exe, **journal) as s:
        s.create(text, page_bytes=8192)
        for rev in range(72):
            before, after = ('x', 'y') if rev % 2 == 0 else ('y', 'x')
            saved = s.edit('alice', rev, text, before * 4000, after * 4000)
            text = text.replace(before * 4000, after * 4000)
            same(saved, text, rev + 1)
    with session(exe, **journal) as r:
        r.serial, r.cursors = s.serial, s.cursors
        r.verify(original, 72)
        assert r.editor('bob', 'version', revision=1)['text'] == original.replace('x', 'y')
        assert r.editor('alice', 'version', revision=0)['text'] == original
        print('PASS history larger than one checkpoint row survives restart')


if __name__ == '__main__':
    with TemporaryDirectory() as temp:
        check(tree(), Path(temp))
    with TemporaryDirectory() as temp:
        large(tree(), Path(temp))
