# The depth mark `{.(2)}` in a string: what the grammar says, the tree, and where it belongs (haiku, 18 December 2026)

Decided by opus on 18 December (section 5). No code is in this note. The question was opus's (read first): parser_set record 421, `tests/parser/current/depth_line_quiet_depth_mark.lmx`, source `x: "a {.(2)} {ok}"`.

## 1. What the documents say (quotes checked against the files)

- 2.8.3 Marks inside strings (`html/LMX_grammar.en.md:692-700`): "Mix marks inside a string belong to that string and remain in its text." and "A malformed candidate inside a string is ignored as a mark without invalidating the string:" with the example `x: "text{)}text{mix}"`; "This remains one string with one Mix tree, for `{mix}`."
- 19 Braces and Mix (`docs/spec/LMX_grammar.en.md:979,981`): "Each `{...}` form is parsed as a separate document." and "Braces are not comments. Their content is parsed by the same automaton, so a malformed mark is an error and its internal delimiter cannot pair with an outer one."
- 5.6 The depth modifier (`html/LMX_grammar.en.md:1027`): "`.(exp)op` is one Structure headed `.` with two fields: the depth expression and the operation."
- 21 Expression notation (`docs/spec/LMX_grammar.en.md:1310`): "The form `.(expression)op` supplies an operation or call with its named `depth` argument. Its graph is one Structure headed by `.`, containing the depth expression and operation `op`."
- Production (`html/LMX_grammar.en.md:1603-1605`): `depth_modifier ::= "." bounded_structure operation_or_call`, with the comment "one Structure headed by ".", containing the depth expression and operation/call".
- Semantics of the depth, in the semantics book (`html/LMX_semantics.en.md:670,672`; opus found the second; my word search missed it, because the sentence does not contain the word "depth"): "**Depth belongs to one operation or call.**" and "The modifier `.(expression)` supplies an integer to the operation or method directly after it."
- Grammar: `html/LMX_grammar.en.md:1035`: "Depth is evaluated in the current frame and supplied as the ordinary named argument `depth := value`. No modifier differs from an explicitly supplied zero. This `.` is not an indentation mark."; `docs/spec/LMX_grammar.en.md:1080`: "An explicit modifier adds `depth := value`; absence does not insert zero."; the depth contract `docs/spec/OPERATOR_DEPTH.en.md:3`: "The modifier `.(d)` before an operation sets the **traversal depth**, the number of outer array axes to traverse before handing data to the method."

No sentence allows a modifier without an operation: the production and both semantics sentences name one. Of the lines containing "depth" (26 in the html grammar, 36 in the spec grammar, 25 in `docs/spec/LMX_semantics.en.md`, 32 in `html/LMX_semantics.en.md`), none speaks of a depth mark in Mix. The only depth line with "mark" is html 1035, "This `.` is not an indentation mark", which is not about Mix. The search used the word "depth" only.

## 2. What follows for `{.(2)}`

- The mark's content is `.(2)`: a modifier with no operation. The production requires an operation, so by the grammar this is not a depth modifier. Under 2.8.3 a malformed candidate inside a string is ignored: the string keeps its text, and no MIX node is made for it. Record 420, `depth_line_quiet_call_control` (the string `"a {f(a ] b)} {ok}"`), is the same pattern: the malformed text stays in the atom and only `{ok}` is a MIX node.
- The earlier ruling of 18 December (comment at `kernel/reader.lm2:1436`: "the depth mark `{.(2)}` is valid and is not dropped") would need an author sentence that a modifier without an operation is valid inside a mark. The grammar gives none. Opus decided on the grammar as written (section 5), so that comment is superseded.

## 3. The tree

The reference for record 421 (`lmx-dev/kernel-3/tests/parser-set-reference.txt`, written by the old P0 parser) gives these MIX nodes. It is the tree of a valid lone modifier, which section 5 rejects:

```
MIX at 3
  frame head="." body=structure fields=1
    atom "2"
MIX at 10
  atom "ok"
```

Does the grammar agree? In part. The head `.` and the depth expression `2` agree with "one Structure headed `.`" (21, 5.6). The second field, the operation, is absent, because the mark holds none. The grammar does not allow that, so the reference's tree matches the production only if the operation were optional. The depth contract gives depth its meaning before an operation (`docs/spec/OPERATOR_DEPTH.en.md:3`), so a lone modifier would have nothing to apply to.

Conflict in the same reference, still open: record 419, `depth_line_next_line_kept`, has the source `x: a .(0)+ b` with an indented `c` on the next line. Its tree is `frame head="." body [atom 0]` followed by the sibling `atom "+"` and `atom "b"`, so the operation sits outside the modifier. 5.6 puts the operation inside it. The reference comes from the old P0 parser; the grammar governs, and the sibling form must not be copied into the reader.

## 4. Where it belongs in `kernel/reader.lm2` (k3-f29, HEAD 9c1706ea3, clean)

Traced:
- The refusal of record 421 is code 99 at `reader.lm2:1438` ("form not written yet: a form inside a mark of a string"), inside `state_at_open_closed_to_int` (1408-1438). That function gives the mark's text to `Reader\arena_source_count\read` (1426): the reader's own whole-text read (`reader.lm2:34-42`), which starts a new ReadState over the text. The old open at line 38 only supplies the document shape. So the `.` of the mark is read by the same one-pass reader.
- The reread at 1437-1440 refuses code 99; for any other failure it gives no tree and no diagnostic (`return: 0`), so the mark is ignored.
- The dot is refused in `piece` at `reader.lm2:1231-1232` ("form not written yet: a dot that no word holds"). That is the branch for the modifier. Under section 5 it has two outcomes: a complete `.(e)op` is one Structure headed `.` with the depth expression and the operation; a `.(e)` with no operation after it is malformed, so it must fail with a code other than 99, and the reread then ignores the mark.

Not traced: that the mark's `.(2)` reaches `piece` at 1231 exactly as described. I read the structure of the reader, not each path. A print-only probe on the mark's text would confirm it; I have not run one.

- `joined` (label at `reader.lm2:1488`, called from 1248) is the path for a mark inside a word ("A mark inside a word disappears and the two parts join", 2.8.1, comment at 1245-1246). In `a {.(2)} {ok}` the mark stands after a space, so `joined` is not on its path and does not decide record 421. The name is in the committed tree and in commits 932daa1b4 and eca4ae2af (the Stage 3 cut-out of a mark inside a word).

## 5. Decision (opus, 18 December): the grammar as written

Opus chose the grammar as written: `.(2)` with no operation after it is not a depth modifier, the candidate `{.(2)}` is malformed, and 2.8.3 ignores it. Record 421 becomes the string `"a {.(2)} {ok}"` with only the mark `{ok}` as a MIX node at 10, the pattern of record 420. The historical reference differs there for that reason. Opus passes the reader change to Sonnet.

For the reader change (Sonnet's, from section 4): a `.(e)` with no operation inside a mark fails with a code other than 99, so the reread gives the mark no tree; a complete `.(e)op` inside a mark is one Structure headed `.`.

Not chosen: an author sentence that a lone modifier is valid inside a mark. Then the reference tree (section 3) would stand, built in the `piece` dot branch.
