from pathlib import Path
import sys, shutil
root=Path.cwd()
kit=root/'dev/pointer_forms/codex/p2911'
sys.path.insert(0,str(kit))
from check_compiled_return_contract import check_nested_replacement
label='s5-held-nested-call-20261204-044131'
stage=root/'build2/sol-scope-audit-6mQIUJ7R/held-nested-call-preview/closure'
prefix=f'opus-{label}'
out=root/'build2/sol-scope-audit-6mQIUJ7R/nested-replacement-real-collect-preview'
cc=[shutil.which('gcc'), '-std=c99', '-I', stage/'headers', '-Werror=implicit-function-declaration']
check_nested_replacement(stage, stage/f'{prefix}-feh01', stage/f'{prefix}-rt02/driver.o', out, cc, stage/f'{prefix}-graph02/graph_trans-prod.exe')

