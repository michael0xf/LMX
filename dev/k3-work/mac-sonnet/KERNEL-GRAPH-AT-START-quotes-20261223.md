# KERNEL-GRAPH-AT-START against the author's sentences: the quote of section 8 is not in the blog; no sentence gives a size (mac-sonnet, 23 December 2026)

**B** = a fenced quote of his in `LMX_blog/`. **R** = from the journal removed on 2 December (`git show 3324c44b8^:LMX_blog/<file>`).

## Your quotes, checked

- Sentences 1-5 and the quote of section 7 are in their entries (20, 21, 23 December); «—» stands where he typed «--».
- The head's «Есть только чистый граф в памяти!!! НИКАКИХ…»: B 2026-12-23-one-clean-graph-no-start-part.md:12, with the marks cut.
- **Section 8, «В памяти должна почявит копия тогографа … пропуски???» is in no blog entry** (`git grep`: only your page). It needs an entry.

## (1) Which part is the imprint, and what is raised after

- B 2026-12-20-kernel-graph-built-by-commands.md:22 «Применяется ограниченно, в ядре только длязапуска самого бинарника ядра -- ровно для той части ядра которая требуется как Си-отпечаток для переноса на другие платформы и последующей самодосборки.»
- B same :16 «… просто доп тулза и ее применение естественно ограничивается  кроссплатформенной базы ядра (и далее кто хочет может ее использовать, …)»
- B same :6 «Главное чтобы такой граф был единственным в соответствующем L3 Thread _и потом печатался toLmx для полной самосборки из fromLmx_»
- B 2026-12-21-imprint-carries-the-minimal-part.md:6-7 «По вопросу какая часть -- _минимально необходимая для развертывания на новой платформе_, мое интуитивное мнение что это та же самая част которая необходима для старта бинарника»
- B 2026-12-22-tolmx-prints-what-the-kernel-holds.md:8 «"sys.toLmx` сразу после запуска печатает только её, и собрать из этого текста всё ядро нельзя." -- нк размеетсятолько ее печатает , а почему он еще википедию не печатает? Для какой цели ему печатать еще и то что уже напечатано????» (his answer accepts that the running kernel holds only the part)
- B 2026-12-23-one-clean-graph-no-start-part.md:12 «ЧТО ТАКОЕ СТАРТОВАЯ ЧАСТЬ????!!!!!  Есть только чистый граф в памяти!!!!!!!!!1 НИКАКИХ ТЕНЕВЫХ И СТАРТОВЫХ ЧАСТЕЙ!!!!!!!!!!!!!!!!!»

No sentence of his says the part is cut by modules, or names what it consists of. Your section 2 is yours.

## (2) The binary reading its own text at the start (your section 3)

No sentence of his is about the state until the commands exist. What he said on the text road:
- B 2026-12-20-kernel-graph-built-by-commands.md:6 — said when the proposal was to read the kernel's text by `sys.fromLmx` at each start (the entry's context line): «… вы имеете полное право написать методы которые печатают Си команды для создавния такого графа в памяти без парсинга LMX.» It is worded as a right.
- B same :28 «Это просто тулза на LMX которая в откомпилированном состоянии _СТРОИТ ГРАФ В ПАМЯТИ БЕЗ ПАРСИНГА_!!!!»
- B 2026-12-20-graph-is-built-before-native-code.md:6 «Парсер должен один раз строить чистый граф перед запуском нативного кода» (of programs)
- B 2026-12-20-base-and-superstructure.md:6 «разумеется, статическая копия графа это и есть сам LMX который нао чем-то из ядра развернуть»
- B 2026-12-16-graph-is-data-not-code.md:8, about a former chain that printed code building the graph node by node at start (the entry's context): «обратите врнимание что вот этой хренью страдать ни в коем случае нельзя. Я очень ясно описал архитектуру.» The commands he allows on 20 December are later.

## (3) Size of the seed or of the commands

I found no sentence of his with a size or a limit of size. Neighbouring:
- B 2026-12-20-kernel-graph-built-by-commands.md:34 «что значит это фраза? Я не вводил ограничение на число генерируемых Си функций из метода LMX»
- «минимально необходимая» (21 December, above). The question he answered showed sizes: `q/imprint-graph-and-squares-20261221.md` (31 cells and 1.65 MB of C; the whole graph about 16 MB; C with the text beside). His words name the part, not a number.

## Also on the imprint, older (R) and the book

- R 2026-11-17.md:107 «То есть а сам этот си-отпечаток делается транслятором по пути L3L2->L1->Си перед компиляцией бинарника.» (cut after this)
- B 2026-12-17-graph-and-expressions-without-translation.md:18 «… инзначальный бинарник ядра на новой платформе собирается из отпечатка генерируемого Си»
- `html/LMX_semantics.en.md` has no passage on the imprint or the seed; :3376 says of the binary «there is no permanent global root pointer or static C mirror of the program data.»
