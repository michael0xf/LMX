# Timed read-only snapshot of working-tree states against the manifest (haiku, stage A).
# Reuses the helpers of intake_check.py. Writes nothing.
import datetime
import json
import os
import sys

sys.path.insert(0, 'C:/Nyasha_Planet/LMX/build2/astra-tensor-20261127/haiku/scratch')
import intake_check as ic  # noqa: E402


def main():
    man = json.load(open(ic.DELIV + '/' + ic.MAN_REL, encoding='utf-8'))
    entries = man['files'] + man['deleted']
    print('snapshot local time:', datetime.datetime.now().isoformat(timespec='seconds'))
    states = {}
    for e in entries:
        p = e['path']
        cur = ic.read(ic.ROOT + '/' + p)
        st = ic.wt_state(cur, e['before_sha256'], e.get('after_sha256'))
        states.setdefault(st, []).append(p)
    for st in sorted(states):
        print(f'{st}: {len(states[st])}')
    for st in sorted(states):
        if st == 'after':
            continue
        for p in sorted(states[st]):
            full = ic.ROOT + '/' + p
            mt = datetime.datetime.fromtimestamp(os.stat(full).st_mtime).isoformat(timespec='seconds') if os.path.exists(full) else '-'
            print(f'  {st:12s} mtime={mt} {p}')
    newest = []
    for e in entries:
        full = ic.ROOT + '/' + e['path']
        if os.path.exists(full):
            newest.append((os.stat(full).st_mtime, e['path']))
    newest.sort(reverse=True)
    print('newest 8 manifest files by mtime:')
    for ts, p in newest[:8]:
        print('  ', datetime.datetime.fromtimestamp(ts).isoformat(timespec='seconds'), p)


if __name__ == '__main__':
    main()
