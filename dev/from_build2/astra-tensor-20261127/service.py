from pathlib import Path as P
import sys,json
sys.path.insert(0,'.');from tools.lmx_dev.spec import SpecIndex
p=P('tools/lmx_dev/catalogue.json');c=json.loads(p.read_bytes());cur={r['id'] for r in c['rules']}
docs={'docs/spec/TENSOR_EXPRESSIONS.md':'normative','docs/spec/BRACKET_SUBPARSER.en.md':'normative','docs/spec/EXPRESSION_ALGORITHM.md':'normative','docs/LMX_INTERPRETER_JIT.md':'implementation','next_core_tasks_v3.md':'implementation'}
c['documents'].update(docs)
def add(id,source,aliases,related=()):
 assert id not in cur
 c['rules'].append(dict(id=id,source=source,aliases=aliases,**({'related':list(related)} if related else {})))
add('expression.notation','docs/spec/LMX_grammar.en.md#expression-notation',['prefix','infix','строго префиксный режим','режим выражения','prefix/infix'])
add('expression.power','docs/spec/EXPRESSION_ALGORITHM.md#power-priority',['power priority','приоритет степени','**'])
add('tensor.brackets','docs/spec/BRACKET_SUBPARSER.en.md#3-interface-and-cursor-ownership',['квадратный подпарсер','bracket subparser','square subparser'])
add('tensor.depth','docs/spec/TENSOR_EXPRESSIONS.md#operator-depth',['глубина операции','tensor depth','.(E)op'])
add('tensor.assignment','docs/spec/TENSOR_EXPRESSIONS.md#assignment-contract',['broadcast assignment','широковещательная запись','запись в массив','.:'])
add('tensor.inventory','docs/spec/TENSOR_EXPRESSIONS.md#operator-inventory',['529 операций','tensor inventory'])
add('plan.grammar','next_core_tasks_v3.md#grammar-complete-20261127',['очередь грамматики','grammar first','первый этап v3'],['expression.notation','tensor.brackets','plan.kernel'])
add('plan.kernel','next_core_tasks_v3.md#kernel-complete-20261127',['этап ядра','все скрипты на L3','third_party','kernel acceptance'],['kernel.interpreter_jit','plan.after_kernel'])
add('plan.after_kernel','next_core_tasks_v3.md#after-kernel-20261127',['полный runtime SLJIT','после ядра','после приёмки ядра'])
add('kernel.interpreter_jit','docs/LMX_INTERPRETER_JIT.md#kernel-before-jit',['общие операции интерпретатора','interpreter JIT design'])
scratch=P('build2/astra-tensor-20261127/service-catalogue.json')
raw=(json.dumps(c,indent=2,ensure_ascii=False)+'\n').encode();scratch.write_bytes(raw)
svc=SpecIndex(P.cwd(),scratch);svc.refresh()
for id in [r['id'] for r in c['rules'] if r['id'] not in cur]:
 r=svc.search(id,max_chars=80000);print(id,r['status']);assert r['status']=='found',r
p.write_bytes(raw)
