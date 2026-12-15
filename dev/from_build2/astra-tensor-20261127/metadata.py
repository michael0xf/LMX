from pathlib import Path as P
import json,sys,subprocess
def get(f):return P(f).read_text(encoding='utf8')
def put(f,s):P(f).write_bytes(s.encode())
p='docs/spec/patterns/tools/rebuild_manifests.py';s=get(p);s=s.replace("sorted(root.rglob('*'))","sorted(root.rglob('*'), key=lambda path: path.relative_to(root).as_posix())").replace("'CHANGES_2026-11-27.json at archive root'","'docs/TENSOR_PATCH_MANIFEST_2026-11-27.json in the original delivery'");put(p,s)
p='steps/docs-edits-log.md';s=get(p);i=s.index('\n## Порядок');s=s[:i]+"""
Запись 46, 2026-11-27. Архив авторского тензорного ТЗ v0.4 и плана реализации опубликован отдельным коммитом `9d4b46341`. В рабочие `docs/spec` перенесены полный договор и каталог 529 операций, материалы операторов, грамматика и семантика, исходники примеров и публикации. В `provenance` обновлены парные исходники. Обычное поэлементное присваивание пишется `:=`, присваивание срезу с приведением формы RHS — `.:`. Операторы `prefix` и `infix` выбирают режим группировки внутри области выражения. Пересобраны производные описи и каталог примеров. [Карта реализации](../docs/TENSOR_IMPLEMENTATION_PLAN.md#integration-v3) · [Действующая очередь](../next_core_tasks_v3.md#grammar-complete-20261127).

"""+s[i:];put(p,s)
sys.path.insert(0,'docs/tools');from sync_lmx_documentation_metadata import Sync
sync=Sync(P('docs'),P('build2/astra-tensor-20261127/example-audit/base'));sync.core();sync.listings();sync.markdown_mirrors()
out=sync.finish(True);d=P('build2/astra-tensor-20261127/checks');(d/'meta-written.json').write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding='utf8')
print(out['changed_files'],out['warnings'])
# Verified the reported unrelocated declaration by name and line against the included source.
assert 'FxKernelOperandDepthContextAPI ::' in get('docs/spec/patterns/LMX_Fn_Receivers/src/kernel_contracts.lmx').splitlines()[43]
