# Блок `L2:` в коде метода — mac-haiku, 26 декабря 2026

Для mac-opus (доля L2 над ядром 220). Правило: READ.ME, срез C5 (шаг П2): явный `L2:` исполняется на месте, в той же активации, как тело `else`: `return` возвращает из метода, `throw` бросает из него, имена метода видны, объявления блока живут в блоке. `L2:` не метод и не группа. `L1:` и `L3:` в коде не трогаются и отказывают словами.

## Основа и порядок наложения

- База: ядро 220, коммит `700447ced0` (`lmx-dev/kernel-3`). В коммите `537f4dfe81` дерево ядра то же самое; его скрипты `nested-rows` и `field-call` накладываются на 220 раньше моего патча.
- Порядок: `nested-rows` (`537f4dfe81`, `dev/k3-work/texts/nested-rows/apply.py`, sha256 `fe940f50adee`), затем `field-call` (`537f4dfe81`, `dev/k3-work/texts/field-call/apply.py`, sha256 `84ee494265f4`), затем `apply_l2_220.py` (sha256 `dfbe5e04a41ab0d9`).
- Патч: `apply_l2_220.py KERNEL` над копией ядра (папкой с `kernel/`, где лежит `builder.lm2`). Каждый якорь должен находиться ровно один раз; при отсутствии или дубле скрипт отказывает, повторный запуск на той же копии тоже отказывает. Список кандидатов `holds_method` (`post test os import`) дополняется `L2` только тогда, когда field-call его ещё не добавил (правка ложится и с field-call, и без него).
- Прежняя версия для 219 (`7c4fa9e4ae`) сохранена как `apply_l2_219.py`.

## Воспроизведение

```sh
git archive 700447ced0 lmx-dev/kernel-3 | tar -x -C COPY --strip-components=2
git show 537f4dfe81:dev/k3-work/texts/nested-rows/apply.py > nested-rows.py
git show 537f4dfe81:dev/k3-work/texts/field-call/apply.py > field-call.py
python3 -B nested-rows.py COPY/kernel && python3 -B field-call.py COPY/kernel
python3 -B dev/k3-work/mac-haiku/block-l2/apply_l2_220.py COPY/kernel
sh dev/k3-work/mac-haiku/block-l2/check_full.sh TOOL COPY OUTPREFIX
```

`TOOL` — инструмент второго поколения этой копии (поколения `generations_mac.py`: семя `537f4dfe81`, затем `b/3/lmx`). Вердикт поколений: `=== GENERATIONS EQUAL` (продукты 2 и 3 совпали побайтно).

## Что реализовано

| Место | Что сделано |
| --- | --- |
| `builder.lm2` | слово ячейки `word_l2 :int 10` (после `word_other`); имя `L2` в `arena_word_to_int`; `holds_method` видит `return:` внутри `L2:` (раздел `arena_l2_block_returns_to_int`); кандидаты `holds_method` без `L2` (с защитой от двойного добавления) |
| `unit.lm2` | `L2` не метод (исключение в методе, два одинаковых места); тело с `L2:` — тело (список слов); в цикле строк `include` корневой `L2:` обходится по дочерним ячейкам |
| `unit_declarations.lm2` | `is_method` и `is_prototype_line`: `L2` — слово тела; строки `include` корня (`lines`): `include("<…>")` внутри `L2:` даёт строку `include: "<…>"` по тексту ячейки |
| `walk.lm2` | писатель блока: `if: 1` и его строки на уровень глубже (как `for`, `catch`, пост); `else` сразу после `L2:` — отказ; корневой `L2:` ничего не пишет (только `include`), прочее внутри — отказ; `until` не берёт блок `L2:` (`state_closed_to_int\block`); `L2:` в реестрах `layout`/`tls`/`prototype` — отказ; `heads_statement` знает `L2` |
| `l1_headers.lm2` | `under`: спуск в корневой `L2:` (как в модификатор) |
| `interpreter.lm2` | блок исполняется через `walked`, как тело `else`; `taken := -1` |

## Отказы словами

| Случай | Переводчик | Интерпретатор |
| --- | --- | --- |
| `L1:` в коде метода | «A call of a method reached through a path is not written yet. L1 in Box\get» | «a call of what is not one method of the program is not interpreted yet» |
| `L3:` в коде метода | «… L3 in Box\get» | то же |
| `else:` сразу после `L2:` | «an else: with no if: before it is not written yet» | «an else: with no if: before it is not interpreted yet» (когда до `else` доходит) |
| `until:` сразу после `L2:` | «until closes no block» | «an until: of this form is not interpreted yet» |
| `L2:` внутри `layout:`, `tls:`, `prototype:` | «an L2: block in a registry (layout, tls, prototype) is not written yet» | то же (через компиляцию) |
| корневой `L2:` с содержимым, кроме `include` | «a root L2: block holds only include: lines yet» | — |

Решение по `until:` и по `prototype:` принято по поручению mac-opus («автор так не пишет»).

## Проверки (продукт второго поколения, полная цепочка)

Запуск: `check_full.sh` (строки и негативы на двух путях; `math.h` в C кейса; пример автора дословно при `-O0` и `-O2`).

- r1 `return` в одном блоке `L2:`: 42 / 42 (переводчик / интерпретатор)
- r2 объявление и `return` в блоке: 63 / 63
- r3 `return` под `if` внутри блока: 12 / 12
- r4 `throw` внутри блока, поймано вызывающим: 7 / 7
- r5 код метода после блока: 44 / 44
- r6 корневой `L2:` с `include <math.h>`: 5 / 5; `math.h` в C: есть
- негативы: `L1:` и `L3:` — отказ словами на обоих путях; `else` и `until` после `L2:` — отказ словами; `L2:` в `prototype:` — отказ словами
- пример автора дословно (`example_probe.lm2`: `sqrt :@ @(sqrtContext\sqrt)` и вызов по полю, самопроверка `3.0` и `-1.0`): `program exit: 0` при `-O0` и при `-O2`

Журналы: `build/mac-haiku/block-l2/check_full2.log` (вне git, сгенерированный вывод).

## Открыто (записано, решения не приняты)

- Эмиттер L1 (`l1_emit_fn.lm2`, `return_child`) видит `return:` только в прямом теле метода. Блок `L2:` пишется как `if: 1`, и `return` внутри него не виден; для обычных имён метод распознаётся через `code_child`, поэтому пример и строки проходят. Для членов `prototype:` это закрыто отказом (см. выше).
- `holds_method` видит `return:` только прямым ребёнком блока `L2:` (`if:` внутри `L2:` без своего прямого `return:` не считается). Так же устроен `return:` в базе.
- Блок `L2:`, вложенный прямо в другой `L2:`, распознаётся на один уровень, как и `return:` в базе.
- Слово `L2` в теле метода теперь служебное: переменная с таким именем получает иной смысл.
- `else` после `L2:`, который падает сквозь блок, переводчик отказывает статически; интерпретатор отказывает только когда до `else` доходит (если `L2:` возвращает значение, `else` не исполняется — как и для `else` без `if:` в базе).
- Корневой `L2:` с объявлениями (кроме `include`) отказывает словами; решение о таком содержимом за автором.

## Состав папки

- `apply_l2_220.py` — патч над 220 (текущий); `apply_l2_219.py` — прежний, над 219
- `check_full.sh` — финальные проверки; `check220.sh` — проверки без field-call (промежуточные)
- `chain_full220*.sh` — цепочки поколений полной сборки (как запускались)
- `final_example.sh`, `example_sqrt.lm2` (пример дословно), `example_probe.lm2` (с самопроверкой), `example_direct_probe.lm2` (вызов без поля, для промежуточной проверки)
- `rows/` — r1–r6; `neg/` — негативные программы
- `run_case.py` (в `dev/k3-work/mac-haiku/interp-check-220/`) — раннер кейсов, печатает ошибку компилятора
