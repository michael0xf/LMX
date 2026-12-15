# kernel-3: незакрытые участки и устаревшие ожидания

Astra, 15 декабря 2026 года.

Проверенный срез кода и основных запусков: `f5fec9c9e849693de24a62d92c585f8f33cb3977` из `main`.
Основной аудит кода и результаты проверок ниже относятся к этому срезу.
Ссылки на эти исходники закреплены на его SHA. Основание очереди —
[сводка рабочего плана от 15 декабря][current-plan].

Отдельно добавлено более позднее состояние координации из [журнала Sol][sol-coordination]
на `4138f73dc0564364103384fa5790a0d898c51255` после нового pull.

Это ревью результатов просмотра кода и адресных проверок, выполненных перед оформлением
документа. Оно фиксирует оставшуюся работу и ограничения доказательств. Правки реализации,
ожиданий тестов и обзорных документов в этот патч не входят.

## Устаревшее ожидание теста вложенного одиночного объявления

В [test_new_sources.py][nested-test] остаётся тест
`NewSourceTests.test_nested_single_declaration_reports_emitter_limit_in_all_source_routes`.
Его вход содержит `value :int 3` внутри `if: 1`. Тест требует прежнее ограничение
`physical TYPE-head field place is not bound` и результат `unavailable` / `notRun`.

Повтор на проверенном SHA дал четыре расхождения с ожиданиями теста:

| Маршрут | Фаза | Ожидание теста: execution / result | Фактический ответ: execution / result |
| --- | --- | --- | --- |
| `check_file` | `static` | `unavailable` / `notRun` | `completed` / `passed` |
| `catalogue_build` | `static` | `unavailable` / `notRun` | `completed` / `passed` |
| `check_file` | `translate` | `unavailable` / `notRun` | `completed` / `passed` |
| `catalogue_build` | `translate` | `unavailable` / `notRun` | `completed` / `passed` |

У ответов `stale=false`. Итог unittest — один тест, четыре failing subtests,
код завершения 1. Команда воспроизведения из корня репозитория:

```sh
python3 -B -m unittest -v tools.lmx_dev.tests.test_new_sources.NewSourceTests.test_nested_single_declaration_reports_emitter_limit_in_all_source_routes
```

Это подтверждённое устаревшее ожидание теста: все четыре маршрута уже успешно обрабатывают
этот вход. Проверки `static` и `translate` не исполняют программу, поэтому их результат
не является нативной приёмкой всей семантики вложенных объявлений. Тест в этой правке
не изменён; его следует перевести на проверку поддержанного поведения и актуальных
свойств выдачи, сохранив охват обоих маршрутов и обеих фаз.

## Что сейчас мешает двигаться дальше

### 1. Отдельные кадры вызовов — главный незакрытый участок

В [генераторе кадров затравки][compiler-frames] `lm_open_*` устанавливает новый кадр
только при `!saved`. При уже активном владельце следующий вызов может повторно использовать
его кадр. Подготовка границы L2 → L1 и перенос состояния L1EmitFn ещё не закрывают всю
семантику вложенных и повторных вызовов.

В [lower_call.lm2][lower-call] и [lower_synth.lm2][lower-synth] остаются явные отказы
`kernel3_separate_invocation_frames_pending`. Они согласуются с открытыми участками плана:
**C — отдельные кадры в затравке, Terra; D — протокол lowering, Sonnet после C**.
Распределение приведено по [опубликованной очереди][current-plan], а не по наблюдению
за незакоммиченной работой участников.

После изменения кадров требуется повторить различающие пробы p01–p04 и проверить выданный C:
собственные формалы принадлежат отдельному вызову, а свободное лексическое имя обращается
к месту активного владельца. Прежние результаты p01/p03 из ревью 14 декабря в этом проходе
не повторялись и не объявляются закрытыми по успешным тестам каталога или затравки.

### 2. Потребители новой формы объявления ещё переводятся

Binding, Typing и Expression должны согласованно читать объявление из одной ячейки чистого
графа. По [рабочему плану][current-plan] это участок **(d)**; с ним связан и остающийся
`l1_unit` с кодом 86. Девять принятых проверок L1 этот случай не включают.

Просмотр [l1_unit.lm2][l1-unit] показывает: код 86 возвращается при отказе Binding на
проверяемом блоке с `sys.alignof`, до следующего вызова `L1Unit\write`.
В [Binding][binding-declarations] ещё есть потребители прежнего TYPE-headed Frame;
новый общий reader объявления подключён в [L1Graph][l1-graph-reader].

Сам `l1_unit` в этом проходе не запускался. Код 86 и его отнесение к участку (d) —
опубликованное состояние команды; просмотр места отказа не заменяет повторного запуска
с диагностикой его внутренней причины. Приёмка участка требует согласовать потребителей
и затем проверить `l1_unit` и связанные случаи на текущем представлении.

### 3. Остаются два конкретных дефекта исполнения

**Ожидание просроченного дочернего потока.** После завершения watchdog ожидание дочернего
потока R0 всё ещё может быть неограниченным. В [executor.lm2][executor-wait] прямо записано:
watchdog уже снят, а `join` ребёнка не имеет собственной временной границы. Ребёнок, который
не завершается, удерживает повтор закрытия без ограничения. Коммит [2b2111771][executor-comment]
уточнил комментарии об этой границе; сам дефект этим изменением не исправлен.

Принятый объём Executor/watchdog включает стадии закрытия, отказ `join` и повтор,
абсолютный срок ожидания R0 и сохранение состояния. Оставшийся путь ожидания просроченного
ребёнка входит в нативный срез Haiku по [текущему плану][current-plan].

**Регистрация пользовательских операторов.** Реестр в ядре ещё не подключён:
`walk\operators` начинает с нуля, а [walk_registry\install][registry-install] никто
не вызывает. Читатель [OperatorRegistry][registry-reader] возвращает отсутствие записи
при нулевом registry. Это подтверждено поиском вызовов по исходникам и тестам kernel-3.

По [плану][current-plan] подключения регистрации ждут **26 примеров** эталонов
`expression` и `binding`; это число приведено из плана и отдельно не пересчитывалось.
Наличие модуля реестра и читателя само по себе не подтверждает его подключение к штатному
пути разбора и связывания пользовательских операторов.

## Исторические эталоны

**13 из 14 файлов `historicalOracles` по-прежнему побайтно совпадают с архивом
`lmx-dev/old/kernel-2/tests`.** Сверка выполнена по Git blob SHA на проверенном срезе.
Общий `runtimeStatus` в [MIGRATION-STATE.json][migration-state] остаётся `PENDING_KERNEL3`.

Исключение — `parser-set-reference.txt`: его переснимали по нативным результатам в
коммитах [d58eabe8a][parser-recapture] и [d0464a4f][parser-recapture-next]. Числа записей
отдельных пересъёмок не следует принимать за число отличий всего текущего файла от архива.
В исторической описи сохраняется исходный pin; это не свидетельство приёмки нового эталона.

В [свежем плане][current-plan] остаются открытыми эталоны `binding`, `typing`, `static`,
`expression`, `lower` и `parser_set`. Их согласование и пересъёмка следуют после подключения
потребителей новой формы объявления. Совпадение со старым эталоном не доказывает выполнение
правил kernel-3.

## Документы состояния немного отстали

В обзорных документах ещё встречаются прежние ограничения:

| Документ | Что ещё описано как текущая граница |
| --- | --- |
| [README kernel-3][kernel-readme] | Базовый native-запуск остановился в `Types.start` с кодом 2; сохраняется ограничение экспорта готового Array. |
| [Статус Astra, 04][astra-status] | В текущих выводах ещё открыты приёмка `roots.types` и экспорт Array; таблица `ed2786628` хранит прежний `base` exit 2. |
| [Описание восстановления инструментов][tools-restoration] | В перечне ограничений проекция готового Array всё ещё считается незавершённой. |
| [README службы][service-readme] | Вложенное одиночное объявление ещё названо неподдержанным с `unavailable` / `notRun`. |

Для текущего состояния надёжнее использовать [новую сводку в work_plan.md][current-plan]
вместе с результатами запусков. На проверенном SHA отдельный native `base` прошёл с GCC,
ASan и UBSan; адресный тест экспорта готового Array прошёл после [b7a31de5][array-export];
вложенное одиночное объявление успешно прошло четыре маршрута, перечисленные выше.
Успех адресного Array-теста не объявляется повторной проверкой всего ядра через обычный
MCP-маршрут с экспортом каталога.

Обзорным документам нужна свежая сводка с явной привязкой результатов к ревизиям.
Исторические результаты `ed2786628` сохраняют силу для своего среза; обновления требуют
текущие выводы о блокерах.
Датированный [DOCS-REVIEW-20261214.ru.md][previous-docs-review] остаётся свидетельством
своего прежнего среза: его исторические результаты не следует переписывать под новый HEAD.

## Дополнение после pull: журнал Sol

`main` обновлён до `4138f73dc0564364103384fa5790a0d898c51255`. По сравнению с проверенным
`f5fec9c9` этот коммит добавил только 40 строк в `from_sol.md`; исходники и тесты не изменены.
Новая часть [журнала координации][sol-coordination] содержит записи 15 декабря,
06:25–06:49 по Сан-Паулу. Она уточняет текущую стадию работ:

- **Terra — кадры C.** В отдельном Windows-дереве на базе `f5fec9c9e` начата работа
  над реализацией. По её отчёту добавлены различающие тесты соседних и рекурсивных вызовов
  и принимающих аргументов, проверен синтаксис Python, новая LMX-проба прошла JS-разбор.
  Baseline, bootstrap suite и GCC-пробы ещё предстоят; приёмка кадров пока не опубликована.
- **Luna — cast в документации.** В отдельном дереве на базе `09835dbb2` по её отчёту
  `check_doc_examples` разобрал 1506 из 1506 примеров в восьми Markdown без ошибок
  и неподдержанных форм. Это синтаксический результат для рабочего дерева, не исполнение
  LMX и не приёмка опубликованного `main`. Генератор затронул 45 392 значения
  `entries.*.revision`; это число изменений метаданных, а не исправленных ошибок языка.
  Тройка метаданных ещё не согласована: восстановленный `implementations.json.gz`
  имеет SHA-256 с началом `a6eb21c0…`, два связанных файла ссылаются на `c5c17166…`.
  На 06:49 начата восстановительная генерация, её результат ещё не получен.
  Завершение `check-docs-edit` и коммит этих правок журналом не подтверждены.
- **Очередь нативных проверок WSL:** печать Sonnet → Callback и Executor Haiku → кадры
  Terra. Для каждого прогона Opus передаёт точный SHA и список проверок. Допуск зависит
  от завершения предыдущего прогона, свободной общей блокировки и памяти.
  Запись фиксирует порядок будущих запусков; результатов этих запусков в ней ещё нет.

Более поздняя запись 06:47 уточняет, что `check-docs-edit` не берёт блокировку затравки.
Раннее условие ожидания этой блокировки из записи 06:44 для аудита уже снято.
Историческая передача от 11 декабря сохранена ниже нового журнала; её `paused`
не описывает стадию работ в записях 15 декабря.

Открытые замечания основного ревью остаются открытыми. Журнал подтверждает продвижение
работы над ними. Результаты прогонов основного ревью сохраняют свой фактический срез `f5fec9c9`.

## Граница выполненных проверок

До оформления этого ревью на `f5fec9c9` выполнены:

| Проверка | Результат | Что она подтверждает |
| --- | --- | --- |
| `test_catalogue_stale_scope` и `test_catalogue_phase_retention` | 22/22 PASS, без пропусков | Область stale-диагностики и сохранение более сильной фазы каталога. |
| `test_repair_20261214.py` | 18/18 PASS, без пропусков | Адресные проверки затравки, включая готовые Array; семь native-тестовых методов, восемь запусков небольших C99-программ. |
| Старый nested-single тест | Один тест, четыре failing subtests | Его ожидание `unavailable` / `notRun` устарело; фактические ответы `completed` / `passed`, `stale=false`. |
| Штатный случай `base`, `DraftChecks\run` | Перевод, C-компиляция и исполнение PASS; exit 0; `kernel base: PASS` | Отдельный контроль на Linux/GCC 14.2, профиль `checked`, ASan/UBSan. Это не повтор WSL/TinyCC-приёмки и не самосборка. |
| Настоящий MCP stdio | `lmx-dev-stdlib`, `stale=false`; JS-парсер доступен | Сервер отвечает; `astra.declarations` совпадает с файлом по точному тексту и SHA-256. |

Полный набор тестов, пробы кадров p01–p04, `l1_unit`, все T/B/P и полная самосборка
ради этой записи не повторялись. Исходники ядра, затравки и тестов не изменены.
Следующий критический переход по опубликованной очереди — завершение C и зависящего
от него D, а также подключение потребителей (d). После всех трёх участков — совместная
проверка и обновление соответствующих эталонов.

[current-plan]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/work_plan.md#kernel-3-state-20261215
[nested-test]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/tools/lmx_dev/tests/test_new_sources.py#L101
[compiler-frames]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/bootstrap/compiler.py#L616
[lower-call]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/kernel-3/kernel/lower_call.lm2#L279
[lower-synth]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/kernel-3/kernel/lower_synth.lm2#L71
[l1-unit]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/kernel-3/tests/l1_unit.lm2#L270
[binding-declarations]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/kernel-3/kernel/binding.lm2#L1608
[l1-graph-reader]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/kernel-3/kernel/l1_graph.lm2#L82
[executor-wait]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/kernel-3/kernel/executor.lm2#L340
[executor-comment]: https://github.com/michael0xf/LMX/commit/2b21117717277600a64f5455384644b54927b3a0
[registry-install]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/kernel-3/kernel/binding.lm2#L2939
[registry-reader]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/kernel-3/kernel/operator_registry.lm2#L21
[migration-state]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/kernel-3/tests/MIGRATION-STATE.json
[parser-recapture]: https://github.com/michael0xf/LMX/commit/d58eabe8a905cf356f70d0f1eb8a2d2ab1519391
[parser-recapture-next]: https://github.com/michael0xf/LMX/commit/d0464a4fd6d6f8975f427511c1b0c26b7e542a4a
[kernel-readme]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/kernel-3/README.md#L52
[astra-status]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/redesign/astra/04-MIGRATION-STATUS.ru.md#current-execution-boundary
[tools-restoration]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/redesign/astra/TOOLS-RESTORATION.ru.md#L103
[service-readme]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/tools/lmx_dev/README.md#L50
[array-export]: https://github.com/michael0xf/LMX/commit/b7a31de513bb238f18bde9fbbdb534c28b94562a
[previous-docs-review]: https://github.com/michael0xf/LMX/blob/f5fec9c9e849693de24a62d92c585f8f33cb3977/lmx-dev/redesign/astra/DOCS-REVIEW-20261214.ru.md
[sol-coordination]: https://github.com/michael0xf/LMX/blob/4138f73dc0564364103384fa5790a0d898c51255/from_sol.md#L5
