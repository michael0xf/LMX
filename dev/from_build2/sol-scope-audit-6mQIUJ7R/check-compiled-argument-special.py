from pathlib import Path
import re
import shutil
import sys

root = Path.cwd()
kit = root / 'dev/pointer_forms/codex/p2911'
sys.path.insert(0, str(kit))
from check_compiled_return_contract import compile_image, after, run, stamp_method

label = sys.argv[1]
job = root / 'build2/sol-scope-audit-6mQIUJ7R'
closure = job / 'compiled-args-v4-rt01-preview-v2/closure'
preview = 'v4-rt01' if label == 'preview' else label
if label == 'preview':
    stage = closure
    tag = 's5-compiled-arguments-v4-20261204-041835'
else:
    stage = root / 'build2/opus-lw' / f'stage-{label}'
    tag = label
prefix = f'opus-{tag}'
graph = stage / f'{prefix}-graph02/graph_trans-prod.exe'
frontend = stage / f'{prefix}-feh01'
driver = stage / f'{prefix}-rt02/driver.o'
cc = [shutil.which('gcc'), '-std=c99', '-I', stage / 'headers', '-Werror=implicit-function-declaration']
proof = job / ('compiled-arguments-special-' + preview)
proof.mkdir()
base = job / 'compiled-args-language-baseline'
for source, entry, expected in (('computed-default-probe', 'Used', 1),
                                ('computed-default-probe', 'Suppressed', 0),
                                ('effect-probe', 'Trial', None)):
    out = proof / entry
    out.mkdir()
    path = base / (source + '.lm3')
    image = out / 'image.lm1'
    run(out / 'emit.log', out, graph, 0, 'entry', 0, '--', 'emit-check', path, image, 'native', 1, entry)
    l1 = image.read_text(encoding='utf-8')
    if expected is not None:
        if 'lmx_graph_compiled_argument(l2_g, l2_arguments, 0U, lmx_graph_intern("x", 1U)' not in l1:
            raise RuntimeError('fixture has no compiled input for x')
        image.write_text(stamp_method(l1, r'\d+', 'COMPUTED-FIXTURE-ENTRY'), encoding='utf-8')
    else:
        labels = re.findall(r'l2_method: .*lmx_graph_get_in\(l2_g, lmx_call_code, 2U\)\)\n +l2_signature: lm_graph_signature(\d+)', l1)
        if labels:
            image.write_text(stamp_method(l1, labels[0], 'EFFECT-TARGET-ENTRY'), encoding='utf-8')
    try:
        log = compile_image(stage, frontend, driver, out, cc)
    except RuntimeError:
        if expected is not None:
            raise
        log = (out / 'compiled.log').read_text(encoding='utf-8')
    snap = after(log)
    facts = [v.strip() for v in re.findall(r'^\s*(?:size_t|int): (?:first|second|ticks|before|after|bodies|producers|edited) \d+$', snap, re.M)]
    visits = [v for v in log.splitlines() if v in ('COMPUTED-FIXTURE-ENTRY', 'EFFECT-TARGET-ENTRY')]
    if expected is not None and (f'int: ticks {expected}' not in facts or 'size_t: first 3000000000' not in facts or
                                 'size_t: second 3000000000' not in facts or len(visits) < 2):
        raise RuntimeError(f'{entry}: {facts}, machine markers {visits}')
    print(f'{entry}: {facts}, machine markers {len(visits)}', flush=True)
