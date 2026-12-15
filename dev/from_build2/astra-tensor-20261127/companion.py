from pathlib import Path as P
import json,re
def get(f):return P(f).read_text(encoding='utf8')
def put(f,s):P(f).write_bytes(s.encode())
p='docs/TENSOR_IMPLEMENTATION_PLAN.md';s=get(p).replace('](../spec/','](spec/').replace('[исправленное ТЗ v0.4](LMX_tensor_specification_2026-11-27_v0.4.md) и [единый тензорный договор](spec/TENSOR_EXPRESSIONS.md)','[единый нормативный текст ТЗ v0.4](spec/TENSOR_EXPRESSIONS.md)')
s=s.replace('](LMX_tensor_specification_2026-11-27_v0.4.md)','](spec/TENSOR_EXPRESSIONS.md)')
pos=s.index('## 1.');s=s[:pos]+"""<a id="integration-v3"></a>
## Как применять предложение в плане v3

| Стадии предложения | Место в рабочей очереди и основание |
| --- | --- |
| 0–1. База, P0 и Expression | [Первый этап v3](../next_core_tasks_v3.md#grammar-complete-20261127). Использовать последнюю совместимую связку и сохранить исходные расписки. `p0_parser.lm2` передаёт курсор туда и обратно через подчинённую грамматику скобок. `lm_graph_build_expression`, `lmx_expr_tree` и обычный frontend сейчас связывают операторы по разным правилам. Индексный подпарсер не решает эту вторую проблему. Все входы должны вернуть одно дерево с теми же границами. Степень `**` требует правой границы 131, а строгая запись `prefix` обходится без сравнения приоритетов. |
| Общее ядро и подготовка интерпретатора | [Второй этап v3](../next_core_tasks_v3.md#kernel-complete-20261127) предшествует исполнительным стадиям тензорного проекта. Выбор вызова, Value, PLACE, корни, явные копии, приём и выходы опираются на один граф. Довести Message, `satisfies`, достижимую таблицу примитивных преобразований и `test`; перевести все скрипты проекта на L3. При переписывании выделять общие операции по [проекту интерпретатора](LMX_INTERPRETER_JIT.md#kernel-before-jit). До завершения ядра никакая сборка не включает `third_party`. |
| 2–4. Операнд, Array и запись | [После ядра](../next_core_tasks_v3.md#after-kernel-20261127). `lm_graph_emit_tree` и интерпретатор используют одно подготовленное применение с `left/depth/right`, включая demand и скалярную степень. Существующие Value, TypeRef, PLACE и корни позволяют сначала внедрить единый typed access и один Map, затем View и writer. Для `[]@` наблюдать тождество ссылок; для плотного Array — геометрию и тип элемента. Общий writer готовит чтения и приём до первого изменения, для `.:` сначала согласует целиком форму назначения. |
| 5–6. Индексные связи, reducer и минимальный fuse | Общий access и View задают реальные области чтения, записи и алиасы. Испытывать индексное свёртывание и разрешённые карты fuse раздельно, в том числе на пустых осях, совпадающих местах и отказе до записи. Сохранять востребованность, порядок эффектов и lifetime временных значений. |
| 7–8. Остальной каталог и оптимизации | Завершить whole-методы и семейства по инвентарю из 529 позиций, проверять адаптеры по их действительным внешним контрактам. После приёмки ядра разрешаются сборки `third_party` и полный runtime SLJIT. Заявлять рабочий профиль по измеренному результату, фиксировать фазу каждого отказа. |

Координаты §1 и §4 относятся к указанному снимку. В рабочем дереве сверять по функции и использующим её путям. Для старого frontend сравнить выбор правейшего минимума с прежним `p+1` в обоих графовых путях. Вставка `131` в три таблицы оставит расхождение на `a ** b ** c` и при смене режима. При замене сохранить выбор кандидата без исполнения, `satisfies=0` для атома-ссылки как одно значение `[]@` и прямое нативное ребро при доказанной цели. Положительные и отрицательные деревья из грамматики нужны уже на первом этапе; выполнение Map, View, reducer и fuse относится к их собственным последующим приёмкам.

"""+s[pos:];put(p,s)
p='docs/TENSOR_UPDATE_2026-11-27.md';s=get(p).replace('](tasks/LMX_tensor_implementation_plan_2026-11-27.md)','](TENSOR_IMPLEMENTATION_PLAN.md)').replace('в [манифесте](TENSOR_PATCH_MANIFEST_2026-11-27.json)','в исходном `TENSOR_PATCH_MANIFEST_2026-11-27.json`, сохранённом в архивном коммите `9d4b46341`')
at=s.index('Распакуйте обновление');s=s[:at]+"""Исходная поставка сохранена побайтно в коммите `9d4b46341`. В него входят 367 файлов из списка и сам манифест. Имена и хеши до/после, а также утилита наложения относятся к базовой редакции поставки. Для воспроизведения на отдельной копии этой редакции утилита сначала сверяет хеши с `--target DIR --check`, затем применяет перечисленные действия с `--target DIR`. Текст тензорного ТЗ находится в [рабочей спецификации](spec/TENSOR_EXPRESSIONS.md), предложение перенесено целиком в [карту реализации](TENSOR_IMPLEMENTATION_PLAN.md#integration-v3). Действующая [очередь v3](../next_core_tasks_v3.md#grammar-first-20261126) учитывает также ядро, конверсию скриптов и ограничения сборок.

"""+s[s.index('Две устаревшие',at):];put(p,s)
p='docs/ARRAY_EXPRESSION_INTEGRATION.md';s=get(p).replace('](tasks/LMX_tensor_implementation_plan_2026-11-27.md)','](TENSOR_IMPLEMENTATION_PLAN.md#integration-v3)');s=s.replace('## Правило пустой строки','<a id="проверка-общей-границы-p0"></a>\n## Правило пустой строки');a=s.index('## Данные и контекст');s=s[:a]+"""В [первом этапе v3](../next_core_tasks_v3.md#grammar-complete-20261127) завершить всю грамматику и обе области записи выражения, включая `prefix` и `infix`. Синтаксическое дерево квадратного метода или `fuse` проверяется в этот срок. Исполнение его семейства планируется после завершения ядра. Общие контракты обхода графа, приёма, хранения корней и выхода интерпретатора проектировать по [плану совместных операций](LMX_INTERPRETER_JIT.md#kernel-before-jit).

"""+s[a:];put(p,s)
p='docs/LMX_INTERPRETER_JIT.md';s=get(p);a=s.index('## 1.');s=s[:a]+"""<a id="kernel-before-jit"></a>
## Что входит в переработку ядра

После [полной приёмки грамматики и группировки](../next_core_tasks_v3.md#grammar-complete-20261127) интерпретатор читает один построенный граф и один подготовленный план операции. Общими становятся выбор цели, получатель и формалы, однократный приём фактических значений, места и их время жизни, TypeRef, результат, ветвления и выходы. Хранить живые места/корни, фактического parent, аргументы ABI и контекст акторов явно. Ветка интерпретатора исполняет только выбранную руку; будущий генератор выдаёт переходы и метки обеих рук, сохраняя эффекты для исполнения.

В [приёмку ядра](../next_core_tasks_v3.md#kernel-complete-20261127) входят Message, `satisfies`, таблица преобразований этого Message, ресивер `test`, все скрипты проекта на L3 и общий порядок «L1/C → интерпретируемые тесты → машинная компиляция → endturn». Прямой вызов при известной цели и обычный выбор динамической цели должны сохранять порядок, скрытые параметры, результат, исключения и очистку. Переход к walker допустим перед входом в тело. При ошибке генерации частичный машинный блок остаётся неустановленным. Отдельно проверяются видимость общих неизменяемых данных и приватных данных акторов, корни и защита адресуемых мест.

До завершения ядра сторонние исходники и библиотеки из `third_party` не участвуют ни в одной сборке. [Следующий этап](../next_core_tasks_v3.md#after-kernel-20261127) проводит собственно полный runtime SLJIT от первой узкой специализации до всех поддержанных операций и ABI. Приёмка охватывает интерпретируемый и машинный caller/callee во всех четырёх сочетаниях, пределы автоматических проверок L2/L3, прямое ребро в сгенерированном коде, общее поведение выходов и `endturn`. Время генерации, размер кода, пиковую память и время исполнения измерять отдельно (§9).

"""+s[a:];put(p,s)
for l in ('en','ru'):
 p=f'docs/spec/kernel-implementation.{l}.md';s=get(p);p1=s.index('\n',s.index('# '));extra={
 'en':"""<a id="interpreter-jit-stages"></a>
## Shared interpreter operations and the runtime SLJIT stage

Complete the common parser and Expression grouper first. The kernel then completes one program graph, Message/Thread, directed `satisfies`, the Message-local primitive conversion table, the `test` receiver and the migration of every project script to L3. Share target selection, argument reception, physical places, owner/root lifetime, result and exit handling. Keep actor-local data out of shared machine code. Preserve level-specific checks, hidden ABI arguments, calls with a known target, and cleanup on `return`, failure, `finally` and `endturn`. The interpreter visits the chosen arm; a generator emits both control-flow arms without executing user code. Choose a walker before body entry so effects are observed once.

Every build excludes `third_party` until kernel acceptance. Full runtime SLJIT follows that boundary. Its acceptance covers all four interpreter/native call directions, explicit compilation with interpreted build tests before installation, direct known calls, fallback on unsupported targets, and separate measurements of generation time, code size, memory and run time. [Interpreter/JIT design](../LMX_INTERPRETER_JIT.md#kernel-before-jit) · [Implementation sequence](../../next_core_tasks_v3.md#kernel-complete-20261127).""",
 'ru':"""<a id="interpreter-jit-stages"></a>
## Общие операции интерпретатора и этап runtime SLJIT

Сначала завершают общий парсер и группировщик Expression. Затем в ядре доводят один граф программы, Message/Thread, направленный `satisfies`, таблицу примитивных преобразований контекста Message, ресивер `test` и перевод каждого проектного скрипта на L3. Общие операции охватывают выбор цели, приём аргументов, физические места, владение/корни, результат и выходы. Данные актора сохраняют отдельно от общего машинного кода. Требуется сохранить проверки по уровням, скрытые аргументы ABI, вызов известной цели и очистку при `return`, отказе, `finally` и `endturn`. Интерпретатор посещает выбранную руку; генератор выдаёт обе ветви управления без исполнения пользовательского кода. Выбор walker делают до входа в тело, чтобы эффекты произошли один раз.

Все сборки исключают `third_party` до приёмки ядра. Полный runtime SLJIT следует после этой границы. Его приёмка охватывает четыре направления вызовов интерпретатора и native, явную компиляцию с интерпретируемыми тестами перед установкой, прямые вызовы известных целей, переход к walker для неподдержанных целей и раздельные измерения времени генерации, размера кода, памяти и времени исполнения. [Проект интерпретатора/JIT](../LMX_INTERPRETER_JIT.md#kernel-before-jit) · [Порядок реализации](../../next_core_tasks_v3.md#kernel-complete-20261127)."""}[l]
 s=s[:p1]+'\n\n'+extra+'\n'+s[p1:];put(p,s)
p='docs/spec/README.md';s=get(p);a=s.index('\n');s=s[:a]+"""

**Tensor revision, 27 November.** The [complete specification](TENSOR_EXPRESSIONS.md) defines Array, depth, square operations, writes and fuse. The [square subparser](BRACKET_SUBPARSER.en.md) and [notation operators](LMX_grammar.en.md#expression-notation) belong to the first implementation stage. The [technical proposal](../TENSOR_IMPLEMENTATION_PLAN.md#integration-v3) maps the operator inventory to the [active sequence](../../next_core_tasks_v3.md#grammar-complete-20261127).
"""+s[a:];s=s.replace('**Latest follow-up — sized axes','**Sized axes');put(p,s)
p='docs/spec/CORE.md';s=get(p);a=s.index('\n');s=s[:a]+"""

The active kernel milestone completes one graph, Message, `satisfies`, the receiving `test`, the primitive conversion table reachable in each Message, and every project script on L3. First finish grammar, parsing and Expression grouping. All builds exclude `third_party` through kernel acceptance. Full runtime SLJIT and the remaining integrations follow. [Kernel acceptance](../../next_core_tasks_v3.md#kernel-complete-20261127) · [Interpreter and JIT](kernel-implementation.en.md#interpreter-jit-stages).
"""+s[a:];put(p,s)
print('Working proposal, release and integration pages, kernel pair and JIT sequence updated.')
