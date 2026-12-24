# Четыре вещи из обзора Astra 24 декабря (lmx-dev/review/astra/24-Dec-2026/drafts.md, раздел 2) — где уже записаны

Только места (без чтения содержания). main, 24 декабря 2026. (a) — записано ли как недостаток или срез у нас; (b) — слова книги `html/LMX_semantics.en.md`.

## 1. `acceleration` (книга 6.2, `:593–611`): `nil` и пропущенная сторона; `required`

(a) Записано:
- `dev/k3-work/examples/TABLE.md:93` — строка блока 74, «6.2 User operations and grouping», «`` `acceleration`8 `` yields 4…»; `TABLE.md:228` — `11 the name is not declared` → блок 74 `acceleration(8, 3)`, «не проверено отдельной пробой».
- `dev/k3-work/examples/NEXT.md:22` — «`nil` and a group returned by a call answer 15, not 11 | eb4f71c55» (срез в очереди).
- `dev/k3-actors/fable/OPERATOR-BY-TYPE-20261223.md:19`, `:109` — «`sys.operators`: the book's `acceleration` (:593)».
- `work_plan.md:941` — «Пропущенная сторона при каждом применении получает `nil`» (план, владелец не назван в строке).
- Чей текст: примеры в `dev/k3-work/examples/` — агентские (examples); `work_plan.md` — план (Opus).

(b) Книга:
- `:597–606` — блок `operators: T :lmx … acceleration: if: left = nil / required: right`.
- `:609` — «In an admitted registered form, an omitted side receives `nil` and remains unsupplied for `required`; an old value does not replace the missing side. A written numeric `0` is a supplied value. `required` retains its call-time check and its executable CODE check…»
- `:2690` — «Explicit zero, `nil`, a null pointer, an empty Structure and an uninitialized value all differ from omission. Thus `required` checks that an argument was actually supplied…»
- `:1163` — «Zero and explicit nil count as supplied values.»
- `:3531` — «omission and an explicit `nil` are different.»

## 2. `length(sys.operators)` и таблица `sys.operators`

(a) Записано:
- `dev/k3-actors/fable/OPERATOR-BY-TYPE-20261223.md:19` (пункт 5, «a user operation is a record of `sys.operators`»), `:89` («`sys.operators` (no match in the kernel)»), `:100` (пункт 3, «The written form of a registration in `sys.operators`»), `:144` («The record of `sys.operators` holds the address of a METHOD (html :590)»).
- `work_plan.md:327` — «Регистрация пользовательских операторов по правилам 01 §11» (ссылка на `lmx-dev/redesign/astra/01-LMX-rules.ru.md#11`).
- `dev/k3-work/examples/TABLE.md:93` (см. п. 1).

(b) Книга:
- `:588` — «A user operation is registered in `sys.operators`. Registration describes a unary or two-sided form, including the attachment side for a unary form.»
- `:590` — «A storage record in `sys.operators` contains `operation :@`, the ordinary method’s address, and `template :lmx`, a reference to its form Structure. Template fields `left :int` and `right :int` describe the sides: 0/1 is prefix, 1/0 suffix, and 1/1 two-sided; 0/0 is not an operator.»
- `:590` (конец) — «The translator obtains registration addresses before execution; native L2 does not look them up by string names.»
- `:521` — таблица приоритетов: «| User operators | Explicitly registered `sys.operators` forms | Highest precedence class |».

Ядро (lmx-dev/kernel-3/kernel): `sys.operators` и чтения/записи его записи — **не найдены** (grep `sys.operators`, `user operator`, `registered form`, `operator registration`: 0 совпадений). Совпадения по слову `operators` — таблица кодов Static (`static.lm2:27`, `operators:` — «the operations of integers that Static evaluates»), `fold.lm2:112`, `interpreter.lm2:705–744` и `builder.lm2:976` (`operators :int`, контекст не разбирался).

## 3. Сумма двух Arrays простым `+` (проба `array_plus`, отказ 15 «array b»)

(a) Записано:
- `dev/k3-work/mac-numbers/kernel-3/tests/walk-own-reference.txt:6606` — «array_plus_number_is_not_written_yet» (mac-numbers; отказ «не записано»).
- `dev/k3-work/examples/TABLE.md` — `:228` и `:234` (`frame_nogroup`, `11 the name is not declared`), «array b» в таблице не найден по этой строке.
- `dev/k3-work/examples/PROGRAMS-BY-KERNEL.md` и `outcomes-gen61-2.tsv` — упоминают отказы (не разбирал).

(b) Книга:
- `:699` — «Ordinary Array expressions reuse scalar operations element by element. `a * b + e`, comparison `=`, and assignment `:=` follow their Array contracts.»
- `:834` — «Arrays reuse these same scalar operations and contexts. Vectorization and tensor processing preserve the chosen meaning of addition and other operations.»
- `:743` — таблица операций: «| `A [+] B`, `A [-] B`, `[-]A` | Addition, subtraction, negation |».
- `:676` — «For standard elementwise traversal, called **Map**, depth counts the Array’s traversed axes.»
- `:680` — «For elementwise arithmetic it agrees with depth 0, while a whole-Array operation distinguishes them: `A [*] B` receives whole matrices.»

Книга говорит «element by element» для `a * b + e` (`:699`), для `+` — без `[+]`, сказано только «reuse scalar operations», а `[+]` — отдельная форма в таблице (`:743`). Прямой фразы «`a + b` двух Arrays поэлементно» в книге, по этим местам, нет.

## 4. Frame под `independent` (проба `joint_path`, `register_path`: отказ 15 «frame_nogroup independent»)

(a) Записано:
- `dev/k3-work/examples/TABLE.md:234` — `frame_nogroup …` | 1 | блок 80 | «`Step\add()`, когда `Step` вложен в класс программы (в корне файла проходит)».
- `dev/k3-work/coder/kernel-3/kernel/walk.lm2`, `dev/k3-work/mac-numbers/kernel-3/kernel/walk.lm2`, `dev/k3-work/examples/kernel-3/kernel/walk.lm2` — копии с тем же отказом (агентские копии; в main — см. ниже).
- `docs/core_catalog/core/selfbuild_index.lmx` — единственное место в main, где найдены `joint_path`/`register_path` (каталог, не проба).

(b) Книга:
- `:1583–1585` (`9.3.3 independent`): «`independent` constructs a root with parent = 0, retaining its fields and internal links. It does not change an existing object's parent.»
- `:242` — «When executed, `independent` cuts the constructed value’s outer lexical link.»
- `:1544–1550` (таблица `9.3`): «| `independent` | Sets a new root's parent to 0 |».
- `:1595` — «`independent` also sets the new root’s parent.»
- `:933` — «A modifier such as `const`, `context`, `required`, `immutable` or `independent` preserves the root declaration meaning of the item it…»

Ядро (main, lmx-dev/kernel-3/kernel): слово `frame_nogroup` — **одно место**: `walk.lm2:9431`, в `state_slot_out_to_int` (заголовок `walk.lm2:9105`): `return: Walk\state_form_to_int\note(state "frame_nogroup")` при `state\group = 0 && sys_method = 0` после проверки `state\named > 1` (`:9428–9430`, «the name is declared more than once at this level; write (i)name»). Отказ «frame under independent» (с `independent` перед группой или Frame) по слову в ядре **не назван**.

## 5. Правило: отказанный перевод останавливается и дальше ничего не пишет

Найдено (частично, по форме, а не по всему переводу):
- `lmx-dev/kernel-3/kernel/walk.lm2:6–7` (шапка модуля): «where it holds a form that the walk does not write yet it says that form in state form and goes no further in it. The walk reads the graph and never writes to it.» — правило **на уровне формы**, не всего перевода.
- `lmx-dev/kernel-3/kernel/graph_walk.lm2:5`, `writer.lm2:4`, `parser_service.lm2:5` — «writes nothing» (о других модулях).
- `walk.lm2:6410` — «it writes nothing here» (отказ имени, повтор объявления).

Не найдено: в `AGENT_RULES.md`, `AGENTS.md`, `docs/spec/CORE.md`, `tools/lmx_dev/*.md` — прямой фразы «после первого отказа перевод ничего не пишет; второй диагноз — ошибка» нет (поиск «первый отказ», «второй отказ», «first refusal», «no further», «nothing more is written»: 0 по этим документам). В книге по «refused … stop» — 0.

## Оговорки

- Номера строк в `work_plan.md`, `OPERATOR-BY-TYPE` и `TABLE.md` — по текущим файлам main.
- Копии `walk.lm2` в `dev/k3-work/*` — агентские, в main не проверялись построчно.
