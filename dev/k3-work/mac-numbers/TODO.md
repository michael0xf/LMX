# The decimal slice: what is left (23 December, evening)

Waiting for mac-opus's hash of D in `walk.lm2` (no `walk.lm2` of mine is shared until then). After it:

1. Merge my files with that main: `bash dev/k3-work/mac-numbers/merge.sh` (two conflicts were met on 97f9f1ea9:
   `literal.lm2`, keep `base_ten := … written_decimal`; `types.lm2`, take main's marks with the width rank and add
   `spelled_numeric\mark("decimal" roots\decimal_class 0)`); apply my `walk.lm2` changes; BASE becomes that commit.
2. Refuse a condition of TYPE `decimal` (found by mac-haiku: `if: a` translates and TinyCC fails): where the walk writes
   `if`/`while` (`said = Builder\cells\word_if`), and the first operand of `?:`; the same note (15), words
   «no row for this sign and these TYPEs: decimal».
3. Build the tool once, tell mac-haiku «tool ready» with `LMX_KERNEL3` = those sources; their table:
   `dev/k3-work/mac-haiku/refusal-results/results.tsv`.
4. Generations, then the whole table on the Mac; `c_words` is KNOWN RED by name. Send opus the hash.
5. Not mine now: (5) admission (ADMISSION-5.md), a step of its own; the TYPE words as names, a step of its own.

Seen and left: `d :decimal 1` is refused by the L1 writer (11, «a literal is not written in this slice»), not by name;
`**` on `decimal` says «sign 0».

## After `decimal` (opus, 23 December): the words of a refusal in the acceptance

Astra's section 5 (`lmx-dev/review/astra/23-Dec-2026/findings.md`): a case `refused:N` is compared by the code alone.
Add an optional expectation to a row, a few words that must stand in the FIRST refusal the tool prints (the operand or
the rule, not the sentence); a row without it stays as today; the driver prints how many refused rows have none.
mac-haiku fills the words from the present outputs; every filled row is read by eye, a wrong reason is a find.
Base the change on speed's `acceptance_by_tool_wsl.sh` (38d663e45, `LMX_CASE_WAY=short`), not on my copy.

## The recipes `program: test` (opus, with mac-haiku)

mac-haiku's copies: `dev/k3-work/mac-haiku/tools/lmx_dev/`. Main's kernel does not read `program:` yet (mac-opus's slice 2,
654919954, stands in `dev/k3-work/texts/kernel-3`): the scripts go into `tools/` only with that kernel or after it, else
every case with code of its own breaks. Say this to opus with the files.

## The operation question (opus, 23 December; page dev/k3-work/texts/forms/OPERATION-QUESTION.md)

Steps 1 and 2 shared (cb3532505), proofs on the Mac in their messages. Next step 6 (the table of common TYPEs), then the rows: fable_pc's form of 23 December (a
`case` branch per TYPE under a Structure per sign; the sign's row gains its address; result = the branch's `return:`).
Conditions: C signs print the same C byte for byte; calls within one per cent of 3 084 418 627 on the kernel of cd3ae8d89
(count1.sh, instrument_counts_mac.py in build/mac-numbers: remake them if build/ is gone).
Library: mac-haiku's wrappers in dev/k3-work/mac-haiku/decimal-library/, to lay in when their runs pass.
The C sources of a library are taken by the build: coder's (opus).

coder, 23 December (dev/k3-work/coder, fe06f132d; on main in lmx-dev by opus): decimal is one translation unit, a module writes
`include: "<lmx_decquad.c>"` (beside the library; decContext.c and decQuad.c in it) — DONE for the library tests, `.sources` is not needed; -I of decnumber is the
caller's. When it is in lmx-dev: the library and its tests take that include and drop their `.sources`.

opus, after j161: steps 1 and 2 are in main. Now step 3, then 6, then the rows (+ - * / and comparisons of two decimals answering a
library method, int to decimal and back, ** for decimal): one hash a step, cases as rows, calls on main before and after each step.

Step 3 shared (20dd1c4af). Next step 6.

## The include of a module only where it is reached (opus, 23 December; mine, both halves)

(1) kernel/unit.lm2, unit_declarations.lm2: a module's `include:` is written into a product only where one of its methods is reached,
or a written declaration of it names a TYPE by its C door; a module without methods as today. A general rule. Includes are written at
unit.lm2 about :190-215 after the methods (UnitDeclarations `includes`, `lines` at :128-152). Risk: a reached method leaning on another
module's header loses it: -Werror catches it, so this one asks the whole table. Proof: the kernel's C by bytes or the differing lines and
why; the C of a small program before and after. coder told (they touch the root).
(2) After (1): decNumber is in neither the kernel nor the seed. The kernel brings the ROWS, which name the methods by path; the library's
module stays in lmx-dev/libraries/numbers and the build takes it when the unit reaches such a method; where the file is looked for is the
recipe's fact; a program without the library at hand is refused 15 or 11 with the method's name, never a C error. If fable_pc's page
(NUMBERS-LIBRARY-20261223.md) leaves open how the tool finds the folder, one letter to fable_pc.
Facts: dev/k3-work/mac-finder/LIBRARY-INCLUDE.md.

include rule (1) shared (da578049a, include/). Next (2): rows of decimal from lmx-dev/libraries/numbers, the module writing its include inside `Decimal:`.

## The signs of decimal (opus, 23 December; on main from 0d859c8d2: table, refusal 11, include rule)

`a + b`, `- * /`, comparisons, unary minus of two decimals, with an int by the table's row and the conversion's; assignment of an int
to a decimal; each through the operator's row that names a method of the library BY PATH (the kernel brings rows, not decNumber).
fable_pc's form: a `case` branch per TYPE under a Structure per sign, method named by its act, result = the branch's `return:`; the
sign table's row gains the Structure's address. A row whose path finds no method: refused «the library of this method is not among the
components of the build» with the path. The places that write recipes (prepare_case.sh, the service, sys.compile) add the libraries as
components from ONE list; then references holding a product's C or lmx.lmx byte for byte are made anew in the same commit (name them
to opus). The short way: form asked of fable_pc (mine to write, in tool.lm2); until it stands the cases go the long way by a mark in the
row (opus adds it when told). One hash a step, cases as rows, calls on main before and after.
Library: dev/k3-work/mac-numbers/lmx-dev/libraries/numbers (decimal.lm2: include inside `Decimal:`; goes to lmx-dev/libraries when opus
takes it).

packages: numbers shared (d7bb92a3d). Next: the signs (rows naming library methods by path); the recipe writers add `packages:` from one list when the library moves to lmx-dev/libraries/numbers.

haiku (24 December): on win32 msvcrt strtod reads no hex floats (memory.lm2 os: win, text_end_to_long): read the hex form ourselves,
decimal by strtod; prove on the Mac against its strtod; haiku runs dev/k3-work/haiku/float_printer_fix/float_printer.lm2 on Windows.

DEBT of the walk (opus, 24 December): LMX_semantics :1920, «`p :@[]int` | A pointer place and its type descriptions, without constructing the pointed Array». The walk reads
`@[]T` and `@[N]T` as the Array TYPE (walk.lm2, classify of a head), so a pointer to an Array and the Array are one TYPE there: wider than sizeof (which places tell the two apart,
what a pointer to a pointer to an Array is). Until then sizeof refuses by name («sizeof of a pointer to an Array»); a field path `s\p` declared so is not asked yet.

24 December: int into a decimal place (`d := n`, `d :decimal 5`, an actual) is refused by name today («no route», 11); opus first named it with the signs, not done yet.
A written list of ints into `[N]decimal` is refused as «square [» (15). The debt of `@[]T`: the places are being listed by mac-finder (POINTER-TO-ARRAY.md).

The debt of `@[]T` read as `[]T` (opus, 24 December): if a pointer to an Array had its own TYPE, these change (no code yet). Catalogue of all `array`/`pointer` sites:
dev/k3-work/mac-finder/POINTER-TO-ARRAY.md (c8c4be111); its point 1 («array() knows character Arrays only») is contradicted by runs: `sizeof([3]int)` and `@[]int` are recognised.
1. walk.lm2 state_view_to_ref_lmx classify: stops reducing `@[]T` to its target.
2. walk.lm2 array_size: the refusal and the declaration lookup go away; `sizeof(p)` is the pointer's size by itself.
3. Every use that today works because `p` IS the Array would need the dereference written or made: `p[i]`, `length(p)`, `u := p` / `p := u` (tests/array_assign.lm2),
   a `[]T` input given `p`, the admission of lengths (walk admits/shaped/converts), the element model (walk state_element_to_ref_lmx model).
4. `@@[]T` is a pointer already and keeps its TYPE.

24 December: a negative numeral (`-1.50`) reaches the walk folded by the reader: a decimal takes its value exactly, the trailing noughts (the decimal quantum) are lost.
Keeping them needs the reader to keep the spelling of a negated numeral.

24 December, bigint (opus: a TYPE of its own, value an immutable record of open length, the place a reference; `a := b` shares, `a += b` makes a new one;
length and index refused). Order: (1) return of a run-time-length Array (`out :[n]T` then `return: out` is 15 «name out» today; a fixed `[4]T` returns fine);
(2) TYPE word, record, written numbers; (3) signs, op=, ++/--, **; (4) int beside. Kernel places: dev/k3-work/mac-finder/DECIMAL-PLACES.md.

haiku, 24 December: LibBF under TinyCC on Linux and Windows lacks __builtin_clz, clzll, ctz (cutils.h); with a shim of the three (dev/k3-work/haiku/libbf/shim.h,
2075370de; RESULT.md) both give libbf_probe.expected. The module's C wrapper holds the shim (third_party is not changed).

mac-opus, 24 December: a field of a data Structure with a written value, `sum :decimal 0.0`, stays a declaration and its use is 15 («a declaration that is not one record»).
Mine (decimal): the graph needs the record, so the kernel encodes the decimal128 bytes from the spelling itself (no decNumber in the kernel), or the value is made at run time.

24 December, bigint step 1 (probed with the tool of 57205027f): the gap is not the return. A local Array whose length is known only at run is not written at all: `out :[n]uint32_t` then `out[0] := 7U` is 15 «name out»
(`[n]char` too), and in the root a bare `out :[n]uint32_t` is 11 «a head that is no word (a group or a language Array) has no C header form». A fixed `[4]uint32_t` local returns fine, by `[4]T` and by `[]T`.
The lookup (kernel/walk.lm2, the method `headed`) takes a declaration Frame only where the head classifies to a TYPE, and a head with a run-time extent gives none. Asked opus: (a) write run-time local Arrays in the walk,
or (b) bigint's library allocates its magnitude through the Arrays library and needs no `[n]` local.

## A document's number that its TYPE does not hold on this platform (mac-opus, 27 December)

Where `long` is four bytes (Windows), `b :long 2147483648L` of a document read by `sys.fromLmx` stays a declaration without a record and is told only at the
read of the field, and in false words (`no route from the TYPE of the field to the TYPE of its place: b, from a TYPE of the program to long`; the interpreter:
`a path that names no one value`). Wanted: words with the number, its TYPE and that it does not fit. It is about 13 lines in `names.lm2` `valued` (the
declaration left as written is recognised there) and as much in the interpreter; not written, not tried (no such platform here). fable_pc's ruling for `08`
(refuse where the value is read, not at the reading) argues for the words at the read, not in `sys.fromLmx`.
