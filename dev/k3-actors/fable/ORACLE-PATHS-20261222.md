# The oracle for addresses, dereferences and paths: the sentence behind each record (fable_pc, 22 December 2026)

Ordered by Opus. `ORACLE-PATHS-20261222.txt` holds 36 records in the format of `tests/parser-set-reference.txt`
(`== record path-bytes expected-bytes mode split offset line phase catalogue`, the path, the tree; the byte counts
are a script's, the other numbers of the head are the reference's own). **Every tree is written from the source file
and the sentences, never from what the Reader prints: I ran nothing and looked at no run for them.** Where a tree
agrees with an accepted record of `reader-own-reference.txt` the row says which.

`:N` is a line of `html/LMX_grammar.en.md` unless the row says semantics (`docs/spec/LMX_semantics.en.md`).

## The records

| Record | Source | The sentence |
| --- | --- | --- |
| 187 | `demo: ⏎     cycles\iterate: ⏎         step :size_t 2U ⏎     return: total` | as record 188, with `return: total` |
| 188 | `demo: ⏎     cycles\iterate: ⏎         step :size_t 2U ⏎     return` | the path keeps its body on its last step: «`S\field\method(args)` is retained as one LMX Structure headed `\`» (grammar :1083), and «whether a body was written in parentheses, in short form or as a block is a spelling and is not retained» (:987), so `a\b: x` is `a\b(x)` (the lead's ruling A); `step :size_t 2U` is a finished declaration, printed by its value; a bare `return` is a field kept as written (:510) |
| 195 | `numbers: ⏎     demo: ⏎         total :size_t 0U ⏎         cycles\iterate: item :int numbers\next() ⏎             step :size_t 2U ⏎         return: total` | as record 196, with `return: total` |
| 196 | `numbers: ⏎     demo: ⏎         total :size_t 0U ⏎         cycles\iterate: item :int numbers\next() ⏎             step :size_t 2U ⏎         return` | the path keeps its body on its last step: «`S\field\method(args)` is retained as one LMX Structure headed `\`» (grammar :1083), and «whether a body was written in parentheses, in short form or as a block is a spelling and is not retained» (:987), so `a\b: x` is `a\b(x)` (the lead's ruling A); «When vertical children follow an inline tail, entering and leaving their level creates a separate Structure field» (:347); the tail is a declaration kept as written (its value is a call) |
| 201 | `right :@[]` | «A composite form can omit the base» (grammar :939): `@[]` is one composite value with no element named, so the declaration stays as written (READER-FORMS section 7) |
| 233 | `x: a[i]\[j]\[k]` | «Graph paths such as `S[i]\[j]\[k]` follow successive structures» (semantics :167): three steps of one path |
| 236 | `x: @y` | «Attached prefix `@x` takes an address … Both are unary Structures» (grammar :152), one Structure for each @ (the accepted op_address) |
| 237 | `F(T @x)` | two actuals: «`f(a -b)` … a unary minus adjoins its operand» (grammar :417), the same for the address sign (:152) |
| 238 | `x: @@y` | «Attached prefix `@x` takes an address … Both are unary Structures» (grammar :152), one Structure for each @ (the accepted op_address) |
| 241 | `x: 1@` | «attached postfix `x@` dereferences» (grammar :152); the head is the name of the form, `var@` (:743); a number is an operand like any other |
| 245 | `x: @(D\field)` | «To address the complete path result, write `@(S\field)`» (grammar :745); `@(…)` is the head `@` with its body in parentheses, as `f(…)`, and the parentheses of a body are not retained (:987), so the path is the one field of `@` (the lead's ruling of 22 December after helper's table; I had kept the group) |
| 258 | `p :@a\b[1] x` | the value is not known when the graph is built, so the declaration stays as written (semantics :1491); the TYPE is a path whose first item is the Frame `@` of `a`, as the accepted own case `decl_type_path_is_cast_shaped` reads `:@Calls\Host` and as a cast group reads the same TYPE (grammar :745; corrected 22 December: the one name `@a` was wrong before a path step) (grammar :345; the lead's ruling B) |
| 261 | `z :int sizeof(@x)` | the value is not known when the graph is built, so the declaration stays as written (semantics :1491): the cell `:`, the TYPE as one value, the value |
| 284 | `p :@@`Exact Model` ⏎ cells :[5]`Exact Model` ⏎ refs :[]@`Exact Model` ⏎ return: @`Exact Model`` | the source declares no Structure of that name, so the three declarations stay as written; after the colon the TYPE is a head: an exact name behind `@@` makes it a composite of two parts, a square makes it a composite as well (READER-FORMS section 7); in `return: @…` the `@` stands where a value stands and is the unary Structure of :152 |
| 286 | `p :@int @value ⏎ pp :@@int @p ⏎ return: @value` | the value is not known when the graph is built, so the declaration stays as written (semantics :1491): the cell `:`, the TYPE as one value, the value; `return` is a field kept as written (grammar :510); the TYPE after the colon is the head as written, one name: «in `ptr :@Model @myModel` it is `@Model`» (grammar :345; the lead's ruling B) |
| 289 | `value :int 7 ⏎ p :@int (cast: (@int) @value) ⏎ return: @value` | the first is a finished declaration (semantics :692); the second stays as written (:1491); the cast as the accepted index_on_cast_group prints it; the TYPE after the colon is the head as written, one name: «in `ptr :@Model @myModel` it is `@Model`» (grammar :345; the lead's ruling B) |
| 361 | `x: a.Lib\T` | «One dot between an initial identifier and its first member is accepted for any identifier root: `library.member\child`» (grammar :1091); the record's name says refused, the grammar does not |
| 758 | `a\b` | a path is one Structure headed `\` with its steps (grammar :1085, «The entire path is attached»; the accepted op_path_two) |
| 759 | `a \ b` | «`a \ b` is three values, the middle one being the scope» (grammar :1085) |
| 760 | `a\ b` | «and `a\ b` is an error» (grammar :1085); the place is that of the accepted backslash_glued_before_refused, the same source |
| 761 | `a \b` | «Leading `\` selects lexical scope, as in `\state`» (grammar :1085); the accepted backslash_scope_prefix, the same source |
| 762 | `x: @x` | «Attached prefix `@x` takes an address … Both are unary Structures» (grammar :152), one Structure for each @ (the accepted op_address) |
| 764 | `x: @@x` | «Attached prefix `@x` takes an address … Both are unary Structures» (grammar :152), one Structure for each @ (the accepted op_address) |
| 771 | `x: @arr[i]` | «`@encoded[i]` takes the address of the selected element» (grammar :745); the accepted index_word_under_address |
| 773 | `x: a[i]\b` | a path is one Structure headed `\` with its steps (grammar :1085, «The entire path is attached»; the accepted op_path_two); the index belongs to the head `a[` (:501) |
| 774 | `x: a\(i)b` | «`S\(number)field`. The whole `(number)field` head is retained» (grammar :1095): one step with a composite name; READER-FORMS V7 and section 7 |
| 775 | `x: a\ [i] b` | «`a\ b` is an error» (grammar :1085); the place is that of the accepted backslash_glued_before_field_refused, the same source |
| 780 | `x: a\b` | a path is one Structure headed `\` with its steps (grammar :1085, «The entire path is attached»; the accepted op_path_two) |
| 781 | `x: a \ b` | «`a \ b` is three values, the middle one being the scope» (grammar :1085) |
| 782 | `f(a\b)` | a path is one Structure headed `\` with its steps (grammar :1085, «The entire path is attached»; the accepted op_path_two) |
| 783 | `f(a \ b)` | «`a \ b` is three values, the middle one being the scope» (grammar :1085) |
| 784 | `a\b: x` | the path keeps its body on its last step: «`S\field\method(args)` is retained as one LMX Structure headed `\`» (grammar :1083), and «whether a body was written in parentheses, in short form or as a block is a spelling and is not retained» (:987), so `a\b: x` is `a\b(x)` (the lead's ruling A) |
| 785 | `a \ b: x` | «`a \ b` is three values, the middle one being the scope» (grammar :1085); the colon heads the word it touches (:1006) |
| 786 | `a\`x y`` | a path is one Structure headed `\` with its steps (grammar :1085, «The entire path is attached»; the accepted op_path_two); an exact name keeps its backticks (grammar :175) |
| 787 | `a \ `x y`` | «`a \ b` is three values, the middle one being the scope» (grammar :1085) |
| 820 | `stack\items[i]: x` | the path keeps its body on its last step: «`S\field\method(args)` is retained as one LMX Structure headed `\`» (grammar :1083), and «whether a body was written in parentheses, in short form or as a block is a spelling and is not retained» (:987), so `a\b: x` is `a\b(x)` (the lead's ruling A) |

## The shapes, after the lead's rulings of 22 December

Two of my three choices were turned, by sentences the lead opened; I agree with both.

1. **A path before a colon is not a head.** I had `frame head="a\b"`. The path is one Structure headed `\` (:1083)
   and the body belongs to its last step, since how a body was written is not kept (:987): `a\b: x` is
   `a\b(x)`. Records 784, 820, 187, 188, 195, 196.
2. **After the colon of a declaration kept as written, `@` before a plain word is the head, one name** (`atom
   "@int"`), by :345. I had the unary Structure there. The unary Structure of :152 stands where a value stands: in a
   list, in a cast's group, after `return:`. An exact name or a square behind the `@` makes a composite. Records
   258, 284, 286, 289.
3. Unchanged: in 195 and 196 the deeper line is a separate Structure field of the last step `iterate`, by :347.

Seven of these records were also written by fifth with the Reader's output before him. Two agreed letter for letter
(201, 261); the five others differed in exactly the two points above.

## Records of the same kinds that are NOT in the file

| Record | Why |
| --- | --- |
| 765 `x: x@y`, 768 `a\@b` | refusals (READER-FORMS R7); no accepted record fixes the place of the refusal, and I do not derive a column |
| 766, 288 | no difference of this kind: `@(2)int` with a constant count is the finished TYPE `@@int`, so the head the reference has is right |
| 973, 1087, 1089 | a Mix mark inside a word (V9): with the Mix slice |
| 416 | the depth modifier (V1): fifth's |
| 132, 242, 249, 267, 295, 345, 346, 562, 926-932, 1018, 1095, 1096, 1100 | they hold binary operations as well: helper's |

## What a disagreement means

A run that compares this file with the Reader gives findings of two kinds: the Reader's, or this page's. The three
choices above are the places where the page is most likely the one to change.

## Portion 2: a path that holds a call (asked by the lead, 22 December)

fifth and helper found that no record of any reference holds a path that ends in a call, and that the dump printed
the head of such a call as one word (`stackf`), so nobody could have seen what the graph held. The cases are in
`ORACLE-PATH-CALLS-20261222.txt`, 18 of them, in the format of `tests/reader-own-reference.txt` (new names, the
source with its backslashes doubled, the tree), built by `oracle/build_path_calls.py`. **From the sentences of
`html/LMX_grammar.en.md` alone; I did not look at what the Reader builds.**

### The question: the path in the head of the call, or the call in the path

**The call is a slot of the path.** The sentences:

- «`S\field\method(args)` is retained as one LMX Structure headed `\`. Ordinary slots of its `storage` contain
  pointers. A computation Structure in a slot is evaluated to obtain the pointer for the next transition» (:1083). The
  written example IS a path that ends in a call, and it is ONE Structure headed `\`: `method(args)` is its last slot.
- «The whole `(number)field` head is retained, with the number expression and name or call inside» (:1095): a call
  stands inside a step.
- The grammar's own `light\(choose(type(pixel)))\white()` (:1111): a computation in the middle slot, a call in the
  last.
- «A computation in a path preserves these boundaries and must yield a pointer when its result continues navigation»
  (:1120): a call may stand in any slot, not only the last.
- The lead's ruling A of this morning for `a\b: x` rests on the same :1083 with :987, and record 820 has it so.

A Frame whose head is the text of the path (`frame head="S\f"` with `x`) has no sentence. It is the former
parser's carrier, as the atoms `]q` were: one name made of what the grammar keeps as slots. It also cannot hold
`S\f(x)\g(y)`, where the call is in the middle.

**What it means for the kernel, said plainly:** every path call of the kernel's sources is read so by the documents,
and the walk and L1 read the path from the head today (the lead's word; I did not open them for this). So this is
one change of the graph's shape with every consumer of a call behind it, not a mend of the Reader alone. Whether the
dump's former print hid a graph that was already right is what fifth's answer will show.

### The cases

| Case | Source | The sentence |
| --- | --- | --- |
| path_call_last | `S\f(x)` | «`S\field\method(args)` is retained as one LMX Structure headed `\`. Ordinary slots of its `storage` contain pointers. A computation Structure in a slot is evaluated to obtain the pointer for the next transition» (:1083): the call is the last slot of the path, a Frame of its own |
| path_call_last_colon | `S\f: x` | the same graph as the line above: «whether a body was written in parentheses, in short form or as a block is a spelling and is not retained» (:987); record 820 of the set has it so for `stack\items[i]: x` |
| path_call_after_two_steps | `S\f\g(x)` | «`S\field\method(args)` is retained as one LMX Structure headed `\`. Ordinary slots of its `storage` contain pointers. A computation Structure in a slot is evaluated to obtain the pointer for the next transition» (:1083): the call is the last slot of the path, a Frame of its own; the steps before it are plain slots |
| path_call_after_two_steps_colon | `S\f\g: x` | the same graph as the line above: «whether a body was written in parentheses, in short form or as a block is a spelling and is not retained» (:987) |
| path_call_then_call | `S\f(x)\g(y)` | «`S\field\method(args)` is retained as one LMX Structure headed `\`. Ordinary slots of its `storage` contain pointers. A computation Structure in a slot is evaluated to obtain the pointer for the next transition» (:1083): the call is the last slot of the path, a Frame of its own; a call in the middle is the «computation Structure in a slot» whose result gives the next transition |
| path_call_then_call_colon | `S\f(x)\g: y` | the same graph as the line above: «whether a body was written in parentheses, in short form or as a block is a spelling and is not retained» (:987) |
| path_call_indexed | `S\f(x)[i]` | «`S\field\method(args)` is retained as one LMX Structure headed `\`. Ordinary slots of its `storage` contain pointers. A computation Structure in a slot is evaluated to obtain the pointer for the next transition» (:1083): the call is the last slot of the path, a Frame of its own; an index after a call is the operation `var[]` over the call and the index (the accepted index_on_call), and it stands in the step, as the accepted index_path_step has `s\m[i][j]` |
| path_call_from_scope | `\f(x)` | «Leading `\` selects lexical scope, as in `\state`» (:1085): the Structure headed `\` with one slot (the accepted backslash_scope_prefix), here the call |
| path_call_from_scope_colon | `\f: x` | the same graph as the line above: «whether a body was written in parentheses, in short form or as a block is a spelling and is not retained» (:987) |
| path_call_occurrence | `S\(1)f(x)` | «`S\(number)field`. The whole `(number)field` head is retained, with the number expression and name or call inside» (:1095): one composite step of two parts, the group of the number and the call. D for the place of the call INSIDE the composite; the other reading is a Frame whose head is the composite `(1)f` |
| path_call_occurrence_colon | `S\(1)f: x` | the same graph as the line above: «whether a body was written in parentheses, in short form or as a block is a spelling and is not retained» (:987) |
| dotted_name_call | `math.cos(x)` | «One dot between an initial identifier and its first member is accepted for any identifier root» (:1091) and «A dot inside a word remains part of the name» (:150): `math.cos` is one name, so this is an ordinary call and no path |
| dotted_name_call_colon | `math.cos: x` | the same graph as the line above: «whether a body was written in parentheses, in short form or as a block is a spelling and is not retained» (:987) |
| dotted_root_path_call | `math.cephes\sqrt(x)` | «Every kernel package separates its first field with one dot and later steps with `\`: `math.cephes\sqrt`» (:1087): the first slot is the dotted name, the last the call |
| dotted_root_path_call_colon | `math.cephes\sqrt: x` | the same graph as the line above: «whether a body was written in parentheses, in short form or as a block is a spelling and is not retained» (:987) |
| path_call_empty | `S\f()` | «`S\field\method(args)` is retained as one LMX Structure headed `\`. Ordinary slots of its `storage` contain pointers. A computation Structure in a slot is evaluated to obtain the pointer for the next transition» (:1083): the call is the last slot of the path, a Frame of its own; a call with no argument is the Frame with an empty body (the grammar's own `light\(choose(type(pixel)))\white()`, :1111) |
| path_call_empty_colon | `S\f:` | the same graph as the line above: «whether a body was written in parentheses, in short form or as a block is a spelling and is not retained» (:987); a short form with nothing after its colon has an empty body |
| call_then_path_step | `f(x)\g` | «`S\field\method(args)` is retained as one LMX Structure headed `\`. Ordinary slots of its `storage` contain pointers. A computation Structure in a slot is evaluated to obtain the pointer for the next transition» (:1083): the call is the last slot of the path, a Frame of its own: here the FIRST slot is the computation, «A computation in a path … must yield a pointer when its result continues navigation» (:1120) |

### Two shapes that are mine

1. `S\(1)f(x)`: I put the call INSIDE the composite step, parts `(1)` and the Frame `f` with `x`, by «with the number
   expression and name or call inside». The other reading is a Frame whose head is the composite name `(1)f`. For the
   lead.
2. `S\f(x)[i]`: the index stands in the step, `var[]` over the call and `i`, as the accepted `index_path_step` has
   `s\m[i][j]`; not `var[]` over the whole path.
