# DOC-AFTER-REMOVAL-20261222

Sentences of the implementation documents and of the kernel-3 README that are no longer true after the removal (3afdd2331) and the cut (3d6429270), checked against the tree at b8592595e. No text is rewritten here. Author quotations are not on the list (none of the listed sentences is one).

How the list was made. Each document was searched for the named topics: P0 and the former parser (parser.lm2, fields.lm2, P0Body, parse_begin, reading in portions), the bootstrap, kernel-draft, mirrors, src/, file counts. Each candidate line was read in full and checked against the tree (existence, grep counts).

Found no sentence with these terms: parse_begin, parser.lm2, fields.lm2, P0Body, kernel-draft, mirror, lmx-dev/bootstrap (in the two documents), src/. Reading in portions is not named: the two English hits of portion are 'proportional' and 'proportionate'; the one Russian hit of частям is about parts of a program. The two documents hold no file counts (no 'N files' sentence); the counts are in the README, listed below.

Dated records not on the list: the README's 10 048 hits in commit ec98eadfb, the 181 sources of the WSL run it names, and the slice 06268bfb4 (kept in row 32, with the count now). Those are records of their commits.

Ruling of the lead: «P0» stays in both documents (the grammar uses it for the parsing rules; it names a stage, not the removed file). The P0 rows are withdrawn. Only rows 1317 (en) and 1237 (ru) change.

## A. docs/spec/kernel-implementation.en.md

|---|---|---|---|
| 1317 | alone. Rebuild affected components and dependencies for code changes; broaden bootstrap/fixedpoint | The bootstrap is not in the tree (lmx-dev/bootstrap was removed by 3afdd2331). The full cycle with the fixed-point check runs on WSL Ubuntu (AGENTS.md, full self-builds). Wording proposed by the lead: «broaden the check of the generations». | docs/spec/kernel-implementation.en.md:1317 |

## B. docs/spec/kernel-implementation.ru.md

|---|---|---|---|
| 1237 | расширяйте охват bootstrap/fixedpoint или регрессионных проверок, когда | Bootstrap нет в дереве (lmx-dev/bootstrap удалён коммитом 3afdd2331). Формулировка, предложенная руководителем: «расширяйте охват проверки поколений». Полный цикл с проверкой неподвижной точки идёт на WSL Ubuntu (AGENTS.md). | docs/spec/kernel-implementation.ru.md:1237 |

## C. lmx-dev/kernel-3/README.md
The README is written anew (dev/k3-work/haiku/kernel-3/README.md); the rows below describe the old text. Row 50 is corrected in place: the two JSON files are at lmx-dev/kernel-3/ itself, not in tests/.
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
| 50 | `bootstrap-check.json` задаёт каталог проверки; | bootstrap-check.json лежит в lmx-dev/kernel-3/ (корень); в tests/ его нет; читателей по имени нет (UNREAD-20261222.md). | lmx-dev/kernel-3/README.md:50 |
| 50 | `module-ledger.json` сохраняет происхождение унаследованных модулей и не является новым runtime-receipt. | module-ledger.json лежит в lmx-dev/kernel-3/ (корень); читателей по имени нет (UNREAD-20261222.md). | lmx-dev/kernel-3/README.md:50 |

