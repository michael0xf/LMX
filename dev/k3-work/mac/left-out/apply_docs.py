# The two calls of docs/ that leave out an input of a kernel method that has grown (found by mac-finder, 25 December 2026). apply_docs.py ROOT
import sys
R = sys.argv[1] + '/'
def edit(name, old, new):
    text = open(R + name, encoding='utf-8').read()
    assert text.count(old) == 1, (name, old[:70], text.count(old))
    open(R + name, 'w', encoding='utf-8').write(text.replace(old, new))
edit('docs/runtime_server/sljit/check/check.lm2', 'run(arena group method arguments result @rule)', 'run(arena group method arguments result @rule 0 0 0)')
edit('docs/com.mtk.map/validation/temporary/engine.lm2', 'Catalogue\\number_path_text\\told(1U a sink)', 'Catalogue\\number_path_text\\told(1U a sink 1)')
