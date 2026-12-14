# Square brackets in LMX

Brackets select an element in `a[i]`, a range in `a[1:4]` and an operation in `a [*] b`. How do we tell them apart? First [read the fields](../../html/LMX_grammar.en.md#array-slices), then resolve the names.

See also [slices](TERNARY_AND_SLICES.en.md), the [matrix operator template](TENSOR_EXPRESSIONS.md#matrix-operator-template), [operation depth](OPERATOR_DEPTH.en.md) and [type declarations](TYPE_DECLARATION_FORMS.md).

## 1. Where a group ends and what it means

- Indexing and TYPE forms in square brackets keep their own adjacency rules, as does `@`. An index opening `[` stands next to the expression it indexes; TYPE forms — `[n]@(N)T`, `[]@int`, `[n]@[m]T` — and `@` stand next to their operands. Thus `a [i]`, `[n] @(N)T`, `[] @int` and `@ x` are not spellings of those forms. The closing `)` of occurrence selection must immediately precede its name: `struct\(i)field`; a space after `\` is not prohibited by itself. A square in another role keeps its notation: operation `A [*] B`, standalone Array actual `f(a, [i])`, literal `[@A, @B]`, and the three-actual form `method(@(@A, @B) @(@A, @B) [@A, @B])`. Address-taking `@` also keeps its adjacency: `f(@ struct)` passes two arguments where `f(@struct)` passes one (the author, 12 December 2026; occurrence notation updated by the author on 13 December 2026).
First locate the closing bracket. Once the whole group is known, its fields can be interpreted.

- The general parser reads the content of `[ ]` as an ordinary Structure `[` with its fields. A colon with no head on its left is an atom, and a number, signed or not, is never a head. The brackets have no grammar of their own (grammar §5.5.1, §5.7).
- Semantic analysis at compilation or interpretation decides what a square Structure is, from the graph and from its position and content: operation first, then index or slice (§2, §5, §6). A TYPE prefix is analysed by the builder pass `sys\fromLmx` (primitive-type analysis). Square Structures have no other consumer; there is no second parser.
- The general parser owns every boundary: the closing `]`, nested groups and square forms, strings, exact names, comments and Mix marks. The analysing passes receive complete Structures and never scan source text.
- When a square is selected as ordinary indexing, its opening `[` is immediately adjacent to the complete expression on its left. Thus `a[i]`, `makeArray()[i]` and `a[i][j]` are allowed; `a [i]`, `makeArray() [i]` and `a[i] [j]` in the indexing role diagnose missing glue and are not reinterpreted as Arrays. This is role-specific, not a general rule that joins expressions across spaces. A standalone `[i]` actual, the three-actual form `method(@(@A, @B) @(@A, @B) [@A, @B])` and the operation `A [*] B` keep their roles.
- Same-name occurrence selection is now written with a round group: `struct\(i)field`. The closing `)` immediately precedes `field`; a space after `\` is not prohibited by itself, for example `struct\ (i)field` (author clarification, 13 December 2026). Earlier square probes remain facts of their source snapshots, not the current target. The graph form is specified in §7; code and native acceptance remain pending.

## 2. Recognition by position: operation first

Semantic analysis reads a square Structure in this order; a TYPE prefix goes to the builder pass `sys\fromLmx` instead.

1. **Operation first.** A single atom `op` is the operation without arguments. `A [*] B` has the Structure `[` with the atom `*`, and semantic analysis forms the operation `[*]`. A Frame headed by `op`, as in `[op: args]`, is the operation with arguments when `op` names a matrix operator in the one namespace of names (grammar §5.7; TENSOR §5.0).
2. **Index or slice.** A square that names no operation receives its role from position and context. In an index or slice role it belongs to the complete item on its left (§5); for ordinary indexing, `[` directly adjoins that expression. Once the context selects indexing, a space is a missing-glue error, not a fallback to an Array literal. In a TYPE position the square gives an extent, analysed by the builder pass `sys\fromLmx`.
3. **Position selects the remaining roles.** The position is a fact of the parse. Each role is selected without evaluating any argument:

| Position | Square Structure | Pass and role | Examples |
|---|---|---|---|
| TYPE, leading | unspecified extent or extent expression | builder pass `sys\fromLmx`: extent of the Array type | `[]int`, `[rows() + 1][cols()]int`, `[](sizes())int` — for a counter that is an expression, see the system-name Structure note below |
| VALUE, DATA, initializer | element stream | semantic analysis: Array constructor with ordinary group and field boundaries | `[]`, `[arr2]`, `[1 2; 3 4]` |
| Declaration head | empty pair before the external name | builder pass `sys\fromLmx`: Array declaration with its initializer when present | `[]: pending`, `[](pending)`, `[]: [1 2]` |
| Suffix of an item (INDEX, PLACE) | index, slice or occurrence before the external name | semantic analysis: index, slice or occurrence selection | `a[i()]`, `makeArray()[i]`, `a[i][j]`, `v[lo():hi():step()]` |
| Operation (rule 1 above) | atom or Frame headed by a matrix operator | semantic analysis: matrix operation | `A [*] B`, `A [*: 1:0] B`, `A [**] n`, `A .(d())[op: …] B` |

A counter that is an expression keeps its graph in a Structure with a system name — the written prefix sequence with `n0`, `n1`, … in the written order — and the template name is duplicated in the canonical type description, descriptions of one type unifying to the internal (the shortest) variant; the draft does not build this Structure yet ([the note](../../design/stage-3-translator/TYPE-TEMPLATE-STRUCTURE.md); the author, 12 December 2026).

4. **Admissibility.** A Structure that its position does not admit is rejected at its source location by the pass that analyses it. A matrix operation in a TYPE position is rejected: `[*: 1:0]int: a` is an error. An operation inside an extent argument is admitted: in `[(length(A [*: 1:0] B))]int: a` the outer TYPE receives an extent expression. `[rows() * cols()]int: a` is an extent expression and is admissible.

The position selects the role without executing any argument, and the consumer validates the values it demands. `[arr2]` in VALUE yields an Array with one whole element. `[]` in VALUE gives a present empty Array; in TYPE it gives an unspecified extent. In `[]: pending` the declaration still creates the Array instance descriptor in value. Missing element data is not an uninitialized Array. TYPE-only use creates the shared type description, not an instance; pointer-to-Array types use that same description.

## 3. Interface and cursor ownership

There is one cursor, the general parser's.

- For a square Structure the general parser returns the position immediately after its matching `]`. The analysing passes never return a position and never consume a following operator, TYPE base, adjacent suffix or caller delimiter.
- The analysing pass receives the Structure with its source span and its role, and returns one graph node. Source positions are facts of the parse, not stored beside the graph ([kernel, §1a](kernel-implementation.en.md#contract)).
- A missing closer is a syntax error of the general parser, with the location of its opener. A blank line cannot synthesize a closer.
- The general parser never pre-scans for an end. `{ … }`, `( … )`, strings, exact names and nested `[ ]` are consumed completely by the general parser; the analysing passes do not inspect their contents for delimiters.

<a id="bracket-boundaries"></a>
## 4. Separators and tokens

- The lexer recognizes complete tokens before a separator is tested. `:=`, `.:`, `->`, `<=` and other compound tokens are never split to obtain a separator. `::` is one token in the parser output; semantic analysis reads it as two separators (grammar §5.5.1).
- A pending `?` pairs first with the colon of the same region that follows it; `a ? b : c` is one operation `?:` (grammar §28). So `a[flag ? 1 : 2:6]` has start `flag ? 1 : 2` and stop `6`.
- `a[(f :: int -> int):end]` keeps the nested signature syntax inside its group; the group is one ordinary expression.
- A named option such as `reduce := min` is an ordinary named argument, and its `:=` is not an axis colon (TENSOR §5.2).
- A relation token inside an axis expression is written inside an ordinary group: `A [*: (axis * 2):(other + 1)] B`. The group is parsed by the general parser; no special arithmetic evaluator exists.
- A bound beginning with `{` delegates its complete Mix region to the general parser; its type is checked by the receiving contract after parsing.

## 5. Slice reading: semantic analysis

When position selects a square Structure with no matrix operation as an index or slice of the item on its left, semantic analysis reads its fields in order (grammar §5.5.1; [§28](LMX_grammar.en.md#conditional-slice-grammar)). Ordinary indexing follows the adjacency rule in §1.

1. An atom `:` is one separator. An atom `::` is two separators.
2. A colon that closes a pending `?` is part of the conditional (§4) and is not a separator.
3. Inside a square region semantic analysis reads every Frame `x: body` as the sequence `x`, `:`, body, recursively. A colon right after a name heads a Frame (grammar §5.5.1), so `values[lo:hi:step]` is the Frame `lo` with the Frame `hi` with `step`, `values[1:hi:2]` is the atoms `1` and `:` followed by the Frame `hi` with `2`, and `values[1:2:3]` is atoms only. All three give the same parts: start, stop and step from the flat sequence.
4. Calls and groups are fields as written. `values[lo():hi():step()]` has start `lo()`, stop `hi()` and step `step()`. The colon after `)` has no head on its left, so it is an atom (grammar §5.5.1).
5. Omitted fields are absent, not zero. `values[::2]` has an omitted start and stop, and step `2`. `values[0::2]` has start `0`, an omitted stop and step `2`. An empty group, as in `a[()]`, is a written field, not an omission.
6. One or two separators divide start, stop and step. A fourth slice part (three separators) is neither a parser nor a syntax error: the square stays as written, and semantic analysis refuses it at compile.
7. The result is an Index or Slice graph description: each present field is its full expression, and each omitted field is absent. Semantic analysis does not read the Array, normalize a bound or reject a zero step; these belong to the consumer ([slice contract](TERNARY_AND_SLICES.en.md#slice-contract)).

Accepted source forms, with the results of the slice contract:

```lmx
[8]int: a := [0 1 2 3 4 5 6 7]
int: flag := 1
@: selected := a[flag ? 1 : 2:6]
# [1 2 3 4 5]
@: alternating := a[::2]
# [0 2 4 6]
@: reversed := a[::-1]
# [7 6 5 4 3 2 1 0]
```

`a[::]` keeps three omitted fields; `a[()]` keeps one present expression.

## 6. Matrix operator arguments: the template method

The operation is the atom `op` or the Frame head `op` (§2). Its arguments are `args`: everything after the colon up to the closing `]`, as the general parser built them (TENSOR §5.0). Semantic analysis builds `MatrixActuals` with the fields `left`, `depth`, `right` and `args` (TENSOR §5.0).

One templated LMX method reads `args` into the configuration of TENSOR §5.2. The operator declares only its profile (TENSOR §4). There is no parser of the operator's own and no loop of its own.

| Source | `args` | Configuration (TENSOR §5.2) |
|---|---|---|
| `A [*] B` | absent | `axisRules` absent: whole matrix multiplication |
| `A [*: -> 1 0] B` | the output part only | `axisRules` absent; the output permutation applies after the product |
| `A [*: ()] B` | present empty group | `axisRules` present and empty: indexed outer product |
| `A [*: 1:0] B` | `1:0` | contract pair: `contract: 1 0`; multiply and sum |
| `A [*: 0=0, 2:1] B` | `0=0, 2:1` | match pair `0=0` and contract pair `2:1` |
| `A [*: 1:0 -> 1,0] B` | `1:0 -> 1,0` | contract pair and output permutation |
| `A [+: 1:0; reduce := min] B` | `1:0` and the setting `reduce := min` | indexed addition with the explicit minimum reduction |
| `[+: 1:] A` | `1:` | unary sum along axis 1 |

- Absent `args` and an empty group are different. An output part or a setting does not supply an empty group (grammar §5.7).
- `A [*(1:0)] B` is the same operation as `A [*: 1:0] B`: the atom `*` followed by the group `(1:0)`; with a name, `[op(1:0)]` is a Frame (grammar §5.7).
- The exact identifier `` `[*: 1:0]` `` is one name, including its backticks; its square characters create no region (grammar §5.7).

## 7. The closer and the input of semantic analysis

The general parser consumes the closing `]` once and returns the position after it. A different token, or the end of input, in its place is an error of the general parser.

The analysing pass receives one complete square Structure: its fields, graphs and contexts (position, role and source span). It receives no partial region and never sees a closer. Same-name field selection is not a square region: its current form is `struct\(myIndex())field`, with `)` immediately adjacent to `field`. A space after `\` is not prohibited, for example `struct\ (myIndex())field`; the former square spelling is not the new target.

<a id="square-occurrence-graph"></a>
**Target P0 graph form for occurrence selection (author clarification, 13 December 2026).** `struct\(i)field` keeps the whole system NAME template `(n0)field` in the Structure head and graph `i` in a separate editable field. The closing `)` remains attached to `field` through printing and reparsing; there is no separate trailing `)field`. P0 does not evaluate `i` or choose its semantic role. Two identical templates retain distinct graphs, parents and slots. Former square probes and snapshots with a separate trailing atom remain facts of their versions, not the current target.

Computed TYPE forms remain square: `[n]T` has P0 template `[n0]T` with field `n`, and `[n]@(m)T` has `[n0]@(n1)T` with fields `n` and `m`. Same-name field selection uses the round form `s\(n)field`; the occurrence number does not become a TYPE. Count it among all same-named physical slots of one owner in slot order, including fields of another kind and same-named TYPE heads; TYPE and callability do not filter them first. In D, `D\(5)field` selects slot 7, while `D\(6)field` is absent although physical slot 6 exists. The index expression returns `size_t`.

`field[k]` keeps its separate square head `field[`. In occurrence selection, the name immediately follows `)`: `s\(k)field` is allowed, while `s\(k) field` lacks the required attachment. The former spelling `s\[k]field` remains in historical snapshots. An unnamed square path step remains valid: `struct[ii] \ [i] \ [j] \ [k]` is still a parseable, mutable chain. The step `\ [i]` applies to the element selected by `struct[ii]`, and the following `\ [j]` applies to the preceding step result. The graph preserves the written path elements; semantic analysis joins them. This representation does not set argument boundaries in `f(struct[ii] \ [i] \ [j] \ [k] field)`.

## 8. Required acceptance observations

- In the indexing role, `a[i]`, `makeArray()[i]` and `a[i][j]` are accepted. `a [i]`, `makeArray() [i]` and `a[i] [j]` diagnose missing glue rather than succeeding as Arrays.
- Distinguish `struct\(i)field` from `struct\(i) field`: the second lacks `)field` attachment. A space after `\` is not separately prohibited.
- The standalone Array actual `f(a, [i])`, three-actual form `method(@(@A, @B) @(@A, @B) [@A, @B])` and matrix operation `A [*] B` keep their existing roles.
- Former square probes for occurrence selection, including a separate final `]field` atom, remain facts of earlier snapshots. The current occurrence form is `s\(k)field`, with P0 template `(n0)field` and a separate expression graph `k`. Square TYPE forms `[n]T` and `[n]@(m)T` retain templates `[n0]T` and `[n0]@(n1)T` with their separate expression fields.

- An unheaded free square has head `[`; prefixed TYPE forms retain their whole written heads. Each square region remains one Structure of the general parser, and successful parsing returns after its own `]`. A spaced `[ op]` preserves the same fields as `[op`.
- `A [*] B`, `A [*: ()] B` and `A [*: -> 1 0] B` keep three different configuration states.
- `a[lo():hi():step()]` stores three complete expression occurrences without evaluating them.
- For computed TYPE `[n]T`, target P0 template is `[n0]T` with field `n`; for `[n]@(m)T`, it is `[n0]@(n1)T` with two fields. For occurrence selection `struct\(i)field`, target template is `(n0)field` with separate graph `i`. Change the graph and verify parent/slot, printing and reparsing, then trace P0 → Builder → binding/selection separately. The former trailing `]field` atom is evidence of an earlier snapshot, not the target.
- `a[flag ? lo() : mid():hi()]` does not split the conditional's colon.
- `a[::2]`, `a[::-1]`, `a[(f :: int -> int):end]` and `a[index := 2]` keep their token boundaries.
- Strings and exact names containing `]`, `:`, `;` or `}`, and nested Mix forms, do not close the bracket.
- A nested `{...}` is consumed once by the general parser; the analysing pass does not rescan it.
- `[n + size()][m]int`, `a[n + size()]`, `[n + size()]` and an operation configuration keep their distinct roles.
- On success the square region ends at its own `]`. For a computed TYPE, P0 puts the attached name in whole system NAME template `[n0]T` and stores expression `n` in a separate field. Same-name occurrence selection uses the round form `(n)field` with P0 template `(n0)field`, not a square region. Other following fields and operators remain outside the square; on failure no closer is invented.

<a id="square-rejections"></a>
### Rejections by position

For each position, test the admissible forms and the rejection of every inadmissible one. Compare the phase, the source span and the owner of the boundary on files and on the same bytes in memory.

| Rejection class | Distinguishing test |
|---|---|
| Position inadmissible for the Structure | A matrix operation where an extent is required (`[*: 1:0]int: a`); a compact operation in an axis-extent position. Pair it with an admissible operation in an Expression and with an admissible operation inside an extent expression. |
| Body does not match its role | A required index field is absent; omitted slice fields are allowed. Test malformed axis rules or options. |
| Error in a delegated expression or bounded region | The general parser's own failure: a missing or foreign delimiter, the end of input before a closer, malformed nesting. A shielded `]` or `:` stays inside its token. |
| Several admissible readings | If the analysing pass cannot choose one reading, it rejects the ambiguity before any effect. |
| Value fails the selected contract | A zero slice stride, an invalid occurrence number or an invalid extent is rejected by the consumer. Record the successful parse and the separate consumer rejection. |
| Meaning refusal at compile | A fourth slice part (three separators) and an undeclared name. The square stays as written; semantic analysis refuses it at compile, and its code is assigned in stage 3. Record the successful parse. |

<a id="square-receiver"></a>
## 9. Shared receiver and arguments

The explicit call uses the exact key `60 5B 5D 60` (`` `[]` ``). With equivalent arguments, bracket notation and the explicit call share preparation and select the same method and body.

| Source | Explicit call |
|---|---|
| `a[i()]` | `` `[]`(source := a, index := i()) `` |
| Historical probe only: `struct\[myIndex()]field` | Earlier snapshot evidence; the current selector is `struct\(myIndex())field`, with no new `[]`-equivalence claim. |
| `v[lo():hi():step()]` | `` `[]`(source := v, slice := (start: lo(); stop: hi(); step: step())) `` |
| `[]` | `` `[]`(items := ()) `` |
| `[extent()]int` | `` `[]`(base := int, extent := extent()) `` |
| `A [*: 1:0] B` | `` `[]`(op := "*", left := A, right := B, args := (1 : 0)) `` |

The graph preserves the internal argument order, the absence of an argument separately from a present empty one, the external operands, the depth, TYPE, NAME and the receiving role. `name := field` supplies the written key even when a variable has the same name. Occurrences are counted from zero among the owner's same-named fields. Physical slot access `S[i]` and dense Array coordinates have their own contracts. Reads, writes and address-taking use the selected place.

Pointers to Arrays support the same admitted Array access, using their existing target's type, length and storage; no descriptor is allocated merely to index a pointer. Graph navigation `struct[i]\[j]\[k]` follows successive values and is separate from adjacent coordinate suffixes of one flat tensor. A pointer being indexable does not make it `lmx` or enable automatic expansion. The anonymous group `(a b c)` is not a `lmx`; `(a b c)[0]` is not authorized by its graph representation. A standalone `[items]` keeps its ordinary Array VALUE constructor role.

Arguments can be computed. Parsing, printing and clean graph construction retain their expressions without running them. The consumer obtains each demanded argument once, in contract order. A slice obtains the source and each present start, stop and step. A named occurrence obtains the owner and index before selecting by name. User matrix methods are installed by ordinary declarations.

Acceptance compares targets, arguments, effects, results and rejection phase for each pair. [End-to-end checks](#square-acceptance).

<a id="square-acceptance"></a>
## 10. End-to-end acceptance of bracket notation and explicit calls

Run each pair from the same initial state. Compare its selected method and argument map or actual body, then its place, TypeRef, result and effects. Record the rejection phase separately, using the [rejection classes](#square-rejections).

| Check | Distinguishing observation |
|---|---|
| General parser entry and return | `v[cond ? a[j] : hi():stop()]` has two square Structures. Each owner consumes its `]`, and the conditional keeps its colon. Repeat with nested Mix and a shielded `]`, using file and buffer input. |
| Same-named occurrence number | D has the fields `field=10, a=100, field=20, field=30, b=200, field=40, field=50, field=60` in order. `D\(5)field`, `D\(myIndex())field` and the explicit call with index 5 select 60 at physical slot 7. A write through the selected place changes the sixth same-named occurrence. Count all fields with that NAME, including other kinds and same-named TYPE heads; TYPE and callability do not filter before counting. `D\field` requires a number when the considered set is ambiguous; `D\(6)field` is absent even though physical slot 6 exists. An outside variable of the same name does not affect NAME. |
| Path-step dereference | Compare `s\\p[i]` with `(s\\p)[i]`, check `s\\(i)field = \(s\(i)field)` and check `s\(\p)[i] = (s\\p)[i] = (\(s\p))[i]`. In the first case the index belongs to the right-hand step before dereferencing; in the second `p` is selected from `s`, then the outer `i` indexes the result. Evaluate the base and index once each; the selected step is also used as a PLACE and address source, for example `s\\field := 5`. Ordinary TYPE and access checks remain. |
| Call boundary | In the admitted call position, `s\\method: 2` uses the same step as `s\\method(2)` and dereferences its result after the argument. `(s\\method): 2` is an explicitly grouped receiver. This rule does not extend to TYPE. |
| Occurrence expression effects | Two calls to `myIndex()` return 0 and 5. Observe reads of 10 and 60 with two evaluations. Repeat writes and address-taking. A skipped branch makes zero calls. An evaluation error propagates before writing. |
| Slice | For `v[startFn():stopFn():stepFn()]`, obtain the source, start, stop and step once each, in order. A failing `stopFn()` prevents `stepFn()`. Read the backing after the effects of the bounds. Cover omissions, `[::2]`, `[::-1]` against `[:-1:-1]`, a zero stride and the overlapping `v[::-1] := v`. |
| Value, TYPE and declaration | `[]` gives an empty Array; `[arr2]` gives one element. `[]T` has an unknown extent, `[0]T` a zero extent and `[](2)T` two axes. Both `[]int: v` and `[]int: v := []` have an Array instance descriptor; neither is uninitialized. Contrast `[3]int: v`, whose fixed storage is allocated immediately without capacity, and `@[]int: p`, whose TYPE descriptors exist without creating a target Array instance. In `[rows() + 1][cols()]int: a := makeValues()`, parsing makes no calls, and consumption evaluates each demanded expression once. Cover compatible groups and the ambiguous initializer under the [Array contract](ARRAY_STORAGE.en.md). |
| Place and access chain | In `[2][2][2]int`, linear index 5 and `[1][0][1]` select the same place. Compare with successive `\` steps in a Structure, `plane[i][:]`, and `v[-1]` against `v[-1:]`. Do not execute an invalid physical access in native L2. |
| Recognition and configuration | Test full designators in `A [\] B`, `A [/] B`, `A [*] B` and `A [**] n`. Distinguish axis-rule, slice and conditional colons. Compare `A [*: 1:0] B` with `A [*: f():f2(args)] B` when the calls return 1 and 0. Check one `*` designator, two full axis expressions including `f2`'s arguments, and one relation token. Both counters stay at zero during parsing. On demand, each call executes once under the selected method's contract, and the result matches the constant form. Apply the same checks to explicitly grouped axis expressions and to a computed named actual. |
| Method and result | For `A=[1 2; 3 4]` and `B=[5 6; 7 8]`, the bracket product and the explicit call give `[19 22; 43 50]`. Elementwise `A * B` gives `[5 12; 21 32]`. Explicit `()` gives an outer product with 16 elements. Test `A [*: -> 1,0] B` without a contract, `1:0`, `0=0`, `0*0`, unary reduction and explicit depth. A user designator with a path or exact name takes both forms through its declared profile. |
| Codec and routes | Compare the boundaries and roles in the original and restored `fromLmx(toLmx(S))` graphs, including NAME and the source occurrence expression. Compare target, result, effect order and cause of failure in the interpreter and native routes. The explicit receiver has a four-byte key; `` `[*: 1:0]` `` remains one exact name. |

The general parser and the preparation of the graph by the analysing passes belong to grammar acceptance. Execution of access and codec state restoration are checked in the kernel stage. Numerical profiles follow tensor acceptance.