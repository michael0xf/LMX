# Operator sites: by-hand recount for seven operators (H15b): повторная проверка после ремонта

Этот путь сохранён для рабочих ссылок. [Полный прежний документ](../../../old/redesign/haiku/operators-inventory/SITES.md) находится в неизменяемом `old` вместе с первоначальными таблицами, командами и результатами. Его снимки графа и свидетельства исполнения относятся к прежней редакции. Ни один прежний PASS не означает приёмку kernel-3.

## Операторы и регистрация

Пользовательская операция регистрируется в `sys.operators` записью `operation` и `template`. Два поля шаблона `left` и `right` задают 0/1, 1/0 или 1/1. Унарное употребление примыкает с указанной стороны, двустороннее отделяется пробелами. Автоматические аргументы типа и `depth` не считаются сторонами. Основная реализация метода используется и при обычном вызове; отдельная операторная обёртка нужна только для дополнительного поведения.

Действующая норма: [решения автора](../../astra/01-LMX-rules.ru.md). Текущее ядро: [kernel-3](../../../kernel-3/README.md). Статусы инструментов и свежие проверки: [восстановление служб](../../astra/TOOLS-RESTORATION.ru.md).

## Что проверить в новой линии

1. Заменить поиск `operatorPriority`, фиксированных имён `T`/`left`/`right` в DATA на чтение явно выбранной регистрации.
2. Проверить регистрацию каждой публичной операции, две унарные формы и двустороннюю, число занятых сторон и примыкание.
3. Выделить операции, которые действительно преобразуют аргументы, обходят массив или передают место записи; сохранить только необходимые адаптеры.

## Статус этого участка

| Проверка | Статус |
| --- | --- |
| Исторические исходники и отчёт | Сохранены в old без изменения |
| Активная копия исходников | Перенесена в новое дерево; механическая миграция не заменяет проверки поведения |
| Данный прежний набор как приёмка kernel-3 | PENDING_KERNEL3 |
| Исполнение данного прежнего набора после ремонта | NOT_RUN |

Новые результаты добавляются с точной командой, входными SHA-256 и разделением фаз. Для ограниченных уже выполненных проб используйте свежий отчёт службы, а не числа из архивной ведомости.

<!-- Старые якоря ведут к этой карте; подробности соответствующего раздела находятся в архивном документе. -->
<a id="operator-sites-by-hand-recount-for-seven-operators-h15b"></a>
<a id="closing-opus-8-dec"></a>
<a id="decisions-of-the-lead-applied"></a>
<a id="candidate-implementing-methods-to-be-confirmed-by-the-lead"></a>
<a id="summary"></a>
<a id="length-lengths-the-header-or-array-length"></a>
<a id="parent-parents-the-parent-of-a-record"></a>
<a id="capacity-syscapacitys-the-capacity-of-a-dynamic-array"></a>
<a id="reserve-sysreserves-n-capacity-made-ready-for-n-items"></a>
<a id="resize-sysresizes-n-the-length-changed-to-n-with-storage"></a>
<a id="indexof-sysindexofs-item-the-position-of-an-item"></a>
<a id="changeparent-syschangeparentchild-parent-a-parent-write-with-a-membership-move"></a>
<a id="partial-one-half-of-a-re-parenting-outside-the-code-that-creates-the-item"></a>
<a id="creation-one-half-inside-the-code-that-creates-the-item-not-partial-not-by-hand"></a>
