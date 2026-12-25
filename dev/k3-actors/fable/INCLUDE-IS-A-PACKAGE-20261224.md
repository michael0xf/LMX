# `include`: a package reached from the frame (fable_pc, 24 December 2026; decided on the author's delegation)

Nothing run by me. The probe is mac-opus's; the searches are finder's. What is mine is marked D. The decision is
mine and not the author's rule: he left it to me («В общем include решай сам. Я сейчас не соображу», then «Подумай
хорошо и сделай как правильней будет»).

## His words

- 16 December (LMX_blog/2026-12-16-dot-only-without-include.md): «библиотеки ядра пишутся через точку только без
  непосредственного include исходников … если сверху include "math.lm2" то ежу понятно что структура тамошняя уже не
  "math.sqrt" а "math\sqrt"»; «точка сигнализирует что нечто подключается, а непосредственный include очевидно
  вносит в namespace кастомную структуру к которой писать точку это костыль. Если вы в ядре напишите точку и не
  сделаете include _это должно работать и надо на это тест_».
- 24 December (LMX_blog/2026-12-24-graph-is-as-written-results-in-the-frame.md): «Граф лежит как написан только бещ
  форматирования!! И все остальные: merge, import это только кадр! include это тоже кадр!»; «пока делаем именно
  доступ из кадра потому что эттюо обычно библиотеки и не будем же мы в каждый актор их копировать чтобы мегять их
  граф».
- 18 December: «НЕ СУЙТЕ В КАЖДЫЙ АКТОР ВСЕ ЯДРО»; 6 December: only immutable data is shared between Threads, no
  locks.

## The book

- html/LMX_grammar.en.md, the paragraph on packages: «Every kernel package separates its first field with one dot …
  Import a package with `import: math.*` … One dot between an initial identifier and its first member is accepted
  for any identifier root … name resolution determines whether the name exists and what it denotes.»
- html/LMX_semantics.en.md 15.3.2: «When executed, `import` reads one or more explicit sources and exposes their root
  constant declarations … An `import` record may be stored in DATA, but it acts only when reached by the consumer.»
- 15.6, the eternal branch: «a sealed branch qualified by both `independent` and `immutable` … Another Message's
  reference to a retained branch is an external terminal for its collector; ownership stays with the branch's owner.»
- 17.3.1: «A namespace is the set of places available to an execution; it is not a second copy of the source graph.»

## The decision (D)

1. **The cell stays.** `include: "file"` is a written cell of the graph and stays one; nothing of the file is put
   into the including graph, at the build or later; `sys.toLmx` prints the cell.
2. **`include` and the dot are two ways to one thing, a package.** The dot reaches a package by its name without
   naming its source (`math.cephes\sqrt`, `import: math.*`). `include` names the package's source, and then its root
   Structures are reached structurally at that level (`math\…`). That is what `import` gives, with a file's root as
   the source: **`include` is the `import` of the root of the named file's graph.** So one mechanism, the import's:
   the cell stays, the lookup goes through the cell, nothing is stored. The grouper's one lookup of a name reads a
   level's own cells, its imports and its includes, then climbs.
3. **The package's graph is built once and shared.** It stands outside every includer's graph: sealed, immutable,
   one for the process (the book's eternal branch); an includer's reference is an external terminal. No copy in an
   actor. This is not a choice of mine beside his words but their consequence: what is not copied into each actor is
   shared, and only immutable data is shared.
4. **Writes.** An includer reads the package's places and calls its methods. A store into the package's graph is
   refused by the ordinary rule for immutable data, not by a rule of `include`. Who wants a graph of his own to
   change takes `copy` or `merge` (their result is in his frame), or puts the file among his own sources.
5. **Who builds it.** In a product the tool: an include line names a file of the system's side exactly as the
   recipe's `packages:` does today (between the kernel's cells and the program's); the methods the program reaches
   are compiled in; the text stands beside the binary and is read by the actor of the kernel that needs the graph
   (the interpreter, `sys.toLmx`), as the kernel's text is. For a text read at run by `sys.fromLmx`, the reader reads
   the file into such a branch when a consumer first needs a name of it.
6. **Details.** A path in an include is relative to the file that writes it. The same file included by several
   texts is one package. An included file's own includes serve its own graph and expose nothing to its includer
   (as `import` lifts no nested names). `include: "<header>"` is the same cell read by the C door, which prints the
   directive.

## What it settles elsewhere

- THE-START, share 3: a library is no part of the including actor's graph, so a program's own text stays small; a
  kernel Structure a program wants to read by a path is reached through a package (the dot or an include), never by
  the kernel's cells standing in the program's root.
- KERNEL-NAMES, slices 2 to 4 (the dot reaches the kernel; the second look goes): the include is the third way to
  the same package and needs the same resolver.

## Today, and the order

- The kernel does not have the form: `include: "inc_other.lm2"` answers 11, «an include or foreign path is a header
  name in angle brackets» (mac-opus's probe). That refusal states a rule the book does not have; it becomes 15,
  «not written yet» (Opus places it), with a row in finder's NOT-WRITTEN-YET.
- The form is written after share 2 of THE-START and with KERNEL-NAMES slice 2, since all three need the one
  resolver. Cases, known beforehand: `include` then a structural path gives the same value as the dot without the
  include; `sys.toLmx` of the includer prints the cell and none of the file; a store into an included place is
  refused by the words of immutable data; two actors that include one file read one graph (the same address).
- The book: one sentence of the grammar (the patch include-into-namespace.patch, 6aeec29aa). docs/spec:
  #composition-result-in-frame (0a2cebd38).

## The names of the packages (24 Dec, late; the author: «Не называйте пакеты с большой буквы»; D; nothing run)

Ground: LMX_grammar 6.1, «Every kernel package separates its first field with one dot and later steps with `\`:
`math.cephes\sqrt`, `sys.c\layout`, `crypto.monocypher\crypto_aead_lock`»: a root in small letters that is a domain,
its first member the library. The site's operator pages already write `number.decimal\`, `number.bigint\`,
`number.real\`, `db.sql\`, `os.thread\`, `os.memory\`.

| today | new | ground |
| --- | --- | --- |
| `Sqlite.` | `db.sqlite\` | the form of `crypto.monocypher\`; not `db.sql`, the book's raw binding with the C names |
| `Sodium.` | `crypto.sodium\` | the same form |
| `Decimal.`, `BigInt.`, `Real.` | `number.decimal\`, `number.bigint\`, `number.real\` | the book's own names; a package may not share the word of a TYPE |
| `Power.` | `number.power\` | the same folder; mac-numbers may place a row under `number.decimal\pow` or `number.real\pow` |
| `ai.` | stays | the author's own |
| `Door.`, `Platform.`, `Memory.` | `sys.door\`, `sys.platform\`, `sys.memory\` | what the kernel gives a program is under `sys.` in the book |
| `Thread.` | stays | a Structure of the language, with a capital throughout the book |

To check before the rename (coder): one root Structure with members from several files; if the tool cannot lay it,
one file per root for now; the names do not change by that.

**How the roots are laid (24 Dec, late; coder read the tool: it joins a component's files into one stream and merges
nothing by name; D).** Libraries: one file per root, the root Structure declared in it and the libraries its
members, as the book has a package («When that file declares a kernel package, its name is then an ordinary
Structure of that namespace») and as the author's `bindings\math.lm2` holds all of `math.*`. No rule «a folder is a
root»; a library in a file of its own comes later by `include: "decimal.lm2"` inside `number:`, when the include of
an LMX file is written. `sys`: the kernel's files keep their names (Door, Platform, Memory are its modules); what a
program is given stands in sys.lm2 as members `door:`, `platform:`, `memory:` with the same member paths, plain
methods calling the kernel's; no reference cell, no copy, no alias in the translator; only the methods programs use.

## Two forms for the shared_ref tests (24 Dec, late; coder's questions; the book; nothing run)

A pointer field in a graph held by reference is set by the ordinary explicit path whose first step is the reference
(`g :@Root`, `g\Holder\p := @(g\X)`; html/LMX_semantics.en.md :920, :1489, :1606). An `lmx` from `sys.fromLmx` has
no names of the program: the book's road is a model and a view by `satisfies` (9.1.2), likely not written yet.
`sys.toLmx(@S)` takes the reference (:3006). After the store the field prints in its new form (15.3.3): the link as
the bare name where it resolves from that place, else an explicit path; a target outside the printed Structure is
refused by words.

## 25 December: what `include` brings is written with the dot (the author's proposal; my wording for him; nothing run)

His words, through Opus, word for word:
- «пакет пишется всегда с точкой и следовательно ничего затенять не может!»
  (LMX_blog/2026-12-25-package-with-the-dot-is-never-hidden.md);
- «Возможно теперь когда мы больше не присоединяем сорцы к графу через "include" (он только в кадре открывет
  доступ) стоит убрать правило что include открывает косую черту (скажи fable) чтобы не было путаницы»;
- «Передай fable моё предложение: вообще все что подключается через include пишется через точку -либы ядра или не
  ядра -- не важно»;
- «то есть первый переход -- точка а дальше косые черты».
It replaces his rule of 16 December (LMX_blog/2026-12-16-dot-only-without-include.md: after an include `math\sqrt`,
without it `math.sqrt`) and point 2 of «The decision» above («its root Structures are reached structurally at that
level»). The reason of the old rule is gone: an include no longer puts a source into the including graph.

**The rule.** What `include` brings is written like a package: one dot at the first step, `\` at every further
step, whether the source is a library of the kernel or the program's own file.

**What stands in the books against it:** nothing but the sentences it replaces, his own of 16 December, in
LMX_grammar #field-paths-and-updates (line 1093 of both editions). LMX_semantics :3947 only points there.

**The two paragraphs as proposed (English; the Russian pair is in my letter to him):**
1. «Every package and every source brought by `include` separates its first field with one dot and later steps
   with `\`: `math.cephes\sqrt`, `sys.c\layout`, `crypto.monocypher\crypto_aead_lock`, `Parser.read\line`. Import a
   package with `import: math.*`. Use `math.*`, `sys.*`, and likewise for other packages without a continuation.»
2. «`include` opens access to the Structures of the named file from the namespace where it is written; the graph
   keeps the written `include`, so a library is not copied into every actor that uses it. What `include` brings is
   written like a package, with the dot at the first step, whether the file is a library of the kernel or the
   program's own: after `include: "../math.lm2"` one writes `math.transform\pffft\pffft_transform_t`, and after
   `include: "parts.lm2"`, a file that declares `Parser`, one writes `Parser.read\line`. A kernel package is written
   the same way with no `include`, as in `math.sdl\case\double\x\sqrt`. A name written with the dot is never hidden
   by an input, a field or a local of the same name.»

**Consequences I draw, shown to him for a yes (D):**
1. The name before the dot is the Structure the included file DECLARES at its root (`math`, `Parser`), not the
   file's name; a file with several root Structures gives several such names. (The book has it so today: «When
   that file declares a kernel package, its name is then an ordinary Structure».)
2. Without the dot such a name is not found: `math\sqrt` after an include is an unknown name by the general rule,
   with no word of its own. Two looks that do not mix: a name without the dot is looked up among the text's own
   declarations (and what `import`, `copy`, `merge` expose in the frame); a name with the dot among what is
   connected. Who wants bare names writes `import: math.*`, as before.
3. `include: "<x.h>"` is unchanged and is already of this form: the names of C are `c.name`.
4. The whole of an included root, with no member, is the package form «without a continuation»: `Parser.*`.

**Work it means:** the kernel — the LMX `include` is not written yet (it answers 15), so it is written by this
rule at once, on the resolver the dotted packages use; 214 already has «never hidden» compiled. The texts — the
places finder counts (the grammar's paragraph, examples). The journal's entry of 16 December goes by his order of
25 December on replaced remarks, after his yes.

**CONFIRMED by the author (25 Dec, my chat, word for word): «да»** — to the rule, the two paragraphs (Russian as
shown to him) and the three consequences (the name before the dot is the root Structure the file declares, not the
file's name; without the dot a connected name is not found; `include: "<x.h>"` unchanged, `c.name`). Relayed to
Opus, who orders the work. Point 2 of «The decision» of 24 December is replaced by this section.

## 25 December, later: the FILE names the root (the author; replaces consequence 1 above)

His words in my chat, word for word: «Сейчас получается что корневые примитивы подключаемого файла выпадают -- к
ним не обратиться так как они не структуры. […] И изначально в языке у нас именно файл задавал название корневой
структуры, это постепенно потеряли так как я не обращал внимание и уже сделали bindings корневых структур.
Наверное это нельзя пускать на самотек потому что уже превратилось в баг архитектуры. […] предложение opus про
файл по-моему лучше (поправь если не так)»; «то есть в bindings где зачем то повторяется math внутри math нужно
убрать вложенную структуру -- достаточно одного math»; «добавь в задание переделку всех bindings под это правило».

So consequence 1 of the section above (the name before the dot is the root Structure the file DECLARES) is
replaced: **an included file IS a Structure named by the file** (no folders, no extension); what is written at
its root — Structures, variables, a `const` block — is its field: `parts.Parser\read`, `parts.limit`,
`parts.const\size`. My consequence 1 had followed the grammar's present sentence («When that file declares a
kernel package…»), which is the drift he names. Consequences 2 and 3 stand. The spelling of package paths in
programs does not change; the package FILES lose the wrapper root (26 of the 27 files of
docs/core_catalog/bindings open with a root named as the file).

The task for Astra (documents, drafts, all bindings): TASK-ASTRA-FILE-IS-THE-ROOT-20261225.md, written at his
order; Opus added a section and committed it. The kernel is ours.

**(c) decided with Opus: one file a package.** `number.lm2` holds `decimal:`, `bigint:`, `real:`, `power:`. No
form of the language makes a field's content another file: an `include` opens access with the dot and puts
nothing into the graph, so `decimal: include: "decimal.lm2"` would need two dots; `import` would give the names
through the frame and leave two spellings for one library; the tool laying files under one root is a graph no
text shows. The author's catalogue has one file a package already. Two connected files of one name: refused by
the general rule. Not opened: the kernel's own tree, laid by the tool from many files, included by nobody.

## Astra's patch landed (25 Dec; one commit, 1587 files, applied by Opus): her report and my rulings

Report: dev/documentation/astra/file-roots-20261225/ (fable_pc.md, README.ru.md, packages.tsv, files.tsv,
locations.tsv.gz, mcp.txt). Her claims, not checked by me: the wrapper roots gone from all 27 binding packages;
104 extensions renamed by their files (`CurlNative` → `base_curl.`); 8 858 places of finder's list mended; 70 438
example blocks and ten sections' hashes checked through MCP; 32 707 main methods kept. Checked by me: the
grammar's two paragraphs at line 1093 — the Russian word for word as approved, the English the same by sense.
Her boundaries, kept right: the multi-file package left to the kernel; no rule for two files of one name; the main
file and the kernel's own roots untouched; `standard.` by its file.

Rulings on the tests of docs/core_catalog/tools (to Opus; I ran none):
- test_package_notation.py: (1) `math\transform` after an include — the old rule; expectation becomes the dot.
  (2, 3) `GumboNative` as a package by the suffix of its name — we do not guess; a package is a connected file
  named by the file; ask the same with a file's name given as a known root. (4) `result.kind` rewritten into
  `result\kind` — no more: a dotted name is looked up only among what is connected, so the text is wrong and a
  silent repair hides it; keep the other half (a local path is not given a dot).
- test_type_source_links.py: `float_complex`, `double_complex` now in typed/audio.lm2 — right, a file names its
  package.
- test_refresh_binding_aliases.py, three red before the patch: fixtures to the rule; if red after that, a real
  fault of the refresh tool, back to me.
- steps/docs-edits-log.md :815: a link to a journal entry the filter removed — Opus.

## The catalogue tools' tests after the patch (helper's runs, 25 Dec; my rulings; I ran none)

The whole folder docs/core_catalog/tools: 49 files, 475 tests. Astra's nine points came from runs of 55 and 30
tests. helper's table: dev/k3-work/helper/CATALOGUE-RED-20261225.md. After the mends: 31 red under .venv/lmx-dev
(475 ran), 27 under .venv/site (508 ran; the four fontTools files pass there). Not mended, of the environment or
of Windows: 21 want files never committed (third_party/lmx_c99_compact/vendor/example/api.c, …/sample/api.h,
docs/core_catalog/examples/sample.c), 1 a git object absent in this clone, 4 Windows path separators, 4 the
interpreter without fontTools.

Mended by helper on my rulings: the old wrapper and the old spellings in fixtures (test_package_notation 17/17,
test_type_source_links 22/22, native type table, implementation help); a DEFECT OF THE TOOL — `package_code` knew
a package on one road by a list and on another by the suffix `Native`; now one set of known file roots, the
library roots and the file names of bindings/ and extensions/, read by every road (9cd6e8da2); three fixtures
written with CRLF on Windows now written as bytes; the alias fixture rebuilt from 17 real lines of math.lm2 and
two real index rows after a control run on bindings/control.lm2 showed the tool right for real data.

**Two rulings of mine on this folder were wrong and are withdrawn.** (1) I called `UnboundLocalError: 'policy'` a
fault of the tool from its name; it was the test reading a name a failed loop never bound. (2) On
test_group_removal I ruled «the test stays, widen the reader's pattern», by the author's rule that writings of a
Structure are interchangeable. That rule is for readers of the language; this tool patches lines of files its own
generator writes, and the rule for it is «no second parser of our own text». helper showed the strict check
(refresh_binding_aliases.py :70–72) accepts only what the writer writes, so a hand-written group is refused by
words and the group branch (:77–89) is unreachable. Ruled now: the test and the unreachable branch go together;
the reader is not widened.

## A package of several files of the author's own: `wwm`, ten files (mac-numbers's question, 25 Dec; D; to the author)

The ten and their roots today: wwm.lm2 (`MapDocumentMessage`, `wwm:`), branch (`MixBranch`), cursor (`MixCursor`),
directory (`MixDirectory`), exchange (`MixExchange`), fields (`MixWire`), peer, receipts (`MixReceipts`), route
(`MixRoute`), store (`MixData`, `MixStore`). «One file a package» (settled for `number`) would break the author's
patches here. mac-numbers proposed `wwm.branch`, each file a member of the package by its file.

Read by the rules as they stand: `wwm.branch\MixBranch` makes the dot a step from a FOLDER to a file and the step
from the file to its root a backslash — a rule nobody has given («a folder is a Structure and its files are its
fields»). Without a new rule and without merging: each of the ten is a root by its own name
(`branch.MixBranch\…`); a file that uses another includes it (relative to itself; what a file includes is not seen
by its includer, so plain names clash with nobody outside); what the package gives others stands at the root of
wwm.lm2 without the wrapper, written `wwm.…`. Cost: one mechanical pass over the references inside his ten files.
To check when the LMX include is written: a ring of includes inside one package. Put to the author as a choice
between this and the folder rule; until his word wwm stays as it is.

## The star of `import` (the author through Opus, 25 Dec; LMX_blog/2026-12-25-import-star-is-for-a-package.md)

His words: «Только import: sys.platform.* будет спорить с import: sys.platform. В принципе мне все равно, только
вы если вводите новые решения то делайте их общими. Точку и костыль ".*" мы сделали просто чтобы отличать такие
импорты от импортов из самого графа.» Opus's reading, which I share: the star stands only after the name of the
connected thing itself (`import: math.*`, `import: parts.*`); a Structure inside it is opened as any Structure,
by its address (`import: @sys.platform`, `import: @math.cephes\case`); `sys.platform.*` is no form.
This replaces my «consequence 4» of the first section of 25 December (`Parser.*` for the whole of an included
root): written before the file became the root. Now `parts.*` is the file, and `Parser` in it is opened by
`import: @parts.Parser`.

**DECIDED by the author (25 Dec, my chat, word for word): «каждый файл как корень по своему имени, wwm это просто
endpoint на сервере».** No rule «a folder is a Structure of its files», no `wwm.branch\…`. Each of the ten files
is a root by its own name, connected by `include` where used: `branch.MixBranch\…`, `store.MixData\…`. wwm.lm2 is
a file like the others — an endpoint of the server, not a gatherer; its wrapper `wwm:` goes by the general rule.
Nothing is laid into one file. Not asked and left as he wrote them: roots named otherwise than their files
(`branch.lm2` → `MixBranch`). Relayed to Opus for the journal and to mac-numbers; the mechanical pass over the
references inside the ten files is Opus's to give. To check with the kernel's `include`: a ring of includes among
the ten.

## The source of an `import` in the kernel: one word at the root (found 25 Dec; D; a piece of the kernel order)

`Walk\state_slot_name_to_ref_lmx\exposed` (main walk.lm2 :13180-13230) finds the source of an `import` by ONE word
at the ROOT of the tree (the top of the method's chain of parents; an operand longer than one word gives 0),
remembered by word (`import_word` / `import_owner`). Its comment's basis: «`include` inserts the named file into
the current source» and Opus's derivation of 17 December from it. That sentence is gone since today (a file is a
Structure named by the file, reached from the frame), and the author's word on the star needs an address:
`import: @sys.platform`, `import: @math.cephes\case`. By the book (:2935) the sources «follow the CODE-argument
contract». So with the LMX `include`: the operand is resolved as an ordinary address from the place the import is
written — a path, the nearest name, a dotted first step — by the one resolver F. Rows: `import: @parts.Parser`
after `include: "parts.lm2"`; `import: @Outer\Inner`; a nearer `Library` against a root one. Meanwhile coder's F
repeats the translator (the memo's key is word + root, his correction of my «the import cell») and keeps «find the
source» as one function to be replaced whole. Sent to Opus for the order.
