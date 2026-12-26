"""R5. Exercise live grants and withdrawals on the very next operation."""
from check_collaboration import session, span, same, tree
from check_collaboration_agent import agent, fragment


def check(exe):
    with session(exe, LMX_WWM_ROLES='agent=read,alice=edit,bob=edit') as s:
        text = 'a :[]char "утро"\nb :[]char "вечер"'
        s.create(text)

        def role(subject, level):
            s.request('root', 'setRole', path=s.path, subject=subject, role=level)

        with agent(exe, s) as ask:
            patch = dict(path=s.path, baseRevision=0, text='день', **span(text, 'утро'))
            fragment(ask('fragment', path=s.path, **span(text, 'утро')), 0, text, 'утро')
            ask('patch', error='denied', **patch)
            ask('propose', error='denied', **patch)
            s.verify(text, 0)
            role('agent', 'suggest')
            ask('patch', error='denied', **patch)
            proposal = ask('propose', **patch)
            s.verify(text, 0)
            s.editor('alice', 'reject', proposalId=proposal['proposalId'], baseRevision=0)
            role('agent', 'edit')
            changed = text.replace('утро', 'день')
            direct = ask('patch', **patch)
            assert direct['revision'] == 1, direct
            assert s.editor('bob', 'presence', baseRevision=1, caret=0)['lastAuthor'] == 'agent'
            s.verify(changed, 1)
            role('agent', 'none')
            read = dict(path=s.path, **span(changed, 'день'))
            denied = ask('fragment', error='denied', **read)
            assert 'text' not in denied and 'cells' not in denied, denied
            ask('patch', baseRevision=1, text='ночь', error='denied', **read)
            ask('watch', path=s.path, since=0, error='denied')
            assert all(row['path'] != s.path for row in ask('documents')['documents'])
            s.verify(changed, 1)
            role('agent', 'read')
            fragment(ask('fragment', **read), 1, changed, 'день')
            ask('patch', baseRevision=1, text='ночь', error='denied', **read)

        # The original handles remain open throughout. An editor may not
        # change rights. Revoking write access also blocks undo.
        s.editor('bob', 'setRole', subject='agent', role='edit', error='denied')
        edited = changed.replace('вечер', 'ночь')
        same(s.edit('alice', 1, changed, 'вечер', 'ночь'), edited, 2)
        role('alice', 'read')
        info = s.editor('alice', 'presence', baseRevision=2, caret=0)
        assert info['mask'] == 1, info
        s.edit('alice', 2, edited, 'ночь', 'сон', error='denied')
        s.editor('alice', 'undo', baseRevision=2, error='denied')
        s.verify(edited, 2)
        role('alice', 'edit')
        assert s.editor('alice', 'presence', baseRevision=2, caret=0)['mask'] == 3
        same(s.editor('alice', 'undo', baseRevision=2), changed, 3)
        s.verify(changed, 3)
        print('PASS R5 dedicated agent client, role changes, direct signature, revocation on live cursors')


if __name__ == '__main__':
    check(tree())
