# LMX_semantics.en.md against the author's texts: calls and DATA (texts, 23 December 2026)

Item 1 is WITHDRAWN: the author, 23 December: an initial value that the method does not read is not computed (`LMX_blog/2026-12-23-unused-initial-value-is-not-called.md`). Our sentences were right.

Portion 2: `docs/spec/LMX_semantics.en.md` (`O` below), lines 781-1205 and 1529-2581: roles, names, assignment sites, callables, arguments, binding, frames,
compilation. Read whole; nothing is edited. `S` is `html/LMX_semantics.en.md`, `B` is `LMX_blog/`. The kernel was not looked at again except where said.
Other places of the same sentence were found by search in `docs/spec`, English side; the Russian editions follow them. L1_spec, L2_spec and the rest are not read yet.

## 1. Contradicts him

| # | Ours, with all the places found | His |
| --- | --- | --- |
| 1 | A computed value of an input left out waits for the first read. O:1606 «A deferred computation retains its ordinary demand and context.»; O:1660 «Initial values are evaluated on demand.»; O:1964 «an unused one does not run»; O:2371 (B23); O:2463, 2465 (the example with `if flag`), 2467, 2471, 2473, 2475, 2489, 2491. Also CORE:512, L2_L3_CODING_INSTRUCTION:742, our guide:822, L1_spec_en:260, L2_spec_en:565 | B `2026-12-23-declared-value-computed-in-the-frame-at-the-call`; S:1167. The two specs cite his word of 12 December for «until a read demands it»; the word of 23 December is later |
| 2 | `sys.compile([@S])`, `sys.translate([@S])`. O:231, 233, 2509, 2523. Also CORE:273, 847, 851; L1_spec_en:325; L2_spec_en:681; our LMX_grammar.en:451; our guide:1001; kernel-implementation.en:1104, 1115, 1144; INTERPRETER_AND_NATIVE:199 | S:3769-3770. Waits for the kernel, by your ruling |
| 3 | `node` as an operation. O:1738 «`node` remains a reserved operation»; O:1740 says both that and «bare `node` is an ordinary name». Also CORE:472, 553; L1_spec_en:181, 222; L2_spec_en:144, 422, 693; OPERATION_FORMS:220 | S:2179. O:420, O:2096 and L2_L3_CODING_INSTRUCTION:101, 582 already follow him. O:420 has lost words: «This form replaces the former `\` and `\`» |
| 4 | O:1022 «Assignment to that bare name, `Struct1 := Struct2`, is refused with or without `const:`.» | S:2327 «`A := B` assigns the fields of `B` to the fields of `A` by position»; B `2026-12-19-structure-assignment-is-group-assignment` «без каких-либо доп запретов и костылей». O:852 and O:2072 already follow him |
| 5 | O:1190 «The order of evaluation of actual arguments remains as the LMX rules establish; carrying over the C precedence table does not carry over the peculiarities or the unspecified order of evaluation of C.»; O:2092 (C12) «Later actuals and the body are not executed» | S:1161 «The order in which the arguments of one call are evaluated is not defined, as in C»; B `2026-12-20-no-evaluation-order-beyond-c`. O:1962 already follows him |
| 6 | O:1596 a declaration in CODE «checks the type on its own line and, when a value is written, assigns» | S:851: reaching CODE `x :int touch()` «creates a second place at the same frame level». O:2290 already follows him |
| 7 | A single declaration reached through its TYPE. O:2285 «CODE `fresh :int 5` declares a new Structure `int` with field `fresh`»; O:2288 «For two `field :int` declarations the path `struct\(index)int\field`». Also CORE:589 «can declare a fresh head and field» | S:272 «there is no intermediate `int` field»; S:2173 `S\(i)field`; S:851. His own site has the old path in two places: see below |

## 2. A ban, a permission or a mechanism he never gave

| # | Ours | Note |
| --- | --- | --- |
| 8 | O:979 «An absent value is written as `nil: T`, for example `nil: int`» (also kernel-implementation.en:527) | Found neither in `html/*.en.md` nor in `LMX_blog/`. S:107-125 has absence by TYPE and `nil` without a head |
| 9 | O:981 «`int: 54554878477838734` returns the number on successful admission or sends a failure to `catch`» | Not found in his texts. S:400 has `int:` as the head of a group |

## 3. Describes what is no longer there

| # | Ours | Today |
| --- | --- | --- |
| 10 | The choice among declarations by the actuals. O:2336 (R15) «The readings are equal; more than one resulting variant is an error.»; words of the same time in O:1899, O:1962 «separately for each possible declaration», O:1996 (A22) | S:1123 «Argument count and types do not choose among same-name targets». O:2044 and O:2060 already follow him |
| 11 | `code\` as the beginning of a path. O:1574 «Explicit paths from `D` and the path `code\` retain the original `D` and `C`»; O:2471 «`D\x` and `code\x`» | S:2185 «`data` and `code` name roles and create no hidden header fields»; S:3422 |
| 12 | O:1178 «the inspected selfbuild implementation, which does not yet implement `**`» | The former implementation is archived. The kernel's table has the sign (`operations.lm2:159`) |

## His own site: the path of a single declaration (for you, with the other replacements)

S:272 and S:2173 give the direct path; three places, the same lines in both editions, still go through the TYPE. By S:272 they would read:

| Place | Old | New |
| --- | --- | --- |
| `html/LMX_semantics.{en,ru}.md:887` | `Model\(1)int\x`, «Read 8 from `x` in the second occurrence of `int`» / «Прочитать 8 из поля `x` во втором вхождении `int`» | `Model\(1)x`, «Read 8 from the second occurrence of `x`» / «Прочитать 8 из второго вхождения `x`» |
| `html/LMX_semantics_guide.{en,ru}.md:461` | `Model\(0)int\x`, `Model\(1)int\x` | `Model\(0)x`, `Model\(1)x` |
| `html/LMX_semantics_guide.{en,ru}.md:598` | `CodeGraph\run\(0)int\local` | `CodeGraph\run\(0)local` |

The kernel should confirm the last one: `run` holds the declaration `local :int 5` and the assignment `local := 9`; I did not check that the assignment is no occurrence of `local`.

## CORE item 4, checked in the kernel (by reading)

A group `int: a := 1, b` «stays the tree it was written as» in the clean graph (`builder.lm2:180`), and each of its cells declares a name of that TYPE
(`interpreter.lm2:858`). I found no dense `[2]int` for it. So CORE:578 is wrong by S:400, and the kernel is not at S:400 either. I would write in CORE his sentence,
and leave the kernel's state to you.

## Next portion

O:1-780 (values, names, types, `satisfies`, construction), then 2583-3190.
