# Nesting recount (H18) on the catalogue after the H19 fix: повторная проверка после ремонта

Этот путь сохранён для рабочих ссылок. [Полный прежний документ](../../../old/redesign/haiku/nesting/REPORT.md) находится в неизменяемом `old` вместе с первоначальными таблицами, командами и результатами. Его снимки графа и свидетельства исполнения относятся к прежней редакции. Ни один прежний PASS не означает приёмку kernel-3.

## Службы, источники и проверки

Штатный `tools/lmx_dev/entry.py serve` использует транспорт MCP stdio на стандартной библиотеке Python. Каталог правил читает текущие docs, JS frontend проверяет синтаксис, отдельная Python-затравка выполняет ограниченный static/translate. Выбранное дерево по умолчанию — `lmx-dev/kernel-3`; вторичное `kernel-draft` задаётся явно.

Действующая норма: [решения автора](../../astra/01-LMX-rules.ru.md). Текущее ядро: [kernel-3](../../../kernel-3/README.md). Статусы инструментов и свежие проверки: [восстановление служб](../../astra/TOOLS-RESTORATION.ru.md).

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
<a id="nesting-recount-h18-on-the-catalogue-after-the-h19-fix"></a>
<a id="the-catalogue-checks"></a>
<a id="the-rule-applied"></a>
<a id="numbers"></a>
<a id="notes"></a>
<a id="the-tables"></a>
<a id="counts-by-status-group-names"></a>
<a id="candidates-one-calling-sibling-group-nest-under-it"></a>
<a id="module-level-groups-no-parent-the-sibling-is-another-module-decision-for-the-lead"></a>
<a id="stay-two-or-more-sibling-callers-calls-from-the-parent-level-or-a-formed-method-below"></a>
<a id="called-from-nowhere-no-external-transition-not-nested-by-the-rule"></a>
