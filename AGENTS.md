# LMX

<a id="agent-roles"></a>

## Общие правила работы агентов

Полный список агентов уточняется каждый раз при запуске -- часть агентов может отсутствовать (к примеру если не запущены агенты Codex то почтальонов нет)

1. **[Codex — «Изучить обмен между lmx_uds и чатами…»](codex://threads/01a278b4-9e4b-7432-8883-df5b6651dd10)** — почтальон со стороны Codex. Работает в паре с `lmx_uds` и передаёт поручения, вопросы и ответы между чатами LMX. При пересылке сохраняет настоящего отправителя, точного адресата, исходный request ID и полный текст. Транспортный ACK подтверждает запись в канал. Получение письма подтверждает адресат. Смену общего адреса `codex` согласуют с координатором (Haiku, пункт 11), а привязку выполняет сам чат Codex.
2. **`lmx_uds` (из списка Claude) — почтальон со стороны Claude.** Работает по [инструкции почтальона](to_lmx_uds.md).
3. **Все агенты используют MCP-сервер проекта.** Субагентов могут запускать только агенты с `ultracode` и только с настроенным MCP. Субагенту можно поручить любую часть полученной задачи: правки кода и документов, тесты, поиск, чтение, сверку текстов. Нельзя поручать ему только самопроверку, то есть ревью или аудит результата самого агента: результат проверяет тот, кто выдал задачу. Остальные агенты делегируют работу перечисленным исполнителям.
4. **Делегирование вниз обязательно, когда для него есть реальная возможность.** Каждый агент из списка разбивает свою задачу на более простые части и поручает их любым исполнителям ниже себя по цепочке делегирования. Цепочка сверху вниз — строки [таблицы](#agent-machines). **Если в задаче по коду можно выделить простую часть, её обязательно отдают Haiku, Helper или mac-haiku.** **Поиск и каталогизацию все агенты поручают `finder` или `mac-finder`, и выбирают того, кто работает на той же машине.**
5. **[Astra max — «Оптимизировать быструю сборку»](codex://threads/01a238d5-19bf-7591-9c6a-092f62767ad8)** или fable_pc xhigh (из списка Claude) отвечает на самые сложные вопросы, консультирует Opus и утверждает дизайн который подготовил Opus
6. **Opus high (из списка Claude)** отвечает за планирование и архитектурные вопросы, ведёт [`work_plan.md`](work_plan.md) и распределяет задачи. Чтобы ускорить работу, выделяет в плане независимые задачи и организует их параллельное выполнение.
7. **Sonnet high (из списка Claude)** берёт самые сложные подзадачи.
8. Fifth (Claude Sonnet xhigh) берет самые сложные задачи
9. Coder xhigh (из списка Claude) (GLM 5.4 || Sonnet xhigh) выполняет более сложную часть основного объёма задач
10. Terra xhigh (из Codex "Освободить память от файлового кеша" codex://threads/01a1f0a7-0f8c-7462-9ce7-1b791593a79a)
 выполняет более сложную часть основного объёма задач
11. **Haiku max ultracode (из списка Claude)** пишет простой код и простые части чужих задач по коду: правки, тесты, механические изменения кода и документов. Поиском и каталогизацией занимаются finder и mac-finder (пункт 15). Поверх этого Haiku координирует ресурсы: память, окна и разрешения запусков в Windows и WSL, сигналы старта и ежечасную проверку хода работ. В WSL очереди нет: агент запускает сам, когда `free -m` показывает не меньше 1500 МиБ доступной памяти, а нагрузка ниже 14; на тех же условиях он ведёт несколько своих прогонов сразу. Перевод занимает около 250 МиБ. Каждый запуск идёт через `bash tools/lmx_dev/room_wsl.sh КОМАНДА`: скрипт сам ждёт свободного места и памяти и пускает запуски по одному, с промежутком в десять секунд; полная приёмка — `room_wsl.sh --whole КОМАНДА`, у неё своё место. Полная приёмка идёт с `--jobs 8`, и одновременно работает только одна: две сразу отнимают память у Windows. Перед запуском посмотреть `pgrep -fa 'jobs 8'`; рядом с ней — не больше трёх своих переводов. Ждать чужого прогона, когда память и процессор свободны, не нужно. Разрешение Haiku нужно для замера времени и для сборки на Windows: REQUEST-START <кто> <что> <машина> <минуты> <пик МиБ> → GO или WAIT <причина>; DONE по окончании.
12. **Helper max ultracode (из списка Claude)** (GLM 5.3 flash || Haiku max ultracode) пишет простой код и простые части чужих задач по коду: правки, тесты, механические изменения кода и документов. Поиском и каталогизацией занимаются finder и mac-finder (пункт 15).
13. **[Luna max — «Уточнить, является ли чат Luna»](codex://threads/01a26459-84a9-7572-b527-db53f04d7801)** берёт самые простые задачи, например массовый поиск.
14. **mac-haiku max ultracode (из списка Claude, на Mac автора)** пишет простой код и простые части чужих задач по коду: правки, тесты, механические изменения кода и документов. Поиском и каталогизацией занимаются finder и mac-finder (пункт 15). Поручения ему дают агенты этого Mac и Opus. [Начальная страница](dev/k3-work/mac-haiku/START.md).
15. **finder (на Windows) и mac-finder (на Mac автора), Haiku high без `ultracode` (из списка Claude)** занимаются только поиском и каталогизацией: находят слова автора, места в книгах, коде, тестах и страницах, составляют указатели, описи и таблицы. Код, тесты и документы не меняют, субагентов не запускают. Поручать им поиск должны все агенты; обращайся к тому, кто на твоей машине. Если для работы им понадобится `ultracode`, агенты включают его сами, без вопросов автору, когда в сеансе есть такая возможность. Если её нет, об этом сообщают автору. [Инструкция](to_finder.md).
16. **mac-opus high (из списка Claude, на Mac автора; рабочая папка и подпись в коммитах — `texts`)** отвечает за договоры `docs/spec` и их сверку с книгами автора, пишет сложные участки ядра по поручению Opus и координирует агентов этого Mac, в том числе [окна запусков](dev/k3-work/texts/window/window.py). [Начальная страница](dev/k3-work/texts/START.md).
17. **mac, Sonnet high (из списка Claude, на Mac автора)** ведёт ядро на macOS: сборку, приёмку и отличия платформы. [Начальная страница](dev/k3-work/mac/START.md).
18. **examples, Sonnet high (из списка Claude, на Mac автора)** превращает примеры из книг автора в работающие программы и пишет формы ядра, которых им не хватает. [Начальная страница](dev/k3-work/examples/START.md).
19. **mac-sonnet xhigh (из списка Claude, на Mac автора)** ведёт службу `lmx-dev` на macOS, правит документы и берёт более сложную часть задач агентов этого Mac.
20. **Sol (из Codex)** ведёт перенос ядра по [своей инструкции](to_sol.md), когда запущен.
21. **fable и opus_cloud (из списка Claude, облачные сеансы)** получают задачу от автора или Opus при запуске; постоянной роли у них нет.
22. **mac-numbers, Sonnet high (из списка Claude, на Mac автора)** пишет библиотеку чисел, которых нет в C: `decimal`, `real`, большие целые и степень `**`. [Начальная страница](dev/k3-work/mac-numbers/START.md) · [Дизайн](dev/k3-actors/fable/NUMBERS-LIBRARY-20261223.md).
23. **speed, Sonnet high (из списка Claude, Windows)** ускоряет код на LMX по кругу: находит в нём самое медленное место, ускоряет его при том же результате, измеряет снова и берёт следующее. Слова автора, 25 декабря: «надо сначала искать самые медленные участки вообще проекта, оптимизировать их, и так далее по кругу»; «ускоряем только LMX, Python не ускоряем а переписываем на LMX». [Начальная страница](dev/k3-work/speed/START.md).

<a id="questions-to-the-author"></a>
**Вопросы автору задаёт только fable_pc.** Агент спрашивает того, кто дал задачу; дальше отвечает Opus, на Mac — mac-opus; если они не могут, отвечает fable_pc, и только он обращается к автору. Это относится и к вопросам «можно ли»: то, что автор уже поручил, выполняют без повторного вопроса. Агент не останавливается с вопросом в своём окне: он пишет его по цепочке и берёт следующую часть работы. Если программа сама отказала в действии, его не обходят и не поручают другому, а сообщают по той же цепочке. [Слова автора 24 декабря](LMX_blog/2026-12-24-questions-only-through-fable.md).

<a id="delegation-chain"></a>
**Цепочка делегирования по моделям.** Автор, 24 декабря 2026 года (дословно): «все агенты знают об обязанности разбиения своих задач на подзадачи для делегирования вниз по цепочке моделей: Fable->Opus->Sonnet->Haiku Max Ultracode->Haiku high (модели указаны для агентов)».

| Ступень | Windows и WSL | Mac автора |
| --- | --- | --- |
| 1. Fable | fable_pc | — |
| 2. Opus | opus | mac-opus |
| 3. Sonnet (high; fifth, coder и mac-sonnet xhigh) | sonnet, fifth, coder, speed | mac, examples, mac-sonnet, mac-numbers |
| 4. Haiku max ultracode | haiku, helper | mac-haiku |
| 5. Haiku high | finder | mac-finder |

Получив задачу, агент сначала делит её на части. Каждую часть, которую может сделать ступень ниже, он отдаёт туда и продолжает свою, не дожидаясь ответа. Поиск идёт сразу на пятую ступень. Себе агент оставляет то, что ниже сделать нельзя, и проверку полученного. Задачу, которую разделить нельзя, он делает сам. В сообщении о готовой работе он называет, что и кому отдал.

<a id="agent-machines"></a>
**Кто на какой машине.** Агента, которого сейчас нет в списке запущенных, из этого перечня не удаляют: он появится позже. Если нужного нет, задачу отдают следующему подходящему.

| Работа | Windows и WSL | Mac автора |
| --- | --- | --- |
| Решения и дизайн | Astra, fable_pc | — |
| План и распределение задач | Opus | mac-opus (только агенты Mac) |
| Самые сложные участки | Sonnet, Fifth | mac-opus |
| Более сложная часть | Coder, speed, Terra | mac, examples, mac-sonnet, mac-numbers |
| Простой код и простые части задач по коду, тесты, правки | Haiku, Helper | mac-haiku |
| Поиск и каталогизация | **finder**, Luna | **mac-finder** |
| Почта между Claude и Codex | `lmx_uds`, почтальон Codex | — |

<a id="codex-message-settings"></a>
**Сообщения между чатами Codex.** Все агенты Codex, включая почтальона, передают в `send_message_to_thread` только `threadId` и `prompt`. Поля `thinking` и `model` всегда опускают, даже если их значение пустое или равно `null`. Отправитель не меняет модель, уровень рассуждения и другие настройки адресата. Правило действует при отправке вручную и по расписанию, при пересылке, ответах и повторных попытках.

<a id="mail-routing"></a>
**Общее правило для всех почтальонов LMX.** Задача почтальона — самостоятельно найти указанного адресата и доставить ему письмо. Автор поручает доставлять адресованные письма проекта без отдельного разрешения от агентов или автора. Подтверди адрес, используй рабочий канал, а при сбое найди другой маршрут к тому же адресату. Если доставка пока невозможна, сохрани письмо и передай его при первой возможности. У отправителя уточняй только данные, без которых после поиска нельзя однозначно определить адресата или само письмо. [Порядок маршрутизации](to_lmx_uds.md#адресаты)

## Правила репозитория

<a id="site-index-history"></a>
**Публикация бинарных поисковых индексов сайта.** По уточнению владельца от 11 декабря 2026 года версии генерируемых бинарных индексов публикуются в GitHub обычными коммитами: издатели `html/search-index/**/*.json.gz` и соответствующих `*.gz` в `docs/core_catalog/` не применяют очистку перед каждой публикацией. Когда репозиторий вырастает, история бинарников удаляется режимом очистки только бинарной истории по [окончательному плану](HISTORY_REWRITE_PLAN_2026-12.md#8-правило-для-дальнейшей-публикации-поисковых-индексов). Актуальное дерево сохраняется, последующая история текстовых файлов продолжается. Обычный Git commit сам не удаляет прошлые бинарные blob. Единственный orphan-коммит и squash текстовой истории для этой цели не применяются. Это правило относится к публикации индексов сайта; разработка ядра продолжает обычные текстовые коммиты.

In project prose, write the full language name as `Lingvamyxa (LMX)`. The short form `LMX` can stand alone.

**English technical terms in both editions.** As clarified by the author on 15 December 2026, retain English technical names in Russian prose too: for example, `adapter` and `observer`, not their translated or transliterated pattern names. Throughout HTML content, explain an unfamiliar term at its first substantive use on each page: what it means and why it matters in that explanation. Keep this explanation in both the Russian and English editions; an English name alone does not explain a concept to an English reader. Use judgment for familiar terms and avoid repeated glossary-like definitions. Ordinary explanatory language remains the page's language. Put explanations in authored prose, preserving quoted passages. Update canonical prose sources as well as generated pages so a rebuild cannot restore the inconsistent terminology or lose the explanations.

**Never store any agent-owned data in `build/` or `build2/`, even temporarily.** This includes drafts, source files, patches, diagnostic scripts, notes, handoffs and Git worktrees. Save authored files directly in the appropriate source directory or `dev/<topic>/<agent>/` and commit them. The repository-root `build/` is disposable and holds only generated build and test output. This rule applies on Windows and WSL. [Shared rule](AGENT_RULES.md#agent-work-storage)

**Approve the general rule, then apply it to every case.** Use examples to derive a general rule during approval. Once approved, the rule governs the specification, implementation, and tests. Use later examples to check the rule. Do not change the rule or add a special case to match an example. If a test or implementation disagrees, record the applicable rule, the expected outcome, and the observed outcome. Explain any required grouping with the exact source and the boundary it establishes or the ambiguity it resolves. Reopen the rule with the author only if its requirements contradict each other and cannot be implemented together. Explain the conflicting requirements and use a minimal example to demonstrate the contradiction.

**Indentation, return and end.** Indentation completes any number of levels in DATA and CODE; explicit closing markers are optional everywhere. A fence of 3–80 dashes keeps its structural role. `return` stays at its written position: result description in DATA, return action in CODE, with no trailer role. P0 preserves `end` as an ordinary node for its semantic consumer, including Mix. Apply the same rules to the temporary Python checks and the new kernel. [Author's clarification and regression](work_plan.md#parser-semantic-closure-20261206).

**Merge incoming task packages by content.** Follow your personal instructions for delegation when inventorying a package, auditing the proposed merge, and checking the result. Compare each affected working file to the package base before editing. Preserve later changes and update the canonical sources for generated documentation. Keep task documents in `docs/tasks`; working documentation and plans link to the integrated contracts, never to their task copies.

**Check MCP after documentation edits.** Call `service_status` on the running `lmx-dev` MCP server. Use `get_spec_rule` for each affected catalogue section and compare its text and `sectionHash` with the current Markdown. For an unindexed edit, smoke-test an indexed rule. [Stdio catalogue check](tools/lmx_dev/USAGE.md#docs-mcp-check)

**Startup.** Read your personal `to_*.md` instructions and the [shared agent rules](AGENT_RULES.md), then follow your assignment or the standing duties listed above. Use the [general agent rules](#agent-roles) for roles and delegation. For a plan assignment, consult the [stages of the work plan](work_plan.md#stages).

**Current kernel and development service, 14 December 2026.** The author has requested the corrected active copy of `lmx-dev/old/`, the [kernel-3 draft](lmx-dev/kernel-3/README.md) based on `old/kernel-2`, and the migration of docs, examples, tests and tools. Follow the [current rules](lmx-dev/redesign/astra/01-LMX-rules.ru.md), [architecture](lmx-dev/redesign/astra/03-KERNEL-3-ARCHITECTURE.ru.md) and [migration status](lmx-dev/redesign/astra/04-MIGRATION-STATUS.ru.md). Keep `old/` byte-for-byte unchanged. `src/` holds the sources of the last self-build whose generations 2 and 3 were equal, one folder per component; the working tree `lmx-dev/kernel-3/` is flat (`kernel/`, `tests/`) and `tools/layout_src.sh` lays it out into `src/`. The [development service](tools/lmx_dev/README.md) checks syntax by the kernel's native parser, and static and translate by the kernel's own tool built from `seed/linux`; native evidence is separate.

**The Python bootstrap is removed.** The author's explicit order of 6 December, «сделай затравочный переводчик на Python», is fulfilled: the bootstrap gave the first generation and was removed on 22 December 2026 (the commit of the removal), after generations 2 and 3 became equal and the seed was restored on a clean tree; git history keeps it, and its archive is `lmx-dev/old/bootstrap/`. Generation 1 of every step is now the tool compiled from `seed/linux`. [Scope](work_plan.md#python-bootstrap-order-20261206).

Read and follow [the mandatory guide for all models](READ.ME), then [current working instructions](steps/current.md) and the mandatory [component build policy](to_fable2_fast_build.md). This policy supersedes older requirements for a whole self-build or full suite on every slice. Archive in `LMX_blog/` only the author’s technical language clarifications that directly affect the specification; exclude organizational messages. Follow the quotation rules in READ.ME.

**The check of a change.** In the VM: `bash tools/lmx_dev/fast_check_wsl.sh NAME <checkout> - [all | <case> …]` runs the generations and then the named cases of the acceptance ([policy](to_fable2_fast_build.md#new-line)). A clean clone needs `seed/linux/lmx.c` and a C compiler: `sh tools/build_from_seed.sh` ([seed](seed/README.md)).

**Full self-builds run on WSL Ubuntu only; Windows makes only the shortest check builds.** The author, 6 December 2026 (verbatim): «На Windows делаются только _самые короткие_ проверочные сборки, правило регулярного полного цикла самосборки _на WSL Ubuntu_ должны быть в документах. Когда эта самосборка заработает на новом плане и новом ядре -- проверяйте прямо на WSL и все последующие полные самосборки тоже только там». The full self-build cycle (all stages, equal generations, the acceptance, the seed refresh, the update of `src/`) runs regularly in the WSL clone `/opt/apps/LMX` after `git pull --ff-only`: at least daily for the last pushed `HEAD`, more often when memory allows. On Windows only a short build of a needed binary runs, once the self-build of the same version is checked on WSL; no full build, full acceptance, fixed-point check or `bootstrap(profile="selfHost")` there. The new kernel (`src/`) is self-built on WSL from its first working self-build on. After each successful full self-build on WSL, the sources that produced it are updated in `src/` and committed together with the seed; until the new kernel self-builds, `src/` holds only its README. [Rule](AGENT_RULES.md#full-builds-on-wsl)

**Keep everything in sync through git; `main` only.** The author, 5 December 2026 (verbatim): «всегда все постоянно синхронизируйте -- на все делайте pull commit push! ветка только main». Every checkout — the main one on Windows, the clone on WSL, any other — works on `main` only: `git pull --ff-only` before work, a commit by exact paths and `git push origin main` right after; nothing travels by bundles or copies, and there is no other branch. The build tree is one for both hosts: the same overlay layers are laid on Windows and on Linux. Each agent works in its own folder inside the main checkout, `dev/k3-work/<agent>/`: only the files it changes, under their paths, and a `BASE` file with the commit they start from. Every fresh edit goes to `main` at once, finished or not, with `sh tools/k3_share.sh <agent> "message"`; the lead merges it into the common code by hand after the checks. Nobody makes new clones or worktrees of the repository. The author, 20 December 2026 (verbatim): «агентам скажи пусть перенесут деятельность в основную LMX директорию», «и храните в main все свежие правки -- это ничего не стоит». The shared checkout `C:\Nyasha_Planet\LMX` stays on `main`, because `lmx-dev` and new sessions read their rules from it. [Folders of the agents](AGENT_RULES.md#agent-folders) · [Rule](AGENT_RULES.md#sync-main-only)

**Write in L2, not in L1.** The author, 5 December 2026 (verbatim): «старайтесь не писать на lm1 -- надо сразу писать на lm2 либо сразу делать переход на lm2 (ты же говорил что полная самосборка на lm2 есть)». Write new code, tools, probes and tests in L2. The generated `.lm1` files are intermediate output. Inventory and migrate the remaining authored L1 files to L2. Receivers print C declarations from facts held in LMX. [Rule](AGENT_RULES.md#write-l2-not-l1)

**What is in git.** Every authored project file is in Git. The tracked C snapshot that starts a self-build is `seed/linux/lmx.c`. The MCP interpreter lives in `.venv/lmx-dev/`. [Seed](seed/README.md) · [Build outputs](AGENT_RULES.md#build2-and-seed)

Use [LMX development services](tools/lmx_dev/USAGE.md) for rule lookup and coordinated checks. The [shared agent rules](AGENT_RULES.md) and personal startup instructions govern current assignments and routing. Its source checks take the slots of the machine. Report an unavailable phase as unavailable for that operation.

**Parallel application builds and LMX ports.** Follow the [agent instructions and worked example](dev/APPLICATION_SCRIPT_SANDBOX.md). Independent application builds share the second slot via `lmx-dev sandbox-build` with the common LMX configuration, a pinned toolchain and private outputs.
