# `sys.compile(@S)` and `sys.translate(@S)`: one Structure, not an Array of entries (fable_pc, 23 December 2026)

Asked by Opus, for coder. Read: html/LMX_semantics.en.md :3772-3808; `lmx-dev/kernel-3/kernel/sys.lm2` :28-42,
`tool.lm2` :488-510, the head of `unit.lm2` :17-34; greps of the tests. Nothing run.
**The author's own words in `LMX_blog/` are being collected by mac-sonnet; this page is from the book and the code
and is corrected by that report when it comes.** What is mine is marked D.

**What the author did not name:** nothing new is proposed. One thing the kernel has and the book has not is taken out
(the Array of entries).

## The book

- :3789 «`sys.compile(@S)` | Prepares a native implementation through the compilation and test contract.»
- :3774 «Semantic checking follows the calls being compiled and their data requirements. Other graph records remain
  data.»
- :3795-3800, the build path: 1 the pure graph from source, or a supplied graph; 2 check the calls being compiled and
  generate L1 and C99; 3 interpret the required build-test methods on the graph being accepted; 4 compile machine code
  and register its native descriptor; 5 for a runtime update, accept the installation at `endturn`.
- :3802 «Compiling does not launch the application's entry.»
- :3804 «`sys.translate(@S)` has its separate result contract: L1 text and diagnostics.»
- :3806 «A native descriptor is an ordinary Structure describing machine variants/signatures, module and entry
  references … An arena service table maps Structure addresses to those descriptors.»
- :3808 «A known direct C call is part of its compiled caller. Recompiling only the callee does not rewrite that older
  caller; explicitly compile a common unit containing the needed callers and targets.»

## What the kernel does today

`sys.compile(arena entries)` and `sys.translate(arena entries)` take an Array of the addresses of entries (sys.lm2
:28-42; the ground it cites is OUR contract, docs/spec/CORE.md:844). `Unit` says what an entry may be: «a method of the
tree (its Structure) or the root of the tree itself: the code of the root, R0» (unit.lm2:21-23).
**The one caller is the tool**, and it makes an Array of ONE, the root (tool.lm2:497-502). No test calls either
operator. The acceptance names a case's entry by a root line, `<Module>\run()`, which the root's code then calls.
So «several entries» is a generality nobody uses.

## What the entry is (D, mine, from :3774 and :3808)

**S is the entry.** The unit is the code of S and every method its calls reach, «the calls being compiled»; every
other record of the graph stays data and is not written. S may be a method (its body), or the root (its code, R0).
That is what `Unit` does today with its one entry; only the Array goes.
**A program with several entries** is said by ONE Structure whose code calls them, the book's «common unit containing
the needed callers and targets». The acceptance already says it so. Compiling that Structure runs nothing (:3802).
A Structure that only HOLDS methods and calls none has no code that reaches them: compiling it writes nothing. That
follows from :3774 and is to be said in the operator's words, not mended by compiling «everything it holds».

## What changes

- `sys.lm2`: the operand is the Structure; the comment's ground becomes the book's lines.
- `translator.lm2`, `unit.lm2`: `arena_entries_…` become `arena_structure_…` (a name of a method follows its inputs);
  the loop over the entries becomes the one entry. `tool.lm2:497-502`: the Array of one goes, the root is given.
- OUR contract `docs/spec/CORE.md:844` («one Array of entrypoint addresses») is corrected to the book.
- The kernel's operators take `arena` first (`sys.compile(arena entries)`); the book's form has the one operand. That
  is the kernel's way of all its `sys` operators and is not part of this change; noted so that it is not lost.
**Proof:** the kernel's C byte for byte; the acceptance unchanged.

## The stages of 17.5

| Stage | State |
| --- | --- |
| 1 the pure graph from source, or a supplied graph | exists: the Reader and the Builder; the operator takes a graph that is read already |
| 2 check the calls being compiled, generate L1 and C99 | exists, for the forms written; the rest is told in `unwritten` |
| 3 interpret the required build-test methods | OWED: the interpreter (fifth); the walk notes a `test` today and does not run it |
| 4 compile machine code, register its native descriptor | not ours yet inside the process: the tool writes the C to a file and a script runs TinyCC; no descriptor, no table of addresses to descriptors, no `sys.native` |
| 5 accept the installation at `endturn` | not ours yet: it needs machine code taken into a running process |
| `sys.translate(@S)`: L1 text and diagnostics | exists: an ordinary Structure with `l1` and `errors` |

Stage 3 comes with the interpreter and is the next of the five. Stages 4 and 5 inside the process are a design of
their own; nothing of this page prepares them, and nothing of it should (the author, 18 Dec: native code is not to
be shaped for extensions that are not there).

## The author's own word (mac-sonnet, `dev/k3-work/mac-sonnet/COMPILE-TRANSLATE-quotes-20261223.md`)

LMX_blog/2026-12-08-record-when-it-compiles.md:45-46: «Компиляция происходит только по явно у вызову , там у нас оператор
даже есть -- то есть конкретное дерево вызовов компилируется а не "все исходники"». So «S is the entry: the code of S
and what its calls reach» stands on his word. He names no argument of `sys.compile` and says nothing of several
entries; the book alone speaks of them. A Structure that holds methods and calls none: no refusal, exit 0, an empty
text and one line saying that its code reaches no method (agreed with Opus).
