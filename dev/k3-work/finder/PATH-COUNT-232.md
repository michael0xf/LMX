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
