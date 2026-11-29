# Формы структурного вызова на принятой связке `coder-p0a2f02`

Sonnet, 29 ноября 2026. Дополнение и поправка к `REPORT.md`. Дерево не
менялось, все запуски через `lmx-dev sandbox-build` в частной копии стадии
(`forms/stage`). Графовые строки — `lmxtool graph-check` (интерпретатор, native,
forced). Программы L2 — `lmxtool suite` (штатная сборка из `.lm2`, запуск native
и forced). Машинный модуль — трансляция, L1, gcc, запуск.

## Поправка к REPORT.md

Там сказано, что `Step\add()` и `call(Step\add)` на программном пути L2
транслируются, и ближайший шаг предлагал расширять этот запуск. После сборки и
запуска это неверно: `Step\add()` выполняется **без эффекта**, а
`call(Step\add)` над телом, читающим вход из DATA, останавливает R0. Работающего
запуска, который достаточно расширить, для `C()` нет. Графовый native и forced
теперь проверены.

## Формы (`forms/make_forms.py`; пробы `forms/graph`, `forms/hosted`, `forms/hosted2`)

| Форма | По норме | Graph, три пути | Программа L2 |
| --- | --- | --- | --- |
| `Step\add()` | 5 | 5 | **сборка и запуск проходят, значение не меняется** (v1, v4, v6, v8) |
| `Bump()` (корневая Structure) | выполняется | не гонялась | **без эффекта** (v7) |
| `Step\add(2)` | 2 | 2 | `assignment value has incompatible type` |
| `Step\add(x := 2)` | 2 | 2 | `assignment value has unknown type` |
| `call(Step\add)`, тело читает `x` из DATA | 5 | 5 | **собирается, `R0 was stopped: its turn failed`** |
| `call(C)`, тело без входов (`Step\add`, `Bump`) | выполняется | — | выполняется (v5, v9) |
| `call((2) Step\add)` | 2 | 2 | `root operation not walkable yet: a reference compared with a number other than 0` в позиции группы |
| `call(Args Step\add)` | 2 | 2 | 2 |
| `call(args := Args; code := Step\add)` | 2 | 2 | `unresolved name` `args` |
| `call(code := Step\add)` | 5 | 5 | `unresolved name` `code` |
| Все формы с результатом: `sum(2 3)`, по именам, `call((2 3) …)`, `call(C)`, `C()`, отброшенный результат, инициализатор | 5 | 5 | `return with a value in a callable that returns nothing` на теле `sum` |
| контроль `fn:` | 5 | 5 | 5 |
| `call((2 3) add)` над `fn:` | историческая цель | интерпретатор отвечает 5 | `call has no value` |

## DATA из `parent(C)` (`forms/make_parent.py`)

У `Data` поле `int: k 3` и тело `read`; вызов `call(Data\read)`.

| Проба | По норме | Graph | Программа L2 |
| --- | --- | --- | --- |
| p01 тело читает `k` | 3 | 3 | R0 остановлен |
| p03 то же из `fn go`, где есть `int: k 9` | 3 | 3 | **9: вместо DATA взято значение вызывающего** |
| p02 тело читает `parent()\k` | см. ниже | ответ 3 | `unknown method` `parent` |
| p04 тело пишет константу | 4 | 4 | 4 |
| p05 явный путь `Data\k` | 3 | 3 | 3 |

## Машинный модуль (`forms/machine`)

`add(2 3)` и `five()` над `fn:` работают. `call((2 3) add)` и `call(five)` в
позиции значения отказывают: `call has no value`. Structure объявить нельзя
(`REPORT.md`).

## Где это в исходнике

`selfbuild/src/l2src/l2_frontend_emit.lm2:5041-5047`: если головой стоит имя
обычной Structure и тело пустое, проверка возвращает успех — «The Frame of an
ordinary named Structure is a structural value, not a call». В порождённом L1
для `Bump()` строится свежая пустая Structure, допускается по модели и
записывается ссылкой в слот; `lmx_call_launch` есть только у `call(Bump)`
(`forms/run03/hosted/v7_unit_structure-native/p.lm1` и
`…/v9_unit_call-native/p.lm1`).

## Противоречие, которое надо снять до закрепления контроля

План (`next_core_tasks_v3.md`, первый приоритет, пункт 2): «Тело явно читает
поле своих DATA через `parent()`». Книга
(`docs/spec/LMX_semantics.ru.md`, таблица `#parent-receiver`, строка 172):
`parent()` без аргумента — это `parent(D)`, где `D = parent(C)`. По книге
`parent()\k` в `read` ищет `k` у родителя `Data`, а не в `Data`; графовый путь
отвечает отказом, что с этим согласуется. Поле своих DATA читается голым именем
или `parent(C)` с явным кодом.

## Не проверено

Контроль `parent = 0` (`independent`) не писал. Вызовы с неоднозначным выбором
W/E не гонял.
