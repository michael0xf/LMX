# What L1 leaves to the C compiler (texts, 23 December 2026; for opus and fable_pc)

Asked by opus for `dev/k3-actors/fable/SLJIT-RUNTIME-BACKEND-20261223.md`. No code is changed. Read at main 73681a12e.

**How counted.** The kernel's own C (73681a12e with 68efe8d03 over it, 62 554 lines) was given to clang, which shows every conversion it adds:
`cc -std=gnu99 -D_GNU_SOURCE -w -fsyntax-only -Xclang -ast-dump lmx.c | python3 -I count.py`. On macOS arm64, `size_t` = `unsigned long`; about twenty of the 2004
functions are inline ones of the system headers. It is the kernel's C and not a program's: a program has more `double`, and no records of the layout.

## The answer

**For slice 1 of SLJIT (a method over `int`) L1 has to be changed in nothing.** L1 names the TYPE of every local, input and result; an operation over `int` needs no
conversion; order, grouping and signs are in the graph. As far as L1 goes, it is the afternoon and not the week. The work begins at slices 2 and 3, and it is two things:

1. **L1 does not say the TYPE of an operation.** The walk knows it and drops it (below, 1).
2. **L1 does not say the offset of a field of a layout record.** Nobody in the kernel knows it (below, 2). An ordinary program does not need it.

## The list

| # | What C supplies | One place in the source | How much |
| --- | --- | --- | --- |
| 1 | Conversion of an operand, an actual, a `return:`, a stored value | `l1_emit_expr.lm2` `operation_infix`: the sign is printed, no TYPE is asked | 1427 at run time, 1370 of them `char` to `int`; 7649 of constants, 7085 of them `0U` to `size_t` |
| 2 | Offset of a field, `p->f` | `l1_emit_expr.lm2`, `l1_emit_stmt.lm2` `prefix`: prints `->` and the name | 13 399 uses, 173 records: the kernel's layout only |
| 3 | `sizeof`, alignment | `l1_emit_expr.lm2`, `sys_form` and the head `sizeof`: the C spelling of the TYPE | 652 |
| 4 | The step of a pointer by the size of its target, `p + i`, `p[i]` | the same printers | 1046 and 5375 |
| 5 | `0` as a null pointer | the same printers | 6930 |
| 6 | A pointer to `void *` and back | `walk.lm2` `opening`: «which C converts by itself» | 1648; no machine code |
| 7 | Order of evaluation | not defined, as in C (the author's rule) | 33 calls with a call in two or more actuals, 287 operations with a call on both sides |
| 8 | Grouping | nothing: the Reader has grouped it, the printer only writes the brackets | 0 |
| 9 | The place of a local | `l1_emit_stmt.lm2` `local_at`; `lm_cells:` where it stands in the arena | 8988 locals; the address is taken of a local 760 times, of a formal 1341 |
| 10 | The callee as a name | `walk.lm2` `named_path`: writes the path of `state\callee`, which is the Structure | 13 918 calls of our methods by name, 4 through a pointer |
| 11 | Storage of a string literal | `l1_emit_expr.lm2` `quoted_text` | 3030 |
| 12 | A function of variable arguments | the door `c.*` | 7 |
| 13 | Branches of a platform, `#if defined(_WIN32)` | the unit writer, from `os:` | 32 |
| 14 | TLS place, `setjmp`, atomics | `l1_receivers.lm2` `LMX_TLS_PLACE`; doors | 10, 2, 14 |
| 15 | A record passed or answered by value | none in the kernel | 0; `decimal` brings the first |

## On 1: the TYPE of an operation

The walk types every node before it writes it (`walk.lm2` `state_slot_out_to_int\type`), by the rules of C99: `Static\arena_type_to_ref_lmx\promoted` and
`Static\arena_left_right_to_ref_lmx\arithmetic`. It writes a cast only where C would refuse (`opening`); what C does by itself it leaves out. Then L1 goes on as TEXT, is read
back by the Reader (`translator.lm2` `compiled`), and the TYPE is gone. In `half := half + a` with `half :double`, `a :int`, L1 holds no trace of the conversion.

Two ways; the choice is yours:
- **A. The walk writes every conversion as `cast:`.** L1 then says it all. Every C changes, the kernel's by about 1400 casts, and the C path pays for text that only the other needs.
- **B. The second module types L1 itself (I would take this).** L1 has every declaration: locals, formals, results, records, prototypes. The two methods of `Static` are there and are
  the same the walk asks, so the rule is not written twice. The C path does not change by a byte. It cannot type a direct `c.*`, which this module does not take anyway.

## On 2: the offset of a field

- **A Structure of the graph needs none.** A field of a program's Structure is a call: `Records\owner_index_method_input_to_ref(graph, index, …)`, then a read through the pointer.
  Four actuals: just what SLJIT's call takes.
- **A record of the layout** (`KernelLmx`, `ThreadFields`, 173 of them) is asked by name of C alone; there is no `offsetof` in the kernel's text but for the alignment of a TYPE. Sizes and
  alignments of all TYPEs the kernel has (`types.lm2` `spelled_bytes_alignment`), so offsets can be counted by the rule of C, and proved once by a check against C's `offsetof`.
  They are needed when code of the kernel is compiled at run time, or a program that imports `@layout`. Not before.

## What SLJIT meets beside L1

- **More than four actuals:** 304 of 2004 functions (15 %) and 1199 of 14 070 calls (9 %), up to 27. Calls inside the unit can pass them as the module likes; a call out cannot.
- **`long double`:** 23 locals, all in the writing and reading of numbers.
- **A string literal** needs storage that lives as long as the code: the graph has it as a record.
- **The Structure of a callee outside the unit:** the walk holds it and writes a name. The module needs the pair, name and Structure. One place, `named_path`; 27 more write a library method.

## Where our C depends on the compiler or the machine

- Tried since: [ONE-TEXT-MANY-MACHINES.md](ONE-TEXT-MANY-MACHINES.md).
- **`char` has the sign of the machine:** signed on x86 and on Apple's arm64, unsigned on Linux ARM. The kernel asks its own C (`types.lm2:425`), so a tool that runs where its product
  runs is right; **a tool that writes C for another machine would type by its own sign.** 153 comparisons `<`, `>` of a `char` stand in the kernel. Whether one of them has a byte above 127 I have not read.
- **The width of `long`:** 4 bytes on Windows, 8 elsewhere. The same: right on its own machine only.
- **`int` overflow, a shift by the width or more, division by zero:** C leaves them open. By the manuals an x86 traps on a division by zero and an arm64 answers 0. `Static` refuses them
  in constants; at run time nobody looks. On three paths (C, interpreter, SLJIT) such a test has no one answer.
- **Order of evaluation:** the 320 places of line 7 may differ between compilers. That none of them has an effect that matters, nobody has checked.

## Not looked at

The list of the statements L1 prints, with counts (mac-haiku's part by the design); Windows; a C of a program with `double` and Arrays; `WASM`.
