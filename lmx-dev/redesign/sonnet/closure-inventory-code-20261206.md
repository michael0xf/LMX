# Inventory of code that follows the old closing rules, 6 December 2026: повторная проверка после ремонта

Этот путь сохранён для рабочих ссылок. [Полный прежний документ](../../old/redesign/sonnet/closure-inventory-code-20261206.md) находится в неизменяемом `old` вместе с первоначальными таблицами, командами и результатами. Его снимки графа и свидетельства исполнения относятся к прежней редакции. Ни один прежний PASS не означает приёмку kernel-3.

## Службы, источники и проверки

Штатный `tools/lmx_dev/entry.py serve` использует транспорт MCP stdio на стандартной библиотеке Python. Каталог правил читает текущие docs, JS frontend проверяет синтаксис, отдельная Python-затравка выполняет ограниченный static/translate. Выбранное дерево по умолчанию — `lmx-dev/kernel-3`; вторичное `kernel-draft` задаётся явно.

Действующая норма: [решения автора](../astra/01-LMX-rules.ru.md). Текущее ядро: [kernel-3](../../kernel-3/README.md). Статусы инструментов и свежие проверки: [восстановление служб](../astra/TOOLS-RESTORATION.ru.md).

## Что проверить в новой линии

1. Получать правила по их текущему тексту и sectionHash; проверить отсутствие чтения норм из old.
2. В каждом отчёте различать syntax, static, translate и native execution, указывать входные хеши и producer.
3. Отсутствующее новое ожидаемое дерево помечать PENDING_KERNEL3/NOT_RUN, а отсутствующий инструмент — UNAVAILABLE.

## Статус этого участка

| Проверка | Статус |
| --- | --- |
| Исторические исходники и отчёт | Сохранены в old без изменения |
| Активная копия исходников | Перенесена в новое дерево; механическая миграция не заменяет проверки поведения |
| Данный прежний набор как приёмка kernel-3 | PENDING_KERNEL3 |
| Исполнение данного прежнего набора после ремонта | NOT_RUN |

Новые результаты добавляются с точной командой, входными SHA-256 и разделением фаз. Для ограниченных уже выполненных проб используйте свежий отчёт службы, а не числа из архивной ведомости.

<!-- Старые якоря ведут к этой карте; подробности соответствующего раздела находятся в архивном документе. -->
<a id="inventory-of-code-that-follows-the-old-closing-rules-6-december-2026"></a>
<a id="0-summary"></a>
<a id="1-scope-method-and-limits"></a>
<a id="2-what-the-old-parser-did-with-return-end-and-levels-reading-key"></a>
<a id="3-python-scripts"></a>
<a id="31-checkers-and-tools-that-handle-indentation-closers-or-trailers"></a>
<a id="32-the-three-examples"></a>
<a id="33-scripts-under-dev-87-files-haikus-rows-reviewed"></a>
<a id="34-not-run"></a>
<a id="35-already-changed-by-f3d9a59c5-not-inventoried-excluded-places"></a>
<a id="4-former-line-parser-code-decision-points-record-for-the-port-nothing-edited"></a>
<a id="41-l2-selfbuildsrcl2srcp0parserlm2"></a>
<a id="42-l1-l1srcparserlm1-the-older-edition-of-the-same-code"></a>
<a id="43-c-generated-regenerated-from-l1-and-l2-so-not-edited"></a>
<a id="44-frontends-and-back-ends-that-read-trailers-consumers-of-the-p0-tree"></a>
<a id="45-parser-tests-of-the-author-testsparsercurrent"></a>
<a id="5-sources-lm2-lm1-lmx-with-return-in-trailer-position"></a>
<a id="51-totals"></a>
<a id="52-per-location"></a>
<a id="53-what-the-yes-rows-are"></a>
<a id="54-low-priority-end-and-----at-multi-level-dedents-stay-valid"></a>
<a id="6-lmx-devkernel-draft-fable-is-checking-it-nothing-edited"></a>
<a id="7-what-i-did-not-do"></a>
