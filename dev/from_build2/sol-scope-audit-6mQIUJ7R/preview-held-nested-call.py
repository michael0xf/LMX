from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import sys

root = Path.cwd()
label = sys.argv[1]
receipt = root / 'build2/sol-scope-audit-6mQIUJ7R' / sys.argv[2]
receipt.mkdir()
proof = receipt / 'closure'
reference = 's5-compiled-arguments-v4-20261204-041835'
ref = root / 'build2/opus-lw' / f'stage-{reference}'
ref_tool = ref / f'opus-{reference}-graph02/graph_trans.o'
ref_fe = ref / f'opus-{reference}-feh01'
stage = root / 'build2/opus-lw' / f'stage-{label}'
rt = stage / f'opus-{label}-rt01/driver.o'
shutil.copytree(ref / 'headers', proof / 'headers')
for name in ('src', 'headers'):
    shutil.copytree(stage / name, proof / name, dirs_exist_ok=True)
for suffix in ('graph02', 'rt02', 'feh01'):
    (proof / f'opus-{label}-{suffix}').mkdir()
for tool in ('l1trans.exe', 'l2_libc.o'):
    shutil.copyfile(ref_fe / tool, proof / f'opus-{label}-feh01' / tool)
private_driver = proof / f'opus-{label}-rt02/driver.o'
shutil.copyfile(rt, private_driver)
gcc = shutil.which('gcc')
assert gcc
exe = proof / f'opus-{label}-graph02/graph_trans-prod.exe'
subprocess.run([gcc, ref_tool, private_driver, ref_fe / 'l2_libc.o', '-o', exe], check=True)
for component in (ref_tool, private_driver, exe, ref_fe / 'l1trans.exe', ref_fe / 'l2_libc.o'):
    print(sha256(component.read_bytes()).hexdigest(), component, flush=True)
subprocess.run([sys.executable, '-I', '-B', root / 'dev/pointer_forms/codex/p2911/check_compiled_return_contract.py',
                proof, label, receipt / 'results'], check=True)


