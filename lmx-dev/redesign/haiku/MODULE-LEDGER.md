# Реестр модулей старого ядра для переписывания (задача C): повторная проверка после ремонта

Этот путь сохранён для рабочих ссылок. [Полный прежний документ](../../old/redesign/haiku/MODULE-LEDGER.md) находится в неизменяемом `old` вместе с первоначальными таблицами, командами и результатами. Его снимки графа и свидетельства исполнения относятся к прежней редакции. Ни один прежний PASS не означает приёмку kernel-3.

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
<a id="реестр-модулей-старого-ядра-для-переписывания-задача-c"></a>
<a id="таблица"></a>
<a id="итог-по-группам"></a>
<a id="раздел-2-плана-этапа-0-механизмы-модулей"></a>
<a id="итог"></a>
<a id="сводка-по-модулям"></a>
<a id="модули-вне-замороженного-этапа-20"></a>
<a id="расхождения-и-исправления"></a>
<a id="суждения-исполнителей-которые-надо-проверить"></a>
<a id="модули"></a>
<a id="srcl2srcconvertlm2"></a>
<a id="srcl2srcconvertimpllm2"></a>
<a id="srcl2srcl1backendemitlm2"></a>
<a id="srcl2srcl1backendplatformposixlm2"></a>
<a id="srcl2srcl1backendplatformwinlm2"></a>
<a id="srcl2srcl1backendstatehelperslm2"></a>
<a id="srcl2srcl1backendtextlm2"></a>
<a id="srcl2srcl2consumeruseslm2"></a>
<a id="srcl2srcl2copyuseslm2"></a>
<a id="srcl2srcl2driverlm2"></a>
<a id="srcl2srcl2frontendalloclm2"></a>
<a id="srcl2srcl2frontendcontextlm2"></a>
<a id="srcl2srcl2frontendcoordslm2"></a>
<a id="srcl2srcl2frontendcorelm2"></a>
<a id="srcl2srcl2frontendemitlm2"></a>
<a id="srcl2srcl2frontendgraphlm2"></a>
<a id="srcl2srcl2frontendhelperslm2"></a>
<a id="srcl2srcl2frontendinternlm2"></a>
<a id="srcl2srcl2frontendlowerlm2"></a>
<a id="srcl2srcl2frontendresolvelm2"></a>
<a id="srcl2srcl2frontendtypeslm2"></a>
<a id="srcl2srcl2frontenduseplanlm2"></a>
<a id="srcl2srcl2frontendvalueslm2"></a>
<a id="srcl2srcl2frontendviewslm2"></a>
<a id="srcl2srcl2graphbuildlm2"></a>
<a id="srcl2srcl2graphemitlm2"></a>
<a id="srcl2srcl2graphretypelm2"></a>
<a id="srcl2srcl2graphtoollm2"></a>
<a id="srcl2srcl2libclm2"></a>
<a id="srcl2srcl2machinetypeslm2"></a>
<a id="srcl2srcl2receivingsourcelm2"></a>
<a id="srcl2srclmxarenalm2"></a>
<a id="srcl2srclmxarenablockslm2"></a>
<a id="srcl2srclmxarenarefslm2"></a>
<a id="srcl2srclmxarrayownedlm2"></a>
<a id="srcl2srclmxarrayrefownedlm2"></a>
<a id="srcl2srclmxcalllm2"></a>
<a id="srcl2srclmxcharslm2"></a>
<a id="srcl2srclmxcharsownedlm2"></a>
<a id="srcl2srclmxcheckslm2"></a>
<a id="srcl2srclmxchildlm2"></a>
<a id="srcl2srclmxclocklm2"></a>
<a id="srcl2srclmxgclm2"></a>
<a id="srcl2srclmxgcgraphlm2"></a>
<a id="srcl2srclmxgraphlm2"></a>
<a id="srcl2srclmxgraphcopyownedlm2"></a>
<a id="srcl2srclmxgraphrunlm2"></a>
<a id="srcl2srclmxidslm2"></a>
<a id="srcl2srclmximplementslm2"></a>
<a id="srcl2srclmxlanguagewordslm2"></a>
<a id="srcl2srclmxlistownedlm2"></a>
<a id="srcl2srclmxmanagerlm2"></a>
<a id="srcl2srclmxmanagerrunninglm2"></a>
<a id="srcl2srclmxmanagerrunninglanelm2"></a>
<a id="srcl2srclmxmergeownedlm2"></a>
<a id="srcl2srclmxorphanlm2"></a>
<a id="srcl2srclmxplatformlm2"></a>
<a id="srcl2srclmxpoollm2"></a>
<a id="srcl2srclmxpostlm2"></a>
<a id="srcl2srclmxprocessdeadlinelm2"></a>
<a id="srcl2srclmxrangelm2"></a>
<a id="srcl2srclmxreparentlm2"></a>
<a id="srcl2srclmxrootlm2"></a>
<a id="srcl2srclmxschedulelm2"></a>
<a id="srcl2srclmxscratchlm2"></a>
<a id="srcl2srclmxservicelm2"></a>
<a id="srcl2srclmxsettlelm2"></a>
<a id="srcl2srclmxsourcenameslm2"></a>
<a id="srcl2srclmxthreadlm2"></a>
<a id="srcl2srclmxturnlm2"></a>
<a id="srcl2srclmxtypeslm2"></a>
<a id="srcl2srclmxvalueownedlm2"></a>
<a id="srcl2srclmxwalkvalueslm2"></a>
<a id="srcl2srcp0ownlm2"></a>
<a id="srcl2srcp0parserlm2"></a>
<a id="srcl2srcp0scanlm2"></a>
<a id="srcl2srcp0textlm2"></a>
<a id="srcl2srcprimitivelm2"></a>
<a id="toolsbuildlm2"></a>
<a id="toolsdocsbodylm2"></a>
<a id="toolsdocschecklm2"></a>
<a id="toolsdocscheckeollm2"></a>
<a id="toolsdocscheckfenceslm2"></a>
<a id="toolsdocscheckgrammarlm2"></a>
<a id="toolsdocschecklinkslm2"></a>
<a id="toolsdocscheckopeninglm2"></a>
<a id="toolsdocscheckparserlm2"></a>
<a id="toolsdocscontrollm2"></a>
<a id="toolsdocsequallm2"></a>
<a id="toolsdocsgrammarlm2"></a>
<a id="toolsdocsinventorylm2"></a>
<a id="toolsdocsjsonlm2"></a>
<a id="toolsdocsmatcherlm2"></a>
<a id="toolsdocspairslm2"></a>
<a id="toolsdocsrenderlm2"></a>
<a id="toolsdocssemanticslm2"></a>
<a id="toolsdocstextlm2"></a>
<a id="toolsdocsunicodelm2"></a>
<a id="toolsgraphtranslm2"></a>
<a id="toolsl2translm2"></a>
<a id="toolslmxchildlm2"></a>
<a id="toolslmxtoollm2"></a>
<a id="toolslmxtoolmethodslm2"></a>
<a id="toolsmigratelm2"></a>
<a id="toolsosfileopenlm2"></a>
<a id="toolsosfilesystemlm2"></a>
<a id="toolsosnativepathlm2"></a>
<a id="toolsospathslm2"></a>
<a id="toolsoswindowspathslm2"></a>
<a id="toolsreplaylm2"></a>
<a id="toolssha256lm2"></a>
<a id="toolssuitelm2"></a>
<a id="toolstextlm2"></a>
<a id="toolsunicodelowerlm2"></a>
<a id="toolswinargslm2"></a>
