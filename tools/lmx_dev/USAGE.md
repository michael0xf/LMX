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

Syntax без entry/closure использует нативный парсер ядра kernel-3 для любого `.lm2`-, `.lm3`- или `.lmx`-файла репозитория. `passed` подтверждает разбор, и ответ называет producer (`kernel-3 reader` либо `kernel-3 P0 …`); `refused` — найденная ошибка записи с позицией и сообщением; `unavailable`/`notRun` — pin не свеж (`missing`, `stale`) либо файл не внутри репозитория, и другой маршрут вместо него не отвечает. Static/translate используют исправленную Python-затравку с неполным lowering нового графа. Они не исполняют программу и не подменяют normative `sys.check`/`sys.translate`.

Для программы ядра entry и замыкание читаются из `bootstrap-check.json`. По умолчанию каталог работает с kernel-3; вторичный kernel-draft выбирается явно и имеет отдельные snapshots. Не смешивайте receipt разных деревьев, ABI или producer. Старый exact stdout в `historical_expectation` не является ожидаемым деревом kernel-3: статус такого случая `PENDING_KERNEL3`.

## Native и прежние связки

Только после поддержанного перевода проверяйте C-компиляцию и результат продукта. Отдельно фиксируйте syntax, static, translate, native execution. Source PASS не переносится в runtime. Проверки старого producer требуют его реальной конфигурации, permit и lock; source-only маршрут их не открывает. Полная selfHost-сборка не запускается от чтения правил или документационного аудита.

<a id="generations"></a>
## Поколения первой сборки

Одна команда внутри WSL Ubuntu доказывает шаг первой сборки — перенос метода, уход файла, изменение обхода (`docs/spec/CORE.md:219-223`, `:249-251`):

```sh
wsl.exe -d Ubuntu --exec sh /mnt/c/<checkout>/tools/lmx_dev/generations_wsl.sh /mnt/c/<checkout>
```

Она переводит `ToolEntry\run` бутстрапом этого checkout (поколение 1) и собирает его закреплённым TinyCC; поколение 1 переводит исходники ядра (поколение 2, `build/generations/a/`); поколение 2 переводит их ещё раз из другой папки (поколение 3, `build/generations/b/`); затем сравнивает два текста C байт в байт и пишет `build/generations/verdict.txt`: коммит, SHA-256 текстов и бинарников, выход, пик и секунды каждого шага. Выход 0 — поколения равны, 1 — различаются, 2 — шаг не закончился как должен. Checkout с git не должен иметь незакоммиченных правок под `lmx-dev/kernel-3` и `lmx-dev/bootstrap`; небольшой checkout без git годится (`sh tools/k3_work.sh run <агент> <папка> --wsl>`): коммит и наложенные файлы читаются из его файла `.k3-work` и входят в вердикт. Около четверти часа; каждый шаг ограничен по времени и памяти; пик бутстрапа около 600 МиБ.

Инструмент поколений сравнивает и тексты программы, если инструмент пишет их: рядом с каждым C второй файл произведения (`lmx.lmx` — то, что `sys.toLmx` пишет о графе программы; при запуске программа читает его через `sys.fromLmx`, `dev/k3-actors/fable/PROGRAM-GRAPH-20261220.md`). Оба текста сравниваются так же, как два текста C, и их SHA-256 входят в вердикт. Инструмент сегодняшнего дня пишет только C; второй файл — следующая часть, с `sys.toLmx`: об этом говорится одной строкой, и тексты остаются вне вердикта. Три переключателя окружением: `LMX_GENERATIONS_NO_AGAIN=1` — поколение 1 не запускается второй раз; `LMX_GENERATIONS_FROM_BINARY=<бинарник>` — бутстрап не запускается, цепочка начинается с готового бинарника поколения 1; `LMX_GENERATIONS_BOUND=<секунды>` — предел одного запуска инструмента (1800).

<a id="fast-check"></a>
## Быстрая проверка правки ядра

Пока правка пишется, поколения проверяет само ядро, без затравки:

```sh
wsl.exe -d Ubuntu --exec bash /mnt/c/Nyasha_Planet/LMX/tools/lmx_dev/fast_check_wsl.sh <имя> <дерево в VM> - [all | случай …]
```

Готовое поколение 2 из `/home/mtk/k3-tool` переводит изменённые исходники, их продукт переводит их ещё раз и ещё раз; второй и третий продукты должны
совпасть, C и текст. Около двух минут и 200 МиБ. С `all` или именами случаев второй продукт проходит и приёмку. Команда запускается отвязанно и пишет
журнал `/tmp/k3-coder-fast-<имя>/log` до строки `FAST-DONE`; прочитанную папку владелец удаляет. Перед публикацией ведущий запускает полную проверку.

<a id="docs-mcp-check"></a>
## После правки документации

```sh
python3 -B tools/lmx_dev/entry.py check-doc-examples changed.md
python3 -B tools/lmx_dev/entry.py check-docs-edit changed.md
python3 -B tools/lmx_dev/verify.py --rule astra.declarations
```

Первая команда проверяет синтаксис LMX-блоков документа нативным парсером kernel-3, вторая — канонические источники/рендер/manifests/каталог, третья сверяет точный текст и хеш через настоящий stdio MCP. Фактические результаты сохраняйте отдельно: отсутствие зависимости или новой ожидаемой выдачи нельзя обозначать PASS.

Все инструменты и детали состояния описаны в [README](README.md), [свежем отчёте восстановления](../../lmx-dev/redesign/astra/TOOLS-RESTORATION.ru.md) и [машинной описи](../../lmx-dev/redesign/astra/script_inventory.json). Авторские исходники/заметки живут в соответствующей подсистеме; build предназначен для производных результатов.
