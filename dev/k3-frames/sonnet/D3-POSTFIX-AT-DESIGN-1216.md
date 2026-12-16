# D3: the postfix `@` (the dereference) in Binding, Expression, Typing and the lowerer (design note, 16 December 2026, Sonnet; for the lead's and Haiku's reading before any code)

The census of `lower_draft` on the S7+S8 tree (`2a3ed814b`, 1283 of 1872 methods lowered, 589 refused) has one rule behind most of what is left: **the language writes a dereference as a postfix `@`**
(P3-BINDING.md: «Разыменование записывается постфиксным `@`, а взятие адреса — префиксным `@`. `@p@` означает `(@p)@`»; L1_spec 19), and **three places know only the prefix `@`**. The lead's split of
16 December: E7 and E17 mine, B1 Haiku's, and since they are ONE rule, one of us implements it. This note says what the rule is, where each of the three symptoms comes from, and a design in which the
three parts are one change. Nothing is coded. Everything below was read in the tree of main `4c5b3a0e0`; no part of it was run.

## 1. The numbers (census after S7+S8, 589 refused methods)

| rule | methods | the form it stops at (the census examples) | what is missing |
| --- | ---: | --- | --- |
| **B1** | 206 | a WORD with the `@` glued behind it: `original_axis@ := 17U`, `value@`, `out_count@ := bytes`, `result@ := 42` | Binding looks up the whole word `value@`, which names nothing (the same step it already takes for an index, `a[`, it does not take for a glued `@`) |
| **E7** | 174 | an operation after a GROUP and its `@`: `(cast: (@int) slots[0])@ != 5` (at `!=` 13, `=` 11, `:=` 14 of the 40 listed), `(fields\graph)@ != work`, `(roots\owner)@ = 0` | the sign `@` has only the prefix use in the table of signs, so after a value it is taken for a prefix operation that waits for its operand, and the next infix sign finds no left operand (E7: too few operands) |
| **E17** | 89 | a cast or a return whose last operand ends with `@`: `(cast: (@KernelArena) (roots\canonical)@)` (at `cast` 33 of the 40 listed), `return: (fields\count)@` (at `return` 7) | the same: `@` is a third root of the list of the cast, which wants two (the TYPE and the value), or a second root of the return, which wants one |
| | **469** | **= 79.6% of the 589 refused, 94% of the upstream front (497)** | |

The census of the sources (counted by a script over `kernel/*.lm2` and `tests/*.lm2`, strings and comments left out): **1543** postfix `@` after a group, `(x\y)@`; **798** after a word, `x@`; **0** doubled
(`x@@`), **0** before a step (`x@\y`). **The prefix `@` before a group, `@(`, is NOT an atom `@` followed by a group: it is a Frame whose head is `@`** (a head glued to its parenthesis, like any call head;
the reference case `address_of_method_expr` of `tests/expression-reference.txt` has `list frame @` for `r :@ @(f)`), so the sign table never sees it and the new suffix use cannot touch it. It stands 168
times in the sources (a bare `@` followed by a group, strings and comments left out), and **78 of those stand right after a value or a TYPE** in the text: 47 are declarations `name :@Type @(path)` and
31 are actuals such as `put(arena graph @(arena_lexical_result\run))` and `select(... (cast: (@KernelLmx) fields\ticket) @(RunningWork\ticket_admission\same) (cast: (@@) @taken))`. An earlier version of this
note said that no `@(` follows a value; that was wrong as a text pattern (found 16 December by re-scanning), and the conclusion holds for the reason above: these are Frames. A standalone atom `@` exists
only where the written `@` is not glued to a following base: after a group (`(x)@`, 1543 times), after a quoted text or a square. After a WORD the glued `@` is part of the word's own atom (`original_axis@`,
the word of the B1 refusal), so a separate atom `@` is never a postfix of a word.

## 2. What exists

- **The rule of the documents** (LMX_semantics.en.md 2091 and 1781, LMX_grammar.en.md 1097): «Dereferencing uses postfix `@`: `ptr@`. Prefix `@` takes the address of a variable's place, or the address of a
  directly named Structure itself. **Address taking binds more strongly than dereferencing, which binds more strongly than the `\` transition.** Thus `@ptr@` returns the original pointer value, and
  `@int_value@` the original integer value.» And: «`@p` addresses the variable place; `p@` dereferences. `@p@` restores the value of `p`. To dereference the whole selected path, use `(S\p)@`; to
  address its place, use `@(S\p)`.» So `@x@` is `(@x)@` and it is valid for a non-pointer.
- The sign table (`Expression binding_to_ref_walk`, expression.lm2 line 95) has one row for `@`: `Operand\uses\prefix`, priority 0, threshold 140, kind `address`. The rows of `++ --` are the model of a sign with
  two uses: `Operand\uses\prefix | Operand\uses\suffix 150 0 140 Expression\kinds\increment`. The comment above the row of `\` already says «the step of a path, and the dereference of what follows it, bind as
  the suffixes do, and tighter than every prefix».
- The use of a sign is decided by its neighbours, not by spaces (`Operand left_right_allowed_to_int usage`, operand.lm2): a value on the left and a value on the right with the infix use allowed is infix;
  a value on the left and the suffix use allowed is suffix; a value on the right is prefix. «Formatting is never kept» (the author), so adjacency cannot be used and is not.
- Typing types a suffix node as what its argument is (`Typing suffix`, typing.lm2 line 352: a copy of the TYPE of the left side, which is right for `++`), a prefix `@` as the pointer to it (`prefix`, kind
  `address`, `pointered`), a step as the target (`target`).
- The lowerer writes a suffix node as `(` argument `)` and the sign (lower.lm2 `form = Expression\forms\suffix`), which is the L1 text of a dereference, `(p)@`; a word is written by its spelling, so a glued
  `value@` of a local is written as it stands, and a place of the DATA is written by `Lower job_slot_result_holder_to_int place`.
- Binding resolves the word of an index, `a[`, by taking the `[` off before the lookup (`walk_slot_word_to_int resolve`, mode 2). Nothing does it for a trailing `@`.

## 3. The design: one rule, three small parts

**The rule.** A dereference is a postfix `@`. Where it is written after a group it is the atom `@`; where it is written after a word it is the last character of the word's atom. Either way it is the suffix
`@` of what stands before it, binds as a suffix (150), and its type is the target of the TYPE of its argument.

1. **Groups (E7 and E17): one row of the sign table, with two strengths.** `@` gets the suffix use besides the prefix one, and the row says the order of the documents with its two numbers, which are
   different fields: the **threshold** (the strength of a prefix sign that waits for its argument) **160** and the **priority** (the strength of the suffix use) **155**, above the `\` step (150, as the
   suffixes `++ --`). The grouper reduces a pending prefix when a sign of lower strength arrives, so: `@x@` first reduces the prefix (160 against the suffix's 154) and groups as `(@x)@`; a bare `@`
   before an operand and a step, `@ x\f`, groups as `(@x)\f`; a suffix after a step, `S\p@`, groups as `S\(p@)` (the suffix wraps the last operand, the step still waits); `p@\f` as `(p@)\f`; `-p@` as
   `-(p@)`. The rule of `usage` then does what is needed with no new code: `(g)@ != 5` has a value on the left and an infix sign on the right, so `@` is a suffix; `@(g)` after an operator has no value on the
   left, so it is a prefix. The readings that change: a bare `@` between two values, `a @ (b)`, now reads as `(a@)` and `(b)`; and the old threshold 140 (below the step's 150) grouped a bare prefix `@`
   before an operand and a step as `@(x\f)`, against the documents. There is no occurrence of either in the sources (checked: no bare `@` before a non-group operand, no `@(` right after a value).
2. **Words (B1): the word the lookup sees is the stem, the leading marks first, the trailing ones after.** `walk_word_container_first lookup` (binding.lm2 2118) already takes the leading `@` marks off
   («the @ it starts with are pointers taken of what it goes on with»); it takes a trailing `@` off the tail too (one, the sources have no more), and the stem is looked up; the result is bound at the slot of
   the atom as for any word. The node stays ONE operand node, and what makes it an address and/or a dereference is the spelling of its own slot, which Typing and the lowerer read: the leading marks are
   applied first and the trailing ones after, as the documents say, so `@int_value@` is the integer and `@ptr@` the pointer.
3. **Typing: the dereference is `target`, applied after the address.** `Typing suffix` keeps copying the TYPE for `++ --` and takes the target for kind `address` (one level of pointer less); `Typing word`
   (typing.lm2 `word`) applies `pointered` for the leading marks, as it does, and then `target` once for a trailing `@`: `@int_value@` is `int`, `@ptr@` the TYPE of `ptr`, `p@` the pointee of `p`. A target
   that does not exist (`p@` of an `int` that was not taken the address of) is the refusal the step already gives.
4. **The lowerer.** A suffix node is already written `(argument)@`. A word with a glued `@` is written as it stands where it is a local or a field; where it is a place of the DATA the access to the place
   is written by `place` and the `@` after it (the same append the plain operand will need in S8's index writer: one line each).

Why not split the word into two nodes in the grouper (an operand node and a suffix node over one slot)? It is the more uniform form, but the table of signs finds a sign by the text of the slot, which for
`value@` is no sign; it would need a field on the node and a change in every consumer that asks for the sign of a node; and no field makes more than two nodes now. The design above changes the table, one line
of the lookup, one case in Typing, and one append in the lowerer.

## 4. What the three symptoms become

- B1 (206): the word `value@` resolves to `value`; the operand is typed as the target of its TYPE.
- E7 (174): `(g)@ != 5` is a suffix node and an infix node over it; `(g)@ := v` is an assignment to the dereference of a place, which the lowerer already writes as `\(f\p) := 3` or `(cast: ...)@ := v`.
- E17 (89): the roots of the cast are `(TYPE)` and `(value)@`; the return has one root.

Each of these methods will then reach the next layer, which is unknown (the rules behind them), so the census after this change, not this table, says how many of the 469 lower.

## 5. Risks and the tests

- **The two strengths.** The first version of this note had one shared row and the reading `@p@` = `@(p@)`, justified by «the same value for every pointer». That was wrong: the documents order the three
  operations (address, dereference, step) and say `@int_value@` is the original integer; `@(x@)` would refuse it for a non-pointer. The row above (160 and 155 against the step's 150) gives the order of the
  documents with the fields the table already has.
- A bare `@` between two values changes its reading (§3.1): none in the sources. The reference of `tests/expression.lm2` pins every grouping: its cases for `@` get the suffix twin.
- Cases. `tests/expression.lm2` (groupings): `(g)@ != 5`, `(g)@ := v`, `f((T) (g)@)`, `@(g)`, `a := @(g)`, `@(g)@`, `S\p@`, `(S\p)@`, `p@\f`, `-p@`. Typing: `@int_value@` is `int`, `@ptr@` is the TYPE of
  `ptr`, `p@` is the pointee, `(S\p)@` the pointee of the whole path. `lower-run-reference.txt`, with values: `deref_word_local` (a local `p :@int` and `p@`), `address_then_deref` (`@int_value@` is the
  integer, `@ptr@` is the pointer), `deref_group_place` (`(lm_s place)@`), `deref_assigned` (`p@ := 9` through the address of a local, as `indexed_input_written_through`), `deref_then_step`
  (`p@\f` of a pointer to a record of a layout).

## 6. Who

The three parts are one change: a table row, one line in Binding, one case in Typing and one append in the lowerer, with their tests. Haiku's tree is open on `binding.lm2` and `expression.lm2` (f1 and the
registry), so nothing is coded before his publication (Haiku has not started B1; the lead has assigned all four parts to me as one slice, D3). Proposal: the same agent does all four and one gate checks them, because the word case (B1) and the group case (E7, E17) share the Typing rule and the
test cases. I am free now and have read all four places; if Haiku has started on the Binding line, he takes parts 2 and 3, I take 1 and 4, and one commit is made of the two.

## 7. Part 5, the L1 emitter (found 16 December while preparing the patch; the note above stops at the lowerer)

The lowerer writes the dereference as L1 text, `(place)@` and `p@` (a suffix node is written `(under)sign`; a word keeps its glued `@`), and the L1 chain reads that text with the same Expression, Binding
and Typing, so parts 1 to 3 make it pass. **The printer to C does not**: `l1_emit_expr.lm2` writes a standalone `@` after an operand as a refusal (`operator_missing`, the branch «the address of a name, written
as one word or as @ and the name»: `@` before an operand is `&`, `@` behind one is refused), and a word ends with `@` as an identifier with an `@` in it. Only the legacy prefix `\p` (`*p`) is printed, and the
lowerer refuses it on purpose (`kernel3_legacy_prefix_dereference`). So D3 has a fifth part:
- the printer writes the postfix `@` behind an operand as C's index 0 of what is already written, `(x)@` as `(x)[0]`, `p@` as `p[0]`, which is the dereference in a streaming writer (C's prefix `*` would need the
  start of the operand, already written); a step, an index or `++` that follows is refused as after the legacy `\p` (`deref_step`, `deref_state := 2`); with the address in front, `@p@`, the two cancel and the word
  is `p` (the semantics: `@ptr@` is the pointer, `@int_value@` the integer);
- its cases in the emitter test (`x: (p)@`, `x: p@`, `x: @p@`, `x: p@ := 3`), and so the gate of D3 runs the entries `l1_emit_expr` and `l1_unit` as well (the lesson of S4-A: a new expectation that never ran is
  unverified).

### 7.1 What `[0]` is not: the pointer to a function (the lead's caveat, 16 December)

`x[0]` is `*x` for a pointer to an object, and for a word, a path, a group or a call result alike, because the index binds as a suffix to all that is already written (`a\b@` is `a -> b[0]`, the
dereference of the member, as the Binding strips the mark and selects the whole path first). It is **not** `*x` for a pointer to a FUNCTION: C forbids indexing one, while the language documents
`(b@)(args)` for a stored callable pointer (semantics 11.4: «`(b@)(args)` dereferences first and then calls the obtained target»). The printer has no TYPE of a local, so what it can know it refuses
exactly, and the rest is left to the front and to the C compiler:
- a call or an index whose HEAD carries the glued mark, `b@(a)` and `p@[i]`, is refused with the rules of the prefix dereference, `deref_call` and `deref_step` (cases 69 to 71);
- the form `(b@)(args)` is, to the printer, a group after an operand: refused as `operator_missing` at the top of an expression; inside the actuals of a call a group after an operand is
  the next actual (a comma) and the graph keeps no adjacency to tell it from the call of a group, so there the printer cannot see the form: the front is to write it as one node;
- the LOWERER, which holds the head kind of the declaration the place was made by, refuses the dereference of a place that is a reference to a method (the head kind `signature`) with
  `kernel3_reference_deref_pending`: calls through references go through the bridge (S4-E), never through an index;
- what stays open, for the lead: a WORD of a C function pointer TYPE that is dereferenced without a call. Its `[0]` is rejected by the C compiler (a visible failure, no silent miscompile) and it can
  only come from hand-written L1 text, since the lowered text of the kernel names its references by `@KernelLmx`; the TYPE of such a word is Typing's to refuse (a `suffix` of kind address over a
  function pointer TYPE has no target TYPE), which is a change of Haiku's file and is not made here.

## 8. One rule for the address before a step (the lead's ruling of 16 December, after the first publication of this note)

In a VALUE the address binds before the step: `@x\y` is `(@x)\y`, the step from the address, exactly as the spaced `@ x\y` (point 1 above: the threshold 160 of the prefix row). The place of a selected
path is addressed by `@(S\p)` and the whole selected path is dereferenced by `(S\p)@` (LMX_semantics 2091, LMX_grammar 1097). Two places of the kernel read it otherwise and are made to follow it:
- **Typing** read the pointer marks of the first word of a path as taken of the WHOLE path at every step (`leading`: `@x\y` typed `@T`). That reading is right for a TYPE path only: `@Calls\Body` is
  the pointer TYPE, one form. The step now applies it only where its sort is a TYPE; in a value the step has the TYPE of its right side. **The one existing expectation that moves** is typing
  `path_address` (`@q\m`): `(\ @q<@@Rec> m<int>)<@int>` becomes `(\ @q<@@Rec> m<int>)<int>`; it is the only value path with a leading mark among the 204 binding, 188 expression and 232 typing cases
  (the other `@Name\Name` of the references are TYPE paths in a declaration or a cast, which keep the whole-path reading because their step is a TYPE).
- **The lowerer**: the hunk of S4-B that wrote the address of a stepped place, `@Holder\place`, as `@(place)` followed the old reading. No source used it (none of the 26 methods that S4-B lowered
  or touched writes such a step), and it is replaced by the exact refusal `kernel3_step_from_address_pending` until the step from an address is lowered.
- Cases (expected texts written from the rules, not filled from a run): expression `address_glued_then_step` (`(\ @inner m)`), `address_apart_then_step` (`(\ (pre @ inner) m)`, which the old
  threshold 140 grouped as `(pre @ (\ inner m))`); typing `path_address_apart` (`@ q\m`, `<int>`, as the glued `path_address`).
