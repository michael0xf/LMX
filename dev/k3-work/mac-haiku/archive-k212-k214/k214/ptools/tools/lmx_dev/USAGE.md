# LMX: инструкция для работающего агента

Начните с текущих правил и статуса службы. `lmx-dev/old` — неизменяемая предыдущая версия. Основной черновик — `lmx-dev/kernel-3`; правила ремонта находятся в [Astra](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md). Ограничения переводчика не изменяют эту норму.

## Запуск

```sh
python3 -B tools/lmx_dev/entry.py mcp-config
python3 -B tools/lmx_dev/entry.py status
```

Первая команда выдаёт готовую клиентскую конфигурацию с абсолютными путями текущего Python и checkout. Stdio MCP — сервер FastMCP, он запускается `entry.py serve`; его зависимость `fastmcp` ставится в `.venv/lmx-dev` ([`install.ps1`](install.ps1)). Синтаксис проверяет нативный парсер ядра kernel-3 на WSL, пока его pin свеж ([проверки текущего кода](README.md#python-bootstrap-checks)). Launchers `start.sh`/`start.bat` берут Python из `.venv/lmx-dev`, затем `LMX_DEV_PYTHON`, затем `python` в Windows и `python3` в Linux.

<a id="running-server"></a>
## Проверьте отвечающий сервер

В `service_status.server` проверьте implementation, доступные tools, загруженные файлы и stale. Реализация — `python`: сервер FastMCP `tools/lmx_dev/server.py`, все инструменты отвечают через общий worker и текущий `tools/lmx_dev/catalogue.json`. После правок загруженного кода сервера переподключите MCP. Если менялась команда клиента, перечитайте конфигурацию. CLI status описывает только процесс CLI.

## Найдите норму

Используйте `get_spec_rule(topic)` либо `entry.py spec TOPIC`. Ответ содержит дословный раздел, файл, anchor и sectionHash. Повторите `sectionTooLarge` с указанным размером; выберите ruleId при неоднозначности. Отсутствующий anchor не заменяйте догадкой.

| Задача | Пример ruleId |
| --- | --- |
| Одиночные/групповые объявления | `astra.declarations` |
| Модификаторы, локальные TYPE, context | `astra.modifiers` |
| Правила имён | `syntax.name_keys` |
| Миграция L2-тестов | `tests.l2_migration` |
| Миграция P0-тестов | `tests.p0_migration` |

Каталог ограничен явно перечисленными документами. Если правило не найдено, читайте указатель актуальной спецификации и карту Astra; не возвращайтесь к отменённым нормам только потому, что старый план имеет знакомый заголовок.

## Выберите проверку

```sh
python3 -B tools/lmx_dev/entry.py check example.lm2 --phase syntax
python3 -B tools/lmx_dev/entry.py check example.lm2 --phase static --entry 'Example\run'
python3 -B tools/lmx_dev/entry.py check example.lm2 --phase translate --entry 'Example\run'
```

Syntax использует нативный парсер ядра kernel-3 для любого `.lm2`-, `.lm3`- или `.lmx`-файла репозитория. `passed` подтверждает разбор (producer `kernel-3 reader`); `refused` — найденная ошибка записи с позицией и сообщением; `unavailable`/`notRun` — форма, которую Reader ещё не пишет, парсер не удалось собрать либо файл не внутри репозитория. Static/translate источника под `src/` или `lmx-dev/` — прогон инструмента ядра в WSL: для модуля нужен `--entry`, программа с корневым кодом проверяется без него. Они не исполняют программу и не подменяют приёмку.

Кроме ядра из `seed/` и стоящего инструмента, производителей C нет: затравочный перевод на Python удалён. Не смешивайте receipt разных деревьев, ABI или producer.

## Каталог фактов графа

Каталог фактов графа строит `catalogue_build`: передайте ему файлы или каталоги `.lm2`, `.lm3`, `.lmx`, например `catalogue-build lmx-dev/kernel-3 --phase syntax` в CLI (читаются только изменившиеся файлы). С `--phase static` каталог ещё проходит программу `tool-program.lm2` дерева и отвечает на `callers` и `callees`, а у `references` отмечает `resolved: true`, где объявление одно. Scope — путь от корня репозитория; обычный — `lmx-dev/kernel-3`. Затем `query_catalogue` отвечает на именованные запросы `definition`, `references`, `forms`, `diagnostics` или на один SQL `SELECT` только для чтения. Ничего не исполняется. В ответе смотрите `staleFiles` (сколько файлов изменилось после чтения); отвергнутые Reader файлы перечислены в `refused`. Подробности — в [README](README.md#source-catalogue).

## Native

Только после поддержанного перевода проверяйте C-компиляцию и результат продукта. Отдельно фиксируйте syntax, static, translate, native execution. Source PASS не переносится в runtime. Полная selfHost-сборка не запускается от чтения правил или документационного аудита.

<a id="generations"></a>
## Поколения ядра

Одна команда внутри WSL Ubuntu доказывает каждую правку ядра (`docs/spec/CORE.md:219-223`, `:249-251`):

```sh
wsl.exe -d Ubuntu --exec sh /mnt/c/<checkout>/tools/lmx_dev/generations_wsl.sh <checkout> [<папка результата>] [all | случай …]
```

Поколение 1 — готовый инструмент: собранный из отпечатка `seed/linux`, где он есть, иначе `/home/mtk/k3-tool`. Он переводит исходники ядра
(продукт 1), продукт 1 переводит их ещё раз (продукт 2), продукт 2 — ещё раз (продукт 3). Продукты 2 и 3 должны совпасть байт в байт: C и текст
графа программы. Отличие продукта 1 от продукта 2 называется отдельно: оно значит, что правка меняет то, что пишет переводчик. С `all` или именами
случаев продукт 2 проходит и [приёмку](acceptance_cases.tsv). `verdict.txt` хранит коммит, SHA-256, выход, пик и секунды каждого шага. Выход 0 —
поколения равны, 1 — различаются, 2 — шаг не закончился как должен. Около двух минут и 200 МиБ.
Переключатели — в начале скрипта.

<a id="fast-check"></a>
То же отвязанно от Windows, с журналом `/tmp/k3-coder-fast-<имя>/log` до строки `FAST-DONE`; прочитанную папку владелец удаляет:

```sh
wsl.exe -d Ubuntu --exec bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/fast_check_wsl.sh <имя> <дерево в VM> - [all | случай …]
```

Сравнение двух ядер (основа и правка): одно и то же дерево, инструмент поколения 3 каждого (продукт 3 из `generations_wsl.sh`, им идёт приёмка; продукт 1 отличается от него строками C и даёт ложные красные), один и тот же `LMX_CASE_WAY`.

<a id="docs-mcp-check"></a>
## После правки документации

```sh
python3 -B tools/lmx_dev/entry.py check-doc-examples changed.md
python3 -B tools/lmx_dev/entry.py check-docs-edit changed.md
python3 -B tools/lmx_dev/verify.py --rule astra.declarations
```

Первая команда проверяет синтаксис LMX-блоков документа нативным парсером kernel-3, вторая — канонические источники/рендер/manifests/каталог, третья сверяет точный текст и хеш через настоящий stdio MCP. Фактические результаты сохраняйте отдельно: отсутствие зависимости или новой ожидаемой выдачи нельзя обозначать PASS.

Все инструменты и детали состояния описаны в [README](README.md), [свежем отчёте восстановления](../../lmx-dev/redesign/astra/TOOLS-RESTORATION.ru.md) и [машинной описи](../../lmx-dev/redesign/astra/script_inventory.json). Авторские исходники/заметки живут в соответствующей подсистеме; build предназначен для производных результатов.
