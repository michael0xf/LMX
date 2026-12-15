# Короткие формы обычного fn для контракта аргументов машины — SOL-HAIKU-NATIVE-ARG-FIXTURES-20261204-21

База: коммит `740b70f49`. Только чтение (`git show`, `git grep`, `git ls-tree`). Сборку не запускал, W3 не открывал, сессии не открывал. Ничего не записано вне этого каталога.

Эталоны — две группы записей коммита: `.expected` (дамп графа для `tests/graph/*.lm3`) и приёмка `dev/acceptance/a4-wide/baseline-a2/` (`graph-verdicts.tsv`, `full-verdicts.txt`). Записи `baseline-a2` старые: я их не воспроизводил и не запускал.

## 1. Что выбрано (минимум, по одной-две фикстуры на контракт)

| Контракт | Вход (коммит 740b70f49) | Источник эталона |
| --- | --- | --- |
| обязательный параметр без значения | `selfbuild/tests/graph/bind_place_required_absent.lm3` | `graph-verdicts.tsv` строка 53; `graph-full-4.tsv` строка 14 |
| собственное значение по умолчанию не заменяется вызывающим | `selfbuild/tests/graph/bind_place_default_kept.lm3` | `.expected` строка 2 (`seen 703`); `graph-verdicts.tsv` строка 46 |
| вычисляемое значение по умолчанию не запускается, если его заменили или не использовали | `selfbuild/tests/graph/bind_place_computed_default.lm3` | `.expected` (ticks 0, seen 3, unused 1); `graph-verdicts.tsv` строка 42 |
| именованные актуалы структурного вызова (`call`/`fncall`) | `selfbuild/tests/graph/call_named.lm3` | `.expected` строки 25–27; `graph-verdicts.tsv` строка 96 (FAIL) |
| позиционный структурный вызов | `selfbuild/tests/graph/call_args_positional.lm3` | `.expected` строка 2 (`steps 73`); записи прогона нет |
| обычный fn: значения по умолчанию, именованные и позиционные актуалы | `selfbuild/tests/dyn/formal_defaults.lm2` | строки 515–520 `full-verdicts.txt`; строка полного списка 164 |
| `:=`-актуалы: именованные, `a: 5` и `a(5)` не именованная подача | `selfbuild/tests/dyn/named_assign_actuals.lm2` | строки 956–961; полный список 211 |
| выбранные именованные поля | `selfbuild/tests/dyn/named_actuals_selected.lm2` | строки 950–955; полный список 170 |
| позиционный актуал после именованного — отказ на переводе | `selfbuild/tests/dyn/named_assign_positional_after_refused.lm2` | строки 962–967; полный список 213 |
| порядок вычисления слева направо, отказ не вычисляет следующие | `selfbuild/tests/dyn/bound_order_axby.lm2` | строки 152–157; полный список 185 |
| каждый актуал принимается сразу после своего вычисления | `selfbuild/tests/dyn/entry_admission_order.lm2` | строки 459–464; полный список 189 |

## 2. Точные наблюдения из эталонов

**Graph (`graph-verdicts.tsv`, запись `baseline-a2`):**
- `bind_place_required_absent` (строка 53): `exit 0 | interp=PASS native=PASS forced=PASS | interp:ans3 native:stop forced:stop`. Ожидание по `.lm3`-заголовку: «a reached `required: value` with no place … refuses 3».
- `bind_place_default_kept` (строка 46): PASS во всех режимах, `interp:ok native:ok forced:ok`; `.expected`: `int: seen 703` (`callee() * 100 + callee(3)` при `x 5` в вызывающем).
- `bind_place_computed_default` (строка 42): PASS во всех режимах; `.expected`: `ticks 0`, `seen 3`, `unused 1`. `tick()` не запускается при актуале и при неиспользовании.
- `call_named` (строка 96): `exit 1 | interp=FAIL native=FAIL forced=FAIL | interp:ans5`. Эталон `.expected` задаёт `named 12`, `mixed 12`, `with_args 17`. В записи приёмки это **FAIL**; причина по записи не видна. Отмечаю как есть.
- `call_args_positional`: `.expected` задаёт `steps 73`; записи прогона в `baseline-a2` нет (поиск по коммиту пуст).

**L2 (`full-verdicts.txt`, режимы forced и native, все `gives 7` / `built`):**
- `formal_defaults`: строки 515–520. Заголовок (строки 1–6): «a call that gives no argument … takes the default of the callable the call selects, a call that gives one takes that argument (zero too), one call's argument does not change the next call's default».
- `named_assign_actuals`: строки 956–961. Заголовок (строки 1–7): «a named actual is written `a := value` … `a: 5` and `a(5)` are no named supply»; «Entry 7; 81-99 the failing step».
- `named_actuals_selected`: строки 950–955 (`gives 7`).
- `named_assign_positional_after_refused`: строки 962–967. Строка полного списка 213: `refuses … "a positional argument of tst after a named one"`, ожидаемый текст отказа на `7:17`. В записи: forced — «no L1 is left», «the refusal says the needle», «the translation refuses»; native — «no L1 is left», «the refusal says the needle», «the translation refuses».
- `bound_order_axby`: строки 152–157 (`gives 7`, forced и native). Заголовок (строки 1–6): «each actual is evaluated and received by its selected formal at once, a refusal leaving the following actuals unevaluated and the body not started».
- `entry_admission_order`: строки 459–464 (`gives 7`, forced и native). Заголовок (строки 1–6): «every actual is received by its formal right after its own evaluation … positional and named, native and the walker».

## 3. Применимость

**К Graph (интерпретатор, native, forced):** только `tests/graph/*.lm3` с `.expected`. Это дампы клеточного графа и вердикты по трём режимам (`graph-verdicts.tsv`). Для `bind_place_*` и `call_named` эталоны — по графу; для `call_named` вердикт FAIL, его нельзя считать подтверждённым.

**К L2 на фронтенде (`tests/dyn/*.lm2`):** эти входы не графовые дампы. Строки полного списка — `runs ... nf`: их прогоняет L2-раннер (`tools/l2/lmxtool.lm2`, `suite LIST REPO STAGE BASE FRONTEND …`), то есть результат зависит от переданного фронтенда. Записи `baseline-a2` фронтенд не называют, поэтому «старый фронтенд» здесь не подтверждён. Для проверки контракта машины эти записи дают только режимы native и forced; интерпретатор по ним не записан.

**Граф и .lm2:** сборщик графа читает путь `.lm2` как код L2 (`selfbuild/src/l2src/l2_graph_build.lm2`, строка 1644 в коммите), поэтому `dyn`-входы можно загрузить и в Graph, но их эталон — это вывод run, а не дамп графа. Смешивать эти два эталона нельзя.

## 4. Что не покрыто

- Позиционный структурный вызов (`call_args_positional`) без записи прогона.
- Интерпретатор для `dyn`-входов: записей нет.
- Причина FAIL у `call_named` в записи `baseline-a2`.
- Вычисление фактических значений слева направо в одном Graph-входе: есть в `dyn` (`bound_order_axby`, `entry_admission_order`), в графовых `.lm3` отдельного входа нет.
- Фронтенд, под которым записаны `baseline-a2`: не назван.
