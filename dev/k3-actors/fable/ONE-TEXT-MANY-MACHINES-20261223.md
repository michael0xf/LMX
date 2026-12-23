# One C text for every machine: which machine the translator asks (fable_pc, 23 December 2026; for Opus)

On mac-opus's probes, `dev/k3-work/texts/l1-and-c/ONE-TEXT-MANY-MACHINES.md` (8a17c9873; his runs on a Mac, not
mine). **Nothing run by me.** D marks what is mine.

## The fact (mac-opus)

The C is one text for every platform (the author's word). But the walk asks the size of `long` and the sign of
`char` of the machine the TOOL runs on (`types.lm2:425`). He built the tool three ways (as it is; `char` unsigned;
`long` of 4 bytes):
- **The kernel is safe:** the same C byte for byte with an unsigned `char`; five constants with another suffix and
  one meaning with a `long` of 4 bytes.
- **A program is not:**
  1. `a :long 5`, `p :@longlong @a`: taken where `long` has 8 bytes, refused where it has 4; and the C written on a
     Mac reads 8 bytes of 4 on Windows.
  2. `choose(type(a + b))` of a `uint` and a `long`: the branch `long` here, `ulong` there.
  3. `choose(type(a))` of a `uint`, with the branch `ulong` written before `uint`: `uint` here, `ulong` there.
  Two and three call ANOTHER METHOD of the program, and nothing is said.
- Where from: `Admission` `same` (admission.lm2:664) holds two TYPEs for one by class and size.

## The words it rests on

- The author: the C imprint of the kernel is one cross-platform text; 1 Dec: «ты должен применять общие правила. Все
  неоднозначности отвергаются.»; 6 Dec: «Есть системные типы и модификаторы… А больше типов нет».
- The book, :2079: «Machine element types retain their C99 target-profile meaning, including plain `char`
  signedness.»

## The rule (D: a consequence of those, so not a question to the author)

**A decision of the translator that depends on the machine is taken from the platforms the product is written for
(the recipe's `os:`), never from the machine the tool happens to run on.**
- Where the answer is the same on all of them: that answer.
- Where it differs: the program as written has two meanings, and it is refused with the rule named. A `cast:` says
  which is meant; so does a recipe that names one platform.
What follows:
- mac-opus's (a): `long` and `longlong` are one TYPE for a pointer's target only in a product all of whose platforms
  have them equal; in a product for every platform, never; nor `ulong` and `size_t`, nor `uint` and `ulong`. The
  kernel has no such pair.
- His (b): a choice by the TYPE of an operation whose TYPE differs between the product's platforms is refused; not
  both branches under `#if`.
- His (c): nothing for `char` in the walk. The 154 comparisons of a `char` in the kernel are a matter of the C text
  itself: the list first.
- **What he held against (a) falls away:** a program that runs on one machine and mixes `long` and `longlong`
  pointers is taken as today, if its recipe names that machine. And a tool on one machine writes right C for
  another.

## What it needs

The profile of each platform as data of the kernel: the sizes and alignments of the system TYPEs and the sign of
`char`, for every `os:` the recipe may name. Today the kernel asks its own C. `Admission` `same` and the two
methods of `Static` that type an operation then ask the profiles of the recipe's platforms.

**Simple parts (finder, mac-haiku, haiku):** the table of profiles from the platforms' C (a program printing
`sizeof` and the sign of `char`, run on each); the list of places in the kernel that ask the machine's sizes or
signs, with file:line; mac-opus's three programs as cases, each on a recipe for every platform (refused, the rule
named) and on a recipe for one (taken).
Not simple: `same` and the typing of an operation over several profiles.

## What the rule does NOT refuse (23 Dec, on mac-opus's plan, `dev/k3-work/texts/platforms/README.md`)

- **An operation by itself decides nothing** (his point, taken): `a + b` of a `uint` and a `long` is `a + b` in the
  C on every machine, and the kernel itself adds `size_t` and `ulong`. The TYPE of an operation over the product's
  platforms is one TYPE or several; only who takes a DECISION by it refuses: `choose(type(…))`, a place that takes
  its TYPE from the value, `same`, a TYPE written into the C for a temporary.
- **A value is the machine's.** `n :longlong a + b` has another value on Windows when the sum is negative: that is
  the book's «C99 target-profile meaning», as the width of `int` is. Left.
- **A written number at an integer place is never refused by its range.** The book, :209, the author's text: «The
  built-in conversion between integer types keeps the low bits of the value and does not fail, as on the JVM». So
  `x :long 3000000000` is taken for every platform; where `long` has 4 bytes it holds the low bits. The plan's «it
  must fit on every platform» is turned. What may vary is the TYPE a bare numeral takes by its size: that is a TYPE
  like any other, refused only where a decision is taken by it.
- A constant the translator would count is counted only where its value is the same on every platform of the
  product; else it is left to C, as an operation is (his point 4, taken).
