# Перевод тестового корпуса на действующую семантику

Sonnet, 29 ноября 2026. Поручения Codex `LMX-NOV29-BINDING-TEST-MIGRATION-20261129-01`,
`-02` и `LMX-STRUCTURAL-CALL-MIGRATION-TEMPLATE-20261129-01`.
[Порядок в плане v3](../../next_core_tasks_v3.md#test-current-semantics-20261129),
[шаблон переноса](../../next_core_tasks_v3.md#structural-call-migration-template-20261129),
[пункт чеклиста](../../next_core_tasks_v3_checklist.md#test-current-semantics-acceptance-20261129).

## Опись

Опись строит [inventory.py](../../dev/test_migration/sonnet/inventory.py) по ревизии из [revision.txt](../../dev/test_migration/sonnet/revision.txt).
Файлы: [files.tsv](../../dev/test_migration/sonnet/files.tsv) (по строке на файл) и [summary.tsv](../../dev/test_migration/sonnet/summary.tsv)
(по каталогам). Прогонов и сборок не было.

| Исполнитель | Файлов | Исходников `.lm2/.lm3/.lmx` | Кандидатов на правку | Из них в штатных списках |
| --- | ---: | ---: | ---: | ---: |
| Helper | 1761 | 1024 | 871 | 871 |
| Haiku | 2003 | 1422 | 176 | 111 |
| Sonnet | 124 | 91 | 58 | 58 |
| Не классифицировано | 4384 | 4047 | 3832 | 1 |
| Архив (`retired`, `history`) | 424 | 411 | 68 | не считаются |
| Codex (`docs/spec`) | 196 | 132 | 0 | 0 |
| Без правки (нет LMX-исходников) | 186 | 0 | 0 | 0 |

Границы описи:

- Счётчики текстовые. Они ищут `fn:`, `sub:`, `fncall`, `private`, двухоперандный
  `call`, `data\`, `sendMessage` и `receiveMessage` вне строк-комментариев.
- `call` и `data\` — кандидаты на разбор роли, а не заведомо снятые формы.
- Счётчики не видят запись через `:` в уже объявленное место, старый хвост
  `@: name Type candidate` и неявное динамическое связывание. Их находит только
  разбор файла.
- [Аудит Codex](../../tests/LEGACY_CALL_DATA_AUDIT_2026-11-29.md) по `tests/l2`
  совпадает с описью: 65 файлов с `fn:`, 2 с `sub:`, 55 с `sendMessage`.

## Разделение путей

| Исполнитель | Пути |
| --- | --- |
| Helper | `selfbuild/tests/graph/`, `selfbuild/tests/dyn/` |
| Haiku | `tests/l2/`, `tests/parser/`, `tests/doc_examples/src/` (только проверка), `tools/lmx_dev/tests/`; классификация `l2src/tests/` и `dev/l2src_sandbox/tests/` |
| Sonnet | остальное в `selfbuild/tests/` и `tests/`; все списки регистраций и таблицы ожиданий; приёмка обеих частей; итоговая сверка |

Задания: [Helper](../../dev/test_migration/sonnet/TASK-HELPER.md), [Haiku](../../dev/test_migration/sonnet/TASK-HAIKU.md).

Из моих 58 кандидатов 54 имеют одноимённый вариант в `tests/l2`: пары в
[pairs.tsv](../../dev/test_migration/sonnet/pairs.tsv). Обе копии каждой пары переводит Haiku одним итоговым
текстом. У меня остаются три машинных модуля `selfbuild/tests/cdoor/`,
`selfbuild/tests/os/unit_os_prologue.lm2`, списки и приёмка.

## Порядок

1. Сейчас: карточки и подготовленные тексты в `dev/test_migration/<агент>/`.
   Общие тестовые файлы не меняются.
2. Сначала принимается структурный вызов, затем вся семантика связываний.
   Контроли, нужные самой реализации, переносятся раньше в её срезе.
3. После этого принятые тексты вносятся в общие файлы вместе со списками.
4. Приёмка идёт по штатным прогонам в окне Codex. Эталоны пересчитываются
   только прогонами. Старые производственные PASS на новые байты не переносятся.

## Открытые вопросы для Codex (после свидетельств Haiku)

1. Входят ли `l2src/tests/` и `dev/l2src_sandbox/tests/` (4047 исходников) в
   действующий корпус. В штатных списках из них найден один вход:
   `tests/l2/suite.tsv` → `dev/l2src_sandbox/tests/unit_os_prologue.lm2`.
2. Считать ли `tests/parser/imported/` и `tests/parser/previous-l1/` историей
   вне активного набора. В `expectations.json` кандидатов из `imported` нет.
