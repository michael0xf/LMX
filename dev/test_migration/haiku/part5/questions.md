# Часть 5 (каталог sonnet, SONNET-HAIKU-TESTMIG-20261129-29): вопросы и правила переноса списков

Источник: dev/test_migration/sonnet/files.tsv (ревизия 31e3e0679, см. sonnet/revision.txt). Исходники: рабочее дерево
selfbuild/ (совпадает с HEAD для этих путей). Вызовы по правилам не переписывались; файлы вне haiku не менялись.
Сборщик: build_part5.py; таблицы: catalog.tsv (58 исходников), registrations.tsv (134 строки реестров с номерами строк),
lists.tsv (23 списка с хэшами и числом строк).

## Итоги

- Исходники владельца sonnet, вид source, ненулевые счётчики: 58. Все 58 содержат `fn:`; `fn:` всего 171 вхождение.
  `sub:` в двух (sub_call_os 2, sub_call_unit 1). Счётчики fncall, private, call2, data_path, old_message нулевые во всех 58.
- Регистрации: selfbuild/inputs.list — 58 исходников (строки 68–153); selfbuild/tests/full-suite.tsv — 51 строка;
  smoke.tsv — 13; smoke-kernel225.tsv — 12. Из 134 строк реестров: 53 — строки SOURCE, 11 — unit-близнецы в поле TWIN
  строк `twins`, 12 — библиотеки в поле LIBS строк `links`.
- Потребители: selfbuild/inputs.list — аргумент LIST суита (код selfbuild/tools/suite.lm2); full-suite.tsv —
  tools/lmx_dev/configure.py:71 (bootstrap selfhost) и код суита; smoke.tsv — tools/l2/inputs/tests.list и README;
  smoke-kernel225.tsv — tools/l2/inputs/README.md:77. `make_example` в отслеживаемых файлах не найден.
- Без строки ожидания: 1 — native_closure_values.lm2 (только inputs.list). Остальные 57 имеют ожидание в реестре
  (full-suite, smoke или smoke-kernel225), в том числе 11 unit-близнецов через строку twins (ожидание строки близнеца).

## Четыре позиции: три машины cdoor и unit_os_prologue

В cdoor три файла `*_machine.lm2` (clock_machine, deadline_machine, schedule_machine). Четвёртой машины cdoor в каталоге нет,
поэтому взяты три машины cdoor и unit_os_prologue как четыре позиции. Назначение четвёртой — вопрос Q-P5-1.

| исходник | счётчик fn | строки реестров | ожидание | старые формы в тексте |
| --- | --- | --- | --- | --- |
| cdoor/clock_machine.lm2 | 1 | inputs.list:75; smoke.tsv:11 | runs 7 | fn: run (строка 9); predef: (7) |
| cdoor/deadline_machine.lm2 | 1 | inputs.list:76; smoke.tsv:12 | runs 7 | fn: run (11); predef: (8–9) |
| cdoor/schedule_machine.lm2 | 1 | inputs.list:74; smoke.tsv:10 | runs 7 | fn: run (11); predef: (8) |
| os/unit_os_prologue.lm2 | 2 | inputs.list:123; full-suite.tsv:15 | runs 7 | fn: pick () @: char в обеих ветвях (6, 9); os: |

Признаки машин: `predef:` на заголовки l2src (C-дверь, функции модуля через C ABI). Правило B относит экспорт машинного
модуля к классу B (раздел «Когда не переписывать»); здесь это внутренний запуск машинных функций, не экспорт, вопрос Q-P5-2.

## Списки: что записано и что меняется при переносе их строк

| список | вид | строк | что записано | что меняется при переносе строк |
| --- | --- | --- | --- | --- |
| selfbuild/tests/full-suite.tsv | tsv | 237 строк | строки runs/refuses/twins/links/machine для суита selfbuild; потребители: configure.py:71, код суита | путь SOURCE — тот же, если текст переписан на месте; код runs — тот же; needle refuses меняется, если позиция или сообщение сместились (правило C); строки twins и links — прежние, если имя близнеца или библиотеки не меняется |
| selfbuild/tests/smoke.tsv | tsv | 9 строк | smoke bootstrap/rebuild (runs, refuses) | как full-suite; строка refuses os_unknown_name_refused (15) — needle при смещении позиции |
| selfbuild/tests/smoke-kernel225.tsv | tsv | 9 строк | smoke kernel225 | как smoke.tsv |
| selfbuild/inputs.list | список путей | 1936 строк | входы суита: 58 исходников Sonnet (строки 68–153) | путь остаётся, если файл на месте; новый файл-проба добавляется строкой |
| tests/l2/suite.tsv | tsv | 37 строк | полный суит tests/l2 (runs/refuses/twins) | как full-suite; строки os_walk_values и root_path_read os/unit (NOT_RUN по ревизии 2026-11-29) — числа остаются ожиданием, не квитанцией |
| tests/l2/smoke.tsv | tsv | 6 строк | smoke tests/l2 | как smoke.tsv |
| tests/l2/smoke-kernel225.tsv | tsv | 9 строк | smoke kernel225 tests/l2 | как smoke.tsv |
| tests/l2/census.tsv | tsv | 4 строки | контрольные строки, которые должны ПАДАТЬ по своей причине (R170-3) | если текст меняется так, что причина пропадает, строка перестаёт падать по причине: её нужно переписать или перенести |
| tests/doc_examples/index.tsv | tsv | 492 строки | индекс примеров документации: id, kind, places, P0, run, class | не меняется переносом тестов; меняется синхронизацией Codex |
| tests/doc_examples/places.tsv | tsv | 934 строки | место примера в документе (doc, block, line) | не меняется переносом тестов |
| tests/doc_examples/transitions.tsv | tsv | 1358 строк | переходы id и sha256 примеров | не меняется переносом тестов |
| tests/doc_examples/merge_receipt.json | объект | — | квитанция слияния примеров | не меняется переносом тестов |
| tests/doc_examples/tools/author/haskell/path_mapping.json | объект | — | соответствие путей | не меняется переносом тестов |
| tests/doc_examples/validation/dynamic_revision_20261129.json | объект | — | статус ревизии dynamic (status, policy) | меняется при принятии ревизии dynamic |
| tests/draft_examples/cases.json | объект | — | черновые случаи (schema, status, purpose) | не меняется переносом тестов |
| tests/draft_examples/validation/sync_report.json | объект | — | отчёт синхронизации | меняется при синхронизации |
| tests/l2/dynamic_binding/expectations.pending.json | объект | — | ожидания dynamic (pending) | переходят в рабочие ожидания при принятии dynamic |
| tests/parser/current/dynamic_binding/pending.json | объект | — | pending dynamic парсера | как предыдущий |
| tests/parser/current/expectations.json | список | 715 записей | ожидания парсера: path, exit, stdout_exact, authority | при изменении дерева меняется stdout_exact; path — прежний; карточки части 2 (128) ссылаются на эти записи |
| tests/parser/previous-l1/divergences.json | список | 23 записи | расхождения previous-l1 (история, правило 40) | не меняется переносом тестов |
| tests/spec_revision_examples/manifest.json | объект | — | манифест примеров ревизии спецификации | меняется при ревизии спецификации |
| tests/validation/example_test_sync_20261129.json | объект | — | проверка синхронизации примеров (3 упоминания имён) | меняется при синхронизации |
| tests/LEGACY_CALL_DATA_AUDIT_2026-11-29.json | объект | — | аудит старых данных вызова (категории: legacy_wrapper, lowering, intentional_negative, old_message) | категории используются картами части 2 (правило 41) |
| tests/binding_revision_2026-11-29.json | объект | — | ревизия связывания (scope, cohorts) | меняется при принятии ревизии связывания |

## Вопросы

- Q-P5-1. Четвёртая машина cdoor. Наименьший пример: `ls selfbuild/tests/cdoor/*_machine.lm2` — три файла. Спрашивается:
  есть ли четвёртая машина, или четвёртая позиция — unit_os_prologue. Предложение: взять unit_os_prologue четвёртой,
  отметить в карточке, что четвёртой машины cdoor нет.
- Q-P5-2. Класс трёх машин cdoor (clock, deadline, schedule). Пример: строки 8–11 schedule_machine.lm2 — `predef:
  "l2src/lmx_schedule.h.lm1"`, `fn: run () int`, `@: s c.LmxSchedule (cast: (@: c.LmxSchedule) c.calloc(...))` (старая
  форма приведения). Спрашивается: класс A (переписать по правилам 1, 12 и 41) или класс B (машинный модуль через predef).
  Предложение: класс B до решения Codex о маршруте машинного модуля; ожидания реестров не меняются.
- Q-P5-3. unit_os_prologue: `fn: pick () @: char` в обеих ветвях os (строки 6 и 9). Спрашивается: класс и переписывание:
  по правилу 1 `pick:` с `return: @char` (ссылка на char, TYPE @char — адрес, правило 693). Ожидание runs 7 в full-suite.
  Предложение: класс A с переписыванием `return: @char`; интерпретатор не исполняет блок os: (наблюдение -22…-28), поэтому
  прогон здесь не подтверждает текст.
- Q-P5-4. native_closure_values.lm2 (fn 13): есть только в inputs.list, строки ожидания нет. Спрашивается: должен ли он
  получить строку в full-suite (runs) или остаться входом без ожидания. Предложение: записать строку runs 7 после
  проверки, либо отнести к классу B до назначения ожидания.
- Q-P5-5. Расхождение позиции в refuses: os/os_implements_refused.lm2 — full-suite.tsv:23 даёт `21:23`, tests/l2/suite.tsv:24
  даёт `21:30`. Спрашивается: какой реестр верен и какая позиция у текущего текста (проверка translate закрыта).
  Предложение: оставить оба до открытия translate; записать в карточке расхождение.
- Q-P5-6. Два реестра одних и тех же исходников: selfbuild/tests (full-suite, smoke, smoke-kernel225) и tests/l2 (suite,
  smoke, smoke-kernel225). Спрашивается: при переносе менять оба реестра или один из них является историей.
  Предложение: менять оба одинаково (строки одинаковые по путям), историю не трогать без решения Codex.
- Q-P5-7. Строки sub (sub_call_os: `sub:` 2, sub_call_unit: `sub:` 1). Спрашивается: при переносе по правилу 2 sub: становится
  областью без return; меняются ли строки twins, в которых он стоит (full-suite:44: twins sub_call_os с близнецом sub_call_unit). Предложение: строки
  не меняются (ожидание 7 у близнеца сохраняется), меняется только текст.

## Счётчики

- Исходники sonnet source с ненулевыми счётчиками: 58; с fn: 58; с sub: 2; с fncall, private, call2, data_path,
  old_message: 0.
- Упоминания имён исходников в списках (lists.tsv, колонка sonnet_sources_named) считаются по имени файла, это
  приблизительная оценка; точные строки — в registrations.tsv.
