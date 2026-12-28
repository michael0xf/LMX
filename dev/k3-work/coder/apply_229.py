"""The five parts of coder for 229 as one script (opus, 27 December), over the commit of 228: `call(code)` and the call by a record
(apply_bare), `code()` by a place and an input (apply_code), a bare field (apply_field), the filling for letters (apply_filled), the
primitive conversions in one place (apply_convert). Each part edits by anchors and stops on a miss; its rows and tests are written too.

Usage: python3 -I apply_229.py TREE
"""
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
for part in ('bare', 'code', 'field', 'filled', 'convert'):
    done = subprocess.run([sys.executable, '-I', str(HERE / ('apply_%s.py' % part)), sys.argv[1]])
    if done.returncode != 0:
        sys.exit('apply_229: the part %s did not apply' % part)
print('applied 229 of coder')
