# LMX: инструкция для работающего агента

Начните с текущих правил и статуса службы. `lmx-dev/old` — неизменяемая предыдущая версия. Основной черновик — `lmx-dev/kernel-3`; правила ремонта находятся в [Astra](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md). Ограничения переводчика не изменяют эту норму.

## Запуск

```sh
python3 -B tools/lmx_dev/entry.py mcp-config
python3 -B tools/lmx_dev/entry.py status
```

Первая команда выдаёт готовую клиентскую конфигурацию с абсолютными путями текущего Python и checkout. Stdio MCP запускается `entry.py serve`; стандартному транспорту не нужны `fastmcp`, `mcp` или `anyio`. Для текущего JS syntax нужен Node.js. Launchers `start.sh`/`start.bat` доступны без установки venv.

<a id="running-server"></a>
## Проверьте отвечающий сервер

В `service_status.server` проверьте implementation, доступные tools, загруженные файлы и stale. Штатная реализация — `lmx-dev-stdlib`; дополнительный Astra-вход использует тот же backend и текущий каталог. После правок загруженного transport-кода переподключите MCP. Если менялась команда клиента, перечитайте конфигурацию. CLI status описывает только процесс CLI.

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

Syntax без entry/closure использует текущий JS frontend. `parsed` подтверждает разбор, `partial`/`unsupported` отмечают границу инструмента, `invalid` — найденную ошибку записи. Static/translate используют исправленную Python-затравку с неполным lowering нового графа. Они не исполняют программу и не подменяют normative `sys.check`/`sys.translate`.

Для программы ядра entry и замыкание читаются из `bootstrap-check.json`. По умолчанию каталог работает с kernel-3; вторичный kernel-draft выбирается явно и имеет отдельные snapshots. Не смешивайте receipt разных деревьев, ABI или producer. Старый exact stdout в `historical_expectation` не является ожидаемым деревом kernel-3: статус такого случая `PENDING_KERNEL3`.

## Native и прежние связки

Только после поддержанного перевода проверяйте C-компиляцию и результат продукта. Отдельно фиксируйте syntax, static, translate, native execution. Source PASS не переносится в runtime. Проверки старого producer требуют его реальной конфигурации, permit и lock; source-only маршрут их не открывает. Полная selfHost-сборка не запускается от чтения правил или документационного аудита.

<a id="docs-mcp-check"></a>
## После правки документации

```sh
python3 -B tools/lmx_dev/entry.py check-doc-examples changed.md
python3 -B tools/lmx_dev/entry.py check-docs-edit changed.md
python3 -B tools/lmx_dev/verify.py --rule astra.declarations
```

Первая команда проверяет примеры, вторая — канонические источники/рендер/manifests/каталог, третья сверяет точный текст и хеш через настоящий stdio MCP. Фактические результаты сохраняйте отдельно: отсутствие зависимости или новой ожидаемой выдачи нельзя обозначать PASS.

Все инструменты и детали состояния описаны в [README](README.md), [свежем отчёте восстановления](../../lmx-dev/redesign/astra/TOOLS-RESTORATION.ru.md) и [машинной описи](../../lmx-dev/redesign/astra/script_inventory.json). Авторские исходники/заметки живут в соответствующей подсистеме; build предназначен для производных результатов.
