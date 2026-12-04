# Read-only details for stage A (haiku): missing entries, the six working-tree deviations, extra untracked files.
import difflib
import hashlib
import json
import os
import subprocess

ROOT = 'C:/Nyasha_Planet/LMX'
DELIV = ROOT + '/docs/tasks/27-Nov-2026'
BASE = '28a57c6bf'
MAN_REL = 'docs/TENSOR_PATCH_MANIFEST_2026-11-27.json'


def sha(b):
    return None if b is None else hashlib.sha256(b).hexdigest()


def read(p):
    if not os.path.isfile(p):
        return None
    with open(p, 'rb') as f:
        return f.read()


def git(*args):
    return subprocess.run(['git', '-C', ROOT, '--no-optional-locks'] + list(args),
                          capture_output=True, check=True).stdout


def main():
    man = json.load(open(DELIV + '/' + MAN_REL, encoding='utf-8'))
    files = man['files']
    print('== A. manifest entries missing in WT or base')
    for e in files:
        p = e['path']
        if read(ROOT + '/' + p) is None:
            base_has = subprocess.run(['git', '-C', ROOT, '--no-optional-locks', 'cat-file', '-e',
                                       f'{BASE}:{p}'], capture_output=True).returncode == 0
            print('  MISSING-IN-WT', 'kind=' + ('added' if e['before_sha256'] is None else 'changed'),
                  'base_has=' + str(base_has), 'before=' + str(e['before_sha256']),
                  'after=' + str(e['after_sha256'])[:16], 'bytes=' + str(e['bytes']), p)
    print('== B. candidates whose content hashes to the manifest before hash of a missing changed entry')
    missing = [e for e in files if e['before_sha256'] is not None and read(ROOT + '/' + e['path']) is None]
    if missing:
        target = missing[0]['before_sha256']
        names = git('ls-tree', '-r', '--name-only', BASE, '--', 'docs').decode('utf-8').splitlines()
        cands = [n for n in names if 'tensor' in os.path.basename(n).lower()]
        print('  base candidates with tensor in name:', len(cands))
        for n in cands:
            blob = subprocess.run(['git', '-C', ROOT, '--no-optional-locks', 'cat-file', 'blob', f'{BASE}:{n}'],
                                  capture_output=True).stdout
            if sha(blob) == target:
                print('  BEFORE-HASH FOUND at base path:', n)
        wt_tensor = []
        for dp, _, fns in os.walk(ROOT + '/docs'):
            for fn in fns:
                if 'tensor' in fn.lower() and 'DELIV' not in fn:
                    wt_tensor.append(os.path.join(dp, fn))
        print('  WT tensor-named files under docs:', len(wt_tensor))
        for full in wt_tensor[:40]:
            rel = os.path.relpath(full, ROOT).replace('\\', '/')
            if sha(read(full)) == target:
                print('  BEFORE-HASH FOUND in WT at:', rel)
            print('   WT:', rel, len(read(full)))
    print('== C. added entries missing in WT: see A above')

    print('== D. WT deviations: inserted/replaced/deleted line blocks vs the delivered file (WT line numbers)')
    for e in files:
        p = e['path']
        after = read(DELIV + '/' + p)
        cur = read(ROOT + '/' + p)
        if cur is None or sha(cur) == e['after_sha256'] or sha(cur) == e['before_sha256']:
            continue
        a = after.decode('utf-8', 'replace').split('\n')
        b = cur.decode('utf-8', 'replace').split('\n')
        print('  FILE', p, 'lines after=', len(a), 'wt=', len(b))
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if tag == 'equal':
                continue
            print('    ', tag, 'delivered', i1 + 1, '-', i2, '| wt', j1 + 1, '-', j2)
            for line in b[j1:min(j2, j1 + 2)]:
                print('        +', line[:140])
            if tag in ('delete', 'replace'):
                for line in a[i1:min(i2, i1 + 2)]:
                    print('        -', line[:140])

    print('== E. extra untracked files outside the manifest')
    for p in ['docs/TENSOR_IMPLEMENTATION_PLAN.md', 'docs/tasks/ffgg.txt']:
        cur = read(ROOT + '/' + p)
        if cur is None:
            print('  absent', p)
            continue
        text = cur.decode('utf-8', 'replace').split('\n')
        print('  ', p, 'bytes=', len(cur), 'lines=', len(text), 'sha=', sha(cur)[:16])
        for line in text[:4]:
            print('      |', line[:140])


if __name__ == '__main__':
    main()
