# Проверка Python-сервера lmx-dev — 6 декабря 2026

Это датированная запись. Пути `build2/lmx_dev` ниже описывают место, где тогда
лежали отчёты и логи; текущая служба использует `build/lmx_dev` и `.venv/lmx-dev`.

## Проект расширения службы: текущая редакция

База — `74a9cd6c880d872e2c3d12a605a213e89b4c9995`. Реализованы пять пунктов
[проекта](../../design/lmx-dev-tools/README.md): проверка правок документации, признак
устаревшего запущенного сервера, каталог исходников, примеры Markdown и разница графов.
Новый сервер объявляет **девять tools**. Все новые операции source-only; legacy compiler window
для них не открывается, исполняемые программы LMX не запускаются. Результаты и временные
базы находятся только под `build2/lmx_dev/`.

### Выполненные проверки

Среда: Linux, Python 3.12, FastMCP 3.4.11. Полный итоговый прогон:

```sh
python -B -m unittest discover -s tools/lmx_dev/tests -p 'test_*.py' -v
```

**73 теста: 72 пройдены, одна существующая проверка Windows junction пропущена на Linux;
34.071 с, exit 0.** Лог: `build2/lmx_dev/service-extension-final-73-tests.log`.
В этот прогон входят восемь проверок графового каталога, семь документационного аудита,
два контроля server state и все десять проверок нового source route. Отдельный повтор
восьми docs/status контролей также завершился exit 0; лог
`build2/lmx_dev/service-extension-docs-status-tests.log`.

До этого полного прогона после исправления публичного ответа `check_file` затронутые десять
source-route проверок повторены: **10/10, 4.217 с, exit 0**. Настоящий stdio подтвердил, что ответ каждой из трёх
фаз содержит `catalogue`, совпадающий `bootstrapProducerSha256` и путь базы, а диагностический
`file` задаётся относительно корня репозитория. Лог:
`build2/lmx_dev/service-extension-final-source-tests.log`. Отрицательный вход проверки полного
замыкания содержит незакрытую группу: произвольные непотреблённые DATA сами по себе не служат
основанием для отказа.

Обязательный offline-режим Git перед итоговым полным прогоном проверен отдельно: семь
тестов аудита и два контроля server state, **9/9, 6.603 с, exit 0**. Новый контроль задаёт
противоположные унаследованные flags и проверяет, что все Git-процессы и настоящий
процесс validator получают `GIT_NO_LAZY_FETCH=1`, `GIT_OPTIONAL_LOCKS=0`.
Лог: `build2/lmx_dev/service-extension-offline-guard-tests.log`.

После изменения producer — диагностики flow, устранения повторных записей resolution
и проверки дерева helpers — адресно повторены `test_new_sources` и `test_graph_tools`:
**18/18, 6.266 с, exit 0**. Проверены три source-фазы, публичные ответы, настоящий stdio,
graph export и его свежесть, queries, Markdown и diff. Лог:
`build2/lmx_dev/service-extension-final-producer-integration-tests.log`.

| Проверяемая область | Фактический контроль |
| --- | --- |
| Служба и протокол | Настоящие MCP stdio initialize/list/call; девять объявленных tools, их параметры и SHA описаний. |
| Stale running process | Правка `mcp.json` и загруженного при старте кода службы после старта даёт `stale` и `action`; правка runtime-конфигурации и затравки `stale` не даёт; `_meta.serverStale` у обычного ответа; новый процесс снимает stale. |
| Snapshot source route | Syntax/static/translate публикуют graph export именно использованного parser/Program/Backend; source SHA и producer SHA совпадают с распиской. |
| Свежесть каталога | Изменение source или producer исключает старые строки; изменение entry/data model относится к другому замыканию. |
| SQL и страницы | Только SELECT в свежих views, запрет обращения к скрытым main tables, лимит времени, `truncated` и `nextOffset`. |
| Разница графов | Реальные Git-объекты, перенос `return` между родителями, добавления/удаления и сохранение исходного уровня. |
| Примеры Markdown | Тот же parser, местоположение исходного блока, якорь, хеш и проверяемые исключения с причиной. |
| Документационный аудит | Все validators продолжаются после отказа другого; source/render diff, manifest bytes/SHA, якоря, sectionHash, бюджет и байтовые дефекты. |

В изолированной fixture проверены одновременно: изменённая generated семантика при неизменном
источнике; изменённая generated грамматика; раздел «Простые правила» длиной 2909 при бюджете
2600; неверные bytes/SHA строки манифеста. Используются настоящие canonical renderers проекта.
Малые stub-команды в этой unit fixture проверяют orchestration внешних validators; их успех
не выдаётся за прогон полного репозитория. Полные команды запускаются отдельно, как указано ниже.

### Проверка документов самого проекта

Настоящий `tools/check_docs.py` после восстановления отсутствовавших tracked входов из HEAD
завершился exit 0. Он проверил 38 пар семантических глав, 33 пары грамматики, 36 verbatim
выдержек, 615 записей импортов, ссылки, начало семантики и LF для 58065 tracked файлов.
Лог: `build2/lmx_dev/service-extension-check-docs.log`.

Read-only аудит с `GIT_NO_LAZY_FETCH=1` отдельно подтвердил canonical semantics/grammar render, штатный
`build_semantics.py --check`, `verify_documentation.py`, все **2318** строк manifest и
**103** правила каталога. Для 34 существующих длинных разделов заданы явные индивидуальные
бюджеты. `guide.rules` сохраняет 2600. Аудит показывает отдельно полный размер раздела,
его нормативный бюджет и фактический стандартный ответ `get_spec_rule` с `max_chars=2600`:
для слишком длинного раздела это отказ `sectionTooLarge`, `truncated=false` и указание
нужного размера, без частичного текста. Индивидуальный бюджет не меняет стандартный ответ молча.

**Общий байтовый аудит не объявлен PASS:** найдено 235 существующих BOM под `steps/`,
из них 232 в сохранённых terminal logs и три в Markdown: `fable134-dynarray-inventory.md`,
`l3-migration-inventory.md`, `root-arrays-170.md`. Исключение для этих результатов не добавлялось,
сохранённые логи не переписывались. Требование проекта о PASS на исходном HEAD не подтверждается
этими байтами. Отдельные снимки, сделанные во время параллельной правки исходников, корректно
возвращают `indeterminate/stale`, а не принимают изменившееся дерево.

Полный offline-снимок `20261206-141848-525032dee6fc` завершился с `stale=false`:
все проверки, кроме указанных 235 BOM среди 9234 документов, прошли. Расписка:
`build2/lmx_dev/docs-checks/20261206-141848-525032dee6fc/report.json`.
`check_docs` в этом прогоне завершился за 28.858 с. Предыдущий запуск был прерван
автоматическим контролем из-за попытки Git lazy fetch; offline-повтор не обращается
к удалённому серверу и использует уже имеющиеся объекты.

Для `syntax.completion`, `guide.rules`, `kernel.redesign`, `plan.kernel` и `plan.stages`
настоящий stdio отдельно сверил точный Markdown, source, строки и sectionHash.
Лог: `build2/lmx_dev/service-extension-final-rules.json`.
`sourceChecks.pipelineBusy=false`, старое `compilerWindow=closed`, `executesProgram=false`.

### Живые примеры грамматики

В обоих обязательных блоках `html/LMX_grammar.en.md#parser-semantic-boundary` parser принял
написанный уровень `return`. Поле `item.length` исправлено на `item\length` в canonical intro,
обоих generated Markdown и HTML-копиях; изменились только две соответствующие строки manifest.
Хеши английских блоков:

```text
48feac579495dad54699cbbb2e5d69166df25ab1f9d06bbc422f5934c7d717fa
9be10d4847ca3967c1209f0d861523ff0fe9f1d2b99ffb0b49d7cb6ae9f47442
```

Вся страница содержит 62 блока. Успех этих двух примеров не означает принятия всех 62:
остальные неподдержанные или намеренно ошибочные примеры сохраняют свои диагностики.
Автоматическая запись исключения по одному отказу parser запрещена. Расписка этого прогона:
`build2/lmx_dev/graph_runs/20261206-130253-15c3ba5c6952/`.

### Каталог полного текущего черновика

Принятое замыкание `DraftAcceptance\run` включает **53 LM2-файла**. Source-проверка
`20261206-154229-2feb7ff02ac9` завершилась `passed`, exit 0, `stale=false` за 544.49 с.
Для неё сравнивались сохранённый export того же Program/Backend и свежие строки каталога:
**122855 узлов, 4196 объявлений, 17103 разрешённых ссылок и 2502 C-символа**.
Совпали producer, все счётчики, полные мультимножества объявлений и C-символов;
устаревших файлов нет. Для сравнения не запускался второй перевод.

По реальным `parent` и `idx` получены 198 `return` после `if` (191 CODE и 7 DATA),
6 после `else` (все CODE), 55 после `while` (50 CODE и 5 DATA), 0 после объявления метода
и 6 после объявления группы (все DATA). Среди 259 вхождений после `if`/`else`/`while`
247 имеют роль CODE; ещё шесть вхождений после группы сохраняются как DATA.
Например, `Child\prepared\bind` в выбранном замыкании не потреблён: у него нет успешных
references и C-символов call/body. Прежние значения 27/0 из другого корпуса не используются
как ожидаемый результат. Машинный отчёт:
`build2/kernel-draft/verification-20261206-184228-6313fbe88276/catalogue-acceptance.json`.
Это проверка точности каталога и исходного графа; нативные запуски имеют отдельный результат.

### Граница доказательства

Source-only `check_file` доказывает разбор, static lowering и получение C. Он не исполняет
LMX-тесты и не доказывает B1/B2/B3. Нативные проверки переработанного черновика публикуются
отдельно в [его отчёте](../../lmx-dev/kernel-draft/VERIFICATION.md). Ниже сохранена приёмка
предыдущей редакции; её старое число tools и прежний C-хеш относятся только к той базе.

## Историческая приёмка до расширения службы

Следующий отчёт относится к предыдущему Python-серверу и черновику на `f3d9a59c5`.

Python-прототип обновлён до функций действующей LMX-реализации и дополнен
проверками нового дерева через временный переводчик. LMX-исходники сервера
сохранены в `previous-lmx-implementation/`. Их алгоритмы и код старого ядра
не переписывались.

### Сопоставление функций

| Возможность | Состояние Python |
| --- | --- |
| Четыре MCP tools, stdio initialize/list/call, CLI spec/status | Сохранены, проверены настоящим stdio |
| Точный Markdown, source lines, sectionHash и working-tree revision | Сохранены; текст и SHA-256 сверены с файлами |
| Legacy closures, producer pins, stage manifests, scoped permit | Сохранены; отрицательные контроли до запуска процесса |
| Atomic machine lock, busy markers, память, cancellation/timeout | Сохранены; отмена убивает потомков и завершает расписку |
| Sandbox-build CLI и отдельный общий слот | Перенесены из LMX; работает при закрытом или занятом core-слоте |
| Incident categories, stderr/journal, MCP advice/_meta/serverIssue/isError | Перенесены; отказ исходника не становится ошибкой сервера |
| Новое дерево `src/` и `lmx-dev/` | Автоматически выбирает `python-bootstrap` |
| Полное замыкание | Ближайший `bootstrap-check.json` либо один явный файл |
| Syntax | Parser затравки, без семантического/исполняющего прохода |
| Static | Анализ и полный lowering subset в памяти; C отбрасывается |
| Translate | Настоящий `bootstrap.py` выдаёт C и closure manifest |
| Legacy smoke/selfHost | Сохранены под прежним permit; в этом поручении не запускались |

Новый маршрут не открывает старое окно и не подставляет старые producers после
отказа затравки. Он берёт общий machine lock. Проверки файлов не компилируют C,
не вызывают тесты LMX и не запускают application entry.

### Выполнено

```sh
python -B -m unittest discover -s tools/lmx_dev/tests -p 'test_*.py' -v
python -B tools/lmx_dev/verify.py \
  --rule syntax.completion --rule call.return_completion \
  --rule kernel.redesign --rule coding.first_build_forms --rule plan.stages
```

Среда: Linux, Python 3.12, FastMCP 3.4.11. Полный прогон после исправлений
parser/semantic boundary и передачи entry в общий analyze:
**56 тестов: 55 пройдены, одна существующая проверка Windows junction
пропущена на Linux; 25.733 с, exit 0.** В него входят все 10 методов
проверки нового маршрута. После последующего исправления bootstrap getter
для непотребляемого тела затронутая часть повторена на окончательных Python
producers: **10/10, без пропусков, 4.386 с, exit 0.** Остальные функции службы
после полного прогона не менялись.

Через настоящий MCP stdio проверены initialize, список четырёх tools,
service_status, три фазы нового check_file, отказ с расположенной диагностикой
и incident metadata. Контрольная программа могла бы создать файл при запуске;
ни одна проверка её не исполнила. Translate вызывает настоящий bootstrap
один раз, без повторного предварительного анализа. Неизвестный, неоднозначный
и начинающийся с дефиса явный entry дают notRun в static и translate.

Для пяти перечисленных rule IDs отдельно сверены источник, якорь, строки,
полный текст и SHA-256 рабочего Markdown после окончательного упрощения
границ блоков. Правила syntax.completion и call.return_completion описывают
необязательное явное закрытие в DATA и CODE, исходный уровень return и
семантический обработчик необязательного end. В этой проверке старое
compilerWindow осталось closed; программы не исполнялись.

Тесты нового маршрута различают:

- отсутствие legacy config/permit и возможность source-only проверки;
- неизвестный entry и отсутствие неявного выбора Main;
- несколько файлов manifest, включая отказ в невызываемом методе;
- запрет выхода manifest за пределы репозитория;
- общий lock новой и старой линии;
- изменение входа во время проверки → stale/indeterminate;
- неподдержанный `.lm3` и явно отключённый маршрут → notRun;
- отсутствие выдаваемого C в static и наличие C/manifest в translate.

Реальные W3 producers, archived LMX executable, Windows process tree и новая
самосборка ядра в этом прогоне не собирались и не исполнялись. Паритет двух
служб проверен по перенесённым функциям и контрактным контролям; оба серверных
executable для сравнения не запускались.

### Настоящий MCP stdio на черновике ядра

После успешного нативного driver6 проведена отдельная сессия активного
Python-сервера: initialize, список четырёх tools, service_status,
get_spec_rule и три вызова check_file. В каждом вызове переданы только файл
`lmx-dev/kernel-draft/tests/base.lm2` и phase. Автоматический маршрут выбрал
python-bootstrap, ближайший bootstrap-check.json, entry `DraftChecks\run`
и полное замыкание **15 LM2** из kernel/ и tests/.

| Фаза | Результат | Время | Расписка в build2/lmx_dev/runs/ |
| --- | --- | ---: | --- |
| syntax | passed | 0.201 с | `20261206-112856-5ed081c62d7e/receipt.json` |
| static | passed | 9.717 с | `20261206-112856-a877e9b644d3/receipt.json` |
| translate | passed | 9.924 с | `20261206-112906-c1580d9d061d/receipt.json` |

Снимки всех входов и Python producers совпали между тремя фазами.
Состав closure.json точно совпал с полным списком manifest; stale=false.
SHA-256 выданного C проверен по самим байтам:

```text
ff219d6441c1a73af2cc211e2c338fec4b63641e4801a59da3f14734f8a656c1
```

Это тот же C, который нативный driver6 уже собрал и исполнил для base в
`build2/kernel-draft/verification-20261206-141837-494abf76b761/`.
Сам check_file подтвердил `executesProgram=false`: его три результата
доказывают разбор, статическую проверку и перевод. Нативные проверки шести
программ описаны в [проверке черновика](../../lmx-dev/kernel-draft/VERIFICATION.md).

После сессии sourceChecks.pipelineBusy=false, старое compilerWindow=closed.
Оба раздела grammar#parser-semantic-boundary и semantics#completion-semantics
сверены с исходными строками и sectionHash через get_spec_rule в этой же
stdio-сессии. Машинный отчёт текущего рабочего прогона:
`/tmp/lmx-kernel-draft-mcp-verification.json`.
