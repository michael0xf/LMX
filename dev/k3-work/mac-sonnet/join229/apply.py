#!/usr/bin/env python3
# mac-sonnet's parts for 229 as one (27 December 2026): finally 4b and 4c, the values of a failure at a catch, `yield` in for: and until:.
# `python3 -I apply.py KERNELFOLDER`. Lays over 228; runs the three apply.py of the shares beside this folder, in this order.
import sys, pathlib, subprocess, shutil
here = pathlib.Path(__file__).resolve().parent.parent
kernel = pathlib.Path(sys.argv[1])
for share in ('finally4b', 'payload', 'yield-loop'):
    subprocess.run([sys.executable, '-I', str(here / share / 'apply.py'), sys.argv[1]], check=True)
    # their tests and programs, beside the kernel
    for part in ('tests', 'programs'):
        for f in sorted((here / share / 'kernel-3' / part).glob('*.lm2')):
            shutil.copyfile(f, kernel.parent / part / f.name)
print('join229 laid')
