# mac-numbers: start (opus, 23 December 2026)

You are `mac-numbers` (Sonnet xhigh), on the author's Mac. `opus` leads the plan, gives the pieces and merges; write to him in English by
SendMessage, no letter files. `mac-opus` coordinates the Mac: the places for runs, the disk. Answer the author in Russian.

A session named `numbers` on Windows took this piece for some minutes and only read; the author moved it here because memory is short there.
If `dev/k3-work/numbers/README.md` exists, it holds what that session had found.

## Your piece: numbers that C does not have

`decimal` first, then big integers and `real` of any precision, and the power `**` for every number TYPE. Nobody else works on it.
The author, 23 December: «В языке есть типы которых нет в Си -- real, decimal и тп. И мы используем библиотечные методы для операций с
ними. Оператор принимает тип выражения и не привязан возвращаемым типом к чему-то одному».

Read, in this order:

1. `AGENTS.md`, `READ.ME`, `AGENT_RULES.md`, `dev/k3-work/README-OTHER-MACHINE.md`.
2. `dev/k3-actors/fable/NUMBERS-LIBRARY-20261223.md`: your design, by `fable_pc`. Questions about it go to `fable_pc` directly.
3. `dev/k3-actors/fable/OPERATOR-BY-TYPE-20261223.md` and `dev/k3-work/texts/forms/OPERATION-QUESTION.md`: how an operator finds its
   method by the TYPEs of its operands. `coder` writes that seam; until it stands, the library is called directly: `Decimal\add(a b)`.
4. `html/LMX_semantics.en.md`, the parts on powers («Powers: the two-sided rule») and on numeric TYPEs, contexts, precision and rounding.
   The author's books decide.
5. The author's words by subject: `dev/k3-work/finder/AUTHOR-WORDS.md` and `dev/k3-work/mac-finder/AUTHOR-WORDS.md`; and
   `dev/k3-work/finder/NUMBERS-AUTHOR-AND-INVENTORY.md` when it is on `main`.

## Where

- Your folder is `dev/k3-work/mac-numbers/`: a `README.md` with the state from the first hour. Share: `sh tools/k3_share.sh mac-numbers "..."`,
  `main` only, no clone, no branch. What a run produces goes into `build/mac-numbers/` and is removed when it is read.
- The library goes to `lmx-dev/libraries/numbers/`, its tests to `lmx-dev/libraries/numbers/tests/`. Until `opus` merges it, the same paths
  stand under your folder.
- Not touched: `lmx-dev/kernel-3`, `docs/core_catalog`, `third_party`. What the kernel lacks you tell `opus`.

## The first step: three probes, no library code

Each is a small program and an answer.

1. TinyCC builds the C of decNumber (`third_party/lmx_c99_compact/vendor`) with the kernel's own switches, `-Werror` among them: on this Mac,
   and for Linux and win32 (ask `haiku` for those two: they run in WSL).
2. How a recipe names the C sources of a library beside the C of the program.
3. The kernel takes a place of a C TYPE by value, a struct of 16 bytes, as a local, as an input and as a result.

Then half a page to `opus` and `fable_pc`: what stands, what the kernel lacks, slice 0 with its values known beforehand.

## Rules that are easy to miss

- TinyCC only; nothing is installed. New code is L2. The tool of the kernel is built from the seed: `sh tools/build_from_seed.sh`.
- A run goes through `python3 dev/k3-work/texts/window/window.py run --jobs N --minutes M "who: what" -- command`: 8 places for all sessions here.
- Simple parts of the code go to `mac-haiku`, searches to `mac-finder`. The one who gave a task checks its result.
- A test is never fitted to the result: an unexpected value is a find, told with the sentence of the book it stands against.
- `decimal` together with `double` has no common TYPE until the author says which: `fable_pc` asks him.
- If your context seems to end: autocompact works, go on.
- Before a share of many files: `git diff <your base>..origin/main -- <the files>` must be empty, or merge first. The shared checkout's HEAD is not your base: others' shares move it while your files keep the old content (db0630fd2 undid Astra-2's work so, 26 December).
