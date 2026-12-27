"""The control of the layouts section (haiku, 27 December 2026; the order of Opus): one row by hand, and the allocator that a layout names
is in the translator's /proc/<pid>/maps while it runs: libjemalloc.so.2 at seed 57 and 89, libtbbmalloc_proxy.so.2 at seed 145.

The row is typed_head_letters, run through the section's own layouts.case with the night's copies of the scripts. The run function of the
layouts module is wrapped only to sample /proc/<pid>/maps and to keep the outputs in files (a pipe that nobody reads could stall the translator);
the runs themselves are the section's. Usage (in WSL, from the room):
    python3 -B layouts_control.py /tmp/k3-night224/root /tmp/k3-night224/tool/lmx /tmp/k3-haiku-control/layouts
"""
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, '/tmp/k3-night224/scripts')
import cases  # noqa: E402  (the night's copy)
import layouts  # noqa: E402  (the night's copy)

EVIDENCE = []


def sampled_run(cmd, cwd, e, timeout=180):
    """cases.run-like: runs cmd, samples /proc/<pid>/maps for the library that LD_PRELOAD names, and records what was seen."""
    want = e.get('LD_PRELOAD', '')
    name = os.path.basename(want) if want else ''
    seen = None
    with tempfile.TemporaryFile() as fo, tempfile.TemporaryFile() as fe:
        p = subprocess.Popen(cmd, cwd=cwd, env=e, stdout=fo, stderr=fe)
        start = time.monotonic()
        while p.poll() is None:
            if time.monotonic() - start >= timeout:
                p.kill()
                p.wait()
                raise RuntimeError('timeout: ' + str(cmd[0]))
            if name and seen is None:
                try:
                    for line in Path('/proc/%d/maps' % p.pid).read_text().splitlines():
                        if name in line:
                            seen = line.split()[-1]
                            break
                except OSError:
                    pass
            time.sleep(0.0005)
        fo.seek(0)
        fe.seek(0)
        out, err = fo.read(), fe.read()
    EVIDENCE.append({'preload': want, 'mapped': seen, 'exit': p.returncode})
    return subprocess.CompletedProcess(cmd, p.returncode, out, err)


def main(root, tool, out):
    a = cases.parser('layouts control').parse_args(['--root', root, '--tool', tool, '--out', out, 'typed_head_letters'])
    a.out.mkdir(parents=True, exist_ok=True)
    row = [c for c in cases.load(a.root) if c.name == 'typed_head_letters'][0]
    layouts.run = sampled_run
    with tempfile.TemporaryDirectory(dir=a.out) as tmp:
        status = layouts.case(a, row, Path(tmp))
    result = {'row': 'typed_head_letters', 'status': status, 'runs': EVIDENCE}
    (a.out / 'control.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print('row typed_head_letters: status', status)
    for item in EVIDENCE:
        print('  LD_PRELOAD', item['preload'] or '-', '| mapped while running:', item['mapped'] or 'no', '| exit', item['exit'])
    return 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:4]))
