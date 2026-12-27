# The parameters of a command line are LMX; the start and the exit are two Messages (27 December 2026)

D, mine, for plan item 42; asked by Opus in three letters of this morning. What I read and what I ran stands in the
last section. Nothing here is built.

## His words (27 December, through Opus)

- «все параметры, поставляемые из командных строк, надо будет тоже переделать на lmx, то есть буквально сразу парсер
  запускаться должен даже на параметры. Прикинул — никаких запрещённых символов в грамматике вроде нет, а те, что
  есть, не важны».
- «Надо эту часть максимально в общем виде элегантно обыграть — экзекутор-заглушка поднимает актор и бросает ему
  Message. Кстати, тут появляется и переделка кода выхода. Пускай код выхода будет как сейчас, но логичней всего
  сменить ему message — это будет обратный message в заглушку.»
- «Минимальную программу надо оставить с дефолтными дырами — входящий не обрабатывает, финальный не посылает. Success
  у неё случается (это у нас общий флаг), и экзекутор уже сам, опираясь на это, возвращает принятый в его системе
  код.»
- Of the order: «последнюю переделку с аргументами-lmx, разумеется, делайте уже на переписанных в lmx скриптах».

Earlier: 18 December, «аргументы запуска — тоже LMX»; 26 December, of the root's last expression as the exit value,
«это вообще старая фраза и не важна. Делайте в максимально общем виде без костылей. Можете так оставить если
хотите — заглушка-экзекутор должна же откуда-то брать код выхода».

Decision in force: [docs/DECISIONS.md#launch-and-exit-are-messages](../../../docs/DECISIONS.md#launch-and-exit-are-messages).
The book, 17.1, already says it (Opus, b037c465c and 8566b45fd); the kernel still keeps the words in a record of
its own (`kernel/stub.lm2`, the slot `launch`).

## 1. The text

The words of the command line after the program's name, joined by one blank, in their order, are one LMX document.
The reader that reads every other text reads it, at the start. There is no second grammar and no syntax of options.

- «The words» are what the system hands to a program. On Windows they are the words of the MS C runtime's split,
  which the start makes already (`stub.lm2:330`). The raw Windows line is NOT taken: every caller but a person typing
  in `cmd` builds that line out of words by the same convention, so the words are the one thing all callers agree on.
- A word that carries line breaks keeps them, and the document then has several lines.
- The name of the program is not part of the text.

**What a program sees** is the graph of that text: the fields of its root, in order. For
`check recipe.lm2 out: "build"` they are the name `check`, the name `recipe.lm2` (a dot inside a word is part of the
name, grammar 1.2) and the Frame `out` with one text. A positional parameter is read by its place, a named one by a
path: `parameters\out`.

**Several named parameters on one line are separated by `;`.** A short Frame takes the rest of its line (grammar
2.1), and «If a short Frame is open at the current depth, a semicolon closes it» (2.3). So `out: build; jobs: 8` is
two fields, and `out: build jobs: 8` puts `jobs` INSIDE `out`. The reader accepts both; a program would find no
`jobs` in the second. This is the commonest slip to expect.

## 2. What the reader accepts, and what it refuses

Checked by the kernel's reader (`lmx-dev` `check_file`, phase `syntax`, producer «kernel-3 reader»), one text per
file in `launch-text-227/` beside this page. The check says accepted or refused; what graph an accepted text gives
I say by the grammar and did not run.

| Text | Reader | What it is |
| --- | --- | --- |
| `recipe.lm2 out: "build"` | accepted | a name and a field |
| `recipe.lm2 out: build; jobs: 8` | accepted | a name and two fields |
| `recipe.lm2 out: build jobs: 8` | accepted | `jobs` lies inside `out` |
| `offer 192.168.1.20` | accepted | the address stays one field, as written (grammar 1.3) |
| `out(build) jobs(8)`, `out := build jobs := 8`, `name: "a b" list: (1 2 3)` | accepted | other writings of LMX |
| `src/app.lmx`, `/opt/apps/LMX/a.lmx`, `./a.lmx` | REFUSED, columns 4, 1, 2: «an expression that the rules of the operations refuse» | `/` is a sign of an operation |
| `build-dir`, `offer-agent 127.0.0.1` | REFUSED, column 6, the same words | `a-b` is an error (grammar 3.2) |
| `key=value`, `*.lmx` | REFUSED, columns 4 and 1, the same words | signs of operations |
| `https://example.org/x?a=1&b=2` | REFUSED, column 7: «`//` is no operator of LMX» | |
| `out: "build` | REFUSED, column 12: «an unescaped line break before the closing quote» | |
| `list: (1 2` | REFUSED, column 7: «unclosed parenthesized form» | |
| `--jobs 8`, `-o out` | accepted | NOT options: a decrement of `jobs`, a minus of `o` |
| `C:\work\a.lmx` | accepted | NOT a path of the disk: a Frame `C` that holds an LMX path of two steps |
| `"C:\work\a.lmx"` | accepted | NOT that path: ordinary quotes follow C99, `\a` is the bell |
| `'''C:\work\a.lmx'''`, `"""C:\work\my file.lmx"""`, `"C:\\work\\a.lmx"`, `"/opt/apps/LMX/a.lmx"` | accepted | a text with the path in it |

**So his estimate holds for names, numbers, dots, colons and quotes, and does not hold for file paths.** A path
with `/`, a name with `-`, `key=value` and `*` are refused when written bare; a Windows path written bare, or in
ordinary quotes, is accepted and means something else. On a command line a path is a TEXT, as it is in a recipe
and in `include:`.

**The form of a path:** a text in three quotes, `'''C:\work\a.lmx'''` or `"""…"""`. Inside them «A backslash is an
ordinary character» (grammar 1.4.2), so a Windows path and a POSIX path are written alike. Ordinary quotes serve
where the path has no backslash.

**One thing asked of the reader (D).** The book says ordinary quotes «follow C99, including … escapes». C99 has a
closed list of escapes, and `\w` is not in it; the reader accepts `"C:\work\a.lmx"`. An escape that C99 does not
define should be refused with its column: that catches the commonest Windows slip at the place where it is made.
What the reader yields for `\w` today I did not check; the owner of the reader looks first.

## 3. A path on a command line, and what the shell takes before us

**The shortest writing of a path (asked by Opus; tried on this machine, see the last section).**

In a text that no shell touches — a recipe, a file of parameters — a path is written in ordinary quotes with `/`:
`"src/app.lmx"`, `"C:/work/a.lmx"`. That is the shortest form the grammar has, and `/` is read by Windows too.

On a command line that form cannot be the one advice, because the three shells do not agree on how double quotes
are kept. What a program received, word for word:

| Typed | Git Bash (the rules of `sh`) | Windows PowerShell 5.1 | cmd |
| --- | --- | --- | --- |
| `tool "src/app.lmx"` | `src/app.lmx` | `src/app.lmx` | `src/app.lmx` |
| `tool '"src/app.lmx"'` | `"src/app.lmx"` | `src/app.lmx` | `'src/app.lmx'` |
| `tool \"src/app.lmx\"` | `"src/app.lmx"` | as `'\"src/app.lmx\"'`: `"src/app.lmx"` | `"src/app.lmx"` |
| `tool '''src/app.lmx'''` | `src/app.lmx` | `'src/app.lmx'` | `'''src/app.lmx'''` |
| `tool "'''src/app.lmx'''"` | `'''src/app.lmx'''` | `'''src/app.lmx'''` | `'''src/app.lmx'''` |

Only the last line gives the reader a text in all three. **So the advice for a person is one: a path in three
single quotes, and the whole in double quotes,** `tool "'''src/app.lmx'''"`. The same holds for the whole text of
the parameters:

    tool "check '''src/app.lmx''' out: '''build-dir'''; jobs: 8"

It came through whole in all three, with a blank in a path too (`"'''C:\work\my file.lmx'''"`). It works because
LMX has two kinds of quotes for a raw text, and none of the three shells takes a single quote that stands inside
double quotes. A backslash needs no care there, except in `sh`, where `\\` inside double quotes becomes one (a path
`\\server\share` is typed with four).

Shorter, for one shell only:

    sh:    tool '"src/app.lmx"'                     tool 'check "src/app.lmx" out: "build-dir"; jobs: 8'
    cmd:   tool '''src/app.lmx'''                   tool check '''src/app.lmx''' out: '''build-dir'''; jobs: 8

In Windows PowerShell 5.1 the `sh` line loses every double quote (`check src/app.lmx out: build-dir; jobs: 8`
arrived), so PowerShell has no shorter form than the common one.

**When nothing needs quoting, nothing is quoted:** `tool check recipe.lm2`, `mix offer 192.168.1.20`,
`tool recipe.lm2 out: build`. Names with dots, numbers and one named field at the end pass every shell bare.

**What else a shell takes.** The first three lines were tried; the rest is what I know of the shells.

| Written | sh, bash, zsh | PowerShell | cmd |
| --- | --- | --- | --- |
| `name: "a b"` | the quotes go: words `name:` and `a b`, read by us as two names | the same | the same (the C runtime's split removes them) |
| `S\x` | the backslash goes: `Sx` | passes | passes |
| `a, b` | passes | PowerShell makes a list: the comma is lost | passes |
| `a; b` | `;` ends the command | `;` ends the command | passes |
| `a & b`, `a | b`, `a > b` | operators | operators | operators (inside `"…"` they pass) |
| `*.lmx` | replaced by file names | passes | passes |
| `f(a b)` | a syntax error | a subexpression | passes |
| `$name`, a backtick | substituted | substituted | pass |
| `%NAME%`, `^` | pass | pass | substituted, removed |

**A run of blanks.** The words are joined by ONE blank. A text with a blank in it that the shell did not keep as
one word comes as several words (`'''C:\work\my file.lmx'''` typed bare in cmd came as two) and is joined back
right, but two blanks in a row would come back as one. Inside the shell's double quotes the text is one word and
nothing is lost: one more reason for the common form.

## 4. Several lines, and a file of parameters

One form for both. A file of parameters holds the text one would write on the line, with line breaks where the
line has `;`:

    check
    '''src/app.lmx'''
    out: '''build-dir'''
    jobs: 8

The program reads such a file itself, by `sys.fromLmx` over its text, and gets a graph of the same shape as the one
the start gave it. The kernel has no word that means «read the parameters from this file»: a program that takes
such a file names it by a parameter of its own. The translator's recipe is that already.

## 5. The first Message

The stub raises the root as an actor and throws it one Message. It is today's launch record, with the document
added:

| Field | What it holds | Today |
| --- | --- | --- |
| `words` | the words as the system gave them, the program's name first | `mainArgs` |
| `environment` | the environment of the process | `environment` |
| `text` | the document as it was read | new |
| `parameters` | the graph of the document | new |
| `refused` | in place of `parameters` where the reader refused the text: line, column, words | new |

- **The words stay.** The document is made from them and nothing is lost; a program that hands its parameters on
  to another program (the loader that starts a compiler or Python) needs them as they came.
- **The environment travels in the same Message.** It is launch data of the same kind, and an actor that starts a
  program gives it whichever environment it chooses, in the same place.
- **A refused text does not stop the start (D).** The reader runs at once, as he said; where it refuses, the
  Message carries the refusal, and the program that TAKES its parameters ends with the reader's words. A minimal
  program does not handle the Message at all («входящий не обрабатывает»), so a letter it never reads cannot be
  what stops it. It is also what lets the programs be moved one by one, as the plan says: 29 `sh` and Python
  files call the translator and the other tools with paths that hold `/` (finder's table, below), and a start
  that refused them would stop each of those calls on the day the kernel changed.
  The other way, a refusal at the start before the program runs, I did not take; he may turn this.

**How a program takes it: `receive`,** the form the book has for an actor that takes a letter as data
(operators, «`receive` | Receive messages as data under the selected filter»; semantics 15.11.3: «Receiving a letter
as data does not execute its contents»). The first Message is the first letter of the root's box.

    launch :@ receive()
    out :@ launch\parameters\out

A program that does not call `receive` is unchanged and pays nothing new: the record is built at every start
today, and the document is one short line for the reader.

- `receive` and `send` as forms of a program are owed by the book and are not in the kernel: the walk and the
  interpreter know `post` and `sys.thread` only. The book does not give their call forms beyond «address
  filtering, obtaining all available mail, and its `0` end marker»; the slice that writes them brings the form to
  me first. `receive()` above stands for «the next letter».
- Reading `launch\parameters\out` in compiled code is a step by name through a place whose Structure is known only
  at run: plan item 37. Until that step is in a kernel, compiled programs read parameters by the kernel's own
  methods, as the translator reads its recipe.
- The end of a program that finds `refused` is ordinary: a small method of a library takes the letter and gives
  the graph, or throws a declared failure that carries the line, the column and the reader's words. Uncaught, it
  ends the program as every uncaught failure does. No new exit code.

**The door.** The start compares its first word with `door.answered()` byte by byte today (`stub.lm2:338`). As a
document that word is a Frame like any other (the reader accepts `door.answered() recipe.lm2 out: build`), so the
comparison becomes a look at the first field of the graph, as I wrote on 24 December; who acts on it is the door's
own slice (mac-opus).

## 6. The way back

One rule: **the exit code is the value of the final Message when the program sent one; otherwise the stub answers
by `success` and the root's value.** «As today» in every line:

| How the program ended | `success` | The code |
| --- | --- | --- |
| it sent the stub a final Message and came to its end | 1 | the value in the Message |
| the root came to its end, no Message | 1 | the root's value where it has one (`7` stays 7), else 0 |
| user code set `success` and ended the turn | 1 | 0, as today (`stub.lm2:68`) |
| an uncaught failure | 0 | 16, its words on the error stream, as today (`thread.lm2:539-540`) |
| stopped (`running` is 0) | 0 | as today |
| the start could not begin | — | 70, as today |

- **The final Message is sent by `send` to the supervising parent** and holds one value, the number. It is
  published as every letter is: «A successful boundary publishes them in staging order; a failed boundary discards
  unpublished staging» (15.8.2). So a Message laid in a turn that then fails never reaches the stub, and the
  failure decides. A failure does not travel in the final Message: the book has its road already («A stopped
  failure graph may be transferred to the parent», 15.9).
- **`7` stays 7.** The root's last evaluated expression is the minimal program's way to give a number without a
  Message. He called the phrase old and left it to us; hundreds of acceptance programs answer by it, so it stays.
- **The seam in 15.9.** The book says «only user code sets `success`. The system neither sets it to 1 nor resets it
  to 0». His «Success у неё случается (это у нас общий флаг)» needs the flag to be 1 after a minimal program that
  never touched it. So one case is added to 15.9, beside the plain letter that is there already:

  > For an executing Message, user code sets `success`. The system does so in one case: a Thread that ends because
  > its main algorithm came to its end, with no failure, ends with `success = 1`. The root of a program ends so.
  > The system never resets it to 0, including on failure.

  > Для выполняемого Message `success` устанавливает пользовательский код. Система делает это в одном случае:
  > Thread, который закончился потому, что его основной алгоритм дошёл до конца без отказа, заканчивается с
  > `success = 1`. Так заканчивается корень программы. В 0 система его не сбрасывает, в том числе при отказе.

  It is said of a Thread that ENDS there. A Thread whose algorithm returned and which lives on to answer letters
  (`interpreter_post.lm2:104`, «once it returns there is none») has not ended, and nothing is set for it; setting
  the flag at the return would stop such a Thread, since «`success = 1` is sufficient to stop the Thread at the end
  of the turn».
  This is the one sentence of the book that states a rule and is changed here, by his words.

## 7. A program started by another actor

It gets the same first Message and gives the same answer: `sys.thread` over the program's graph, a Message with
whatever `parameters` and `environment` the starter chooses (built as a graph directly, or from a text by
`sys.fromLmx`), then the child's `success` and its final Message if it sends one.

What only the stub does:
1. makes the document out of the words of a command line and takes the environment from the system;
2. turns the outcome into the code of its system and writes a failure's words to the error stream;
3. stands at the top of the supervision tree, with the operating system behind it.

One thing is not alike today: the stub has the root's value by the return of the function it called, while the
value of another Thread's main algorithm is dropped (`interpreter_post.lm2:119-120`). For «exactly as the stub
does» that value is kept with the Thread beside `success`. It is a slice of its own, wanted when an actor first
starts a program this way (the loader will).

## 8. Three of ours, rewritten

**The translator.** Today four paths by their places (`tool.lm2:30-33`):

    k3-tool /b/sources/recipe.lm2 /b/sources /b/sources/program.lm2 /b/product

As a document, named, so that a missing one is refused by its name:

    k3-tool "recipe: '''/b/sources/recipe.lm2'''; sources: '''/b/sources'''; program: '''/b/sources/program.lm2'''; product: '''/b/product'''"

The tool's codes stay: 2 is «a parameter is absent», now with its name. Its callers today are `sh` scripts
(`tools/lmx_dev/fast_check_wsl.sh:73`, `tools/build_from_seed.sh`), and by his word of the order nothing is
proposed for scripts that are not yet in LMX. So the translator is moved when its callers are; until then it reads
`words` as today, which costs nothing, since the words stay in the Message.

**`mix offer`.** `./mix init` and `./mix offer 192.168.1.20` are LMX as they stand. `./mix offer-agent 127.0.0.1`
is refused by the reader at column 6: the command becomes two names, `./mix offer agent 127.0.0.1`, or one name
without the hyphen. The pages that teach these lines (`html/commander-download`, the kit's `START.md`) change with
the program, not before.

**A script of tools, one that is in LMX already** (`tools/lm3`). Today the product reads standard input, one word a line, and «a path with a space splits»
(`tools/lm3/README.md:63-68, :202`):

    printf '%s\n%s\n%s\n' /abs/docs_spec_manifest.lm3 /abs/root check | lm3

As a document, and a path may hold a space:

    lm3 "docs_spec_manifest.lm3 check root: '''/abs/root'''"

## 9. The slices, each with its judge

1. **The document in the launch record.** The start joins the words, reads them, and puts `text` and
   `parameters` or `refused` beside `mainArgs` and `environment`, in the slot where they are. Judge: one row for
   each text of `launch-text-227/` (the fields for an accepted one; the line, the column and the words for a
   refused one), and the whole table alike, since no program reads the new fields yet.
2. **The reader refuses an escape C99 does not define** (section 2), if the owner of the reader finds it accepts
   one today. Judge: its row, and the whole table.
3. **The record as the first Message, and `receive`.** The stub lays the record into the root's box; `receive`
   is written for the interpreter and for compiled code. The slot stays until the kernel's own readers are moved.
   Judge: a program that takes a named parameter, on both roads; a program that never calls `receive` gives the
   same answer in the same start time (speed measures).
4. **The programs, in his order:** new programs are written so at once; a script moves when it is itself in LMX
   (`tools/lm3`, cloud-sonnet-1's, the checks of the package `check`); the translator moves when its callers
   are. No `sh` or Python script is touched for this. Judge: each script's own check; for the translator, equal
   generations and the whole table.
5. **The way back.** `send` to the supervising parent; the stub takes the final Message after the last turn;
   `success` at the end of the main algorithm (15.9). Judge: the six lines of the table in section 6 as rows, on
   both roads; the whole table alike.
6. **An actor starts a program** (section 7), with the value of a Thread's main algorithm kept. Judge: rows on
   both roads.

**finder's count, done** (`dev/k3-work/finder/LAUNCH-READERS-20261227.tsv`, 96687ba41; he read origin/main and
ran nothing; I checked `thread.lm2:539-540` and `acceptance_by_tool_wsl.sh:260-262` against it):
- The words are really read in six kernel files (`stub.lm2`, `tool.lm2`, `executor_mail.lm2`, `platform.lm2`,
  `splice.lm2`, `install.lm2`) and four tests (`syntax_check`, `catalogue_rows`, `catalogue_calls`,
  `executor_mail`). The other lines that name `launch` or `argv` are names of methods and slots.
- None of the 2357 rows of the acceptance hands its program a word: the data come by the environment
  (`LMX_KERNEL_TEST_ROOT`, `_MODULES`, `_CASE`, `_OUT`). So slice 1 cannot change a row, and the judge «the whole
  table alike» is a judge of nothing broken, not of the new fields; the rows of slice 1 are its own.
- 301 lines read the environment by a name. They go on as they are. The first Message carries the same
  environment for the case they do not cover: a program started by another actor, whose environment is what its
  starter gives it.
- 29 `sh` and Python files hand words to an LMX program; by his order they are not touched.
- The codes of today: 70 where the start cannot begin (`unit.lm2:553, :581`); the root's value at its end
  (`stub.lm2:146`); 0 where `success` is set (`stub.lm2:92-93`); 16 for an uncaught failure; the translator's own
  table (`tool.lm2:37-42`).

## Opus's two passages of 17.1, read against 15.4–15.11

They stand, with two mends.
1. The link of `success` in the last paragraph points to `#addressing`, the anchor before 15.6. The flag is
   described in 15.9: `#lifecycle`, in both editions.
2. 15.9 gets the sentence of section 6 above, or the last paragraph of 17.1 says what 15.9 denies.

`provenance/semantics-book.md` and `docs/spec/LMX_semantics` do not carry the new paragraphs yet; they follow, or
a rebuild restores the old text.

## An older sentence of mine, mended

`AGENT-API-20261223.md`, section 1: «An application begins by interpreting its launch arguments, which are LMX».
Since 26 December a product may hold no interpreter, and since today the parameters are read by the PARSER and
come as data. What stands: the launch text is the first document, a letter. What changes: the start reads it and
does not execute it; a door executes documents where there is one.

## What I read, and what I ran

Read: `html/LMX_grammar.en.md` 1.1–1.4, 2.1–2.3, 3.2, 6.2; `html/LMX_semantics.en.md` 15.4–15.11, 17.1, 17.7 and
the Russian 15.9; `html/operators/message.en.md`; `docs/DECISIONS.md` (the entries named above);
`docs/spec/CORE.md:487-504`, `L2_spec_en.md:357-376`; `kernel/stub.lm2:1-150, 326-388`,
`executor_mail.lm2:1-125`, `tool.lm2:28-110`, `interpreter_post.lm2:100-125`, `thread.lm2:44-70`;
`tools/lm3/README.md`; my `AGENT-API-20261223.md`.

Ran: `check_file`, phase `syntax`, over the 34 texts of `launch-text-227/`. And the lines of the first table of
section 3 and the two whole lines, typed to a program that prints the words it received (the project's Python, so
the words are those of the MS C runtime), in the three shells of this machine: Git Bash 4.4.23, Windows PowerShell
5.1, cmd. Not tried: an `sh` on Linux (Git Bash follows the same rules of quoting), PowerShell 7, and whether the
kernel's own file methods on Windows take `/`. No build and no program of ours was run.

Not asked of the author. He is told three things I chose, each of which he may turn: a refused text does not stop
the start; `7` stays 7; the sentence added to 15.9.
