#!/usr/bin/env python3
# apply_root_exit.py TREE (helper, 27 December 2026; opus: "no whole files; only the candidate's own changes, each anchor found exactly once, else it stops").
# It lays the exit value of the root onto the kernel files of TREE (lmx-dev/kernel-3/kernel: interpreter.lm2, layout.lm2, walk.lm2 of the 227 release), in
# three steps that each look for their anchors exactly once (a step that does not find its anchor stops the whole run, and nothing is written):
#   1. p1d_patch.py: the mark of the root's own statement (interpreter) and its field beside `supplied` (layout);
#   2. p1g_interp.py: the parenthesized call's mark, the clear that keeps the value of an expression, the answer of an expression that is no call;
#   3. p1h_walk.py: the translator's return for the root's last expression, one road, and the route into int asked as a declaration asks it.
# The three results are written back only when all three steps have worked. Run by root-job.sh with APPLY=1; a control runs without it.
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TREE = sys.argv[1]
KERNEL = os.path.join(TREE, 'lmx-dev', 'kernel-3', 'kernel')
INTERP = os.path.join(KERNEL, 'interpreter.lm2')
LAYOUT = os.path.join(KERNEL, 'layout.lm2')
WALK = os.path.join(KERNEL, 'walk.lm2')
for path in (INTERP, LAYOUT, WALK):
    if not os.path.isfile(path):
        print('apply_root_exit: no kernel file: ' + path, file=sys.stderr)
        sys.exit(2)

work = tempfile.mkdtemp(prefix='k3-apply-root-')


def step(script, args):
    code = subprocess.call([sys.executable, '-B', os.path.join(HERE, script)] + args)
    if code != 0:
        print('apply_root_exit: the step ' + script + ' stopped: an anchor is not found exactly once in the 227 files; nothing is written', file=sys.stderr)
        sys.exit(2)


interp_1 = os.path.join(work, 'interp_1.lm2')
layout_1 = os.path.join(work, 'layout_1.lm2')
step('p1d_patch.py', [INTERP, LAYOUT, interp_1, layout_1])
interp_2 = os.path.join(work, 'interp_2.lm2')
step('p1g_interp.py', [interp_1, interp_2])
walk_1 = os.path.join(work, 'walk_1.lm2')
step('p1h_walk.py', [WALK, walk_1])

shutil.copyfile(interp_2, INTERP)
shutil.copyfile(layout_1, LAYOUT)
shutil.copyfile(walk_1, WALK)
shutil.rmtree(work, ignore_errors=True)
print('apply_root_exit: interpreter, layout and walk changed by their own anchors (each found once)')
