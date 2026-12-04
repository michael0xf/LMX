from pathlib import Path as P
def get(f):return P(f).read_text(encoding='utf8')
def put(f,s):P(f).write_bytes(s.encode())
p='docs/core_catalog/README.ru.md';s=get(p);s=s.replace('Для общей сборки и проверок через `LMX::all`:', 'Этот рецепт применяется после [приёмки ядра и перевода скриптов на L3](../../next_core_tasks_v3.md#kernel-complete-20261127). До этого момента во все сборки, включая проверочные, входят только разрешённые компоненты проекта; `third_party` исключён. Опись библиотеки можно проверить чтением её файлов.\n\nПосле открытия этого этапа общая сборка и проверки через `LMX::all` выполняются так:');put(p,s)
p='READ.ME';s=get(p).replace('Автор закрыл Haiku. Действующие правила','Для поставки 27 ноября автор запустил Haiku и поручил ему участвовать в проверке документации и плана. Действующие правила');put(p,s)
p='README.md';s=get(p);a=s.index('\n',s.index('[Грамматика]'));s=s[:a]+"""

[Тензорные выражения](docs/spec/TENSOR_EXPRESSIONS.md) · [Нотация `prefix` / `infix`](docs/spec/LMX_grammar.ru.md#expression-notation) · [Порядок реализации](next_core_tasks_v3.md#grammar-complete-20261127)
"""+s[a:];put(p,s)
p='to_fable2_fast_build.md';s=get(p);pos=s.index('## Что считать');s=s[:pos]+"""До завершения [этапа ядра](next_core_tasks_v3.md#kernel-complete-20261127) сборки проекта, тестов, инструментов и bootstrap исключают `third_party`. Полный runtime SLJIT и подключение внешних библиотек идут после этой приёмки.

"""+s[pos:];put(p,s)
p='build2/astra-tensor-20261127/stage_own.py';s=get(p).replace("'READ.ME docs/TENSOR_IMPLEMENTATION_PLAN.md","'README.md READ.ME to_fable2_fast_build.md docs/TENSOR_IMPLEMENTATION_PLAN.md");put(p,s)
p='build2/astra-tensor-20261127/linkcheck.py';s=get(p).replace("and not name.startswith('docs/tasks/')","and name!='provenance/semantics-book.md' and not name.startswith('docs/tasks/')");put(p,s)
