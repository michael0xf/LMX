# DOC-AFTER-REMOVAL-20261222

Sentences of the implementation documents and of the kernel-3 README that are no longer true after the removal (3afdd2331) and the cut (3d6429270), checked against the tree at b8592595e. No text is rewritten here. Author quotations are not on the list (none of the listed sentences is one).

How the list was made. Each document was searched for the named topics: P0 and the former parser (parser.lm2, fields.lm2, P0Body, parse_begin, reading in portions), the bootstrap, kernel-draft, mirrors, src/, file counts. Each candidate line was read in full and checked against the tree (existence, grep counts).

Found no sentence with these terms: parse_begin, parser.lm2, fields.lm2, P0Body, kernel-draft, mirror, lmx-dev/bootstrap (in the two documents), src/. Reading in portions is not named: the two English hits of portion are 'proportional' and 'proportionate'; the one Russian hit of частям is about parts of a program. The two documents hold no file counts (no 'N files' sentence); the counts are in the README, listed below.

Dated records not on the list: the README's 10 048 hits in commit ec98eadfb, the 181 sources of the WSL run it names, and the slice 06268bfb4 (kept in row 32, with the count now). Those are records of their commits.

## A. docs/spec/kernel-implementation.en.md

| line | the sentence, word for word | what is true now | where I saw it |
|---|---|---|---|
| 51 | P0 already carries all receiver forms; the backend resolves the canonical | P0 is no longer a parser: parser.lm2 and fields.lm2 are not in kernel-3/kernel. The Reader reads the source (kernel/reader.lm2); P0Document remains only as the name of the Reader's result record (kernel/layout.lm2:101). | docs/spec/kernel-implementation.en.md:51 |
| 137 | \| P0 parser \| Preserve groups, order, source positions, lexical links and atom spellings \| Input for the builder \| | No P0 parser component now. The Reader (kernel/reader.lm2) is the parser; its result goes to the Builder (kernel/builder.lm2; kernel/parser_service.lm2:103 calls Reader). | docs/spec/kernel-implementation.en.md:137 |
| 169 | The common P0 closing mechanism recognizes a blank physical line outside escaped content as a | There is no P0 closing mechanism. The blank line is one of the line kinds named in the Reader (kernel/reader.lm2:21); the line continues in the file. | docs/spec/kernel-implementation.en.md:169 |
| 356 | P0/translator/runtime acceptance of this revision remains **NOT_RUN**. | The P0 part of this status no longer applies (P0 is removed). The status of the rest (translator and runtime) was not verified here. | docs/spec/kernel-implementation.en.md:356 |
| 562 | After P0, common expression analysis determines grouping, priorities and value | No P0 step now. The step after the Reader is the Builder (kernel/builder.lm2). | docs/spec/kernel-implementation.en.md:562 |
| 1041 | once in demand order. P0 preserves the written receiver and does not execute it. | P0 no longer exists. Whether the Reader keeps the written receiver was not checked here. | docs/spec/kernel-implementation.en.md:1041 |
| 1317 | alone. Rebuild affected components and dependencies for code changes; broaden bootstrap/fixedpoint | The bootstrap is not in the tree (lmx-dev/bootstrap was removed by 3afdd2331). The full cycle with the fixed-point check runs on WSL Ubuntu (AGENTS.md, full self-builds). | docs/spec/kernel-implementation.en.md:1317 |
| 1319 | A clean traversal test starts a second traversal with no previous namespace tables or P0 tree, | There is no P0 tree in the kernel any more; the sentence names an object that is gone. | docs/spec/kernel-implementation.en.md:1319 |

## B. docs/spec/kernel-implementation.ru.md

| line | the sentence, word for word | what is true now | where I saw it |
|---|---|---|---|
| 51 | P0 уже несёт все формы ресиверов; | P0 больше не парсер: parser.lm2 и fields.lm2 отсутствуют в kernel-3/kernel. Источник читает Reader (kernel/reader.lm2); P0Document остаётся только именем записи результата Reader (kernel/layout.lm2:101). | docs/spec/kernel-implementation.ru.md:51 |
| 126 | \| Парсер P0 \| Сохранить группы, порядок, позиции в источнике, лексические связи и написание атомов \| Данные для построителя \| | Компонента «Парсер P0» нет. Парсер — Reader (kernel/reader.lm2); его результат идёт в Builder (kernel/builder.lm2). | docs/spec/kernel-implementation.ru.md:126 |
| 159 | Общий механизм закрытия P0 распознаёт пустую физическую строку вне экранированного содержимого как полное закрытие до | Механизма закрытия P0 нет. Пустая строка — один из видов строк, которые называет Reader (kernel/reader.lm2:21); строка продолжается в файле. | docs/spec/kernel-implementation.ru.md:159 |
| 342-343 | Production P0/транслятор/runtime для этой редакции остаются **NOT_RUN**. | Часть про P0 больше не относится (P0 удалён). Состояние остальных частей (транслятор, runtime) здесь не проверялось. | docs/spec/kernel-implementation.ru.md:342-343 |
| 538 | После P0 общий анализ выражений определяет группировку, приоритеты и зависимости | Шага P0 больше нет. Следующий шаг после Reader — Builder (kernel/builder.lm2). | docs/spec/kernel-implementation.ru.md:538 |
| 974 | P0 сохраняет ресивер и не исполняет его. | P0 больше не существует. Сохраняет ли Reader написанный ресивер, здесь не проверялось. | docs/spec/kernel-implementation.ru.md:974 |
| 1237 | расширяйте охват bootstrap/fixedpoint или регрессионных проверок, когда | Bootstrap нет в дереве (lmx-dev/bootstrap удалён коммитом 3afdd2331). Полный цикл с проверкой неподвижной точки идёт на WSL Ubuntu (AGENTS.md). | docs/spec/kernel-implementation.ru.md:1237 |
| 1239 | обход без прежних таблиц namespace и дерева P0 | Дерева P0 в ядре больше нет; в предложении назван несуществующий объект. | docs/spec/kernel-implementation.ru.md:1239 |

## C. lmx-dev/kernel-3/README.md

| line | the sentence, word for word | what is true now | where I saw it |
|---|---|---|---|
| 16 | reader уже вызывается из `operand.lm2`. | operand.lm2 не содержит вызова reader (поиск «reader» без учёта регистра пуст). | lmx-dev/kernel-3/README.md:16 |
| 21 | Старые P0/P3/P4, Binding, полное построение кадра, выбор case/dispatch и native lowering ещё нуждаются в согласованном подключении к новому графу. | P0 как парсер удалён (parser.lm2, fields.lm2 отсутствуют); P0Document — имя записи Reader (kernel/layout.lm2:101). Групп P3 и P4 в kernel/ нет. | lmx-dev/kernel-3/README.md:21 |
| 23 | Python-затравка ещё повторно использует активный кадр владельца; | Python-затравки в дереве нет: lmx-dev/bootstrap удалён коммитом 3afdd2331. | lmx-dev/kernel-3/README.md:23 |
| 32 | В срезе `06268bfb4` все 12 reference-файлов содержат 41 443 строки и побайтово совпадают с `old/kernel-2/tests`. | Это запись среза 06268bfb4: верна для него. Сейчас в kernel-3/tests 11 файлов *-reference.txt (extents, fold, forms, lexer, parser-set, parser-stream, reader-numbers, reader-own, static, typing, walk-own). | lmx-dev/kernel-3/README.md:32 |
| 34 | Отдельно ждут обновления вместе с кодом три набора, ожидающие отменённую нормализацию вычисляемого TYPE: | Набора три только в тексте. s3a-machine-reference.txt отсутствует, typing-reference.txt и static-reference.txt есть, но без строк с n0. | lmx-dev/kernel-3/README.md:34 |
| 38 | \| [`s3a-machine-reference.txt`](tests/s3a-machine-reference.txt) \| 12 \| [`s3a_machine.lm2`](tests/s3a_machine.lm2) \| | Ни эталона, ни потребителя (s3a_machine.lm2) в tests/ нет. | lmx-dev/kernel-3/README.md:38 |
| 39 | \| [`typing-reference.txt`](tests/typing-reference.txt) \| 11 \| [`typing.lm2`](tests/typing.lm2) \| | typing-reference.txt есть, строк с n0 — 0; typing.lm2 в tests/ нет. | lmx-dev/kernel-3/README.md:39 |
| 40 | \| [`static-reference.txt`](tests/static-reference.txt) \| 2 \| [`static.lm2`](tests/static.lm2) \| | static-reference.txt есть, строк с n0 — 0; static.lm2 в tests/ нет. | lmx-dev/kernel-3/README.md:40 |
| 42 | Итого 25 строк ожидают имена наподобие `[n0]int` и `@(n0)int`. | Сейчас строк с n0 в оставшихся эталонах нет (typing-reference.txt и static-reference.txt — по 0). | lmx-dev/kernel-3/README.md:42 |
| 42 | Потребители этой структуры, унаследованная печать в `tests/expression.lm2` и проверки должны быть согласованы до новой выдачи эталонов. | tests/expression.lm2 в дереве нет. | lmx-dev/kernel-3/README.md:42 |
| 44 | Положительные исходники старой формы встречаются и в Python-строках тестов `bootstrap/tests`; они требуют отдельного переноса. | bootstrap/tests нет: lmx-dev/bootstrap удалён коммитом 3afdd2331. | lmx-dev/kernel-3/README.md:44 |
| 44 | Строки внутреннего конструктора тестового графа в `parser_output.lm2` имеют собственные разделители; | tests/parser_output.lm2 в дереве нет. | lmx-dev/kernel-3/README.md:44 |
| 48 | Python bootstrap не объявляется полным kernel-3. | Python bootstrap в дереве нет (lmx-dev/bootstrap удалён); предложение описывает то, чего уже нет. | lmx-dev/kernel-3/README.md:48 |
| 50 | `bootstrap-check.json` задаёт каталог проверки; | bootstrap-check.json нет ни в kernel-3/tests, ни в lmx-dev/bootstrap. | lmx-dev/kernel-3/README.md:50 |
| 50 | `module-ledger.json` сохраняет происхождение унаследованных модулей и не является новым runtime-receipt. | module-ledger.json нет в kernel-3/tests. | lmx-dev/kernel-3/README.md:50 |

