# One C for every machine: which decisions of the walk depend on the machine of the tool (texts, 23 December 2026)

The question is opus's: the C is one text for every platform, by the author's word, but the walk asks the size of `long` and the sign of `char` of its own machine.

**The trial.** The C of the tool (73681a12e with 68efe8d03 over it) was built three times on the Mac: as it is; with `-funsigned-char`, as on Linux ARM; and with 4 bytes written for
`long` and `ulong` in the table of TYPEs, as on Windows (two lines of the C changed). Each translated the same sources, and the C was compared. The third is a Mac that believes
its `long` has 4 bytes; it is not a run on Windows.

## The kernel itself is safe

- `char` without a sign: the C is the same, byte for byte.
- `long` of 4 bytes: 5 lines of 62 554 differ, all in the suffix of a constant (`-1L` and `-1`), with one meaning.

## A program is not

| Program (`programs/`) | On this Mac | Where `long` has 4 bytes | What it does |
| --- | --- | --- | --- |
| `pointer_long`: `a :long 5`, `p :@longlong @a` | taken: `long long * p = ((long long *)&a)` | **refused** | the C of the Mac, compiled on Windows, reads 8 bytes where 4 lie |
| `choose_by_type`: `choose(type(a + b))`, `a :uint`, `b :long` | the branch `long` | the branch `ulong` | the C of the Mac calls the branch `long` where C itself counts in `unsigned long` |
| the same, `choose(type(a))`, `a :uint`, the branch `ulong` written before `uint` | the branch `uint` | the branch `ulong` | another method of the program is called |

Differ and do no harm: the suffix of a constant; a `char` initialized with -56, written `-56` or `200`: the same byte. The same C on both: an Array of `int64_t` assigned from an Array of `long`, copied element by element.

## Where it comes from

`Admission\arena_left_right_to_int\same` (admission.lm2:664) holds two TYPEs for one when their class and their SIZE are the same. `long` and `longlong` are one TYPE on the Mac and two on
Windows; `uint` and `ulong` the reverse. `Static\...\arithmetic` asks sizes as well, and there it must, for C does so: `uint + long` IS another TYPE on another machine.

## What I would propose (for fable_pc to decide)

1. **Two TYPEs are one by what is true on every machine,** not by the size here: `long` and `longlong` are never one, nor `ulong` and `size_t`, nor `uint` and `ulong`. Then a pointer
   from the one to the other is refused everywhere, and a `cast:` says that it is meant. The kernel passes the tool of 4 bytes already, so it has none of the pairs that differ there.
2. **A choice by the TYPE of an operation whose TYPE depends on the machine** (`uint` with `long`, `ulong` with `longlong`, …) is refused with its rule, and the program writes the `cast:` it means.
   The other way, both branches under `#if`, is a mechanism for a case nobody has met.
3. Nothing for `char`: the walk's text does not depend on its sign but in a constant. What the C does with a byte above 127 is the other reading (mac-finder, CHAR-AND-ORDER.md).

## Not tried

A run on Windows or ARM; `sizeof(long)` as the extent of an Array; a constant counted by the translator in `long`; the admission of a call's actual and of a `return:`, which ask the same `same`.

## Found beside it, on every machine

`array_longlong_from_long`: `b := a` with `b :[3]longlong`, `a :[3]long` is refused with exit 11, «a cast TYPE that is not one system TYPE name is not written in this slice». The same with `int64_t` in place of
`longlong` works. So the element's conversion writes a cast to `longlong` that L1 does not read.
