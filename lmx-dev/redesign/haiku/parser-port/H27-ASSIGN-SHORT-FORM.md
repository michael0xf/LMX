# H27: cases that depend on the old `:=` short form (applied): повторная проверка после ремонта

Этот путь сохранён для рабочих ссылок. [Полный прежний документ](../../../old/redesign/haiku/parser-port/H27-ASSIGN-SHORT-FORM.md) находится в неизменяемом `old` вместе с первоначальными таблицами, командами и результатами. Его снимки графа и свидетельства исполнения относятся к прежней редакции. Ни один прежний PASS не означает приёмку kernel-3.

## Разбор и граф операций

Текущий frontend сохраняет поток как storage LMX. Унарная и двусторонняя операции имеют собственные структуры. Весь путь — одна структура с головой `\`; готовые шаги содержат указатели, вычисляемые шаги возвращают указатели. Одиночное `a :int 5` хранится непосредственно в родителе, группа `int: a := 1, b := 2` сохраняется как плотный массив. Пустая физическая строка по-прежнему завершает блок; исторические тесты отступов сохраняют смысл только после проверки исходника.

Действующая норма: [решения автора](../../astra/01-LMX-rules.ru.md). Текущее ядро: [kernel-3](../../../kernel-3/README.md). Статусы инструментов и свежие проверки: [восстановление служб](../../astra/TOOLS-RESTORATION.ru.md).

## Что проверить в новой линии

1. Проверить пробелы у бинарных и примыкание у унарных операторов, адрес `@`, разыменование `@` после операнда и начальный лексический `\`.
2. Пересоздать ожидаемые деревья из новой нормы: старые Frame/Head/Body-снимки не принимаются как oracle kernel-3.
3. Проверить точное написание `(expr)name`, вычисляемого TYPE, `.(depth)op`, квадратного вызова и срезов без теневого текстового индекса.

## Статус этого участка

| Проверка | Статус |
| --- | --- |
| Исторические исходники и отчёт | Сохранены в old без изменения |
| Активная копия исходников | Перенесена в новое дерево; механическая миграция не заменяет проверки поведения |
| Данный прежний набор как приёмка kernel-3 | PENDING_KERNEL3 |
| Исполнение данного прежнего набора после ремонта | NOT_RUN |

Новые результаты добавляются с точной командой, входными SHA-256 и разделением фаз. Для ограниченных уже выполненных проб используйте свежий отчёт службы, а не числа из архивной ведомости.

<!-- Старые якоря ведут к этой карте; подробности соответствующего раздела находятся в архивном документе. -->
<a id="h27-cases-that-depend-on-the-old--short-form-applied"></a>
<a id="1-the-old-and-the-new-rule"></a>
<a id="2-counts"></a>
<a id="3-old-p0-second-check-known-divergence"></a>
<a id="4-recorded-cases-13"></a>
<a id="41-currentassignkeptframegluedlmx-ab"></a>
<a id="42-currentassignkeptframespacedlmx-a--b"></a>
<a id="43-currentassignkeptincalllmx-fx--y"></a>
<a id="44-currentassignkeptingrouplmx-a--b"></a>
<a id="45-currentassignkeptinindexlmx-xa--b"></a>
<a id="46-currentassignkeptindexgroupassignlmx-xa--b-c"></a>
<a id="47-currentassignkeptnovaluelmx-a-"></a>
<a id="48-currentassignkepttwonameslmx-a-b--c"></a>
<a id="49-currentprefixtypeandindexroleslmx-line-5-t5--value"></a>
<a id="410-currentt237a03flagsassignlmx-x--5"></a>
<a id="411-currentdoublecolonassignkeptlmx-name--a-then-a--5"></a>
<a id="412-currentblank01factorylmx-lines-9-and-12-nodepayload--10"></a>
<a id="413-importedrevision2026-12-01src02-lingvamyxatestsl1exprstrfencelmx-refused-at-915"></a>
<a id="5-files-with-a-7-december-log-and-no-record-28"></a>
<a id="6-files-with-neither-a-record-nor-a-log-25"></a>
<a id="7-unchanged-cases-10"></a>
<a id="8-questions-and-the-leads-answers-7-december"></a>
<a id="9-not-done"></a>
<a id="10-applied-state-7-december"></a>
