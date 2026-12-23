# Прогон форм управления и вызовов на паре 95a739610 (haiku, 23 декабря 2026)

Пара: ядро `95a739610` (дерево `kernel-3` совпадает с `7f54b4715`: между ними менялись только скрипты приёмки в `tools/lmx_dev`); инструмент `7f54b4715` (общий, COMMIT). Корень перевода: `k3-root-haiku-95a739610-094057`, создан от `HEAD` 95a739610 (09:41). Программа: `gen_control_calls.py`, 23 ячейки и контроль; ячейка c20 исправлена по книге (`until` — постусловие именованного метода `step`, значение 3).

## 1. Полная программа ControlCalls (23 ячейки): перевод отказан (exit 15)

Инструмент перечисляет все отказы; вот полный список:

| место | отказ инструмента | комментарий |
|---|---|---|
| `c04` | call_method loop | вызов вложенного метода в теле с `until` |
| `c09` | call_method inner | вызов вложенного метода с местами владельца |
| `c18` | operation whose operands only a conversion joins p | указатель на метод `p :@ @M1\value` |
| `c19` | то же | перенацеливание `p := @M2\value` |
| `c20` | call_method until (в `Upto\step`) | `until` внутри именованного метода читается как вызов |
| `c21` | call_method loop | как `c04` |
| `c22` | operand_field calc | именованный актуал `(1)a := 9` в пути вызова |
| `c23` | a declared value that names another input, to be computed in the method's frame b | ожидаемый отказ (join125) |
| группа `Hval` | name int | группа без полей; через неё `c14`, и `c15` через `Ct` |

Полная программа не переводится, пока эти формы не записаны. Значения остальных ячеек по полной программе не получены.

## 2. Нативная программа из 13 ячеек (c01 c02 c03 c05 c06 c07 c08 c10 c11 c12 c13 c16 c17)

Без отказавших ячеек и групп (`NOT_NATIVE_TODAY`, `NOT_NATIVE_GROUPS` в генераторе):

- семья: перевод exit 0 (10 с), прогон exit 0, расхождений нет;
- контроль (`c01` ожидание +1): перевод exit 0, прогон exit 1, одна строка `control_calls_if_else 2` (значение `c01` равно 2, при контроле ожидается 3).

## 3. Семья Arrays на той же паре: m05

- семья (17 ячеек, с `m19` и списком `m21`): перевод exit 0, прогон exit 0, расхождений нет. `m05` (копирование int) зелёный; на `8bfd70b30` давал `arrays_copy_int 1`;
- контроль: перевод exit 0, прогон exit 1, одна строка `arrays_declaration_int 3`.

## 4. Что ждёт join125

- `c14`, `c23` — вычисляемые объявленные значения: нативно из join125;
- `c04`, `c09`, `c20`, `c21` — вызовы вложенных методов и `until` внутри именованного метода;
- `c18`, `c19` — указатели на методы;
- `c22` — именованный актуал в пути вызова.

После join125 полная программа (23 ячейки) переводится заново на паре того же коммита.

## Пара ad7049901 (инструмент ad7049901, корень k3-root-haiku-ad7049901-100728; 10:07–10:09)

Семья, 13 ячеек (c01 c02 c03 c05 c06 c07 c08 c10 c11 c12 c13 c16 c17): перевод exit 0, прогон exit 0, расхождений нет.
Контроль (c01 +1): перевод exit 0, прогон exit 1, одна строка `control_calls_if_else 2`.

Одиночные строки — отказы инструмента, слова:

| строка | exit | слова инструмента |
|---|---|---|
| c04 | 11 | a single declaration has one value n (ControlCalls\c04); L1Unit: a cast TYPE that is not one system TYPE name is not written in this slice (at the name cast) |
| c21 | 11 | a single declaration has one value s (ControlCalls\c21); та же строка L1Unit |
| c09 | 15 | a form is not written yet: call_method inner (ControlCalls\c09) |
| c14 | 15 | a form is not written yet: name int (ControlCalls\Hval) |
| c15 | 15 | a form is not written yet: name int (ControlCalls\Hval) |
| c18 | 15 | an operation whose operands only a conversion joins p (ControlCalls\c18) |
| c19 | 15 | то же (ControlCalls\c19) |
| c20 | 11 | return: takes one value; several are written as a group n (ControlCalls\Upto); та же строка L1Unit |
| c22 | 15 | operand_field calc (ControlCalls\c22) |

Изменение относительно пары 95a739610 с инструментом 7f54b4715: строка c15 там переводилась и печатала `matrix value 9` (прогон 10:02:02, до смены инструмента в 10:03:44); на ad7049901 отказана в Hval (name int). Остальные отказы совпадают на обоих инструментах (старый прогон семьи 10:00:55).

Прогоны pr2 и pr3 (1004 и 1006) шли на корне 95a739610 с инструментом ad7049901: это не пара, их не учитывать.

## Пара 1af02713a (инструмент 1af02713a, корень k3-root-haiku-1af02713a-103113; 10:31–10:33)

COMMIT инструмента 1af02713a до и после перевода. Семья, 15 ячеек (c01–c03, c05–c08, c10–c17, с c14 и c15): перевод exit 0, прогон exit 0, расхождений нет. Контроль (c01 +1): прогон exit 1, одна строка `control_calls_if_else 2`.

| строка | exit | результат |
|---|---|---|
| c04 | 15 | call_method until (ControlCalls\c04) |
| c09 | 15 | call_method inner (ControlCalls\c09) |
| c18 | 15 | an operation whose operands only a conversion joins p (ControlCalls\c18) |
| c19 | 15 | то же (ControlCalls\c19) |
| c20 | 15 | call_method until (ControlCalls\Upto\step) |
| c21 | 15 | call_method until (ControlCalls\c21) |
| c22 | 15 | operand_field calc (ControlCalls\c22) |
| c23 | 0 | печатает 45 (держится, нативно) |
| c24 | 0 | печатает 1 при ожидании 0 (без следа: неиспользуемое значение вычислено; строка для мендинга Соннета) |

Старые одиночные строки c14 и c15 на диске не используются: семья их содержит.
