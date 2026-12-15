# Таблица «старый путь → новый путь», версия 2 (OPUS-PLAN-FIRST-G-20261206-H8)

- Request ID: OPUS-PLAN-FIRST-G-20261206-H8, v2. Решения: [GROUP-NAMES.md, #decisions-h7](../../../design/plan-first-item/GROUP-NAMES.md#decisions-h7) (cbc884ce6), дополнение 44deb0518. Версия 1: [group-names-table-20261206.md](group-names-table-20261206.md).
- Основа: HEAD `292105c75`. Б2 закрыт (`f3f8c20ed`). Файлы: 38 модулей `kernel/` и 14 файлов `tests/`, всего 52. `gate.lm2` в HEAD нет (удалён в `6833f890c`).
- Таблица построчно: [group-names-table-20261206-v2.tsv](group-names-table-20261206-v2.tsv), LF, одна строка на группу.
- Только чтение: ни один `.lm2` не изменён.

## Как посчитаны ссылки

- Общий каталог службы (`catalogue_build`) читает рабочую копию (`graph_tools._work`: хэш `root/name`), в ней 30 незакоммиченных файлов ядра Соннета. Этот каталог для v2 не использован: счёт по нему был бы по незакоммиченным правкам.
- Вместо него: `git archive HEAD` в scratch; тот же `graph_worker.py` в фазе `static` (вход `DraftChecks\run` из `bootstrap-check.json`, `linux`, `lp64`); результат: 52 файла, 0 диагностик, 4179 объявлений, 11439 ссылок, **все 11439 с разрешённым `decl`**. Экспорт загружен в scratch-базу тем же `SourceCatalogue.ingest`. Общий каталог службы не менялся.
- Группы и методы: по правилу 9 (синтаксически, тот же классификатор, что в v1/v2). Цели ссылок сопоставляются по полному пути `decl.name` (каталог хранит `Группа\…\имя`).
- **Ограничение каталога:** в экспорте не записаны 2285 из 4392 текстовых вызовов в исходниках HEAD (сверка: `coverage`), в том числе `elapsed\between(…)` и `wide\now()` в `clock.lm2:29`. Поэтому счётчики ссылок — **нижняя оценка**, а вложения проверены по тексту (раздел «Вложения»).

## Итоги

| Показатель | Число |
| --- | --- |
| Групп до (правило 9, HEAD) | 481 (корни пакетов 52; вложенных 429) |
| Правило 1: корни пакетов, имя сохраняется | 52 |
| Правило 6: структуры без методов, имя сохраняется | 74 |
| Переименований по правилу 2 (входы) | 250 |
| Переименований по правилу 5 (тип результата) | 11 |
| Переименований с суффиксом `_to_` (правило 4) | 65 |
| Слияний (правило 3) | 22 |
| Групп после слияний | 459 |
| Вложений-кандидатов по каталогу, строго (одна соседняя группа, без подгрупп) | 78 |
| — из них без текстового спора | 37 |
| — из них спорных по тексту | 41 |
| Групп с внешними вызовами, но без вложения | 215 |
| Разрешённых ссылок в каталоге (все с `decl`) | 11439 |
| Изменений имён/правил/слияний относительно v2 на `30bc8d3e8` | 0 |

Переименования, слияния и вложения считаются отдельно. Вложение не меняет число групп. Перечень переименований и слияний — в TSV, колонки `proposed_path`, `merge_target`.

Строки модуля `platform.lm2` с ветками `os:` (`win:`/`default:`): у девяти групп две строки в тексте, имена одинаковы в обоих вариантах цели (`linux`, `win`).

## Спорные строки (правила 3 и 4)

Спорных строк по правилам 3 и 4 нет. Все случаи C1–C11 v1 решены решениями H8 и дополнением 44deb0518; на текущем HEAD ни одно имя не осталось в конфликте после суффикса результата и различающихся типов входов.

## Спорные вопросы для Опуса

1. **Вложения, спорные по тексту (41).** Каталог выбрал их как «все внешние вызовы из одной соседней группы напрямую», но в тексте HEAD есть непокрытые каталогом вызовы с тем же именем метода из других групп. Проверка по последнему сегменту имени консервативна (может ловить однофамильные методы). Строки помечены `disputed by text` в TSV, с перечнем вызывающих мест в `v2_nest_disputed.json`.
2. **Вложения по тексту без спора (37).** Применять ли их, решаете вы; до пересчёта каталога на устоявшемся дереве я их не применял.
3. **Блоки с телом CODE, которые каталог считает группами (69).** По правилу 9 (решение (a)) это методы: `ArrayCheck\run`, `Clock\wide\now`, `Clock\since\read` и другие. Каталог классифицирует их по использованию (вызов из другого места), поэтому расходится. В таблице они методы.
4. **Корни пакетов не вкладываются.** Группы глубины 1 (модули) по правилу 1 имеют имя владельца и не рассматриваются как вложения.
5. **Охват каталога.** Каталог не записывает часть вызовов (см. «Как посчитаны ссылки»). Если нужна полная картина вызовов, нужна доработка экспорта (фаза static, `return:` с аргументами-вызовами); это вне моей задачи, не менял.

## Вложения-кандидаты

Все 78 строгих кандидатов (группа → под какой соседней группой; число внешних вызовов в каталоге):

| Группа (старый путь) | Вложить под | Внешних вызовов | Статус |
| --- | --- | --- | --- |
| `Arena\chain` | `Arena\span` | 4 | без спора по тексту |
| `Arrays\capacity` | `Arrays\size` | 1 | спорно по тексту |
| `Arrays\reserve_query` | `Arrays\capacity` | 1 | спорно по тексту |
| `Clock\deadline` | `Clock\waiting` | 1 | спорно по тексту |
| `Collection\creation` | `Collection\owner` | 1 | спорно по тексту |
| `Collection\mail` | `Collection\roots` | 1 | без спора по тексту |
| `Collection\metadata` | `Collection\mail` | 1 | без спора по тексту |
| `Collection\pruning` | `Collection\state` | 5 | без спора по тексту |
| `Collection\roots` | `Collection\owner` | 1 | без спора по тексту |
| `Collection\state` | `Collection\owner` | 1 | спорно по тексту |
| `Collection\structure` | `Collection\record` | 1 | без спора по тексту |
| `Collection\weak` | `Collection\state` | 5 | без спора по тексту |
| `Collection\work` | `Collection\state` | 1 | без спора по тексту |
| `ExecutorMail\arguments` | `ExecutorMail\settings` | 1 | спорно по тексту |
| `ExecutorMail\environment` | `ExecutorMail\settings` | 1 | спорно по тексту |
| `Executor\cleanup` | `Executor\configuration` | 11 | без спора по тексту |
| `GraphTransfer\entry` | `GraphTransfer\record` | 6 | без спора по тексту |
| `GraphTransfer\eternal` | `GraphTransfer\session` | 1 | без спора по тексту |
| `GraphTransfer\implementation` | `GraphTransfer\record` | 1 | без спора по тексту |
| `GraphTransfer\pointer_place` | `GraphTransfer\repair` | 2 | без спора по тексту |
| `GraphTransfer\targets` | `GraphTransfer\record` | 2 | спорно по тексту |
| `MailCheck\letter` | `MailCheck\owned` | 8 | спорно по тексту |
| `MailCheck\owner` | `MailCheck\owned` | 2 | спорно по тексту |
| `Manager\binding` | `Manager\pair` | 1 | спорно по тексту |
| `Manager\round` | `Manager\API` | 1 | спорно по тексту |
| `MemoryCheck\arena` | `MemoryCheck\owned` | 10 | спорно по тексту |
| `MemoryCheck\written` | `MemoryCheck\owned` | 10 | спорно по тексту |
| `Orphan\value` | `Orphan\owner` | 1 | спорно по тексту |
| `OwnershipCheck\actor` | `OwnershipCheck\closing` | 1 | спорно по тексту |
| `OwnershipCheck\closing` | `OwnershipCheck\merge` | 1 | спорно по тексту |
| `OwnershipCheck\context` | `OwnershipCheck\merge` | 2 | спорно по тексту |
| `Ownership\absents` | `Ownership\pair` | 1 | без спора по тексту |
| `Ownership\chains` | `Ownership\pair` | 4 | без спора по тексту |
| `Ownership\reserves` | `Ownership\pair` | 1 | без спора по тексту |
| `Platform\running` | `Platform\pause` | 1 | спорно по тексту |
| `Post\interface_accept` | `Post\API` | 1 | без спора по тексту |
| `Post\interface_take` | `Post\API` | 1 | без спора по тексту |
| `Post\monitor_pair` | `Post\relay` | 5 | спорно по тексту |
| `Post\nodes` | `Post\outgoing` | 1 | спорно по тексту |
| `Post\relay` | `Post\cursor_relay` | 1 | спорно по тексту |
| `Post\ring` | `Post\transfer` | 1 | без спора по тексту |
| `ProcessDeadline\execution` | `ProcessDeadline\bound` | 1 | без спора по тексту |
| `ProcessDeadline\fatal` | `ProcessDeadline\execution` | 1 | спорно по тексту |
| `Reparent\ancestry` | `Reparent\operation` | 1 | спорно по тексту |
| `Reparent\context` | `Reparent\operation` | 1 | спорно по тексту |
| `Reparent\edge` | `Reparent\graph` | 4 | без спора по тексту |
| `Reparent\edit` | `Reparent\edge` | 1 | без спора по тексту |
| `Reparent\graph` | `Reparent\scan` | 1 | без спора по тексту |
| `Reparent\operation` | `Reparent\pair` | 1 | спорно по тексту |
| `Reparent\ownership` | `Reparent\edge` | 1 | спорно по тексту |
| `Reparent\preparation` | `Reparent\operation` | 1 | без спора по тексту |
| `Reparent\selected` | `Reparent\edge` | 1 | без спора по тексту |
| `Reparent\staged` | `Reparent\preparation` | 1 | без спора по тексту |
| `Reparent\visibility` | `Reparent\edge` | 1 | спорно по тексту |
| `Retention\pointer` | `Retention\closure` | 2 | без спора по тексту |
| `Retention\sealed` | `Retention\sealing` | 1 | без спора по тексту |
| `Retention\word` | `Retention\written` | 1 | без спора по тексту |
| `Retention\workspace` | `Retention\sealing` | 1 | спорно по тексту |
| `RunningManager\control` | `RunningManager\API` | 1 | спорно по тексту |
| `RunningManager\members` | `RunningManager\API` | 1 | спорно по тексту |
| `RunningManager\pair` | `RunningManager\API` | 2 | спорно по тексту |
| `RunningManager\reference` | `RunningManager\API` | 1 | спорно по тексту |
| `RunningManager\round` | `RunningManager\API` | 1 | спорно по тексту |
| `RunningWork\execution` | `RunningWork\creation` | 1 | без спора по тексту |
| `Service\absent` | `Service\delivery` | 3 | спорно по тексту |
| `Service\allocation` | `Service\registration` | 1 | спорно по тексту |
| `Service\comparison` | `Service\point` | 1 | без спора по тексту |
| `Settle\pair` | `Settle\cycle` | 1 | без спора по тексту |
| `ThreadCheck\body` | `ThreadCheck\bindings` | 1 | без спора по тексту |
| `ThreadCheck\fixture` | `ThreadCheck\suite` | 8 | спорно по тексту |
| `ThreadCheck\fixture_owner` | `ThreadCheck\suite` | 7 | спорно по тексту |
| `ThreadCheck\host` | `ThreadCheck\bindings` | 2 | спорно по тексту |
| `Thread\bound` | `Thread\stop` | 1 | без спора по тексту |
| `Thread\invocation` | `Thread\execution` | 1 | без спора по тексту |
| `Thread\source_tuple` | `Thread\source` | 1 | спорно по тексту |
| `Turn\outcome` | `Turn\boundary` | 1 | без спора по тексту |
| `Types\array` | `Types\arena` | 1 | спорно по тексту |
| `Types\seed` | `Types\arena` | 2 | без спора по тексту |

## Сигнатуры и поля `API`, которые меняются с переименованием

Таблица строк не изменилась относительно версии 2 на `30bc8d3e8`, поэтому список тот же: 37 упоминаний `@Группа\имя` в типах сигнатур и 24 форм `Имя :: @группа` в объявляющем файле (`uses_v2.json` в scratch). Для вложений типы и формы меняются так же, как при переименовании.

## Пределы

- Счётчики ссылок — нижняя оценка (каталог не записывает часть вызовов).
- Вложения по тексту: сверка консервативная; спорные не применены.
- Б2 закрыт: 87 строк модулей Б2 (`b2_module`) пересчитаны на закрытом HEAD, имена и правила не изменились.
- Общий каталог службы не публиковался (он читает рабочую копию); при возврате к каталогу службы нужно дерево без незакоммиченных правок.
