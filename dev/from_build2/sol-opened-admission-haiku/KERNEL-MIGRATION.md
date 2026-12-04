# Миграция ядерных фикстур: групповой спред и повтор имени — SOL-HAIKU-ORDINARY-GROUP-20261204-15

Правило: `docs/spec/EXPRESSION_ALGORITHM.md` §6. `f((1 2))` — один актуал; метод выбирается обычным именем или явным индексом; перегрузки по альтернативным прочтениям нет. R15 из `LMX_semantics` не использовал для ожиданий. Сборок, Git, общего кода, документов и W3/W4 не трогал. Инвентаризационные скрипты и промежуточные файлы вынесены из папки отчёта в scratchpad: `C:/Users/mtkra/AppData/Local/Temp/claude/6d92abb4660ab27f/036f2e31-6780-4712-923b-0ed525b978e4/scratchpad/sol-kernel-inventory`.

## 1. Что такое «suite10» и lw_selftests

- `dev/leaf_writer/opus/l1/lw_selftests.sh` запускает `suite` на строках `dyn/graph_*` и `dyn/arena_hot_subsequence` из `tests/full-suite.tsv` стадии. Это **19 строк** (в прошлом журнале: `SUITE 19 rows, 0 failures`). Имя `suite10` к нему не относится.
- **suite10** — профиль `bootstrap:smoke` (`tools/lmx_dev/configure.py`, строки 59–67): `suite {stage}/tests/service-smoke.tsv`, успех `SUITE 10 rows, 0 failures`. Исходный список — `dev/acceptance/a4-wide/service-smoke.tsv`, **10 строк**. В стадии `s5-static-admission-20261204-013748` `service-smoke.tsv` нет; есть `smoke.tsv` (9 строк) — другой список.
- Инвентаризованы: набор lw (19), набор suite10 (10) — вместе 28 уникальных исходников — и полный `full-suite.tsv` (239 исходников) как надмножество.

## 2. Метод

- Фикстуры `.lm2` смешанные: C-обвязка через `c.` и LMX-программы, которые записываются в C-строках (`c.fputs("…fn: …")`), либо целиком LMX-файлы (`bits/`, `dyn/formal_default_type_refused`, `dyn/receiver_literal_unrepresentable_refused`).
- Сканер (`scan3.py`) извлекает LMX-программы и ищет: (a) групповой вызов `имя((…))`; (b) структурный спред `имя(S)`, где `S` — объявленная структура, а у `имя` два и более формала; (c) повтор `fn:`/`sub:` одного имени у одного владельца; ветки `win:`/`default:` считаются разными владельцами (выбор ветки до трансляции). Самопроверка на известном примере дала `GROUP` и `STRUCTARG`.
- Ограничение: текстовый поиск. Утверждения C-обвязки (счётчики `nargs`, сравнения результатов) не разбирались по смыслу; ожидания взяты из комментариев и арифметики выхода там, где они явно записаны.

## 3. Результат по набору lw (19) и suite10 (10)

**Ни одна фикстура из этих 28 не зависит от группового спреда, структурного спреда или повтора имени.** Миграция не требуется.

Строки для сверки: `dyn/graph_*`, `dyn/arena_hot_subsequence`, `dyn/index_integer_value`, `dyn/index_numeric_receive`, `dyn/index_checked_access`, `dyn/common_numeric_value`, `dyn/common_numeric_array`, `dyn/exact_scalar_storage`, `bits/bit_mixed_refused`, `dyn/receiver_literal_unrepresentable_refused`, `dyn/formal_default_type_refused`, `os/os_*` и `lib/`, `cdoor/`, `rr2/` — см. `sources.txt` в scratchpad.

## 4. За пределами двух наборов (полный full-suite, 239 исходников)

Найдены три случая, где ожидание зависит от правила, которое §6 отменяет. Они не входят в lw/suite10, но входят в полный список `full-suite.tsv`.

### 4.1. `dyn/p0_groups.lm2` — групповой спред

- Строка полного списка 197: `runs dyn/p0_groups.lm2 7 nf0`.
- Строки 7–8: `int: first add_fields((2 3))` и `int: second add_fields((operand) 3)`, `add_fields (int: a; int: b)`; ожидание выхода `7` (5 + 5 − 3). Под §6 каждая группа — один актуал; второй формал `b` не получает значения.
- **Минимальная миграция, сохраняющая итог 7:** `int: first add_fields(2 3)` и `int: second add_fields(operand 3)`; `return: (first + second - 3)` не менять. Ожидание 7 остаётся.
- **Назначение «группа остаётся одним обычным актуалом»** этим не сохраняется. Для него нужен отдельный контроль с одноформальным методом, например `fn: first_only (int: a) int` и `first_only((2 3))`. Исход такого вызова §6 **не задаёт** (один многополевой актуал в один `int` — допуск или отказ). Решение за автором; ожидание записать после решения.

### 4.2. `dyn/whole_arguments.lm2`, `dyn/whole_direct_fields.lm2`, `dyn/whole_unsupplied_formal.lm2` — спред полей структуры

- Строки полного списка: 196 (`whole_arguments`), 201 (`whole_direct_fields`), 341 (`whole_unsupplied_formal`). Все `runs ... 7 nf`.
- Заголовок `whole_arguments` утверждает, что вызов с одной структурой равен вызову с цепочкой её полей («решения автора 7–8 ноября 2026»). Ожидания 46 (`mytest(Args)`), 39 (`mytest(Only)`), 35 (`pack`), 10 (`g(GArgs)`) получены спредом полей. §6 прямо говорит, что `f(S)` не превращает поля S в произвольное число входов. Поэтому эти ожидания на текущем правиле неверны.
- **Минимальная миграция, сохраняющая числа:** заменить структурный актуал на именованные актуалы с `;` (форма `name := value; …`, проверена на стадии: `sum(a := 1; b := 2)` → 3):

| Строка | Было | Стало | Ожидание |
| --- | --- | --- | --- |
| `whole_arguments` 127 | `return: mytest(Args)` | `return: mytest(c := Args\c; a := Args\a)` | 46 |
| `whole_arguments` 113 | `return: mytest(Only)` | `return: mytest(a := Only\a)` | 39 (c по умолчанию 3) |
| `whole_arguments` 130 | `return: g(GArgs)` | `return: g(p := GArgs\p; q := GArgs\q)` | 10 |
| `whole_arguments` 133 | `return: g(SArgs)` | по образцу `g(GArgs)` с полями `SArgs` | как было |
| `whole_arguments` 110 | `return: mytest(pack)` | `return: mytest(a := 5)` (поле `a` задано слиянием) | 35 |
| `whole_direct_fields` 28 | `return: k(QZ)` | `return: k(q := QZ\q; z := QZ\z)` | как было |
| `whole_unsupplied_formal` 12 | `code := pick(Only)` | `code := pick(a := Only\a)` (`b` не задан, как в исходном случае) | как было |

- Эта миграция сохраняет числа, но **меняет назначение** фикстуры: «целая структура равна цепочке полей» становится «именованные поля дают те же значения». Исходное утверждение эквивалентности вызывает решение автора: либо контроль «структура как один актуал» с ожиданием по §6 (отказ или иной исход — решение автора), либо удалить эквивалентность из заголовка.
- Строки миграции не проверены сборкой; это эскиз, а не результат.

### 4.3. `dyn/whole_field_refused.lm2` — отказ по `satisfies`

- Строка 202, `refuses ... "satisfies is false in function argument"`: вызов `g(BArgs)` с `g (Point: p; int: q)`.
- Под §6 `BArgs` — один актуал, поэтому причина отказа может измениться. Ожидаемый текст отказа (needle) сейчас не проверен на текущем правиле; **источник менять не предлагаю**, пока не проверен исход. Нужно запустить эту строку на текущей стадии и сравнить причину.

## 5. Не требуют миграции (повторы имени — не перегрузка)

- `os_twins/*` (8 строк `twins`), `os/os_requirements.lm2`, `os/os_throws.lm2`: повторы `os_bump`, `os_twice`, `os_peek` и др. стоят в ветках `win:` и `default:` блока `os:`. Выбор ветки выполняется до трансляции (`OPUS-CODEX-20261022-OSBRANCH`, L2 §20). Одновременного двойного объявления нет. Пример: `os_twins/root_vertical_above_os.lm2`, строки 7–17.
- `dyn/bound_order_axby`, `named_actuals_selected`, `place_write_form`, `callable_place_fields`, `callable_place_signature`, `entry_admission_order`, `bound_typed_reception`: `f` объявлена у разных владельцев (`Places`, `Two`, `Dflt`, …). Например, `bound_order_axby.lm2` строки 51, 56, 61.
- `dyn/graph_private_binding.lm2`: `read` у `Library` и `Other`; вызовы по пути `Library\read()` и `Other\read()`.

Проверка по владельцам: ни в одном прямом файле `dyn/` нет двух объявлений одного имени у одного владельца.

## 6. Что не проверено

- C-обвязка полного списка: не разбирал, какие её ожидания зависят от числа актуалов по существу (`nargs` — параметр C-ABI, не спред LMX).
- Фактические исходы после миграции: не запускались (сборки запрещены).
- Причина отказа в `whole_field_refused`: не проверена (4.3).
- Решение по `first_only((2 3))` и по контролю «структура как один актуал» — за автором (4.1, 4.2).
