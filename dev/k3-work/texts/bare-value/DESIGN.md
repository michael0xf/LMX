# A value read through a bare `:@`, in compiled code (mac-opus, 26 December 2026)

Plan item 37, slices 5–8 of [the page of `fable_pc`](../../../k3-actors/fable/COMPILED-CODE-AND-THE-GRAPH-20261224.md), whose rule the author approved the same day and the book holds (`html/LMX_semantics.en.md`, 9.1.4, the paragraph «A value read through a step by name»). Over the join of 224 (34ffc4039) after my four parts. Slices A and B are written (`apply.py`).

**What stands.** `fifth` built the search: `Names\arena_structure_bytes_count\held` finds the slot of the one field of a name, and `Walk\state_unknown_path_to_int` writes a path of such steps. A field that is no Structure ends with «a value read through a step by name is not written yet», when the program runs.

**What is added.**

1. *At translation* the read gets the TYPE that its position states. First the receiving places: a typed declaration, an assignment to a typed place, an input, a declared result. Then the other operand of an operation. Then a literal or `nil` beside it, which takes the TYPE of the field. Where nothing states a TYPE, the translator refuses by words that ask for it.
2. *At run* the last step is asked by a method beside `held`, which takes the address of the stated TYPE too. The TYPE of the record is the same address: the answer is the address of the value, and the read is a load. Another TYPE: the row of the pair in the conversion table of the arena of the running Thread (`ConversionTable row find`, `admits`); the value converted goes into a local of the frame that the caller gives, and its address is the answer. No route: the failure at the access, by words that name the field and both TYPEs.
3. Beside an operand only a route that widens without loss is taken (`ConversionTable kind_of`: identity, widen); any other is the failure.

**Slices, each with its rows on both roads.**

| Slice | What | Rows |
| --- | --- | --- |
| A | a receiving place, the same TYPE; another TYPE fails by words | declaration, assignment, input, result; a wrong TYPE; a missing field |
| B | a receiving place, a conversion by the table | an integer narrowed (low bits), widened, `int` to `double`; a pair the table forbids |
| C | the other operand; a literal and `nil` | `message\units > 0`, a floating field, an address beside `nil`; a wider field refused; two such reads refused |
| D | the find is kept at its place in the frame | the same Structure twice, another Structure, the graph changed between |

**What must not change.** A program that has no such step: its C is the same byte for byte, the kernel's own among them. A store through a bare `:@` stays refused: the page does not order it.

**State, 26 December, 19:15.** Slices A and B are one part: a declaration, an assignment, a result and an input of an arithmetic TYPE take a value found by name; its own TYPE or one that the table of the running arena routes. Eight rows of eight by the second generation. The kernel had no method that converts a value while a program runs, so `Names\arena_from_value_into_place` does it as C would. Between two integers of which the table says nothing (`longlong` has no rank there) the conversion is the built-in one of the book, 2.6.

Slice C has a row that waits for it: s1406/01a of `cloud-fable-3`, `return: item\n > 0` with `item :@`; `fifth` left it to this part. Until C is written such an operand is refused, with the words «The TYPE `lmx` (a link) in this operation is not written yet».

Proved: the generations over the join and my four parts are equal, and the source of the join with the four by the new tool is the same C as before but the signature of the text. Not proved yet: the neighbours, the interpreter's answers to the eight programs. A pointer place that receives an address found by name is not in A.
