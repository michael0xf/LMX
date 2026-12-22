# The instructions as they read on the day after the removal (fable_pc, 22 December 2026)

Ordered by Opus: the new sentences for every document that INSTRUCTS and names a removed path, as a table «file and
lines, what stands, what replaces it». **It is applied in the removal commit, not before.** Paper only.

**Rules of this page.**

- The author's verbatim words are never changed. Where an order of his is fulfilled, the sentence around the quote
  says so and the quote stays.
- A document that only tells history is not rewritten: a link into a removed tree becomes plain text, nothing else
  (section 6).
- `<DATE>` and `<COMMIT>` are the day and the hash of the removal commit.
- Line numbers are those of main at 871302001 (22 December). I opened every passage quoted here.
- **D** marks a wording that rests on a decision not yet carried out: the seed as the C alone (the author's answer A
  of 21 December; Coder makes it), and the layout of `src/` by components.

## 1. The five things every instruction now says the same way

These are the sentences the rows below reuse. Russian for the Russian files, English for `AGENTS.md` and `CORE.md`.

| What | English | Russian |
| --- | --- | --- |
| A generation | `sh tools/lmx_dev/generations_wsl.sh <checkout>` inside WSL Ubuntu: the tool compiled from `seed/linux` translates the kernel's sources, that product translates them again, and again; the second and the third product must be equal byte for byte | `sh tools/lmx_dev/generations_wsl.sh <checkout>` внутри WSL Ubuntu: инструмент, собранный из `seed/linux`, переводит исходники ядра, его произведение переводит их ещё раз и ещё раз; второе и третье произведения должны совпасть байт в байт |
| The check of a change | `bash tools/lmx_dev/fast_check_wsl.sh NAME <checkout> - [all \| <case> …]` in the VM: the generations and then the named cases of the acceptance, detached; the log is `/tmp/k3-coder-fast-NAME/log` and its last line is `FAST-DONE` | `bash tools/lmx_dev/fast_check_wsl.sh NAME <checkout> - [all \| <случай> …]` в VM: поколения, затем названные случаи приёмки, без привязки к окну; журнал — `/tmp/k3-coder-fast-NAME/log`, последняя строка `FAST-DONE` |
| The service | `entry.py check FILE --phase syntax\|static\|translate`: syntax by the native parser of the kernel, static and translate by the kernel's own tool built from the seed; all three run in WSL and none executes the checked program | `entry.py check FILE --phase syntax\|static\|translate`: синтаксис проверяет нативный парсер ядра, static и translate — собственный инструмент ядра, собранный из отпечатка; все три идут в WSL и проверяемую программу не исполняют |
| A clean clone | `seed/linux/lmx.c` and a C compiler: `sh tools/build_from_seed.sh` builds the tool and shows that the seed writes itself | `seed/linux/lmx.c` и компилятор C: `sh tools/build_from_seed.sh` собирает инструмент и показывает, что отпечаток воспроизводит сам себя |
| Where the source stands | `src/kernel/<component>/`, `src/tool/`, `src/tests/` hold the sources of the last accepted self-build; the working tree is `lmx-dev/kernel-3/` in the same folders | в `src/kernel/<компонент>/`, `src/tool/`, `src/tests/` лежат исходники последней принятой самосборки; рабочее дерево — `lmx-dev/kernel-3/` с теми же папками |

## 2. `AGENTS.md`

| Lines | Stands | Replaces it |
| --- | --- | --- |
| 51 | «…Reserve `src/` for the checked self-build. The development service defaults to kernel-3 and distinguishes syntax, bootstrap subset and native evidence; full kernel-3 acceptance is pending.» | the last two sentences become: «`src/` holds the sources of the last accepted self-build, one folder per component; `lmx-dev/kernel-3/` is the working tree in the same folders. The [development service](tools/lmx_dev/README.md) checks syntax by the kernel's native parser and static and translate by the kernel's own tool built from `seed/linux`; native evidence is separate.» The rest of the paragraph stays. |
| 53 | «**Temporary Python bootstrap.** The author's explicit order of 6 December, «сделай затравочный переводчик на Python», authorizes the translator … Remove the bootstrap only after B2/B3 and clean seed restoration. [Scope] · [Tool](lmx-dev/bootstrap/README.md).» | «**The Python bootstrap is removed.** The author's explicit order of 6 December, «сделай затравочный переводчик на Python», is fulfilled: the bootstrap gave the first generation, generations 2 and 3 became equal, the seed was restored on a clean tree, and the bootstrap left on `<DATE>` (`<COMMIT>`). Its archive is `lmx-dev/old/bootstrap/`. Generation 1 of every step is now the tool compiled from `seed/linux`. [Scope](work_plan.md#python-bootstrap-order-20261206).» |
| 55 | «This policy supersedes older requirements for a whole bootstrap or full suite on every slice.» | «This policy supersedes older requirements for a whole self-build or full suite on every slice.» |
| 57 | «**Short s5 build.** Check the shared pipeline with `lmx-dev` `service_status` and follow the component build policy (…#s5-quick). For a clean clone, see the seed instructions.» | «**The check of a change.** In the VM: `bash tools/lmx_dev/fast_check_wsl.sh NAME <checkout> - [all \| <case> …]` — the generations, then the named cases of the acceptance ([policy](to_fable2_fast_build.md#new-line)). A clean clone needs `seed/linux/lmx.c` and a C compiler: `sh tools/build_from_seed.sh` ([seed](seed/README.md)).» |
| 65 | «The tracked C snapshots that start self-builds live in `seed/` for the L2 chain and `lm1/build/` for the L1 chain.» | «The tracked C snapshot that starts a self-build is `seed/linux/lmx.c`.» |
| 67 | «`lmx-dev` manages the main compiler window, its permit and the shared lock. … Author-authorized official producers for another agreed closure (such as W4) use the shared lock while the W3 service permit stays closed.» | **for the lead:** the window and the permit served the former producers. If nothing of them remains after the removal, the three sentences go and one stays: «Report an unavailable phase as unavailable for that operation.» I did not trace what `permit` still guards. |

## 3. `AGENT_RULES.md`

| Lines | Stands | Replaces it |
| --- | --- | --- |
| 56-57 | «До этой команды отдельное поручение «сделай затравочный переводчик на Python» от 6 декабря разрешило затравку и её проверки» | «До этой команды отдельное поручение «сделай затравочный переводчик на Python» от 6 декабря разрешило затравку и её проверки; поручение исполнено, затравка удалена `<DATE>` (`<COMMIT>`)» |
| 58-61 | «…автор разрешил черновик ядра в `lmx-dev/kernel-draft/`, его проверки затравкой и обновление Python-службы `tools/lmx_dev`. Проверенные исходники самосборки поступают в `src/` после приёмки; текущий черновик остаётся вне него. Продолжение передаётся Opus в [HANDOFF.md](lmx-dev/kernel-draft/HANDOFF.md)…» | «…автор разрешил черновик ядра, его проверки затравкой и обновление Python-службы `tools/lmx_dev`. Черновик стал рабочим деревом `lmx-dev/kernel-3/`; исходники принятой самосборки лежат в `src/`. Прежний черновик сохранён в `lmx-dev/old/kernel-draft/`.» |
| 62-63 | «Работы в прежней линии (`selfbuild/`, слои наложения под `dev/`) прекращены словом автора от 6 декабря» | «Работы в прежней линии прекращены словом автора от 6 декабря; её деревья (`selfbuild/`, слои наложения под `dev/`, `l1src/`, `l2src/`, `lm1/`) удалены `<DATE>`, как требует [архитектура](docs/spec/CORE.md#source-tree)» |
| 103-107 | «**Адресное исключение от 6 декабря:** по прямому поручению автора временный затравочный переводчик … пишутся на Python в `lmx-dev/bootstrap/`. … Затравка удаляется после B2/B3 и проверенного восстановления seed» | «**Адресное исключение от 6 декабря исполнено и закрыто:** временный затравочный переводчик на Python дал первое поколение и удалён `<DATE>` после равенства поколений 2 и 3 и восстановления отпечатка на чистом дереве ([поручение](work_plan.md#python-bootstrap-order-20261206)). Архив — `lmx-dev/old/bootstrap/`.» |
| 108-111 | «…Python-прототип службы разработки … временно становится действующим `tools/lmx_dev`, использует затравку для новых исходников и сохраняет управление старым окном.» | «…Python-служба разработки `tools/lmx_dev` остаётся: синтаксис она проверяет нативным парсером ядра, static и translate — инструментом ядра из отпечатка.» The sentence on `previous-lmx-implementation/` and the last one stay. |
| 177-182 | the paragraph «Для короткой сборки линии **s5** … `bash dev/leaf_writer/opus/l1/start_pf_s5.sh NEW_LABEL --quick FULL_BASE` … `--resume-graph STOPPED_LABEL`. [Примеры…](to_fable2_fast_build.md#s5-quick)» | «Изменение ядра проверяется в VM одной командой: `bash tools/lmx_dev/fast_check_wsl.sh NAME <checkout> - [all \| <случай> …]`. Она переводит изменённые исходники инструментом из отпечатка, строит три произведения, сравнивает второе и третье и затем исполняет названные случаи приёмки. Журнал — `/tmp/k3-coder-fast-NAME/log`, последняя строка `FAST-DONE`; папку удаляет её владелец, когда прочитал. Проверяемые правки сначала попадают в коммит либо в малую рабочую копию `tools/k3_work.sh`. [Порядок](to_fable2_fast_build.md#new-line)» |
| 196-198 | «…Полная сборка, полная приёмка, проверка фиксированной точки и `bootstrap(profile="selfHost")` на Windows не запускаются.» | «…Полная сборка, полная приёмка и проверка фиксированной точки на Windows не запускаются.» |
| 213-215 | «Из сборки в git лежит только Си-отпечаток ядра, с которого начинается самосборка: `seed/` для цепочки L2; `lm1/build` для цепочки L1.» | «Из сборки в git лежит только Си-отпечаток ядра, с которого начинается самосборка: [`seed/linux/lmx.c`](seed/README.md).» |
| 216 | «…Дерево наложения s5 создаётся в `build/opus-lw/tree-src-LABEL`, журналы контролей — в `build/controls-runs/`.» | the sentence leaves; «Git игнорирует корневой `build/`.» stays |
| 218 | «…Рабочий черновик находится в `lmx-dev/kernel-3/`; дополнительные платформенные зависимости и неподдержанные фазы указаны в его описи.» | «…Рабочее дерево — `lmx-dev/kernel-3/`, принятые исходники — `src/`.» |
| 219 | «Перенос 4 декабря: [что и куда вынесено](dev/from_build2/README.md).» | leaves with `dev/from_build2/` |
| 220-225 | «Чистому клону, где нет `build/`, достаточно `gcc`: `bash tools/build_from_seed.sh` за 4 минуты собирает из `seed/` инструмент, фронтенд и объект runtime. Первую полную сборку … `start_pf_s5.sh NEW_LABEL` … `LW_SEED_ONLY=1` … D-109» | «Чистому клону, где нет `build/`, достаточно компилятора C: `sh tools/build_from_seed.sh` на WSL собирает инструмент из `seed/linux/lmx.c`, переводит им исходники `src/` и сверяет результат с отпечатком байт в байт (ответ «SEED REPRODUCES ITSELF»). Проверки проекта собирает закреплённый TinyCC ([правило](#tinycc-only)); как его поставить, написано в [seed/README.md](seed/README.md).» |
| 226-227 | «После каждой приёмки отпечаток обновляется: `bash tools/seed_refresh.sh LABEL`, затем проверка `bash tools/build_from_seed.sh --label LABEL-check` и коммит `seed/`.» | «После каждой принятой полной самосборки на WSL отпечаток и `src/` обновляются одним коммитом: в `seed/linux/` кладётся C поколения 2, в `src/` — исходники, которые его дали. Затем `sh tools/build_from_seed.sh` на дереве этого коммита без `build/`. Цикл ведёт Coder, коммит публикует Opus.» |
| 292 | «Окно нужно только прежним producers (legacy). Новые исходники под `src/` и `lmx-dev/` идут в Python bootstrap без этого окна.» | **for the lead**, with row 67 of `AGENTS.md`: if no former producer remains, lines 288-293 leave; otherwise the second sentence becomes «Исходники под `src/` и `lmx-dev/` проверяет инструмент ядра без этого окна.» |

## 4. The other instructing files

| File and lines | Stands | Replaces it |
| --- | --- | --- |
| `READ.ME:16-20` | «**Действующая работа от 6 декабря.** Ядро пишется заново по плану. Последующее поручение размещает [черновик](lmx-dev/kernel-draft/README.md) в `lmx-dev/kernel-draft/`; `src/` содержит уже проверенную самосборку. Python-служба `tools/lmx_dev` использует временную затравку для новых исходников. [Результаты](…VERIFICATION.md) · [Продолжение для Opus](…HANDOFF.md).» | «**Действующая работа от 6 декабря.** Ядро написано заново по [плану](work_plan.md#stages) и собирает само себя. Рабочее дерево — `lmx-dev/kernel-3/`; `src/` содержит исходники последней принятой самосборки, `seed/linux/lmx.c` — отпечаток, с которого она начинается на чистом клоне. Python-служба `tools/lmx_dev` проверяет исходники парсером и инструментом самого ядра.» |
| `READ.ME:48`, `:280`, `:436`-`:505` | sentences of past slices that say «bootstrap quick», «целый bootstrap» | history of the former line: unchanged |
| `to_fable2_fast_build.md`, the head (1-8) | the order of 18 November and the sentence on `third_party` | stay. After line 5 one new section, anchor `new-line`: «## Новая линия: как проверять изменение. Изменение ядра проверяется в VM: `bash tools/lmx_dev/fast_check_wsl.sh NAME <checkout> - [all \| <случай> …]`. Называйте только те случаи приёмки, чьи исходники затронуты; `all` — перед публикацией и в ежедневном полном цикле на WSL. Полный цикл: `generations_wsl.sh` с `all`, ворота форм `form_gate_wsl.sh`, затем обновление `seed/` и `src/` одним коммитом. Разделы ниже описывают прежнюю линию s5 и сохранены как история: её сценарии удалены `<DATE>`.» |
| `to_fable2_fast_build.md:33-216`, `:309-325` | the commands of the s5 line (`start_pf_s5.sh`, `seed_refresh.sh`, `LW_*`) | history: unchanged but for the links into removed paths, which become plain text. The anchors `s5-quick`, `s5-seed` stay, so that old links land on the history |
| `to_fable2_fast_build.md:217-308` (`build-only-when-blocked`) | the rule «собирать только тогда, когда без сборки дальше нельзя» | stays: it is the author's order and names no removed path in its rule. Its line 275, «Обновление отпечатка: `bash tools/seed_refresh.sh LABEL`, затем `bash tools/build_from_seed.sh --label LABEL-check`, коммит `seed/`», becomes «Обновление отпечатка: C поколения 2 в `seed/linux/`, исходники в `src/`, один коммит; затем `sh tools/build_from_seed.sh` на дереве этого коммита» |
| `to_sol.md:23` | «Первое условие приёмки переноса — исправление вложенного одиночного объявления в затравке. Sol владеет `lmx-dev/bootstrap/graph.py` для этого среза…» | «Снято `<DATE>`: затравка удалена, вложенное одиночное объявление читает парсер ядра.» |
| `to_astra.md:143` | the table row «`lmx-dev/kernel-draft/README.md`, `lmx-dev/bootstrap/README.md` \| строки `admission`, `static` и `extent` … \| правило с пометкой, что черновик и затравка это вычисление ещё не ведут» | the row leaves: both files are removed |
| `tools/lmx_dev/USAGE.md:43` | «Затравочный перевод на Python вызывается только по имени (`--closure python-bootstrap`): … читаются из `bootstrap-check.json`. По умолчанию каталог работает с kernel-3; вторичный kernel-draft выбирается явно…» | «Static и translate выполняет инструмент ядра из `seed/linux`: служба готовит папку случая (`prepare_case.sh`: ядро, файл и модули его тестов, рецепт, программный файл из одной строки `Entry()`) и запускает инструмент один раз (`tool_check_wsl.sh`). `passed` — выход 0; `refused` — отказ парсера или переводчика с местом; любой другой выход — `notRun` со строкой инструмента. Translate дополнительно сохраняет C. Старый exact stdout в `historical_expectation` ожидаемым деревом не является.» |
| `tools/lmx_dev/USAGE.md:62` | «…Python-затравка запускается только переключателем…» | the clause leaves; the switch `LMX_GENERATIONS_BOOTSTRAP` leaves the script in the same commit |
| `tools/lmx_dev/README.md:37`, `:40` | the rows `catalogue_build` «Каталог фактов явно выбранной фазы bootstrap» and `bootstrap` «Явно запрошенный запуск прежней настроенной связки» | `catalogue_build`, `query_catalogue`, `graph_diff`: «Недоступно: источник (экспорт графа затравки) удалён `<DATE>`; вернётся на графе ядра» (the lead's decision of 21 December). The row `bootstrap` leaves |
| `tools/lmx_dev/README.md:46-55` (`python-bootstrap-checks`) | «Затравочный перевод на Python остаётся до его удаления и вызывается только по имени…» | the paragraph leaves; the anchor stays over the paragraph on the native parser, renamed in text to «Проверки текущего кода» |
| `tools/lmx_dev/README.md:75-77` | «Основное дерево — `lmx-dev/kernel-3`. Вторичное `lmx-dev/kernel-draft` выбирается `--tree-root`… Каталог графовых фактов использует собственный поддержанный bootstrap frontend.» | «Дерево одно: `lmx-dev/kernel-3`.» The second sentence leaves |
| `tools/lmx_dev/README.md:95-98` (`legacy-window`) | the window of the former producers | **for the lead**, with `AGENTS.md:67` |
| `seed/README.md` | the whole file describes the seed of the former line (stage a4e, `gcc`, `seed_refresh.sh`) | rewritten whole, section 5 |
| `src/README.md:19-22` | «…Пока самосборки нового ядра нет, здесь только этот файл. Работа идёт в [lmx-dev/kernel-2/]… по [текущей очереди](…#kernel-2-20261213).» | «…Рабочее дерево — [lmx-dev/kernel-3/](../lmx-dev/kernel-3/README.md) с теми же папками; сюда попадает только то, что дало принятую самосборку.» |
| `docs/spec/CORE.md:108-113` (the tree of 0.3) | the lines `gate/`, `bootstrap/`, `kernel-2/`, `kernel-draft/` under `lmx-dev/` | `lmx-dev/` keeps `<step>/<agent>/` and gains `kernel-3/           the working tree, in the folders of src/` and `old/                the archive of the former kernel, draft and bootstrap`; the four lines leave |
| `docs/spec/CORE.md:119-120` | «The former trees (`selfbuild/`, the overlay layers under `dev/`, `l1src/`, `l2src/`, `lm1/`) are read-only source material. They are removed when the first build is accepted.» | «The former trees (`selfbuild/`, the overlay layers under `dev/`, `l1src/`, `l2src/`, `lm1/`) were removed on `<DATE>`, when the first build was accepted; git history keeps them.» |
| `docs/spec/CORE.md:121-127` | «The service `lmx-dev` … temporarily uses its Python implementation. New `.lm2` files … go through the Python bootstrap with their complete manifest: `check:syntax` … `check:translate` emits C. … The former producers retain their permit and lock rules…» | «The service `lmx-dev` (`tools/lmx_dev`: the MCP server for rule lookup and coordinated checks) uses its Python implementation. `check:syntax` is answered by the kernel's native parser; `check:static` and `check:translate` by the kernel's own tool built from `seed/linux`. None executes LMX. Native compilation and execution have separate evidence. The former LMX service is archived in `tools/lmx_dev/previous-lmx-implementation/`. The working directory `lmx-dev/` is a different thing with the same name.» |
| `docs/spec/CORE.md` 0.6, the paragraph «The temporary bootstrap and development service stand outside that closure. …» and «The seed is the C snapshot of generation 2. Before anything is removed … a clean clone starts from `seed/`.» | present and future tense | the first paragraph in the past tense, its facts unchanged, ending «The bootstrap was removed on `<DATE>`; its source is in the archived bootstrap.» The second: «The seed is the C snapshot of generation 2. It was restored on a clean tree that had neither `build/` nor the bootstrap translator nor a product of the former line, and the self-build of `src/` was repeated from it; then the bootstrap translator and the former trees were removed. A clean clone starts from `seed/`.» |
| `tools/k3_work.sh:16-19`, `:27` | «…of four parts of the tree: lmx-dev/kernel-3, lmx-dev/bootstrap, tools/lmx_dev and tools/k3_work.sh … a path that begins with kernel-3/ or bootstrap/ lands under lmx-dev/»; `PARTS="lmx-dev/kernel-3 lmx-dev/bootstrap tools/lmx_dev tools/k3_work.sh"` | «…of four parts of the tree: lmx-dev/kernel-3, seed, tools/lmx_dev and tools/k3_work.sh … a path that begins with kernel-3/ lands under lmx-dev/»; `PARTS="lmx-dev/kernel-3 seed tools/lmx_dev tools/k3_work.sh"`. The seed is in, because generation 1 of a work checkout is made from it |
| `.gitignore:5`, `:9`, `:20-28` | `/build2/`; `/dev/l2src_sandbox/build*`; the comment and the two `!lm1/build/` lines; the comment on the L2 seed | `:9` and `:20-26` leave; `:27-28` become «# The seed is seed/linux (the C of generation 2): it is outside every build path, so no rule is needed.» `/build2/` stays while `AGENTS.md:39` forbids writing there. The `dev/mixa_sandbox` lines stay |
| `.gitattributes:11`, `:104-105` | `dev/pointer_forms/helper/p2911/strings2-cases/** -text`; «# The seed of the L2 build chain (tools/seed_tool.py): byte for byte, its SHA-256 is pinned by seed/MANIFEST.tsv.» and `seed/** -text` | `:11` leaves with its files; `:104` becomes «# The seed (seed/linux): byte for byte, the generations compare it.»; `seed/** -text` stays |

## 5. `seed/README.md`, whole

```markdown
# seed/ — the C snapshot that starts a self-build

`seed/linux/lmx.c` is the C of generation 2 of the last accepted self-build of the kernel, for Linux LP64. With it
and a C compiler a clean clone builds the kernel's tool; the tool then translates the sources of `src/`, and what it
writes is this file again.

    sh tools/build_from_seed.sh          # in WSL Ubuntu; exit 0 and «SEED REPRODUCES ITSELF»

The script compiles the seed, runs the tool on `src/`, compares its product with the seed byte for byte, compiles
that product and does it once more. It needs no `build/`, no Python and nothing of a former line.

The C compiler is `$CC` (`tcc` where it is not named). The project's checks use TinyCC 0.9.27, the package
`tcc 0.9.27+git20200814.62c30a4a-1` of Ubuntu jammy, unpacked without installing:

    apt-get download tcc
    dpkg-deb -x tcc_0.9.27+git20200814.62c30a4a-1_amd64.deb ~/.local/opt/lmx-tcc-jammy/root

The seed is refreshed after every accepted full self-build on WSL, in one commit with `src/`
([rule](../AGENT_RULES.md#full-builds-on-wsl)). A seed for another target comes when the target is a field of the
recipe.
```

**D.** The file says «the C» alone. If the removal comes before Coder's imprint by the author's answer A, the first
sentence names two files, `lmx.c` and the text of the kernel's graph `lmx.lmx` beside it, and the rest holds.

## 6. Documents that only tell history

No sentence of theirs is rewritten. A link into a removed tree becomes plain text (the path stays as written, the
brackets and the address go): `to_codex.md` (79 lines), `to_openrouter.md:26`, `to_sol.archive-2026-12-03.md`,
`from_*.md`, `work_status.md`, `about_current_step.md`, `next_core_tasks_*.md`, `optimization_*.md`,
`plan_critical_*.md`, `HISTORY_REWRITE_PLAN_2026-12.md`, the notes under `dev/` and `design/`, `steps/`,
`docs/short/macos-self-build.md` (it instructs for the former line on macOS: marked at its head «прежняя линия,
удалена `<DATE>`», nothing else), the reviews under `docs/spec/reviews/` and `docs/spec/validation/`. `LMX_blog/` is
not touched at all. `work_plan.md` is the lead's: proofs 5 and 8 shown, the queue of 14 December without the
mirrors.

`tools/check_docs.py` on the commit names every link that still breaks; the list of this section is by search and
may miss one.

## 7. For the lead

1. The window and the permit of the former producers (`AGENTS.md:67`, `AGENT_RULES.md:288-293`,
   `tools/lmx_dev/README.md:95-98`): do they guard anything after the removal? I did not trace it.
2. `to_fable2_fast_build.md` keeps its name and its s5 sections as history under one new section. A new file with a
   plain name would be cleaner; `AGENTS.md:55` calls this one «the mandatory component build policy», so I kept it.
3. The two **D** of the head: the seed as the C alone, and `src/` by components. Both wordings assume them done.
