from pathlib import Path
import re
import shutil
import sys

repo = Path.cwd()
sys.path.insert(0, str(repo / 'dev/pointer_forms/codex/p2911'))
from check_compiled_return_contract import ARG_SOURCE, FN_ARG_SOURCE, build_translated, attach_translated_module, compile_image, stamp_method, run, after

label = sys.argv[1]
stage = repo / 'build2/opus-lw' / f'stage-{label}'
frontend = stage / f'opus-{label}-feh01'
graph = stage / f'opus-{label}-graph02/graph_trans-prod.exe'
driver = stage / f'opus-{label}-rt02/driver.o'
cc = [shutil.which('gcc'), '-std=c99', '-I', stage / 'headers', '-Werror=implicit-function-declaration']
receipt = repo / 'build2/sol-scope-audit-6mQIUJ7R/compiled-argument-machine-baseline-v2'
receipt.mkdir()
_, module = build_translated(stage, frontend, receipt / 'module', cc, graph, ARG_SOURCE)
for entry in ('Named', 'Explicit', 'Default'):
    folder = receipt / ('structure-' + entry)
    folder.mkdir()
    try:
        log = attach_translated_module(stage, frontend, driver, folder, cc, graph, ARG_SOURCE, entry, module)
    except RuntimeError:
        log = (folder / 'compiled.log').read_text(encoding='utf-8')
    snapshot = after(log)
    print('structure', entry, 'entries', log.splitlines().count('ABI-ENTRY'),
          re.findall(r'^\s*(?:size_t|int): (?:before|after|entries|edited) \d+$', snapshot, re.M), flush=True)
for entry in ('Named', 'Nested', 'Default'):
    folder = receipt / ('fn-' + entry)
    folder.mkdir()
    emitted = folder / 'image-generated.lm1'
    run(folder / 'emit.log', folder, graph, 0, 'entry', 0, '--', 'emit-check', FN_ARG_SOURCE, emitted, 'native', 1, entry)
    source = emitted.read_text(encoding='utf-8')
    labels = re.findall(r'l2_method: .*lmx_graph_get_in\(l2_g, lmx_call_code, 2U\)\)\n +l2_signature: lm_graph_signature(\d+)\(l2_g\)', source)
    assert len(labels) == 1, (entry, labels)
    (folder / 'image.lm1').write_text(stamp_method(source, labels[0], 'FN-ENTRY'), encoding='utf-8', newline='\n')
    try:
        log = compile_image(stage, frontend, driver, folder, cc)
    except RuntimeError:
        log = (folder / 'compiled.log').read_text(encoding='utf-8')
    snapshot = after(log)
    print('fn', entry, 'entries', log.splitlines().count('FN-ENTRY'),
          re.findall(r'^\s*(?:size_t|int): (?:before|after|entries|edited) \d+$', snapshot, re.M), flush=True)

