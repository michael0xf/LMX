# Greek letters in a bare name of program code (fable_pc, 28 December 2026; asked by the author; no decision of his yet)

The author, my chat, 28 December (slips corrected): «Насколько сложно будет сделать внешне несерьёзную, но важную стилистическую
правку: в список разрешённых символов идентификатора (без обратных кавычек) внести буквы греческого алфавита (взять их
стандартную)? Это может иметь неприятные последствия, но сделать ход конём: за дефолтную 128..255 принять именно греческую, а все
остальные типа русской писать utf? Хорошо подумай». And then: «Это речь только про интерпретатор и транслятор, парсер и граф у нас
всё проглатывать должны, что не запрещено грамматикой».

D, mine, the analysis. The searches are finder's (his letters of 28 December); I opened grammar 1.2 and ran two syntax checks
through the service. My translate through the service met its time limit (16 minutes, no answer). A run on both roads is asked
of Opus for helper.

## The facts

- Grammar 1.2 (`html/LMX_grammar.ru.md` :146-150): a bare name may hold any character outside the grammar's signs, «включая
  символы вне ASCII»; «Ограничение имени применяется конкретно: только к структуре, которая компилируется по дереву вызовов, и
  только если имя действительно мешает её компиляции». EBNF :1361: a bare identifier is a run of bytes outside the parser's
  forbidden set. 7.1: «В исходнике допустим Unicode».
- The kernel-3 reader accepts `α :int 2` and `число :int 2` as bare names in a method (probes/greek_name.lm2,
  probes/russian_name.lm2; syntax only).
- Rows: rule_g0146_01a has `цена` as a DATA field, green on both roads; sys_name_cyrillic — three Cyrillic letters are six
  bytes; quoted_local — a back-quoted name that is no C identifier is written into C as `lmq_x` and the hex digits of its bytes.
- The translator, by finder's reading (l1_text.lm2 :55-105; l1_emit_decl.lm2 :171-186; l1_emit_expr.lm2 :418): `lmq_x` and
  the hex pairs are written ONLY for a back-quoted name. A bare name goes through `spelled_prefix` and `bytes\add(name n)`:
  its bytes are written into the C as they are, with no test of being a C identifier and no refusal. The one refusal there is
  of a reserved word of C99 that reads as a system TYPE. So there is no list of allowed characters in the translator today;
  whether `int α = 2;` compiles is left to the C compiler (gcc from 10, clang and TinyCC take UTF-8 bytes in an identifier;
  an older gcc does not; C99 itself promises only `\uXXXX`).
- In the seed's C a local keeps its own spelling (`int by_machine = …`).

## What I told him

1. Written in UTF-8, as every keyboard and editor writes them, the change is small: the reader, the graph and the interpreter
   need nothing; the translator needs one decision.
2. The single-byte Greek page for 128..255 is not advised: a file would hold two encodings at once (single-byte names beside
   UTF-8 texts), which no editor, git, GitHub, page of the site or agent reads; a letter typed in the usual way arrives as
   two bytes anyway; a Russian bare name in UTF-8 is made of bytes that are no letters of that page. The one gain is a letter
   in one `char`.
3. What stays with UTF-8 too: look-alikes (`Α Β Ε Ζ Η Ι Κ Μ Ν Ο Ρ Τ Υ Χ`, `ο`). Three lists put to him: the letters with no Latin
   twin (all small ones but `ο`, and `Γ Δ Θ Λ Ξ Π Σ Φ Ψ Ω`) — mine; the whole alphabet; no list at all, by 1.2 (then `число`
   compiles too, with more twins).

## D, mine, for the translator whatever list he chooses

A bare name that is no C identifier is written into C by hex digits of its bytes, as a back-quoted one is, under a prefix of
its own (bare `α` and back-quoted `` `α` `` are two names — rows name_quoted_local_plain and _quoted), so that the C does not
depend on what a compiler allows in an identifier. If he chooses a list, the test of the list stands before it and refuses the
rest by words. Rows: the two probes on both roads; a bare and a back-quoted name of the same letters as two places; a name
outside the list refused (if there is a list).

## The run (Opus, 28 December; released 229 and the tool of 230; through the real acceptance, compiled by TinyCC)

Both probes give 6 on both roads, 8 of 8: `zz_greek` and `zz_russian`, by the translator and by a letter to the interpreter. The
C declares the local under its own letters: `int α = 2; int β = 3; return α * β;` and `int число = 2;`. **So nothing is to be
allowed: it is allowed already.** Two rows for 231 (greek_name, russian_name), with a method and a group named so besides.

**My «D for the translator» above is withdrawn as a task:** writing a bare non-C name by hex is needed only for a C compiler
that takes no UTF-8 in an identifier, and none of ours is such (gcc from 10, clang, TinyCC; MSVC with /utf-8). It stays here as
the known way if such a compiler ever becomes a target. Nothing is built for it now.

Left with the author: whether he wants a LIST at all (a restriction against look-alikes), and what the single-byte page was
meant to solve. A sentence for grammar 1.2 with `α` and `число` as examples waits for that answer.
