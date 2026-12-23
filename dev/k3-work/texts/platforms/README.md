# The translator asks the platforms of the product, not its own machine: the plan (texts, 23 December 2026)

The rule: `dev/k3-actors/fable/ONE-TEXT-MANY-MACHINES-20261223.md` (fable_pc). The trial and the programs: `../l1-and-c/ONE-TEXT-MANY-MACHINES.md`. The places: `dev/k3-work/mac-finder/ASKS-THE-MACHINE.md`,
24 of them. Read, not written yet. fable_pc has read this plan and turned decision 3.

## What differs between the platforms we have

`long` and `ulong` (8 and 4 bytes), `wchar_t` (4 and 2, and its sign), `ldouble`, and the sign of `char` (ARM Linux). The rest of the system TYPEs is to be the same on all; the profiles that mac-haiku and
haiku print say whether it is. **Known and left:** the row `default` of `os:` holds Linux on x86 and on ARM, which differ in the sign of `char`. Nothing in the walk asks it today but the spelling
of a constant. On the day something does, `default` is two profiles.

## The set of platforms

- The recipe's rows of `targets` name them; no `targets` means every platform. The tool puts the set beside `system_end` in the arena's record. Nothing put there: the own machine alone
  (`sys.compile` in a running program makes code for the machine it runs on).
- The widths of the profiles are data of the kernel, one small table. A record of this process keeps its own size: `Types\item\bytes` stays as it is for the arena, `Records`, the interpreter's places.

## The decisions, by what they do to the C

1. **Two TYPEs are one** (`Admission\...\same`, 24): one on every platform of the set, else two. It decides a pointer's target, a branch of `choose`, the two sides of `?:`. A difference is a refusal
   by the rule that stands there already.
2. **The TYPE of an operation** (`Static` `promoted`, `arithmetic`; `walk` `promoted` for `wchar_t`: 1, 2, 3). **An operation by itself decides nothing:** `a + b` is `a + b` in the C on every machine. The
   kernel itself adds `size_t` and `ulong`, whose sum has another NAME of TYPE on Windows. So the TYPE of an operation over the set is one TYPE or SEVERAL, and only who takes a decision by the TYPE
   refuses «several»: `choose(type(…))`, a place whose TYPE is taken from the value, `same`, a TYPE written into the C for a temporary.
3. **A number in a place is never refused by its range.** `x :long 3000000000` is taken on every platform and keeps its low bits where `long` has 4 bytes: «The built-in conversion between integer types
   keeps the low bits of the value and does not fail» (html/LMX_semantics.en.md:209). That is a value, and a value is the machine's. (My first plan refused it; fable_pc turned it by the author's text.)
   What may vary is the TYPE of a BARE numeral, by its size (`3000000000` with no place that names a TYPE; 5, `holding`, asked by `carrier`, static.lm2:967, and by fold.lm2): it goes under 2.
4. **A constant that the translator counts** (6 to 10): counted in `long`, it may have another value on each. Where the values differ, the constant is not counted but left to C, as an operation is.
5. **The spelling of a constant** (14 to 17): the suffix is that of the TYPE's NAME, `1L` for a long whatever its width. (I had called it harmless. It is not, once an operation is left to C: `1L - 2U` is -1
   and `1 - 2U` is 4294967295 where long has 8 bytes. The test of the rule found it.) A decimal with the suffix of a long, too large for 4 bytes, stays as it is written, and C reads it on each platform.
6. **Characters above 0xFFFF in a wide literal** (12): refused where some platform of the set has a `wchar_t` of 2 bytes. After the others, it is met by nobody yet.
7. The interpreter (19, 20) runs on this machine, and a build test answers for it alone. Not touched; to be said where the tests of a build are described.

## Slices

1. **Written and proved over e356eeb3c** (`apply.py`; three generations equal, main's C byte for byte, 43 of 43 cases), laid over d91c2a732. The set, the table, and `same` (1). Cases: `pointer_long` refused with no `targets`, taken with `mac` alone; `choose` of a `uint` before `ulong`.
2. **Written and proved over d91c2a732** (`apply2.py`; three generations equal, main's C byte for byte, 51 of 51 cases). The TYPE of an operation and of a bare numeral: one or several (2, 3). Case: `choose(type(uint + long))`.
3. **Written and proved over 0874be3b3** (`apply3.py`; three generations equal, main's C byte for byte, 51 of 51 cases; the four cases that parted before are the same byte for byte by both tools). The constants that the translator counts (4): fold.lm2 `computed`, the one place that decides (mac-finder, FOLD-SITES.md).

**Proof for each:** the kernel's C byte for byte; the acceptance; the three programs; and the tool with a `long` of 4 bytes (`cases_by_machine.sh`) writes the same C as the plain one for every case: that is
the rule itself, said as a test.

## The number (23 December, 447 cases of main at e356eeb3c)

Every case translated by two tools, long of 8 and of 4 bytes (`../l1-and-c/cases_by_machine.sh`, the short way, nothing compiled): **no case is taken by the one and refused by the other.** 432 have the same C;
13 differ in the suffix of constants alone; two differ in a constant that the translator counted in `long` or `ulong` (decision 4): `signed_numbers` (`-9223372036854775807L - 1L`: the least long, and 0) and
`fold_bases` (a `longlong` that is -1, and 4294967295). So no case mixes `long` and `longlong` where it matters, and none has to name a platform in its recipe.

What the trial cannot see: a pair that is one TYPE for both tools and two for a third set. By the profiles there is none.
4. **Written and proved over 1f423c27c with slice 3** (`apply4.py`; three generations equal, C 51d0ec2d5d29cd95; 46 of 46 cases; main's C is the same but for one line, the new one). A written program knows the platforms of its recipe: `main` says them to its arena before the
   graph is read (`arena\platforms := 7`), the canonical arena has them from `Stub begin`, and every arena opened from it takes them; sys.translate asked by the program judges by them. Found by helper. Case platforms_asked.
5. **Written and proved over cd3ae8d89 with slices 3 and 4** (`apply5.py`; three generations equal, C 3ea1bb1ace01ecbd; 44 of 44 cases; main's C the same but for the line of slice 4). An open number too large for a long of 4 bytes is a longlong on every machine, written by a
   digit or counted by the reader (`Static holding`); `(-2147483647L - 1)` is written so everywhere. sized_literals, signed_numbers, fold_bases, numbers_pairs: the C of both tools byte for byte. Six rows of fold's reference say longlong; the case signed_numbers asks sizeof(long).
   On real Windows (haiku, j156, before slice 3): the C and the text parted in the numbers alone, `dev/k3-work/haiku/win32_table/signed-fold-windows.md`.

## The test of the rule over the whole table (23 December, slice 3 over 0874be3b3)

`l1-and-c/cases_by_machine.sh`, the tool with a long of 4 bytes against the plain one: 461 cases, the exits the same in all, **460 the same C byte for byte**. The one: sized_literals, `1099511627783` with no suffix, `L` by the one and `LL` by the other;
one number of one width, the letters alone differ. It is mended with `x :long 3000000000`, below. The script runs once a day on the Mac beside the whole table (opus).

## Known and left

- **A number written as the first value of a long place,** `x :long 3000000000`, `u :ulong 5000000000`. Tried by the tool with a long of 4 bytes: `long x = -1294967296L`, and the TEXT of the program loses it too (`y :long -1294967296`). An
  assignment is right (`x = 4000000000LL`). The cause: a declared place with a plain number IS its record {type value}, and the record has the width of the place on the machine of the tool. So it is no matter of printing: on a tool where long
  has 4 bytes such a declaration must stay a declaration with an expression, as `x :long a + b` is, and that is the Builder's. Only a tool that runs on Windows does it; no case and no line of the kernel has it. To do after the door.
- Rows 12, 13 of the list (a wide character above 0xFFFF, the digits of a float by the width) are not touched.
