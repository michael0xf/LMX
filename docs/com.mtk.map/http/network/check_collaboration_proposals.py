"""R4. A human resolves one agent proposal against the current document."""
from check_collaboration import same, session, span, tree


def check(exe):
    with session(exe, LMX_WWM_ROLES='agent=suggest,alice=edit,bob=edit') as s:
        text = 'a :[]char "верх"\nb :[]char "низ"'
        s.create(text)

        def offer(rev, source, old, new):
            params = dict(path=s.path, baseRevision=rev, text=new, **span(source, old))
            tag = s.fresh()
            response = s.request('agent', 'propose', request_id=tag, **params)
            assert s.request('agent', 'propose', request_id=tag, **params) == response
            assert type(response['proposalId']) is int, response
            s.verify(source, rev)
            return response['proposalId']

        def see(who, rev, number, stale):
            frame = s.editor(who, 'presence', baseRevision=rev, caret=0)
            row = frame['proposal']
            assert row['proposalId'] == number and row['author'] == 'agent', row
            assert row['stale'] is stale, row
            return row

        rejected = offer(0, text, 'низ', 'первый')
        row = see('alice', 0, rejected, False)
        assert row['before'] == 'низ' and row['after'] == 'первый', row
        s.editor('alice', 'reject', baseRevision=0, proposalId=rejected)
        s.editor('bob', 'accept', baseRevision=0, proposalId=rejected, error='unknownProposal')
        s.verify(text, 0)

        number = offer(0, text, 'низ', 'второй')
        assert number != rejected
        longer = text.replace('верх', 'начало первой строки')
        same(s.edit('alice', 0, text, 'верх', 'начало первой строки'), longer, 1)
        row = see('bob', 1, number, False)
        assert all(row[k] == v for k, v in span(longer, 'низ').items()), row
        wanted = longer.replace('низ', 'второй')
        s.editor('bob', 'accept', baseRevision=0, proposalId=number, error='staleRevision')
        s.verify(longer, 1)
        accept = dict(baseRevision=1, proposalId=number, request_id='decision')
        result = s.editor('bob', 'accept', **accept)
        same(result, wanted, 2)
        assert s.editor('bob', 'accept', **accept) == result
        assert s.editor('alice', 'presence', baseRevision=2, caret=0)['lastAuthor'] == 'agent'
        s.verify(wanted, 2)
        same(s.editor('bob', 'undo', baseRevision=2), longer, 3)
        s.verify(longer, 3)

        stale = offer(3, longer, 'низ', 'третий')
        changed = longer.replace('низ', 'своя правка')
        same(s.edit('bob', 3, longer, 'низ', 'своя правка'), changed, 4)
        see('alice', 4, stale, True)
        s.editor('alice', 'accept', baseRevision=4, proposalId=stale, error='staleProposal')
        s.verify(changed, 4)
        s.editor('alice', 'reject', baseRevision=4, proposalId=stale)
        s.verify(changed, 4)
        print('PASS R4 proposal, reject, shift, accept once, author, undo and overlap protection')


if __name__ == '__main__':
    check(tree())
