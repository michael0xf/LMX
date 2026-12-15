# Построчная сверка 25 модулей черновика ядра (OPUS-PLAN-FIRST-G-20261206-H2), версия 2: повторная проверка после ремонта

Этот путь сохранён для рабочих ссылок. [Полный прежний документ](../../old/redesign/haiku/draft-25-modules-review-20261206.md) находится в неизменяемом `old` вместе с первоначальными таблицами, командами и результатами. Его снимки графа и свидетельства исполнения относятся к прежней редакции. Ни один прежний PASS не означает приёмку kernel-3.

## Новая приёмка восстановленной линии

Исторический результат относится только к записанным в нём исходникам и инструментам. У kernel-3 меняются физическое представление объявлений, операции, пути, типы и регистрация операторов. Прежние количества PASS не переносятся на новую линию; повторная приёмка должна иметь отдельные хеши, команды, ABI и фактический результат.

Действующая норма: [решения автора](../astra/01-LMX-rules.ru.md). Текущее ядро: [kernel-3](../../kernel-3/README.md). Статусы инструментов и свежие проверки: [восстановление служб](../astra/TOOLS-RESTORATION.ru.md).

## Что проверить в новой линии

1. Проверить адресные инварианты: единую таблицу имён, стабильность адреса value, отсутствие тени slot→name и сохранение parent при copy/import.
2. Проверить плотность групп, вычисляемые дескрипторы кадра, true-only отметки модификаторов и явную установку точек входа на endturn.
3. Выполнить реальные native-пробы после поддержанного static/translate и сравнить результат с заново проверенным ожиданием.

## Статус этого участка

| Проверка | Статус |
| --- | --- |
| Исторические исходники и отчёт | Сохранены в old без изменения |
| Активная копия исходников | Перенесена в новое дерево; механическая миграция не заменяет проверки поведения |
| Данный прежний набор как приёмка kernel-3 | PENDING_KERNEL3 |
| Исполнение данного прежнего набора после ремонта | NOT_RUN |

Новые результаты добавляются с точной командой, входными SHA-256 и разделением фаз. Для ограниченных уже выполненных проб используйте свежий отчёт службы, а не числа из архивной ведомости.

<!-- Старые якоря ведут к этой карте; подробности соответствующего раздела находятся в архивном документе. -->
<a id="построчная-сверка-25-модулей-черновика-ядра-opus-plan-first-g-20261206-h2-версия-2"></a>
<a id="что-изменилось-относительно-версии-1"></a>
<a id="правила-на-которые-даны-ссылки"></a>
<a id="метод"></a>
<a id="пределы"></a>
<a id="пересмотр-04"></a>
<a id="3-x1--группы-нарушающие-правило-02-названы-по-данным-которые-они-хранят"></a>
<a id="4-x2--вложенные-помощники-правило-03"></a>
<a id="5-г-1--построчная-сверка-с-прежними-файлами"></a>
<a id="51-сводка-по-модулям"></a>
<a id="52-таблицы-субагентов"></a>
<a id="521-a1--post-threadmail"></a>
<a id="a1-former-lmxpostlm2-against-kernel-draft-postlm2-and-threadmaillm2"></a>
<a id="inputs"></a>
<a id="table-1-former-lmxpostlm2-items"></a>
<a id="table-2-header-declarations-used-by-the-former-file-seedbasesrcl2srclmxposthlm1-and-layoutlm2"></a>
<a id="table-3-threadmaillm2-items-and-their-former-counterparts-lmxthreadlm2-outside-the-assigned-file"></a>
<a id="table-4-new-items-in-postlm2-with-no-former-counterpart-in-lmxpostlm2"></a>
<a id="behaviour-differences-postlm2"></a>
<a id="behaviour-differences-threadmaillm2"></a>
<a id="verdicts"></a>
<a id="five-most-important-differences"></a>
<a id="522-a2--collection-executionroots"></a>
<a id="a2-former-lmxgclm2-and-lmxgcgraphlm2-against-kernel-draft-collectionlm2-and-executionrootslm2"></a>
<a id="inputs-1"></a>
<a id="module-1-lmxgclm2-to-collectionlm2"></a>
<a id="module-2-lmxgcgraphlm2-to-collectionlm2-and-executionrootslm2"></a>
<a id="new-items-with-no-former-counterpart-in-these-two-files"></a>
<a id="searched-not-found-in-the-new-draft"></a>
<a id="behaviour-differences-module-1-lmxgclm2-to-collectionlm2"></a>
<a id="behaviour-differences-module-2-lmxgcgraphlm2-to-collectionlm2-and-executionrootslm2"></a>
<a id="missing-parts-module-2-no-home-in-the-new-draft"></a>
<a id="verdicts-1"></a>
<a id="points-the-lead-should-decide"></a>
<a id="523-a3--reparent"></a>
<a id="a3-reparent-former-lmxreparentlm2-against-kernel-draft-reparentlm2"></a>
<a id="header"></a>
<a id="table-reparent"></a>
<a id="behaviour-differences-reparent"></a>
<a id="verdict-per-module"></a>
<a id="new-items-without-a-former-counterpart"></a>
<a id="reparent-related-items-the-porting-map-gives-to-retention-or-graphtransfer"></a>
<a id="notes"></a>
<a id="524-a4--graphtransfer-retention"></a>
<a id="a4-former-graph-copy-and-reparent-retention-items-against-graphtransfer-and-retention"></a>
<a id="inputs-2"></a>
<a id="method-and-scope"></a>
<a id="table-1-graphtransfer-gt"></a>
<a id="table-2-retention-rt"></a>
<a id="behaviour-differences"></a>
<a id="graphtransfer-gt"></a>
<a id="retention-rt"></a>
<a id="verdicts-2"></a>
<a id="counts"></a>
<a id="table-3-last-former-items-not-carried-by-graphtransfer-or-retention-with-the-reason"></a>
<a id="525-a5--executor-executormail"></a>
<a id="a5-former-lmxrootlm2-against-executorlm2-and-executormaillm2"></a>
<a id="inputs-3"></a>
<a id="table-1-executorlm2-former-items-whose-home-is-executor"></a>
<a id="table-2-executormaillm2-former-items-whose-home-is-executormail"></a>
<a id="table-3-former-items-with-no-home-in-executor-or-executormail-or-moved-elsewhere"></a>
<a id="new-items-without-a-former-counterpart-added"></a>
<a id="behaviour-differences-executorlm2"></a>
<a id="behaviour-differences-executormaillm2"></a>
<a id="field-map-former-lmxroot-fields-to-executorfields-ex70-82"></a>
<a id="verdict-per-module-1"></a>
<a id="526-a6--service-manager-orphan"></a>
<a id="a6-former-service-manager-and-orphan-modules-against-the-kernel-draft-modules"></a>
<a id="inputs-4"></a>
<a id="module-1-service"></a>
<a id="service-behaviour-differences"></a>
<a id="service-verdict"></a>
<a id="module-2-manager"></a>
<a id="manager-behaviour-differences"></a>
<a id="manager-verdict"></a>
<a id="module-3-orphan"></a>
<a id="orphan-behaviour-differences"></a>
<a id="orphan-verdict"></a>
<a id="points-for-the-lead"></a>
<a id="527-a7--ownership-child-checkpoint"></a>
<a id="a7-former-arena-ownership-and-checkpoint-parts-and-former-child-vs-kernel-draft-ownership-child-checkpoint"></a>
<a id="0-header"></a>
<a id="1-summary-counts"></a>
<a id="2-table-ownership"></a>
<a id="3-table-checkpoint"></a>
<a id="4-table-child-former-lmxchildlm2"></a>
<a id="5-table-arena-items-not-compared-arena-module-collection-implements"></a>
<a id="6-behaviour-differences"></a>
<a id="61-ownership-former-arena-vs-ownershiplm2"></a>
<a id="62-checkpoint-former-arena-vs-checkpointlm2"></a>
<a id="63-child-former-lmxchildlm2-vs-childlm2"></a>
<a id="7-verdicts"></a>
<a id="8-arena-items-the-porting-map-gives-to-ownership-or-checkpoint-that-are-not-in-those-new-modules"></a>
<a id="528-a8--managerrunning-runninglane-runningwork-schedule-turn"></a>
<a id="a8-former-running-manager-running-lane-schedule-and-turn-against-the-kernel-draft-modules"></a>
<a id="inputs-5"></a>
<a id="module-1-managerrunning-former-m"></a>
<a id="module-2-runninglane-former-l"></a>
<a id="module-3-schedule-former-s"></a>
<a id="module-4-turn-former-t"></a>
<a id="verdict-summary"></a>
<a id="five-most-important-differences-1"></a>
<a id="529-a9--threadtls-threadmail-локальная-часть"></a>
<a id="a9-selfbuildsrcl2srclmxthreadlm2-against-threadtls-and-threadmail"></a>
<a id="inputs-6"></a>
<a id="table-1-threadtlslm2"></a>
<a id="table-2-threadmaillm2-items-from-lmxthreadlm2-only"></a>
<a id="behaviour-differences-threadtlslm2"></a>
<a id="behaviour-differences-threadmaillm2-thread-local-part"></a>
<a id="verdict-per-module-2"></a>
<a id="section-lmxthreadlm2-items-not-carried-by-threadtls-or-threadmail"></a>
<a id="points-for-the-lead-outside-this-module-pair-found-while-comparing"></a>
<a id="5210-a10--settle-processdeadline-clock-с-платформой"></a>
<a id="a10-settle-process-deadline-clock-former-vs-kernel-draft"></a>
<a id="inputs-7"></a>
<a id="module-1-settle"></a>
<a id="behaviour-differences-settle"></a>
<a id="verdict-settle"></a>
<a id="module-2-process-deadline"></a>
<a id="native-items-from-lmxplatformlm2-clock-read-and-deadline"></a>
<a id="behaviour-differences-process-deadline"></a>
<a id="verdict-process-deadline"></a>
<a id="module-3-clock"></a>
<a id="behaviour-differences-clock"></a>
<a id="verdict-clock"></a>
<a id="proposed-ledger-rows"></a>
<a id="verdicts-summary"></a>
<a id="5211-a11--deliver-прежний-донор"></a>
<a id="a11---the-deliver-gap-former-source-new-homes-proposed-ledger-row"></a>
<a id="former-source-evidence"></a>
<a id="former-items-and-new-homes"></a>
<a id="behaviour-differences-1"></a>
<a id="verdict"></a>
<a id="proposed-ledger-rows-1"></a>
<a id="53-предложения-строк-реестра-module-ledgerjson-не-записаны"></a>
<a id="54-вопрос-опуса-по-f1-делал-ли-прежний-lmxreparent-то-же-самое-копия-затем-присоединение"></a>
<a id="6-итоги-по-пунктам-версии-2"></a>
