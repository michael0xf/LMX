# Read-only intake of the 27-Nov tensor delivery (haiku, ASTRA-HAIKU-TENSOR-20261127, stage A).
# Reads: the manifest, the delivered payload on disk, git base 28a57c6bf, HEAD, the working tree.
# Writes only: scratch/intake_report.json. No git index writes, no checkout, no copies into the tree.
import difflib
import hashlib
import json
import os
import subprocess
from collections import Counter

ROOT = 'C:/Nyasha_Planet/LMX'
DELIV = ROOT + '/docs/tasks/27-Nov-2026'
BASE = '28a57c6bf'
MAN_REL = 'docs/TENSOR_PATCH_MANIFEST_2026-11-27.json'
SCRATCH = ROOT + '/build2/astra-tensor-20261127/haiku/scratch'
ARCH = 'docs/tasks/27-Nov-2026/'


def sha(b):
    return None if b is None else hashlib.sha256(b).hexdigest()


def lf(b):
    return b.replace(b'\r\n', b'\n')


def crlf(b):
    return lf(b).replace(b'\n', b'\r\n')


def git_batch(refs):
    if not refs:
        return []
    inp = ''.join(r + '\n' for r in refs).encode('utf-8')
    proc = subprocess.run(['git', '-C', ROOT, '--no-optional-locks', 'cat-file', '--batch'],
                          input=inp, capture_output=True, check=True)
    data, pos, out = proc.stdout, 0, []
    for _ in refs:
        nl = data.index(b'\n', pos)
        header = data[pos:nl].decode('utf-8', 'replace')
        pos = nl + 1
        if header.endswith(' missing') or header.endswith(' ambiguous'):
            out.append(None)
            continue
        size = int(header.split()[2])
        out.append(data[pos:pos + size])
        pos += size + 1
    return out


def read(path):
    if not os.path.isfile(path):
        return None
    with open(path, 'rb') as f:
        return f.read()


def base_state(blob, before):
    if blob is None:
        return 'absent'
    if before is None:
        return 'present-unexpected'
    if sha(blob) == before:
        return 'match'
    if sha(lf(blob)) == before:
        return 'match-after-lf'
    if sha(crlf(blob)) == before:
        return 'match-after-crlf'
    return 'differs'


def wt_state(cur, before, after):
    if cur is None:
        return 'absent'
    h = sha(cur)
    if h == after:
        return 'after'
    if h == before:
        return 'before'
    if after is not None and sha(lf(cur)) == after:
        return 'after-lf-only'
    if before is not None and sha(lf(cur)) == before:
        return 'before-lf-only'
    return 'other'


def line_delta(cur, ref):
    a = lf(ref).decode('utf-8', 'replace').split('\n')
    b = lf(cur).decode('utf-8', 'replace').split('\n')
    hunks = removed = added = 0
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes():
        if tag != 'equal':
            hunks += 1
            removed += i2 - i1
            added += j2 - j1
    return [hunks, removed, added]


def top(path):
    parts = path.split('/')
    return parts[1] if len(parts) > 2 else '(docs root files)'


def kind_of(e):
    if e.get('after_sha256') is None:
        return 'deleted'
    return 'added' if e['before_sha256'] is None else 'changed'


def main():
    man = json.load(open(DELIV + '/' + MAN_REL, encoding='utf-8'))
    files, deleted = man['files'], man['deleted']
    c = man['counts']
    print('manifest keys:', sorted(man))
    print('baseline:', man['baseline'])
    print('counts:', c)
    print('entry keys (files):', dict(Counter(k for e in files for k in e)))
    print('entry keys (deleted):', dict(Counter(k for e in deleted for k in e)))
    print('kinds (files):', dict(Counter(kind_of(e) for e in files)), '| deleted entries:', len(deleted))
    print('noop (before==after):', [e['path'] for e in files if e['before_sha256'] == e['after_sha256']])
    print('duplicate paths:', [p for p, n in Counter(e['path'] for e in files + deleted).items() if n > 1])
    print('arith result = baseline + added_incl_manifest - deleted:',
          man['baseline']['files'] + c['added_including_manifest'] - c['deleted'], 'vs', c['result_files'])
    print('arith archive = changed + added_incl_manifest:', c['changed'] + c['added_including_manifest'], 'vs', c['archive_files'])
    print('arith baseline = changed + deleted + unchanged_omitted:',
          c['changed'] + c['deleted'] + c['unchanged_omitted'], 'vs', c['baseline_files'])

    payload = {}
    for dp, _, fns in os.walk(DELIV):
        for fn in fns:
            full = os.path.join(dp, fn)
            payload[os.path.relpath(full, DELIV).replace('\\', '/')] = full
    man_paths = [e['path'] for e in files]
    print('payload files:', len(payload))
    print('payload not listed in files[]:', sorted(set(payload) - set(man_paths)))
    print('files[] not in payload:', sorted(set(man_paths) - set(payload)))
    print('deleted[] present in payload:', [e['path'] for e in deleted if e['path'] in payload])

    disk = {p: read(payload[p]) for p in payload}
    bad_disk = [(e['path'], len(disk[e['path']]), e['bytes']) for e in files
                if sha(disk[e['path']]) != e['after_sha256'] or len(disk[e['path']]) != e['bytes']]
    print('payload on disk vs after/bytes mismatches:', len(bad_disk), bad_disk[:5])
    print('manifest sha256 (on disk):', sha(disk[MAN_REL]))
    print('payload files with CRLF on disk:', sum(1 for p in payload if b'\r\n' in disk[p]))

    arch_blobs = dict(zip(payload.keys(), git_batch([f'HEAD:{ARCH}{p}' for p in payload])))
    arch = Counter()
    for p in payload:
        g, d = arch_blobs[p], disk[p]
        if g is None:
            arch['missing-in-HEAD'] += 1
        elif sha(g) == sha(d):
            arch['byte-equal'] += 1
        elif sha(lf(g)) == sha(lf(d)):
            arch['eol-only-difference'] += 1
        else:
            arch['other'] += 1
    print('archive HEAD blob vs payload on disk:', dict(arch))

    entries = files + deleted
    paths = [e['path'] for e in entries]
    base_blobs = dict(zip(paths, git_batch([f'{BASE}:{p}' for p in paths])))
    head_blobs = dict(zip(paths, git_batch([f'HEAD:{p}' for p in paths])))
    wt = {p: read(ROOT + '/' + p) for p in paths}

    rows = []
    for e in entries:
        p, b, a = e['path'], e['before_sha256'], e.get('after_sha256')
        row = {'path': p, 'kind': kind_of(e),
               'base': base_state(base_blobs[p], b),
               'head': base_state(head_blobs[p], b),
               'wt': wt_state(wt[p], b, a)}
        if a is not None:
            row['payload'] = 'after' if sha(disk[p]) == a else 'DIFF'
        rows.append(row)
    for k in ('changed', 'added', 'deleted'):
        sub = [r for r in rows if r['kind'] == k]
        print(f'{k} ({len(sub)}): base={dict(Counter(r["base"] for r in sub))}')
        print(f'{" " * len(k)}  HEAD={dict(Counter(r["head"] for r in sub))}')
        print(f'{" " * len(k)}  WT  ={dict(Counter(r["wt"] for r in sub))}')
    print('payload check:', dict(Counter(r.get('payload') for r in rows)))

    st = subprocess.run(['git', '-C', ROOT, '--no-optional-locks', 'status', '--porcelain=v1', '--', 'docs'],
                        capture_output=True, text=True, encoding='utf-8', check=True).stdout.splitlines()
    status = {line[3:].strip('"'): line[:2] for line in st}
    print('git status docs:', dict(Counter(status.values())))
    man_set, del_set = set(man_paths), {e['path'] for e in deleted}
    wtM = {p for p, s in status.items() if 'M' in s}
    wtD = {p for p, s in status.items() if 'D' in s}
    wtU = {p for p, s in status.items() if s == '??'}
    m_outside = sorted(wtM - man_set - del_set)
    u_outside = sorted(wtU - man_set - {MAN_REL})
    print('WT modified outside manifest:', len(m_outside), m_outside[:60])
    print('WT deleted outside deleted[]:', sorted(wtD - del_set))
    print('WT deleted that are in deleted[]:', sorted(wtD & del_set))
    print('WT untracked outside manifest:', len(u_outside), u_outside[:30])
    print('WT untracked in manifest:', len(wtU & man_set), '| manifest manifest-file untracked:', MAN_REL in wtU)
    print('manifest entries equal to HEAD in WT (not applied):', sorted(r['path'] for r in rows if r['wt'] == 'before')[:40])

    others = [r for r in rows if r['wt'] in ('other', 'before-lf-only', 'after-lf-only')]
    print('WT deviations:', dict(Counter(r['wt'] for r in others)))
    detail = []
    for r in others:
        p = r['path']
        if r['kind'] == 'deleted':
            continue
        cur = wt[p]
        detail.append({'path': p, 'kind': r['kind'], 'wt': r['wt'],
                       'size_wt': len(cur), 'size_after': len(disk[p]),
                       'delta_vs_after_hunks_removed_added': line_delta(cur, disk[p]),
                       'delta_vs_base_hunks_removed_added': line_delta(cur, base_blobs[p]) if base_blobs[p] else None})
    for d in detail[:60]:
        print('  DEV', d)

    comp = Counter((top(e['path']), kind_of(e)) for e in entries)
    print('composition (folder, kind):', dict(sorted(comp.items())))
    ext = Counter((os.path.splitext(e['path'])[1].lower() or '(none)') for e in files)
    print('extensions (files[]):', dict(ext.most_common()))

    try:
        applied = json.load(open(SCRATCH + '/apply_check_wt.json', encoding='utf-8'))
    except Exception as ex:
        applied = {'unreadable': str(ex)}
    print('apply --check against WT:', applied.get('status'), 'errors:', len(applied.get('errors', [])))
    for err in applied.get('errors', []):
        print('  APPLY-ERR', err)

    report = {'rows': rows, 'deviations': detail, 'wt_modified_outside': m_outside,
              'wt_untracked_outside': u_outside, 'archive_vs_disk': dict(arch),
              'apply_check': applied}
    with open(SCRATCH + '/intake_report.json', 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(report, ensure_ascii=False, indent=1))
    print('report written')


if __name__ == '__main__':
    main()
