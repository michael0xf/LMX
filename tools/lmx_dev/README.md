# Служба разработки LMX

Штатный stdio MCP — сервер FastMCP (`server.py`): читает текущие правила и проверяет исходники из активного дерева. Для запуска нужны Python 3.11+ и `fastmcp` ([`requirements.txt`](requirements.txt)). Синтаксис проверяет нативный парсер ядра kernel-3 (WSL, закреплённый TinyCC 0.9.27); JavaScript-парсер `lmx-dev/js-parser` — подсветка сайта, служба его не вызывает. Перевод и native-сборка имеют отдельные границы готовности.

## Установка и подключение

Из корня репозитория:

```sh
python3 -B tools/lmx_dev/entry.py mcp-config
python3 -B tools/lmx_dev/entry.py status
python3 -B tools/lmx_dev/entry.py serve
```

Репозиторный [mcp.json](mcp.json) запускает `sh tools/lmx_dev/start.sh` из корня репозитория. В Windows нужен `sh.exe` из Git for Windows в `PATH`. Скрипт использует `LMX_DEV_PYTHON`, если он задан, затем ищет Python своей платформы в `.venv/lmx-dev`. Если окружение отсутствует, он запускает `python` в Windows и `python3` в Linux.

Для клиента без `sh` или с другим рабочим каталогом команда `mcp-config` выдаёт JSON с абсолютными путями. В Windows выполните `python -B tools/lmx_dev/entry.py mcp-config`. Для прямого запуска сервера в Windows также доступен `tools\lmx_dev\start.bat`.

Зависимости ставятся в `.venv/lmx-dev`: `fastmcp` для сервера и на Windows `pywin32` для job management прежнего native-конвейера ([`install.ps1`](install.ps1) или `pip install -r tools/lmx_dev/requirements.txt`). Сервер — `server.py` (FastMCP). `tools/astra_mcp` — сервер облачных дел: `serve` его не запускает, и ни один модуль `tools/lmx_dev` его не импортирует.

В stdout находятся только JSON-RPC сообщения. Диагностика идёт в stderr, подробные логи проверок — в производные каталоги запусков. После изменения кода подключённый клиент должен переподключить сервер; после изменения команды запуска — перечитать свою конфигурацию.

## Инструменты и CLI

CLI ниже следует за `python3 -B tools/lmx_dev/entry.py`.

| MCP | CLI | Фактическая работа |
| --- | --- | --- |
| `service_status` | `status` | Текущие capabilities, producer, дерево, locks и permits |
| `get_spec_rule` | `spec astra.declarations` | Точный раздел актуального документа с source/anchor/sectionHash |
| `check_file`, phase syntax | `check file.lm2 --phase syntax` | Нативный парсер ядра kernel-3 (WSL, TinyCC 0.9.27) для любого `.lm2`, `.lm3` или `.lmx` файла репозитория, где бы он ни лежал; ответ называет producer. Без свежего pin — `native route unavailable` с названием состояния, без подмены маршрута |
| `rebuild-syntax` | `rebuild-syntax`; `rebuild-syntax --finish` | Фаза 1: перевод входа и запрос сборки (берёт машинный лок); фаза 2 на WSL: `tools/lmx_dev/syntax_build_wsl.sh`; `--finish` пишет pin по результату |
| `check_file`, phase static | `check file.lm2 --phase static --entry 'Area\run'` | Анализ и проверка ограниченного bootstrap lowering без исполнения |
| `check_file`, phase translate | `check file.lm2 --phase translate --entry 'Area\run'` | Выдача C поддержанным bootstrap и closure manifest |
| `check_doc_examples` | `check-doc-examples file.md` | Синтаксис LMX-блоков документа (`lmx`, `lm2`, `lm3`) нативным парсером kernel-3, страница за один вызов; без исполнения программы |
| `check_docs_edit` | `check-docs-edit file.md` | Согласованность канонических документов, генераторов и каталога |
| `catalogue_build` | `catalogue-build lmx-dev/kernel-3 --phase syntax` | Каталог фактов явно выбранной фазы bootstrap |
| `query_catalogue` | `query-catalogue --query forms` | Именованный запрос или ограниченный read-only SELECT |
| `graph_diff` | `graph-diff REV_A REV_B files` | Разность графовых фактов двух локальных ревизий выбранного producer |
| `bootstrap` | `bootstrap smoke` / `bootstrap selfHost` | Явно запрошенный запуск прежней настроенной связки и её правил допуска |

Наличие команды не означает наличия всех требуемых внешних producer. Обычный `check_file` не исполняет программу и не называет себя нормативным `sys.check`/`sys.translate`. Успешная проверка синтаксиса не подменяет перевод или запуск.

<a id="python-bootstrap-checks"></a>
## Проверки текущего кода

Синтаксис любого `.lm2`-, `.lm3`- или `.lmx`-файла репозитория, где бы он ни лежал (`lmx-dev/`, `src/`, `dev/`, `docs/`), проверяет нативный парсер ядра kernel-3 (`SyntaxCheck\run`, `lmx-dev/kernel-3/tests/syntax_check.lm2`): программа собрана на WSL закреплённым TinyCC 0.9.27 с флагами нативных ядер, без gcc и clang. Проверка запускает её через `wsl.exe -d Ubuntu --exec env LMX_SYNTAX_FILE=<путь в WSL> <бинарник>` с путём к файлу в VM (без оболочки); отказ печатается как `line:column: message`. Пока pin свеж и SHA-256 бинарника в WSL совпадает с ним, ответ несёт producer решившей ступени — `kernel-3 reader` либо `kernel-3 P0 …` там, где reader ещё не пишет форму. Если pin отсутствует или не совпадает (`missing`, `stale`), ответ — `native route unavailable` с названием состояния; другой маршрут вместо него не отвечает. Сборка: `python -m tools.lmx_dev rebuild-syntax` (берёт машинный лок), затем WSL-фаза `tools/lmx_dev/syntax_build_wsl.sh`, затем `rebuild-syntax --finish`.

LMX-блоки документов (`check_doc_examples`) читает тот же парсер. Блоки запрошенной страницы пишутся файлами в новый каталог под `build/lmx_dev/fence-checks/` и читаются за один вызов в VM (`tools/lmx_dev/syntax_many_wsl.sh`); каталог удаляется по прочтении. Каждый блок принят, отвергнут с позициями на строках документа или недоступен; незакрытый блок и устаревшая запись в `doc_examples.json` отвергают ответ. `lmx-dev/js-parser` — только подсветка сайта: в проверке синтаксиса он не участвует.

`static`/`translate` используют `lmx-dev/bootstrap`, ближайший `bootstrap-check.json` либо явно переданный entry. Затравка уже читает `a :int 5`, новые указатели и лексические переходы. Полный lowering структур операций, путей, плотных групп, локальных вычисляемых TYPE и повторных вхождений ещё не принят. Неподдержанная форма имеет `notRun` с причиной.

Текущая граница построителя физического графа — одиночное объявление внутри управляющего блока: оно разбирается, но его место ещё не связано через `nested_places`. Диагностика `physical TYPE-head field place is not bound` получает `unavailable`/`notRun` и в `check_file`, и в `catalogue_build`; это не отказ языка. Каталог в таком случае содержит только установленные синтаксические факты.

Каждая проверка получает отдельную квитанцию с фазой, closure, входами, их хешами, producer и диагностикой. Изменение входов во время проверки не должно выглядеть свежим PASS. Команда translate выдаёт C и не запускает его.

<a id="source-catalogue"></a>
## Деревья и каталоги

Основное дерево — `lmx-dev/kernel-3`. Вторичное `lmx-dev/kernel-draft` выбирается `--tree-root` у catalogue/query и соответствующим исходником/manifest у checks. Каталоги и квитанции изолированы; подмена пути или чужого замыкания отвергается. `lmx-dev/old` хранит предыдущую версию, а не рабочий источник норм.

Каталог графовых фактов использует собственный поддержанный bootstrap frontend. Он не обязан иметь ту же полноту, что нативный парсер kernel-3. Фаза и producer каждого результата остаются видимыми; пустой или устаревший каталог не служит свидетельством принятия программы.

<a id="server-identity"></a>
## Идентичность сервера

Сервер — FastMCP (`server.py`), `implementation=python`. Все инструменты отвечают через общий worker и актуальный `tools/lmx_dev/catalogue.json`. Фактические инструменты, их схемы, загруженные файлы и хеши находятся в `service_status.server`.

`stale` означает изменение загруженного сервером кода. CLI `status` описывает свой новый короткоживущий процесс, не чужую уже открытую MCP-сессию. Worker читает текущие исходники на каждый вызов. Статус дополнительно показывает pin нативного парсера (`nativeSyntax`): записан ли он и совпадают ли названные им файлы.

<a id="document-edit-checks"></a>
## Документы и каталог норм

`get_spec_rule` читает содержимое рабочего дерева. `catalogue.json` хранит ссылки и поисковые синонимы, а не копию нормы. Ответ сообщает точный файл, anchor, диапазон и hash. При `ambiguous` выбирается ruleId; при `sectionTooLarge` повторяется запрос с нужным `max_chars`. Отсутствующий якорь — ошибка индекса, не разрешение подобрать похожий текст.

Индекс отдаёт английскую пару, если она существует; документы только на русском остаются на русском. Снятые Message-local symbolic type bindings и старые operator templates не должны появляться как актуальные нормы. История читается только при явном запросе либо по ссылке в old.

`check_docs_edit` запускает read-only валидаторы, сверку рендера, manifests, каталога и байтов. Исправлять нужно канонический источник и затем регенерировать производный документ. Сам аудит не переписывает docs и не скачивает историю Git. `check_doc_examples` независимо проверяет синтаксис LMX-блоков документа нативным парсером kernel-3.

<a id="legacy-window"></a>
## Явно выбранные прежние producers

Механизмы конфигурации, permits, locks, отмены и receipts сохранены. Source-only проверки не открывают legacy compiler window. Явный `--closure NAME` выбирает зарегистрированный producer с его собственной поддержкой; это не делает его реализацией новых правил kernel-3. Отсутствующая конфигурация старой сборки не мешает чтению правил или нативной проверке синтаксиса.

Полный `selfHost` является отдельным действием, не побочным эффектом проверки документа. Разрешения не меняются ради обхода недоступного producer. При недостатке ресурсов, отсутствии инструмента или неподдержанной фазе возвращается фактическая причина и `notRun`/`unavailable`.

<a id="sandbox-build"></a>
## Прикладные сборки

`sandbox-build` сохраняет имеющийся маршрут явно выбранной прикладной сборки. Обязательны поддержанный producer, реальный entry и конфигурация цели. Исходники и авторские пробы находятся в дереве проекта; `build/lmx_dev` содержит только производные продукты и квитанции. Настройка Windows-маршрута проверок через затравку хранится в отслеживаемом [`windows-source-check.config.json`](windows-source-check.config.json) и передаётся через `--config`. `build/` можно удалить целиком между прогонами: замок, папки прогонов, квитанции и каталог служба создаёт заново.

<a id="incidents"></a>
## Ошибки, отмена и достоверность

Отказ проверяемого исходника, ошибка сервера, недоступность producer, timeout и отмена различаются. Диагностика содержит координаты только того формата, который распознал adapter; позиция C не выдаётся за позицию LMX. Exit 0 без обещанного результата не подтверждает успех.

MCP обслуживает ping во время работы и передаёт отмену штатному worker. EOF прекращает незавершённые вызовы. POSIX использует отдельную process group, Windows — свой job management. Возможности платформы указываются по фактически проверенной среде.

Штатный stdio сохраняет журнал `lmx-dev-errors.jsonl` рядом с выбранным config и возвращает ту же запись в `_meta["lmx-dev/incident"]`. Отказ исходника остаётся `sourceRejected`; неподдержанный маршрут получает `notRun`. Ошибка сервера имеет отдельное поле `serverIssue`. Журнал содержит диагностику и ссылки на квитанцию и лог, а не копию проверяемого исходника.

## Проверка сервиса

```sh
python3 -B lmx-dev/redesign/astra/check_restored_tools.py --smoke
python3 -B tools/lmx_dev/verify.py --rule astra.declarations --rule astra.modifiers
```

Обе команды запускают настоящий сервер: нужен Python окружения `.venv/lmx-dev` с `fastmcp`. Первая проверяет источники скриптов и ограниченные группы probes, в том числе реальный MCP stdio и четыре native-программы bootstrap. Она не исполняет автоматически все архивные suites. [TOOLS-RESTORATION](../../lmx-dev/redesign/astra/TOOLS-RESTORATION.ru.md) и [script_inventory.json](../../lmx-dev/redesign/astra/script_inventory.json) дают точные результаты и открытые участки. Тесты JavaScript-парсера (`node --test lmx-dev/js-parser/tests/…`) проверяют подсветку сайта, а не службу.

Проверки stdio, отмены, журнала ошибок, текущих правил и выбора producer запускают настоящий сервер через `tools/lmx_dev/stdio_client.py`:

```sh
python -B -m unittest tools.lmx_dev.tests.test_services tools.lmx_dev.tests.test_closures tools.lmx_dev.tests.test_server_state tools.lmx_dev.tests.test_new_sources
```

В тестах прежнего producer явно задаётся `closure`; проверка синтаксиса без `entry`/`closure` идёт к нативному парсеру kernel-3, а пока его pin не свеж, отвечает `native route unavailable` и ничего не запускает. Контрольные процессы сервиса не являются исполнением программ ядра.
