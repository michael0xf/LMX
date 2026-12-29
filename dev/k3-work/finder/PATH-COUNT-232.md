# PATH-COUNT-232 (finder, для speed и fable_pc; второй проход)

Замена прежнего счёта (коммит 19d133154): старый скан обрывал путь на `[` и не видел вычисляемых шагов. Этот — построчный разбор: имя, `\имя`, `\(…)`, `[…]`, `имя(…)` после шага. Дерево: worktrees/join232, kernel-3/kernel; для библиотек и Commander — дерево main.

**Оговорки.** (1) Разбор по тексту, без парсера; строки в кавычках и комментарии убраны. (2) **Указатель (`:@`) по тексту не различим:** шаг через поле `:@` нельзя отличить от обычного поля без типа; поэтому «остановка на указателе» не посчитана — она сидит внутри «static». (3) «Вызов `\f(x)`» — счётчик stop=call: путь кончается вызовом метода (обычный вызов), это не вычисляемый шаг. (4) «Локальное» имя — объявлено в том же файле (`Имя:` или `Имя :`); «не локальное» — не объявлено в этом файле (пришло через import/include, из другого модуля или из другого файла проекта); проверка по объявлениям не полная.

## 1. Kernel (join232, kernel-3/kernel, *.lm2)

- путей с ≥1 шагом после первого имени: **63620**
- остановка (stop): call: 33913; index: 1213; static: 28494; 
- первое имя: local: 39556; not_local: 24064; 
- не локальные первые имена — по файлам:

| файл | путей с не локальным первым именем |
|---|---|
| walk.lm2 | 9980 |
| interpreter.lm2 | 2849 |
| unit.lm2 | 779 |
| builder.lm2 | 660 |
| tool.lm2 | 504 |
| writer.lm2 | 487 |
| reader.lm2 | 434 |
| native_rows.lm2 | 411 |
| graph_tool.lm2 | 401 |
| native_thunks.lm2 | 330 |

- не локальные первые имена — самые частые:

| первое имя | путей |
|---|---|
| Printer | 5274 |
| LowerOut | 5177 |
| Memory | 2551 |
| Types | 2048 |
| Names | 1774 |
| Records | 1060 |
| Thread | 437 |
| Builder | 425 |
| Walk | 408 |
| L1Graph | 351 |

## 2. Библиотеки и Commander (main)

- путей: **33572** (библиотеки lmx-dev/libraries и docs/com.mtk.map)
- остановка (stop): call: 12368; index: 861; paren: 2; static: 20341; 
- первое имя: local: 25805; not_local: 7767; 
- по файлам, с не локальным первым именем (топ-8):

| файл | путей |
|---|---|
| docs/com.mtk.map/lmx_commander/native/window.lm2 | 657 |
| docs/com.mtk.map/lmx_commander/native/tree.lm2 | 264 |
| docs/com.mtk.map/lmx_commander/native/live.lm2 | 218 |
| docs/com.mtk.map/lmx_commander/native/ide.lm2 | 192 |
| lmx-dev/libraries/catalogue/catalogue.lm2 | 191 |
| docs/com.mtk.map/lmx_commander/native/tables/changes_check.lm2 | 171 |
| docs/com.mtk.map/lmx_commander/native/machine.lm2 | 164 |
| docs/com.mtk.map/lmx_commander/native/gui/navigation.lm2 | 155 |

## 3. Не сделано

- Читатели ячеек-шагов (Printer, Walk, Interpreter, translator, SLJIT, copier): не сделаны.
- Указатели `:@` как остановка: не различимы текстом (см. оговорку 2); нужен разбор типов.
- Статический префикс по каждому пути: только число в колонке «шагов до остановки» в tsv, не свод.

## 4. Не объявленные в файле первые имена: деление (по запросу speed)

Оговорка: класс (a) — имя совпало с заголовком Structure где-либо в том же дереве (kernel-3/kernel; lmx-dev/libraries; docs/com.mtk.map), не проверено, что это именно тот же сборочный набор. Класс (b) — остальное, в файле есть import: или include:; имя не проверено по членам импортированного модуля. Класс (c) — ни то ни другое (найдено во время прогона или неизвестно).

| дерево | (a) корневая Structure дерева | (b) import/include в файле | (c) не найдено | всего |
|---|---|---|---|---|
| kernel (join232) | 23 833 | 231 | 0 | 24 064 |
| lmx-dev/libraries | 252 | 473 | 0 | 725 |
| docs/com.mtk.map (Commander) | 6 700 | 339 | 3 | 7 042 |

Десять файлов с наибольшим (b):

- kernel: static.lm2 108; ownership.lm2 44; interpreter_numbers.lm2 24; platform.lm2 12; collection.lm2 7; checkpoint.lm2 5; fold.lm2 4; l1_headers.lm2 4; l1_emit_fn.lm2 3; tool.lm2 3.
- libraries: mcp/agent/external.lm2 44; mcp/agent/jobs.lm2 40; catalogue/catalogue.lm2 37; mcp/agent/generator/publish.lm2 35; mcp/agent/statements.lm2 35; door/json/values.lm2 29; service/generator/model.lm2 28; math/math.lm2 27; mcp/agent/generator/branches.lm2 25; mcp/agent/generator/failures.lm2 25.
- Commander: src/native/snapshot.lm2 30; validation/native/text_pages.lm2 24; p0/native/text.lm2 19; lmx_commander/native/script.lm2 18; lmx_commander/syntax.lm2 18; validation/native/marked_text.lm2 18; p0/native/text_owner.lm2 12; validation/temporary/engine.lm2 12; lmx_commander/examples/catalogue/publish.lm2 11; validation/native/check.lm2 11.
