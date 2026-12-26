"""Owner-selected programs. Live POSIX PTYs, a private Mix channel and two clients."""
from pathlib import Path
from shutil import copy2, which
from tempfile import TemporaryDirectory
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from check_machine import network, panel, policy


def share(doc, words, programs, suffix=''):
    text = ('message:\n    id: "exports"\n    expression:\n        share:\n'
            f'            slot2: "{words}"\n            programs:\n')
    for name, path, members in programs:
        text += ('                program:\n'
                 f'                    name: "{name}"\n'
                 f'                    path: "{path}"\n'
                 f'                    members: "{members}"\n')
    tmp = doc.with_suffix('.next')
    tmp.write_text(text + suffix, encoding='utf-8')
    tmp.replace(doc)


def test(exe, base):
    cat, wc = [str(Path(which(cmd)).resolve()) for cmd in ('cat', 'wc')]
    first = ('echo', cat, 'slot2 slot3')
    second = ('lines', wc, 'slot2')
    hidden = ('other', cat, 'slot3')
    with network(exe, base, cat) as (files, doc, config):
        with panel(exe, config) as ask:
            share(doc, 'see', [first])
            assert 'programs' not in ask('fsPlaces')
            assert not ask('termOpen', name='main', program='echo')['ok']
            share(doc, 'launch', [first, hidden, second])
            places = ask('fsPlaces')
            assert places.get('programs') == ['echo', 'lines'] and cat not in str(places), places
            for extra in ({}, dict(program='other', actor=3), dict(program=cat),
                          dict(program='echo', args=['x']), dict(program='echo', path=cat)):
                reply = ask('termOpen', name='main', **extra)
                assert not reply['ok'] and 'error' in reply, reply
            # The same session name is independent for each program.
            a, b = [ask('termOpen', name='main', program=key) for key in ('echo', 'lines')]
            assert a['ok'] and b['ok'] and a['instance'] != b['instance'], (a, b)
            echo = dict(name='main', program='echo', instance=a['instance'])
            lines = dict(name='main', program='lines', instance=b['instance'])
            assert not ask('termPoll', name='main', program='lines', instance=a['instance'])['ok']

        with panel(exe, config) as ask:
            assert ask('termOpen', **echo)['ok']
            share(doc, 'launch', [('echo', cat, 'slot3'), second])
            # A directory refresh also retires detached programs.
            assert ask('fsPlaces')['programs'] == ['lines']
            assert not ask('termPoll', **echo)['ok']
            assert ask('termPoll', **lines)['ok']
            share(doc, 'launch', [first, second])
            assert not ask('termOpen', **echo)['ok']
            assert ask('termPoll', **lines)['ok']
            share(doc, 'launch', [('lines', cat, 'slot2')])
            assert not ask('termOpen', **lines)['ok']
            print('PASS per-program membership, hidden paths, independent sessions and selective revocation')

            # No malformed or inaccessible list can select the legacy program.
            for entries, suffix in (([], ''), ([hidden], ''), ([first, first], ''),
                                    ([first], '            programs:\n'),
                                    ([('echo', 'cat', 'slot2')], ''),
                                    ([('echo', cat, 'slot2 slotx')], '')):
                share(doc, 'see launch', entries, suffix)
                assert not ask('termOpen', name='main')['ok'], entries
                assert not ask('termOpen', name='main', program='echo')['ok'], entries
            # The published tree cannot supply an executable even through
            # an external spelling, a parent link or a second hard link.
            inside = copy2(cat, files / 'cat')
            alias = base / 'alias'
            alias.symlink_to(inside)
            linked = base / 'linked'
            linked.symlink_to(files, target_is_directory=True)
            for path in (inside, alias, linked / 'cat', files / '..' / 'share' / 'cat'):
                share(doc, 'launch', [('echo', path, 'slot2')])
                refused = ask('termOpen', name='work', program='echo')
                assert not refused['ok'] and 'Cannot start' in refused['error'], refused
            separate = base / 'share-tools'
            separate.mkdir()
            copy = separate / 'cat'
            os.link(inside, copy)
            share(doc, 'launch', [('echo', copy, 'slot2')])
            assert not ask('termOpen', name='work', program='echo')['ok']
            inside.unlink()
            # A sibling with the same prefix remains eligible.
            reply = ask('termOpen', name='work', program='echo')
            assert reply['ok'] and reply['alive'], reply
            assert ask('termClose', name='work', program='echo', instance=reply['instance'])['ok']
            print('PASS exported executable and links denied, sibling directory allowed')
            policy(doc, 'launch')
            assert 'programs' not in ask('fsPlaces')
            assert not ask('termOpen', name='main', program='echo')['ok']
            legacy = ask('termOpen', name='main')
            assert legacy['ok'] and legacy['alive'], legacy
            assert ask('termClose', name='main', instance=legacy['instance'])['ok']
            print('PASS empty, invalid and duplicate lists denied, legacy program only without a list')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('Run with assertions enabled: check_programs.py TREE')
    with TemporaryDirectory() as path:
        test(Path(sys.argv[1]).resolve(), Path(path).resolve())
