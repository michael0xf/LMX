# Final read-only stage-A checks at a timestamp (haiku). Writes only scratch/intake_final.txt.
import datetime
import difflib
import hashlib
import json
import os
import subprocess
import sys

sys.path.insert(0, 'C:/Nyasha_Planet/LMX/build2/astra-tensor-20261127/haiku/scratch')
import intake_check as ic  # noqa: E402

OUT = ic.SCRATCH + '/intake_final.txt'
lines = []


def say(s=''):
    lines.append(s)
    print(s)


def base_full_search(target_sha):
    # Stream every docs blob at the base commit and compare its sha256 with the manifest before hash.
    ls = subprocess.run(['git', '-C', ic.ROOT, '--no-optional-locks', 'ls-tree', '-r', ic.BASE, '--', 'docs'],
                        capture_output=True, check=True).stdout.decode('utf-8').splitlines()
    items = []
    for line in ls:
        meta, path = line.split('\t', 1)
        items.append((meta.split()[2], path))
    proc = subprocess.Popen(['git', '-C', ic.ROOT, '--no-optional-locks', 'cat-file', '--batch'],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    import threading

    def feed():
        proc.stdin.write(''.join(s + '\n' for s, _ in items).encode('utf-8'))
        proc.stdin.close()
    t = threading.Thread(target=feed)
    t.start()
    hits, n = [], 0
    out = proc.stdout
    for _, path in items:
        header = out.readline().decode('utf-8', 'replace').rstrip('\n')
        size = int(header.split()[2])
        content = out.read(size)
        out.read(1)
        n += 1
        if hashlib.sha256(content).hexdigest() == target_sha:
            hits.append(path)
    t.join()
    proc.wait()
    return n, hits


def main():
    say('snapshot local time: ' + datetime.datetime.now().isoformat(timespec='seconds'))
    man = json.load(open(ic.DELIV + '/' + ic.MAN_REL, encoding='utf-8'))
    files = man['files']

    say('== 1. apply tool --check verdict at this moment (read-only)')
    res = subprocess.run([sys.executable, '-I', ic.DELIV + '/docs/tools/apply_tensor_documentation_patch.py',
                          '--target', ic.ROOT, '--check'], capture_output=True, text=True, encoding='utf-8')
    try:
        verdict = json.loads(res.stdout)
    except Exception:
        verdict = {'raw': res.stdout[:500], 'stderr': res.stderr[-500:]}
    say('   status=' + str(verdict.get('status')) + ' errors=' + str(len(verdict.get('errors', []))))
    for err in verdict.get('errors', []):
        say('     - ' + err)

    say('== 2. deviation size per file (WT now vs delivered), hunks / removed / added lines')
    for e in files:
        p = e['path']
        cur = ic.read(ic.ROOT + '/' + p)
        if cur is None or ic.sha(cur) in (e['after_sha256'], e['before_sha256']):
            continue
        a = ic.lf(ic.read(ic.DELIV + '/' + p)).decode('utf-8', 'replace').split('\n')
        b = ic.lf(cur).decode('utf-8', 'replace').split('\n')
        h = rem = add = 0
        spans = []
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if tag == 'equal':
                continue
            h += 1
            rem += i2 - i1
            add += j2 - j1
            spans.append(f'{tag}@wt{j1 + 1}-{j2}')
        say(f'   {p}: hunks={h} removed={rem} added={add} | ' + '; '.join(spans[:6]) + (' ...' if len(spans) > 6 else ''))

    say('== 3. the plan: delivered tasks/ copy vs the working-tree copy docs/TENSOR_IMPLEMENTATION_PLAN.md')
    dl = ic.read(ic.DELIV + '/docs/tasks/LMX_tensor_implementation_plan_2026-11-27.md')
    wtp = ic.read(ic.ROOT + '/docs/TENSOR_IMPLEMENTATION_PLAN.md')
    say(f'   delivered bytes={len(dl)} sha={ic.sha(dl)[:16]} | WT bytes={len(wtp)} sha={ic.sha(wtp)[:16]}')
    dh = [x for x in ic.lf(dl).decode('utf-8').split('\n') if x.startswith('#')]
    wh = [x for x in ic.lf(wtp).decode('utf-8').split('\n') if x.startswith('#')]
    say(f'   heading lines: delivered={len(dh)} WT={len(wh)}')
    only_d = [x for x in dh if x not in wh]
    only_w = [x for x in wh if x not in dh]
    say(f'   headings only in delivered ({len(only_d)}): ' + ' | '.join(h[:70] for h in only_d[:8]))
    say(f'   headings only in WT ({len(only_w)}): ' + ' | '.join(h[:70] for h in only_w[:8]))

    say('== 4. the missing spec: full search of every docs blob at base 28a57c6bf for the manifest before hash')
    spec = [e for e in files if e['path'].endswith('LMX_tensor_specification_2026-11-27_v0.4.md')][0]
    n, hits = base_full_search(spec['before_sha256'])
    say(f'   base docs blobs scanned: {n}; before-hash matches: {hits if hits else "none"}')

    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    say('written ' + OUT)


if __name__ == '__main__':
    main()
