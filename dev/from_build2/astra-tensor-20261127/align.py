from pathlib import Path as P
import json,subprocess,tarfile,shutil,os,sys
def get(f):return P(f).read_text(encoding='utf8')
def put(f,s):P(f).write_bytes(s.encode())
for f in ['docs/spec/kernel-implementation.en.md','docs/spec/kernel-implementation.ru.md','docs/spec/CORE.md','docs/spec/README.md']:
 s=get(f);s=s.replace('../../next_core_tasks_v3.md#kernel-complete-20261127','../TENSOR_IMPLEMENTATION_PLAN.md#integration-v3').replace('../../next_core_tasks_v3.md#grammar-complete-20261127','../TENSOR_IMPLEMENTATION_PLAN.md#integration-v3')
 if f.endswith('README.md'):s=s.replace('maps the operator inventory to the [active sequence](../TENSOR_IMPLEMENTATION_PLAN.md#integration-v3).','maps the operator inventory to the active implementation stages.')
 put(f,s)
p='docs/spec/patterns/validation/tensor_baseline_20261127.json';j=json.loads(P(p).read_bytes());h=j['historical_provenance'];del h['source_task'];h['source_specification']='TENSOR_EXPRESSIONS.md';h['archived_input_commit']='9d4b46341b5c740744302da23656ad55104106dc';h['source_filename_in_delivery']='LMX_tensor_specification_2026-11-27_v0.4.md';put(p,json.dumps(j,ensure_ascii=False,indent=2)+'\n')
p='next_core_tasks_v3.md';s=get(p);a=s.index('- <a id="grouped-place-assignment-plan">');b=s.index('- <a id="operand-preparation-plan">',a);s=s[:a]+"""- <a id="grouped-place-assignment-plan"></a>**21.12. Групповое присваивание.** В редакции v0.4 группа мест принимает результат обычной записью `(a b c) := f()`. Формы `(a b c) := (c, a, b)`, `(a b c) := copy(s)` и `(a b c) := (copy(s))` проверяют позиционное соответствие. Возвращённый Array передаётся целиком. Writer получает группу как один left, сохраняет RHS и проверяет все места до первой записи. На несовместимой форме ни одно место не меняется. Для назначения срезу `.:` отдельно проверить широковещательное согласование полной формы до выбора глубины. Обычная запись ссылки `ptr := (copy(Pair))` сохраняет собранную Structure одним значением. Синтаксис принимается на [первом этапе](#grammar-complete-20261127); исполнение следует зависимостям общего writer. [Нормативный договор](docs/spec/TENSOR_EXPRESSIONS.md#assignment-contract) · [Группы мест](docs/spec/LMX_semantics.ru.md#group-assign).

"""+s[b:]
s=s.replace('`(a b c) .: copy(d)` пишется','`(a b c) := copy(d)` пишется').replace('Для поэлементной записи на глубине 1 действует форма `.:` из','Обычную поэлементную запись `:=` и запись с broadcast `.:` определяет').replace('Текущие проверки используют префиксный TYPE, `.:`,','Текущие проверки используют префиксный TYPE, обычное `:=` и broadcast `.:`,')
s=s.replace('Structure — группа, именованная с другим фактическим `parent` — группа, именованная с `parent` лексического','написанная Structure — группа, достигнутая обычная именованная с другим фактическим `parent` — группа, именованная с `parent` лексического').replace('контекста — обычный вызов. Группировка рекурсивна','контекста — обычный вызов. Для графового атома-ссылки на Structure действует проверка шаблона операнда и сохранение целого `[]@` при результате 0 (§29.8.4). Группировка рекурсивна')
put(p,s)
p='next_core_tasks_v3_checklist.md';s=get(p).replace('`(a b c) .: (c, a, b)`','`(a b c) := (c, a, b)`');put(p,s)
p='READ.ME';s=get(p).replace('Текущая форма записи результата вызова в группу мест — `(a b c) .: f()`','Текущая форма записи результата вызова в группу мест — `(a b c) := f()`')
pos=s.index('\n');s=s[:pos]+"""

**Очередь от 27 ноября.** Сначала завершить грамматику, P0 и разбор Expression, включая `prefix` и `infix`. Затем завершить ядро и все проектные скрипты на L3. До приёмки ядра ни одна сборка не включает `third_party`. Полный runtime SLJIT следует после неё. [План v3](next_core_tasks_v3.md#grammar-complete-20261127) · [Тензорная спецификация](docs/spec/TENSOR_EXPRESSIONS.md).
"""+s[pos:];put(p,s)
p='tools/lmx_dev/USAGE.md';s=get(p);pos=s.index('\n## ');s=s[:pos]+"""

Для редакции 27 ноября сервис возвращает правила `expression.notation` (`prefix`/`infix`), `expression.power`, `tensor.brackets`, `tensor.depth`, `tensor.assignment` и `tensor.inventory`. Порядок работы можно запросить по `plan.grammar`, `plan.kernel` и `plan.after_kernel`; общие операции интерпретатора — по `kernel.interpreter_jit`. У больших разделов передайте указанный ответом `sectionTooLarge` размер в `max_chars`. Эти запросы читают текущие файлы и возвращают хеш раздела. Проверяйте фактическую фазу и версию связки отдельно через статус сервиса.
"""+s[pos:];put(p,s)
p='provenance/grammar.json';j=json.loads(P(p).read_bytes());e=j['sections'][24]['examples'][0];e['text']=e['text'].replace('    notation_region     ::= ("prefix" | "infix") expression_region\n    // Expression region boundaries come from the common parser; mode selects semantic grouping.','    expression          ::= [ notation_operator ] expression_region\n    notation_operator   ::= "prefix" | "infix"\n    // The common parser supplies the bounded expression_region and its nested groups.\n    // Each nested Expression may select a mode; the grouper applies the selected notation.')
put(p,json.dumps(j,ensure_ascii=False,indent=2)+'\n');sys.path.insert(0,'tools');import build_docs;build_docs.main()
# Complete the immutable metadata baseline with source-backed catalog records.
base=P('build2/astra-tensor-20261127/example-audit/base').resolve()
proc=subprocess.Popen(['git','archive','28a57c6bf','docs/core_catalog'],stdout=subprocess.PIPE)
with tarfile.open(fileobj=proc.stdout,mode='r|') as ar:
 for m in ar:
  if not m.isfile():continue
  p=base/m.name.removeprefix('docs/');assert p.resolve().is_relative_to(base);p.parent.mkdir(parents=True,exist_ok=True)
  with p.open('wb') as out:shutil.copyfileobj(ar.extractfile(m),out)
proc.stdout.close();assert proc.wait()==0
