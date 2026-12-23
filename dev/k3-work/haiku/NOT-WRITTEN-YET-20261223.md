# «Not written yet»: what the translator still refuses, and what the book says (haiku, 23 December 2026)

Draft. Source of the rows: `family/conversions/table/refusals-06613c4ca.tsv` (36 acceptance rows that expect refusal 15; every one answers 15 on 06613c4ca). Book sentences: `finder/REFUSALS-BOOK-20261223.md` (main 3f4f300e5); the six «legal» lines I read myself in `html/LMX_semantics.en.md` (:475, :1618, :1630, :1881, :1883). Columns «form» are filled from the one-line reading of the test files (workflow `wp8ay3cx7`), not yet in this draft.

Reading rules: «legal by book» = a sentence states the form directly; «nearest» = the topic is named, the form is not decided by it; «no sentence» = no sentence of the book, so the author decides.

Totals (36): legal by book 6 (control_calls_c04, c18, c19, c20, c21, c22); nearest 17 (of which c09 is close to legal: the headed form in CODE is named, the nested method is not); no sentence 13.

| # | case | translator refusal (06613c4ca) | book sentence | reading | form (one line) | owner |
|---|---|---|---|---|---|---|
| 1 | test_expression | a test that the build-test phase would execute | :1468 stored `test:` is data, runs in the build-test phase | nearest | `test: (value + 1) @CheckExpression\positive` | unassigned |
| 2 | test_unreadable | the same test refusal | :1468 | nearest | `test: value > 0` | unassigned |
| 3 | type_word_input | a system TYPE name on an input | — | no sentence | `short :int` | unassigned |
| 4 | shape_local | a pointer place takes a target of another layout | :2409 the first source of one merge supplies the model layout | nearest | `a :@S @(ShapeLocal\G\g)` | unassigned |
| 5 | pointer_other | the same pointer refusal | :1501 a pointer formal retains a shared target | nearest | `a :@Model @Other` | unassigned |
| 6 | pointer_return_other | the same pointer refusal (return) | — | no sentence | `return: @Other` | unassigned |
| 7 | pointer_return_field | a field behind a returned pointer | — | no sentence | `return: g\get()\n - 3` | unassigned |
| 8 | pointer_field_initial | a field declaration that is not one record link | :1167 the selected implementation supplies the initial value | nearest | `p :@Model S\link` | unassigned |
| 9 | computed_field | a computed field of the graph read as a value | :447 a computed description keeps its source expressions | nearest | `return: S\j` | unassigned |
| 10 | view_refused | a view taken of a Structure or an Array | :709 a View is an ordinary Array with a system parent | nearest | `p :@[]@ @x` | unassigned |
| 11 | os_branch_absent | a call under os: with the other branch missing | — (`os:` not found in the books) | no sentence | `return: OsBranchAbsent\pick\run()` | unassigned |
| 12 | os_branch_signature | the same os: refusal | — | no sentence | `return: long` | unassigned |
| 13 | os_branch_other | the same os: refusal | — | no sentence | `linux:` | unassigned |
| 14 | refused_structure_zeros | a copy into an element of an Array of Structures by value | — | no sentence | `xs :[2]Model [0 0]` | unassigned |
| 15 | walk_v3_refused_p2_pointer | a counted step of a value p | :1822 pointer depth counts pointer levels | nearest | `p\(1)n := 13LL` | unassigned |
| 16 | refused_same_fields_field | a pointer place takes a target of another layout (equal fields) | :1501 | nearest | `Holder\link := @Same` | unassigned |
| 17 | refused_same_fields_return | the same (return) | — | no sentence | `return: @Same` | unassigned |
| 18 | refused_same_fields_initial | the same (initial) | — | no sentence | `p :@Model @Same` | unassigned |
| 19 | refused_structure_array | a copy into an element of an Array of Structures by value | — | no sentence | `xs :[2]Model [0 0]` | unassigned |
| 20 | method_table_by_path | call_method first in a table of method references read by path | :1881 `p :@ @method` declares a pointer without calling | nearest | `first :@Op @(MethodTableByPath\add_one)` | unassigned |
| 21 | refused_structure_element | a copy into an element of an Array of Structures by value | — | no sentence | `xs[1] := @Model` | unassigned |
| 22 | int_pow | power of int, sign 0 | :2317 powers follow the selected numeric contract | nearest | `return: 6 ** 4` | unassigned |
| 23 | double_pow | power of double, sign 112 | :2317 | nearest | `d :double 6.5 ** 2.0` | unassigned |
| 24 | refused_computed_default_address | the address of a method whose input has a computed value | — | no sentence | `target :@Lib\Entry @(Lib\rows\total)` | unassigned |
| 25 | arrays_pointer_depth_m11 | an array of Structure through a pointer of depth 2 | :1822 | nearest | `pp :@(2)int @p` | unassigned |
| 26 | control_calls_c04 | call_method until in ControlCalls\c04 | :1618 an anonymous `until` body runs in the current activation | **legal by book** | `until: n > 0` | unassigned |
| 27 | control_calls_c09 | call_method inner in ControlCalls\c09 | :1618 the headed form in CODE calls its head (nested method not named) | nearest, close to legal | not identified by the reader; to look at by hand | unassigned |
| 28 | control_calls_c18 | an operation whose operands only a conversion joins (call through a pointer) | :1883 `b(args)` calls a stored callable pointer | **legal by book** | `return: p()` | unassigned |
| 29 | control_calls_c19 | the same operation (after reassignment) | :1881 `p := @otherMethod` changes its target | **legal by book** | `return: p()` | unassigned |
| 30 | control_calls_c20 | call_method until in ControlCalls\Upto\step | :1618 a named Structure with an `until` postcondition is a callable | **legal by book** | `until: q@ > 2` | unassigned |
| 31 | control_calls_c21 | call_method until (continue in until) | :1630 after `continue` the loop tests its condition | **legal by book** | `until: n > 3` | unassigned |
| 32 | control_calls_c22 | operand_field calc (occurrence form) | :475 an ambiguous reference requires `(number)name` | **legal by book** | `return: Dupin\calc((1)a := 9)` | unassigned |
| 33 | refused_array_field_text | an Array field with a written value in a Structure by value | — | no sentence | `name :[]char "xyz"` | unassigned |
| 34 | registry_mixed | a registry that holds a method beside a declaration line | :2767 registries are ordinary data Structures | nearest | `prototype:` | unassigned |
| 35 | path_through_root | a path through a pointer field of the graph | :450 heading of 5.5.1 only | nearest | `got :int Holder\model\a` | unassigned |
| 36 | refused_throws_expression | throws inside a larger expression | :1673 `throws` lists failure names | nearest | `return: 1 + Failing\fail()` | unassigned |

Owners: the categories of Opus's list go to their owners (sonnet: arrays as input and result; coder: `S\(i)field`, a place by value in a group; mac-opus: failures with a value; examples: call_result and context with type(sample)). Rows 14, 19, 21, 33 (Arrays of Structures by value) and the array rows are the candidates for those owners; the assignment is Opus's, not mine.

Not yet done: section (2), the count of programs in `dev/k3-work/examples` and in the matrices that meet each `note(state "…")`; it needs translations on WSL and waits for a slot. Finder's lists: `dev/k3-work/finder/NOTE-STATE-LIST.md` (289 calls: walk 278, unit 11, unit_declarations 0), `EXAMPLES-LM2-LIST.md` (129 .lm2: kernel-3 15, programs 114).

## Found on 23 December (on 97f9f1ea9)
- Cast of a value to a Structure name: `return: (cast: (Model) 7)` — refused with exit 15, «a form is not written yet: cast run in Case\run». Program: dev/k3-work/haiku/refusal_smallest/c3_cast_value_user_record.lm2 (on main).
- The sentence fifth quoted («a cast TYPE that is not one system TYPE name is not written in this slice», L1Unit) did not reproduce in eight candidates (c1, c5, c7, c8 accepted; c4, c6 showed my own call errors). Attempts: dev/k3-work/haiku/refusal_smallest/README.md.

## Count on the kernel of main 97f9f1ea9 (haiku, 23 December; shared translator 97f9f1ea9; one translation each)
- Matrix over all ordered pairs: 20 programs, 60 cells each = 1200 cells, 0 differs (family/conversions/table/matrix/out-97b/summary.tsv).
- Places (family/places/programs, 50 programs): 17 run (exit 0); 33 refused: «a form is not written yet» (an Array from a value that is no written list, square, a place of the TYPE of a Structure s by pointer or path, path_level, call_method), «the local is read before anything gives it a value» (3, the value of an unset place; sonnet's check), «the call leaves out an input» (3).
- Examples (dev/k3-work/examples, 114 programs, no kernel-3 copies): 64 translate; 36 «a form is not written yet» (by the form: call_method 7, name 7, path_level 5, throws 3, array_element 3, declaration 2, context_chain 2, operand_field 1, frame_nogroup 1, square 1, group_of_many 1, and 3 more with the same head); 14 other refusals (unset local read, a call with a missing input, a path through a modifier, a TYPE that names nothing, a group assignment with unequal places).
- The 36 acceptance rows (refused:15) were not yet rerun on 97f9f1ea9; their answers on 06613c4ca are in family/conversions/table/refusals-06613c4ca.tsv.
- The cast refusal of fifth (group arena_chains with its splice call) is reproduced on this kernel: refusal_cast_chains/ (patches and README). It is not in the counts above: the examples and places do not hold it.

## Found by the setjmp probe (haiku, 23 December 2026, product j150)
- A DATA field that is a pointer to a C TYPE, read by a path: `where :@c.jmp_buf` as a field of Holder, with `Holder\where := @buf` and `c.setjmp(Holder\where)`. Refused, exit 15: «a form is not written yet: path_level where in Land\run». The file as it stands: probes/jump_landing/setjmp_door.lm2 (on main after the share of this day).
- A local of a C TYPE read by a door call before anything gives it a value: `buf :c.jmp_buf` then `c.setjmp(buf)`. Refused, exit 11: «the local is read before anything gives it a value buf in Land\run». probes/jump_landing/setjmp_v1.lm2.
- The address of a C-TYPED local given to setjmp (`c.setjmp(@buf)`) translates (exit 0), but the generated C is `setjmp(&buf)`, a jmp_buf * against the parameter of setjmp: TinyCC with -Werror refuses it («assignment from incompatible pointer type»). probes/jump_landing/setjmp_v2.lm2. Working form: `c.setjmp((cast: (@) @buf))` (setjmp_v3.lm2): translates, builds and runs on Linux, exit 42, the leap lands and the statement after the deep call does not run.
