# Проверка переименования плана `next_core_tasks_v3.md` → `work_plan.md` (задача D)

Запрос: FABLE-HAIKU-REDESIGN-20261206-01, задача D (только чтение, ничего не исправлено). Исполнитель: Haiku.

**Состояние.** Проверено на коммите `4d7f5c521` (полный хэш 4d7f5c5216b30d832a26efafee90ecfd9945799e), это HEAD `main` в начале и в конце проверки. Все файлы читались через `git show`, `git grep` и `git ls-tree` по этому коммиту; рабочая копия не использовалась. В ходе работы `main` двигался: `f81d3d408` (исходная точка) → `89a07decf` → `4d7f5c521` (коммиты `[fable]`); первый прогон дал 590 ссылок в D1, второй 591 — разница от коммита `89a07decf`. В отчёт попадает последний прогон. Этот файл добавляется отдельным коммитом и в проверку не входит.

## D1. Ссылки `work_plan.md#якорь` в отслеживаемых `.md` и `READ.ME`

- Отслеживаемых `.md` и `READ.ME`: 3097. Файлов со ссылками с якорем на план: 184.
- Проверено вхождений `work_plan.md#…`: **591** (527 в синтаксисе ссылки `](…)`, 64 в обычном тексте). Якорь проверяется по `<a id="…">` в `work_plan.md` на HEAD (111 якорей в файле).
- Не разрешаются как написано: **1** из 591.
- Прежние якоря старого плана (`a60019a56`): 95 шт. Отсутствуют в `work_plan.md`: 0.

| файл | строка | якорь (как написано) | вид | замечание |
| --- | ---: | --- | --- | --- |
| `steps/handoff/docs-pass-agent-reports-20261111.md` | 301 | `m6/#m7/#m11` | text | три якоря через «/#»; каждый существует: m6, m7, m11 |

## D2. Оставшиеся упоминания `next_core_tasks_v3.md` (точное имя, по HEAD)

Всего: **116 файлов**, **476 строк**, **492 вхождений**. «Строка» — строка, содержащая имя; «вхождение» — каждое появление имени в строке. Группы — по расширению и месту; «журнал» — `LMX_blog/2026-12-06-kernel-redesign.md`.

| группа | файлов | строк | вхождений |
| --- | ---: | ---: | ---: |
| author verbatim words («…» in .md / READ.ME) | 4 | 7 | 7 |
| work_plan.md and the journal entry of 6 Dec (not inside «…») | 1 | 1 | 1 |
| my inventory files (lmx-dev/redesign/haiku) | 3 | 36 | 45 |
| LMX sources and fixtures (.lm1 .lm2 .lm3 .lmx) | 45 | 48 | 48 |
| scripts (.py .ps1 .sh) | 18 | 44 | 47 |
| data records (.json .tsv) | 7 | 301 | 303 |
| pins and lists (.list .txt) | 38 | 39 | 41 |
| fits no group | 0 | 0 | 0 |
| **итого** | **116** | **476** | **492** |

Состав мелких групп:

- **author verbatim words («…» in .md / READ.ME):**
  - `LMX_blog/q/coder-self-answers-20261204.md:4` — next_core_tasks_v3.md до самого конца (настрой себе цель если есть такая опция). Не останавливайся и не жди моих решений,
  - `from_coder.md:220` — Поручение автора (4 декабря, около 14:12 SP, сеанс coder, дословно): «продолжай по плану next_core_tasks_v3.md до самого конца (настрой себе цель если
  - `steps/current.md:4146` — «изучи план работ C:\Nyasha_Planet\LMX\next_core_tasks_v3.md  и попроуй продолжить выполнение этого плана».
  - `steps/current.md:4694` — закоммить, пушни, и делай по плану next_core_tasks_v3.md до конца. Вопросов мне пока не задавай, то есть можешь
  - `steps/current.md:5105` — **Поручение.** «теперь совсем мало осталось предложений по докам и доплнению плана next_core_tasks_v3.md, изучи и
  - `steps/current.md:5131` — stop, continue next_core_tasks_v3.md», «never wait for codex review». Opus — единственный writer/build/docs и владелец
  - `work_plan.md:21` — старого, замени все упоминания next_core_tasks_v3.md на work_plan.md. Код должен писаться с нуля, единообразно
- **work_plan.md and the journal entry of 6 Dec (not inside «…»):**
  - `LMX_blog/2026-12-06-kernel-redesign.md:14` — > напиши пожалуйста проект глобального редизайна desing\redesign.md -- надо будет _с нуля_ начать ядро, в новой рабочей директории lmx-dev и новой дир
- **my inventory files (lmx-dev/redesign/haiku):**
  - `lmx-dev/redesign/haiku/MODULE-LEDGER.md:145` — \| `migrate.lm2` \| tools \| 452 \| 6 \| 1 \| Plan M7 (next_core_tasks_v3.md#m7), steps 1 and 3 -- a program part: methods only (the program includes \| — \| 
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:1` — # Инвентаризация переименования `next_core_tasks_v3.md` (задача B)
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:7` — **Совпадение с заданием.** Файлов с именем `next_core_tasks_v3.md`: **405**; строк: **1460**; вхождений: 1536. Ссылок с якорем `next_core_tasks_v3.md#
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:11` — **Чего не нашлось.** Ни одного URL (`http`/`https`) с этим именем во всех отслеживаемых файлах: `git grep` по a60019a56 даёт 0 строк. Ни одного более 
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:15` — 1. **Блокирует работу MCP.** `tools/lmx_dev/catalogue.json:35` (ключ `documents`) и девять правил с `source` вида `next_core_tasks_v3.md#…` (строки 98
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:29` — \| `LMX_blog/q/coder-self-answers-20261204.md` \| 4 \| 3 \| да \| продолжай по плану ⏎ next_core_tasks_v3.md до самого конца (настрой себе цель если есть т
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:30` — \| `from_coder.md` \| 220 \| 220 \| да \| продолжай по плану next_core_tasks_v3.md до самого конца (настрой себе цель если есть такая опция). Не останавлив
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:31` — \| `steps/current.md` \| 4138 \| 4138 \| да \| изучи план работ C:\Nyasha_Planet\LMX\next_core_tasks_v3.md  и попроуй продолжить выполнение этого плана \|
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:32` — \| `steps/current.md` \| 4686 \| 4685 \| да \| после того как закончишь -- ⏎ закоммить, пушни, и делай по плану next_core_tasks_v3.md до конца. Вопросов мн
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:33` — \| `steps/current.md` \| 5097 \| 5097 \| нет \| теперь совсем мало осталось предложений по докам и доплнению плана next_core_tasks_v3.md, изучи и ⏎ напиши 
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:34` — \| `steps/current.md` \| 5123 \| 5122 \| да \| please dont ⏎ stop, continue next_core_tasks_v3.md \|
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:35` — \| `steps/handoff/docs-pass-agent-reports-20261111.md` \| 856 \| 856 \| нет \| Трансляторы этих правил ещё не исполняют ([план](../next_core_tasks_v3.md#m1
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:36` — \| `steps/handoff/docs-pass-by-name-reports-20261111.md` \| 166 \| 166 \| нет \| трансляторы этого правила ещё не исполняют ([план](../next_core_tasks_v3.m
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:37` — \| `steps/handoff/docs-pass-by-name-reports-20261111.md` \| 612 \| 612 \| нет \| трансляторы нового правила ещё не исполняют ([план](../next_core_tasks_v3.
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:38` — \| `steps/handoff/docs-pass-by-name-reports-20261111.md` \| 634 \| 634 \| нет \| трансляторы нового правила ещё не исполняют ([план](../next_core_tasks_v3.
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:39` — \| `steps/handoff/docs-pass-by-name-reports-20261111.md` \| 1731 \| 1731 \| нет \| (подшаг 5а [плана](next_core_tasks_v3.md#m11)) \|
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:40` — \| `steps/handoff/docs-pass-by-name-reports-20261111.md` \| 1775 \| 1775 \| нет \| реализация — шаги 5 и 8 [раздела M11 плана](next_core_tasks_v3.md#m11); 
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:41` — \| `steps/handoff/docs-pass-editor-reports-20261111.md` \| 106 \| 106 \| нет \| Этим решением заменены два прежних правила. … Трансляторы и их фикстуры пок
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:42` — \| `steps/handoff/docs-pass-editor-reports-20261111.md` \| 106 \| 106 \| нет \| Этим решением заменены два прежних правила. … Трансляторы и их фикстуры пок
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:43` — \| `steps/handoff/docs-pass-editor-reports-20261111.md` \| 174 \| 174 \| нет \| [N4-U](next_core_tasks_v3.md#code-data-occurrences) возвращает этот путь ка
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:47` — Найдено: **0**. Ни один URL во всех отслеживаемых файлах не содержит `next_core_tasks_v3.md`, поэтому закреплённого коммитом или веткой URL нет. Все с
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:53` — \| `next_core_tasks_v3.md` (без пути; включая текст без ссылки) \| 1029 \|
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:54` — \| `../../next_core_tasks_v3.md` (префикс пути) \| 194 \|
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:55` — \| `../next_core_tasks_v3.md` (префикс пути) \| 190 \|
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:56` — \| `../../../next_core_tasks_v3.md` (префикс пути) \| 116 \|
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:57` — \| `READ.ME/to_fable.md/next_core_tasks_v3.md` (префикс пути) \| 1 \|
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:58` — \| `\Nyasha_Planet\LMX\next_core_tasks_v3.md` (префикс пути) \| 1 \|
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:59` — \| `next_core_tasks_v3.md.` (с точкой конца предложения) \| 5 \|
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:69` — \| `tests/parser/current/expectations.json` \| 24 \| поле `authority` (текст «Norm-derived record of next_core_tasks_v3.md#…»), не цель ссылки; строка 34
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:70` — \| `dev/pointer_forms/sonnet/controls/EXPECTED.tsv` \| 7 \| столбец 6 `rule`: «plan 29.9 (next_core_tasks_v3.md:1516-1518); …» \| `dev/pointer_forms/helpe
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:73` — \| `dev/names_p1_2/fable/norm_findings_verified.json` \| 16 \| поле `file`: `"next_core_tasks_v3.md"` (строки 2603, 2614) — источник находки \| **нет** по
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:84` — \| `steps/handoff/coder-20261129/coder-tools-20261129/straight_quotes.py:17, 25–31` \| разовый скрипт: читает `next_core_tasks_v3.md` (строка 27), замен
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:95` — - **Имя внутри более длинного токена** (префикс не является путём к той же папке): **2 места**. `optimization_proposal_from_fable.md:5` содержит `READ
  - `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:96` — - **Путь с префиксом** — относительные ссылки: `…/next_core_tasks_v3.md` (см. B2). Имя заменяется, префикс пути остаётся: строки `](../next_core_tasks
  - `lmx-dev/redesign/haiku/PLAN-V3-INVENTORY.md:1` — # Инвентаризация плана v3: `next_core_tasks_v3.md` (задача A)
  - `lmx-dev/redesign/haiku/PLAN-V3-INVENTORY.md:5` — **Источник.** `next_core_tasks_v3.md` в HEAD ветки `main` (`a60019a56` до этого коммита), взят `git show HEAD:…`; совпадает с рабочей копией. Файл: **

Итого слов автора: **8 строк в 5 файлах** — 7 строк в «…» (4 файла: `LMX_blog/q/coder-self-answers-20261204.md:4`, `from_coder.md:220`, `steps/current.md` ×4, `work_plan.md:21`) и 1 строка в блоке цитаты `>` в журнале (`LMX_blog/2026-12-06-kernel-redesign.md:14`, не в «…», поэтому в группе журнала).

Не отнесено ни к одной группе: **0**.

Вне счёта (другие строки, не точное имя):

- `next_core_tasks_v3_checklist.md`: 140 строк — другой файл, не переименовывался.
- Голый стебель `next_core_tasks_v3` без `.md`: 9 строк — `dev/pointer_forms/helper/p2911/SQUARE-A.md:108`; `dev/pointer_forms/helper/p2911/SQUARE-INVENTORY.md:26`; `dev/pointer_forms/helper/p2911/SQUARE-INVENTORY.md:173`; `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:20`; `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:21`; `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:98`; `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:99`; `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:100`; `lmx-dev/redesign/haiku/PLAN-RENAME-INVENTORY.md:101`.

## D3. Шесть строк автора из B1: байтовое совпадение с `a60019a56`

| файл | строка в a60019a56 | строка на HEAD | совпадение байт | вхождений старого имени на строке |
| --- | ---: | --- | :---: | ---: |
| `LMX_blog/q/coder-self-answers-20261204.md` | 4 | 4 | да | 1 |
| `from_coder.md` | 220 | 220 | да | 1 |
| `steps/current.md` | 4138 | 4146 | да | 1 |
| `steps/current.md` | 4686 | 4694 | да | 1 |
| `steps/current.md` | 5097 | 5105 | да | 1 |
| `steps/current.md` | 5123 | 5131 | да | 1 |

Сдвиг: `steps/current.md` +8 строк (4138→4146, 4686→4694, 5097→5105, 5123→5131); две другие строки без сдвига.

## D4. Текст под «Часть 2» против `next_core_tasks_v3.md` (a60019a56, со строки 2)

- Заголовок «## Часть 2» в `work_plan.md` на строке 270; под ним 8374 строк (до конца файла).
- Сравнивается: строки 2..8371 файла `next_core_tasks_v3.md` (8370 строк).
- Результат: **не совпадает построчно**. Различий: 1.
  - `insert`: вставка перед строкой 2 старого плана, строки `work_plan.md` 271..274 (новые, в старом плане их нет):
    - 271: ``
    - 272: `Текст прежнего плана на 6 декабря 2026 года, без изменений. Порядок работ он не задаёт`
    - 273: `([правила](#plan-rules)). Слова "принят", "открыт" и "в работе" в нём относятся к прежнему ядру: для нового ядра`
    - 274: `каждый раздел — требование, а не отчёт о сделанном.`

## D5. Ссылки в четырёх новых и переписанных документах

Проверяются относительные ссылки в синтаксисе `](…)`, которые лежат внутри указанного диапазона (кодовые блоки исключены). Цель существует в HEAD (файл или каталог); если указан якорь и цель `.md` или `READ.ME`, якорь ищется как `<a id>` или как заголовок (GitHub-подобный слаг). Якоря в не-markdown целях не проверялись — их число указано отдельно.

| документ | диапазон | ссылок | с якорем | якорь в не-md цели (не проверен) | внешних | ссылок на несуществующее | ссылок с неверным якорем |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `design/redesign.md` | whole file, 1..200 | 14 | 9 | 0 | 0 | 0 | 0 |
| `work_plan.md` | part 1: lines 1..269, above the heading «## Часть 2» at line 270 | 107 | 99 | 0 | 0 | 0 | 0 |
| `docs/spec/CORE.md` | section 0: lines 33..186 | 50 | 40 | 0 | 0 | 0 | 0 |
| `docs/spec/L2_L3_CODING_INSTRUCTION.md` | section 0: lines 33..266 | 21 | 12 | 0 | 0 | 0 | 0 |

Ни одна ссылка в этих диапазонах не ведёт на отсутствующий файл или отсутствующий якорь.

