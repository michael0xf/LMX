# Инвентарь коротких входов для шага 404 — SOL-HAIKU-COMPILED-SIGNATURE-20261204-19

Только чтение и поиск. Сборку не запускал, W3 не открывал, сессии не запускал. Все пути и строки проверены по дереву коммита `f918f8f16` (`git diff` рабочей копии и `git grep`/`git show` для каждого цитируемого файла: совпадают).

Текст шага 404 в коммите: `next_core_tasks_v3.md`, пункт 8 раздела `#explicit-compilation-plan` (строки 6838 и 6856–6858). Связанный шаг 404 описывает: entry и compiled signature выбираются одной парой до binding actuals; live return ≠ ABI старого бинаря; в короткую приёмку входят изменение live return `size_t/ulong → int`, сохранение соседних bytes/context и выбор нового варианта после явной компиляции и endturn.

## 1. Старый машинный результат size_t/ulong после live return → int

**Нет.** Контроля изменения живого `return` после компиляции в дереве нет (`git grep -i 'live return|edited return'` в `selfbuild/tests` и `tests` — пусто). Прямые заметки: `steps/witnesses/m14-native-signature-20261115/notes.md`, строки 64–68 — «Do not read an edited live return as the ABI of an older binary» — перечислено как оставшаяся реализация, не как проверка.

Ближайшие существующие пробы (без правки после компиляции):
- `selfbuild/tests/dyn/common_numeric_array.lm2`, строки 5–9 (`fn: cn_array_rhs (...) ulong`) и 11–23 (запись в `[]: ulong items 2`, сравнение с `~0`, выход `return: 7` в строке 23). Строка полного списка 296: `runs ... 7 nf`. Ожидание: выход 7, RHS выполняется один раз.
- `selfbuild/tests/graph/sc_result_scalar_size_t.lm3`, строки 1–13, ожидание `sc_result_scalar_size_t.expected` строка 1: `size_t: r 3000000000U` (результат не урезается до int).
- `selfbuild/tests/dyn/common_numeric_value.lm2`, строки 32–35 — ветка «старый ULONG64/SIZE_T32 failure»; строка полного списка 295.

Чего нет: сравнения «прежний бинарный вход получает назначение прежней ширины» после правки return → int.

## 2. Соседние данные и канарейка

**Есть**, в `selfbuild/tests/dyn/exact_scalar_storage.lm2` (строка полного списка 284, `machine ... nf es_storage_check`):
- строки 568–580 — канарейка: результат `lmx_call_result_value` пишется в `canary`, `prior_context` сравнивается `memcmp`; для защищённого INT (`protected_int`, строки 574–581) ожидается статус 4 и `lmx_int_value_known == 0`; при ожидаемом отличии статус 4 и неизменный контекст;
- строки 583–592 — соседние байты: `protected + 1` и `protected − 1` через `lmx_walk_call_prim_dispatch` дают `LMX_CALL_NOT_CALLABLE`, а `2U*abi` байт остаются прежними (`memcmp`), коды возврата 110–112;
- строки 333–349 — соседние байты при описании скаляра (`wrapped + 1U`, `before`).
- Исходы по записи в `dev/acceptance/a4-wide/baseline-a2/full-verdicts.txt`, строки 477–478: `PASS exact_scalar_storage forced root0/root1: gives 7`.

Чего нет: канарейки и соседних байтов именно для живого `return` после компиляции и смены ширины `size_t/ulong → int`.

## 3. Выбор старой и новой версии вокруг endturn

**Нет.** `selfbuild/tests/dyn/code_write_words.lm2`, строки 1–3 (строка полного списка 121) прямо пишут: какое тело вызывает переопределённый callable до явной компиляции и endturn, «не фиксируется нормой, поэтому здесь не наблюдается». Других `endturn` в `selfbuild/tests` и `tests` в коммите нет; упоминания — в `docs/core_catalog` и `docs/runtime_server`.

Требование шага 404 (`next_core_tasks_v3.md`, строка 6858): выбор нового варианта после явной компиляции и endturn; endturn без компиляции новой сигнатуры не создаёт — проверки нет.

## 4. Существующие приёмки PRIM и C9

**PRIM (есть):**
- `selfbuild/tests/dyn/execution_gc_roots.lm2`, строки 280–301 (`LMX_PRIMITIVE_OK/FAIL`, реальные вызовы PRIM 0/2 входа, ожидающие аргументы, сборка и очистка); строка полного списка 285 `machine ... eg_roots_check`.
- `steps/witnesses/m14-native-signature-20261115/notes.md`, строки 18 и 54: PRIM-потребитель использует тот же reader физической сигнатуры; «real PRIM0/2-input calls».
- Отрицательная проба `selfbuild/tests/graph/head_primitive_refused.lm3` с `.expected`: «invalid selected primitive refuses before the actual has an effect», ожидание `effects 0`. Строка `graph-full-2.tsv` 94, `baseline-a2/graph-verdicts.tsv` 371 (PASS).

**C9 (нормы нет):** в плане коммита (строка 744) — «Typed C9 entry leaf»; в заметке `native-descriptor-table-20261124/notes.md`, строка 49 — «`fn` a typed C9 `LmxPrimitiveEntry`»; в `exact_scalar_storage.lm2`, строка 505 — `c.LmxScalarType9`. Определения C9 в `docs` и `steps` не найдено (поиск по `\bC9\b` даёт только JSON-проверки и бинарные PDF/XLSX). Это метка типа листа входа, но её значение не записано в норме.

## 5. Интерпретируемый build-test (положительный и отрицательный)

**Нет.** Норма есть: `docs/spec/CORE.md`, строка 472; `docs/spec/implementation-notes.en.md`, строки 224–247 — фаза build/test в интерпретации до машинной компиляции. Но в коммите нет ни одного `sys\compile` в `selfbuild/tests` и `tests` (`git grep -F 'sys\compile'` — пусто).

Ближайшее:
- `selfbuild/tests/graph/own_initializer.lm3`, строка 11 `test: tick()` и `.expected`, строка 12 — это дамп графа, не результат запуска фазы тестов.
- `selfbuild/tests/graph/declared_model_interface.lm3`, строка 6 `fn: test` и `fn_author_forms.lm3`, строка 8 `int: r test()` — обычные методы с именем `test`.
- Положительный интерпретируемый запуск с выходом: `common_numeric_array.lm2` (выход 7).
- Отрицательный запуск без эффекта: `head_primitive_refused.lm3` (`effects 0`).

## 6. Живое Message с двумя ссылками на одного потомка

**Пример есть только как исходник, не как исполняемая приёмка.** `docs/runtime_server/src/agent.lmx`:
- строка 9 — поле `@LmxServerService: service 0` в `LmxServerAgentJob`;
- строка 58 — указатель на того же потомка `@LmxServerService: service job\service` в `OnModel\accept`;
- строки 190–191 — `job\service := service` и `job\model := model` при создании;
- строки 24, 30, 98, 105, 108 — повторные пути `job\exchange` к одному потомку.

Проверка только статическая: `docs/runtime_server/validation/source_checks_20261130.json` содержит запись `agent.lmx` с `errors: []`, `unsupported: []`, `c_tokens: 0`. Исполняемого теста на «Message с двумя ссылками на одного потомка» в `selfbuild/tests` нет (`git grep -l Message` в `selfbuild/tests` — пусто).

## 7. Что можно взять без копий

| Проба | Путь | Строки полного списка | Ожидание |
| --- | --- | --- | --- |
| канарейка и соседние байты | `selfbuild/tests/dyn/exact_scalar_storage.lm2` 568–592 | 284 | исход `gives 7`, неизменные байты |
| ulong-возврат через массив | `selfbuild/tests/dyn/common_numeric_array.lm2` 5–23 | 296 | выход 7 |
| ulong/size_t ширина | `selfbuild/tests/dyn/common_numeric_value.lm2` 32–35 | 295 | ветка SIZE_MAX не падает |
| PRIM-вызовы и сборка | `selfbuild/tests/dyn/execution_gc_roots.lm2` 280–301 | 285 | `eg_roots_check` |
| отрицательный PRIM | `selfbuild/tests/graph/head_primitive_refused.lm3` | `graph-full-2.tsv` 94 | effects 0 |
| endturn (только комментарий) | `selfbuild/tests/dyn/code_write_words.lm2` 1–3 | 121 | не наблюдается нормой |
| Message-пример (исходник) | `docs/runtime_server/src/agent.lmx` 9, 58, 190–191 | — | только статическая проверка |

Новые файлы потребуются для: живого return после компиляции (`size_t/ulong → int`); выбора версии вокруг endturn; интерпретируемого build-test с `sys\compile`; исполняемого Message с двумя ссылками на одного потомка.

## 8. Поправка к собственному чтению

В промежуточных заметках я считал канарейку в `exact_scalar_storage.lm2` объявленной и неиспользуемой. Проверка по коммиту показала: канарейка используется в строках 568–580. Вывод из раздела 2 исправлен на это.
