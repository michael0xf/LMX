# H24: how the clean graph represents each written form, from the norms: повторная проверка после ремонта

Этот путь сохранён для рабочих ссылок. [Полный прежний документ](../../../old/redesign/haiku/parser-port/REPRESENTATION.md) находится в неизменяемом `old` вместе с первоначальными таблицами, командами и результатами. Его снимки графа и свидетельства исполнения относятся к прежней редакции. Ни один прежний PASS не означает приёмку kernel-3.

## Имена, адреса и вхождения

Имя конечного значения хранится в единой связи `address→name`. Ключ — адрес самого значения, а не адрес слота и не пара «владелец, индекс». Отдельных `slot_names`, `name_index` или таблиц нормализованных голов не требуется. Порядок одноимённых вхождений определяется storage и явным `(number)name`. Обычный L2 native работает с адресами, не выполняя поиск имён.

Действующая норма: [решения автора](../../astra/01-LMX-rules.ru.md). Текущее ядро: [kernel-3](../../../kernel-3/README.md). Статусы инструментов и свежие проверки: [восстановление служб](../../astra/TOOLS-RESTORATION.ru.md).

## Что проверить в новой линии

1. Проверить имя литерала и одиночного примитива непосредственно по адресу value.
2. Перенести потребителей slot-таблиц к адресу значения; номер вхождения оставить свойством обхода конкретного storage.
3. Не подменять написанную голову вычисляемого типа системными `e0`/`n0`; сохранить выражения и их лексическое окружение.

## Статус этого участка

| Проверка | Статус |
| --- | --- |
| Исторические исходники и отчёт | Сохранены в old без изменения |
| Активная копия исходников | Перенесена в новое дерево; механическая миграция не заменяет проверки поведения |
| Данный прежний набор как приёмка kernel-3 | PENDING_KERNEL3 |
| Исполнение данного прежнего набора после ремонта | NOT_RUN |

Новые результаты добавляются с точной командой, входными SHA-256 и разделением фаз. Для ограниченных уже выполненных проб используйте свежий отчёт службы, а не числа из архивной ведомости.

<!-- Старые якоря ведут к этой карте; подробности соответствующего раздела находятся в архивном документе. -->
<a id="h24-how-the-clean-graph-represents-each-written-form-from-the-norms"></a>
<a id="0-method-conventions-and-limits"></a>
<a id="1-base-rules-of-the-graph-norm"></a>
<a id="2-the-6-december-rule-applies-to-every-form-below"></a>
<a id="3-written-forms"></a>
<a id="31-a-frame-and-its-head"></a>
<a id="32-a-bounded-group-parentheses"></a>
<a id="33-an-anonymous-structure"></a>
<a id="34-a-segment"></a>
<a id="35-the-----boundary"></a>
<a id="36-atoms"></a>
<a id="37-a-declaration-as-a-record-or-a-tree"></a>
<a id="38-a-comment"></a>
<a id="39-a-mix-document-and-its-marks"></a>
<a id="310-square-forms"></a>
<a id="311-the-names-table"></a>
<a id="312-the-cast-form-design-addition"></a>
<a id="313-signatures--and---design-addition"></a>
<a id="314-expression-grouping-design-addition"></a>
<a id="4-where-designs-contradict-the-norm-or-the-6-december-rule"></a>
<a id="5-what-the-norm-is-silent-about-no-guess-made-here"></a>
<a id="6-what-was-not-read"></a>
<a id="7-notes-for-the-stage-2-design"></a>
<a id="8-sources-read-anchors"></a>
<a id="9-h24b-sections-read-now-the-norms-answers-and-the-authors-words-on-the-silent-points"></a>
<a id="91-what-was-read"></a>
<a id="92-norm-statements-that-answer-or-narrow-the-silent-points"></a>
<a id="93-the-authors-words-by-silent-point"></a>
<a id="94-points-answered-and-points-still-silent-norm-only-the-lead-decides"></a>
<a id="95-conflicts-inside-the-norm-and-the-authors-words-for-decision"></a>
<a id="96-the-leads-wordings-checked"></a>
