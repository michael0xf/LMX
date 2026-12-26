"""R2. A peer's unrelated edit survives undo and redo, including a page split."""
from check_collaboration import same, session, span, tree


def check(exe):
    with session(exe) as s:
        original = 'a :[]char "дом"\nb :[]char "кот"'
        s.create(original, page_bytes=len(original.encode()) + 1)
        s.editor('alice', 'undo', baseRevision=0, error='nothingToUndo')
        first = original.replace('кот', 'рысь')
        same(s.edit('alice', 0, original, 'кот', 'рысь'), first, 1)
        both = first.replace('дом', 'длинная строка')
        same(s.edit('bob', 1, first, 'дом', 'длинная строка'), both, 2)
        bob = original.replace('дом', 'длинная строка')
        s.editor('alice', 'undo', baseRevision=1, error='staleRevision')
        s.verify(both, 2)
        undo = dict(baseRevision=2, request_id='firstUndo')
        answer = s.editor('alice', 'undo', **undo)
        same(answer, bob, 3)
        assert s.editor('alice', 'undo', **undo) == answer
        s.verify(bob, 3)
        same(s.editor('alice', 'redo', baseRevision=3), both, 4)
        same(s.editor('bob', 'undo', baseRevision=4), first, 5)
        s.verify(first, 5)
        same(s.editor('bob', 'redo', baseRevision=5), both, 6)
        s.editor('bob', 'redo', baseRevision=6, error='nothingToRedo')
        s.verify(both, 6)
        print('PASS R2 independent undo and redo, shifted ranges, stale base, exact retry')

        # Overlapping changes. The choice shown to Alice belongs only to
        # the revision she saw. A later change invalidates that choice.
        changed = both.replace('рысь', 'медведь')
        same(s.edit('bob', 6, both, 'рысь', 'медведь'), changed, 7)
        conflict = s.editor('alice', 'undo', baseRevision=7, error='overlap')
        assert conflict['revision'] == 7, conflict
        assert conflict['beginByte'] == span(changed, 'медведь')['beginByte'], conflict
        assert (conflict['before'], conflict['after'], conflict['current']) == (
            'кот', 'рысь', 'медведь'), conflict
        s.verify(changed, 7)
        other = changed.replace('длинная строка', 'сад')
        same(s.edit('bob', 7, changed, 'длинная строка', 'сад'), other, 8)
        s.editor('alice', 'undo', baseRevision=7, force=True, error='staleRevision')
        s.verify(other, 8)
        again = s.editor('alice', 'undo', baseRevision=8, error='overlap')
        assert again['beginByte'] == span(other, 'медведь')['beginByte'], again
        assert again['current'] == 'медведь', again
        chosen = other.replace('медведь', 'кот')
        same(s.editor('alice', 'undo', baseRevision=8, force=True), chosen, 9)
        s.verify(chosen, 9)
        # A new local edit branches away from the old redo queue.
        latest = chosen.replace('кот', 'заяц')
        same(s.edit('alice', 9, chosen, 'кот', 'заяц'), latest, 10)
        s.editor('alice', 'redo', baseRevision=10, error='nothingToRedo')
        s.verify(latest, 10)
        print('PASS R2 overlap report, explicit choice bound to revision and redo invalidation')


if __name__ == '__main__':
    check(tree())
