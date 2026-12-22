# The notes of the walk: refused by a sentence, not written yet, or a guard (fable_pc, 22 December 2026)

Ordered by Opus. **Paper only.** Main c3104dd23: `Walk\state_form_to_int\note` is called 200 times, 197 in
`kernel/walk.lm2` and 3 in `kernel/unit.lm2`, under about 135 names. I read the method, the head of every call (its
condition and the comment over it, by a script), the path from a note to the tool's exit, and the sentences quoted
below. **I did not read the code around each of the 200 calls.** So the table has a fourth column: where the name
and the comment do not settle the class, the row says what has to be read at the site. That reading is helper's.

`S` is `docs/spec/LMX_semantics.en.md`, `H` is `html/LMX_semantics.en.md`, `G` is `html/LMX_grammar.en.md`.

## 1. What happens today

`note` keeps the first name met in `state\form` and answers 1 (`walk.lm2:277-287`; its comment: «a form that the walk
does not write yet»). The unit turns it into one diagnostic whose rule is the text «a form is not written yet:
<name> <word>» (`unit.lm2:1107-1123`), an entry of `errors` of `sys.compile`. The tool ends with 11 for any entry of
`errors`, and the service answers `notTranslated` for 11 (`tool_checks.py:182-184`). So a program with a wrong text and
a program the kernel cannot translate yet get one answer.

## 2. The three classes

- **Refused by a sentence.** The text is wrong, and a sentence of the documents says so. The user must change the text.
- **Not written yet.** The documents give the form a meaning, and the kernel does not translate it. The text is not
  wrong. A refusal that the kernel makes because it has no transport for a valid thing is of this class too.
- **A guard.** A state that a read graph and a whole kernel cannot give: a cell that is 0, a method of the kernel's own
  library that is not found, memory. It says nothing about the text.

## 3. The smallest change

1. **A second method beside `note`,** `Walk\state_rule_to_int\refuse(state "words")`: it keeps the words as `note`
   keeps the name and sets one new cell of the state, `state\ruled := 1`. `note` stays as it is and keeps its meaning
   («not written yet»), guards included.
2. **Two Arrays in the answer of `sys.compile`.** `errors` keeps its documented meaning: «A diagnostic names the rule
   refused and the node» (`layout.lm2:464-466`). A form not written is no rule refused, so its diagnostic goes into a
   second Array, `unwritten`, of the same shape. No mark inside a diagnostic and no prefix of a text tells the two
   apart: the place does. One sentence for the kernel contract, both editions, beside the one on `reads`:
   «`unwritten` holds a diagnostic for each form of the text that this kernel does not translate yet; while it is not
   empty no `c` is made. It is empty once every documented form is written, and leaves the answer then.»
3. **The rule of a refusal is its sentence in short words,** not a code: `the name is declared twice at this level`
   and never `refused B5`. The words are in section 5.
4. **The tool's exit.** 11 stays for `errors` (the text is refused). A new exit, **15**, where `errors` is empty and
   `unwritten` is not. Where both hold entries the exit is 11, since the text is wrong whatever else is true; the tool
   prints both lists.
5. **The service.** 11 → `refused`, with the rule and the place, as 9 is for the parser. 15 → `notTranslated`, with the
   name of the form. The status `notTranslated` then means one thing: the service cannot judge the text.

**D, why not a third exit for guards.** A guard and a form not written both say «not the text's fault», and the
service's answer is the same. What a guard needs is to end aloud where it stands; that is its own slice.

## 4. One finding outside the classes: a fixed size

`depth` is noted at 13 sites of the form `state\top + n > state\room`, and the room is set once, `state\room := 512U`
(`walk.lm2:44`). An expression nested deeper than the room is refused as «a form not written yet». `CORE.md:64`: «Sizes
come from counts. Fields, formals, methods, paths, depths and ranks have no fixed limit.» It is neither class: the
cells have to grow with the count, as the tables of step 2 of the graph pointer do.

## 5. Refused by a sentence

| Note (sites) | The words for the rule | The sentence |
| --- | --- | --- |
| `refused B5` (4) | `the name is declared more than once at this level; write (i)name` | «When the considered set contains more than one, explicit `(i)` is required to select one in a path, Frame, call or named actual; a bare name is ambiguous, including on the right-hand side of assignment» (`S:1137`) |
| `actual_label_unknown` (1), `actual_twice` (1), `actual_extra` (1) | `the call names an input the method does not have`; `the call gives one input twice`; `the call gives more actuals than the method has inputs` | «Unknown explicit names, supplying the same selected formal twice and excess actuals are errors» (`S:1880`) |
| `actual_after_label` (1) | `an unnamed actual follows a named one of another position` | «Naming a different position disables it; all subsequent actuals must be named. It never restarts» (`S:1880`) |
| `required_input` (1) | `the call does not supply a required input` | «For a direct call the translator refuses a call that does not supply a `required` input» (`H:1171`) |
| `return_no_result` (1) | `return: value in a method whose group describes no result` | «`return: int` in DATA describes the requirement for an int result» (`H:1265`); «No result can be obtained: its parent const has no result description» (`H:949`) |
| `context_untyped` at `walk.lm2:2068` | `context: with a name and no TYPE` | «A name alone after `context` is insufficient» (`S:2134`) |
| `context_type` at `walk.lm2:2394` | `the caller's place of that name is not of the TYPE the input declares` | «A value obtained by lookup must meet the declaration's requirement … A matching name alone does not establish this» (`S:2237`) |
| `name_type` (2) | `the word names no TYPE` | the comment at the site says it is a refusal: a TYPE word that is neither of the closed set, nor a Structure of the source, nor a door. **To read:** which sentence; I did not find one by search |
| `path_index_integer` (1), `array_index_type` (1) | `an index is not an integer` | the comment quotes C99 6.5.2.1 and «Indexing `a[i]` selects an array element»; **to read:** that the condition is only the TYPE of the index |
| `path_index_held` (1) | `the item indexed is neither an Array nor a pointer` | the same; to read likewise |

## 6. Not written yet, though the text is valid

Each has a documented meaning; the note keeps its name and stays a `note`.

| Notes | The documented form |
| --- | --- |
| `return_local_address` | the address of a local returned: the language provides its storage (the author, 20 December; `H` #returned-local-storage). **It must never be told to the user as an error of the text** |
| `constant_written` | a write to, or an address of, a place of a group of literal values: «An explicit path selects a place of the clean graph» (CORE); the flat route folded the place to its literal |
| `method_ref_hidden`, `context_address`, `graph_address` (unit) | the address of a method that needs an owner place, a context or the graph, taken at a TYPE that is no general entry: by the semantics the call is valid («Without an active owner ordinary declaration sources and binding rules apply», `S:1608`; «actual intermediate LMX calls keep their ordinary place in the chain», `S:2147`); the first build has no transport for it |
| `context_chain`, `context_outer_place` | steps 2 and 3 of the context input (`S:2218`, `S:2188`) |
| `array` (4), `sign` (4), `lmx` (3), `dereference`, `conditional`, `arms` | an operation over Arrays (elementwise), the slice assignment `.:`, the power, the signature `::`, the prefix backslash, an operation over Structures, the conditional in the old text route. **To read for `lmx` and `arms`:** whether a part of the condition is a real refusal (an arithmetic sign over a link) |
| `square` (14), `operand_square` (3), `statement_square`, `array_form` (3), `array_element`, `array_extent`, `array_element_type` (2), `array_of_structure` | square forms: a literal Array in an operand, an index of more than one axis, a typed block of Arrays, an extent that is no number |
| `cast` (3), `cast_type`, `cast_type_spelling` | a cast to a TYPE that is no word of the closed set and no pointer to a Structure |
| `group_of_many` (2), `frame_unnamed`, `frame_unnamed_text`, `frame_arity`, `frame_call`, `frame_nogroup`, `frame_head` | a group of several fields as a value; a Frame that is no operation and no call |
| `path_use` (2), `path_step` (2), `path_level`, `path_other`, `path_end`, `path_noname`, `structure`, `flat_name`, `hidden_foreign_type` | steps of a path the flat route does not write; a place of an outer group; a value of a Structure TYPE going on into an operation |
| `declaration` (3), `declaration_form`, `declaration_head`, `declaration_name`, `header_type` (5), `block_member`, `input_source` (2), `input_source_named` (2), `autofill_formal` | declaration forms and headers whose TYPE the walk does not write. **To read for `declaration_form`:** after the Reader's mend of `x :int 5 y :int 6` whether more than one value can still arrive |
| `operand_mark` (2), `operand_string_mark`, `statement_mark`, `operand_depth`, `statement_depth` | a Mix mark or a depth modifier in a code position (`G` 2.8, 5.6): superstructures |
| `operand_skip` (2), `statement_skip`, `operand_comment`, `statement_comment`, `operand_disabled` (2), `statement_disabled` | a skipped position, a comment or disabled source where an operand or a statement stands (`G` 2.3, 2.7). **To read:** a comment and disabled source in a statement position are no code, so these should be passed over and never noted |
| `call_method`, `call_result`, `call_callable`, `call_parent` (2), `callback_target` (2), `method_entry` | calls through a variable, the query `parent`, the callback's target. **To read for `call_callable`:** a call of a variable that holds nothing callable is a refusal |
| `operand_float`, `operand_integer`, `operand_row`, `operand_literal`, `operand_form`, `operand_field`, `statement_literal`, `statement_field`, `statement_word`, `operand_noname_*` (5), `record_text`, `condition`, `return_values` | numbers and literals of rows the text route does not write; a statement that is a bare value; `return:` with several values. **To read for `return_values`:** whether a sentence gives several returned values a meaning |

## 7. The names the user most needs told apart: `name` (5 sites)

`name` is noted where a word is held by no declaration the walk looks at (`seen != 1`). The comment at `walk.lm2:3451`:
«a name that more than one declaration of one level holds is refused (B5), any other word (a TYPE, a method, a group)
is a form that is not written yet». So one note covers a misspelt variable and a valid word of a kind the walk does not
write. The site cannot tell them with what it has. The mend is one more look: where no declaration, method, group, TYPE
or door of the graph has the word, it is `refuse` with `the name is not declared`; otherwise it stays a note. **The
sentence for the refusal is to be found before the code;** I did not find one that says an undeclared name is an error
in so many words.

## 8. Guards

| Notes | What they guard |
| --- | --- |
| `depth` at `cell = 0` (4 sites) | a cell of the graph that is 0 |
| `need_table_places`, `need_table_nodes`, `need_table_closure` | memory of the need tables |
| `array_library`, `array_library_axes`, `array_library_known`, `array_library_open`, `array_library_array`, `graph_place_read` (3), `callback_arena`, `entry_lexical`, `call_target` (2) | a method of the kernel's own library that the walk does not find |
| `graph_place_owner` (3), `graph_place_cell`, `graph_place_none`, `graph_place_type` | a place of the graph the walk itself chose and cannot reach. **To read:** `graph_place_none` and `graph_place_type` may be a place with no TYPE written, which is «not written yet» |
| `graph_mark`, `graph_hole` (unit) | a hole of the assembly that is no hole, or in a text with no pointer |
| `alias_cycle` | a signature that names itself. **To read:** if a text can write it, it is a refusal with its sentence |
| `local_is_a_word` (2) | a local named by a word of the language. **To read:** whether a sentence refuses it or the L1 text only cannot spell it |
| `refused: no TYPE by the rules` (1) | the comment speaks of an operation whose operands C does not allow, and of doors of C. **To read:** the two halves are of two classes |

## 9. For helper: the reading that is left

The rows marked «to read» name the sites. For each, at its site: can a text that the documents allow reach this line? If
not, it is a refusal and needs its sentence; if yes, it stays a note; if no text can reach it at all, it is a guard.
The counts by class come out of that reading; I give none, since a count from the names alone would be a guess.

## 10. For the lead

1. `unwritten` as a second Array of the answer, with its sentence; or a mark in the diagnostic, which I advise against.
2. Exit 15, and 11 where both lists hold entries.
3. Section 4: the room of 512 is a fixed size against `CORE.md:64`.
4. Two classes in this page reverse what a reader of the notes would assume: `return_local_address` and
   `constant_written` look like refusals and are valid text by the author's words.

## 11. The sentence for a name that nothing declares (asked by the lead after the page)

No sentence says «an undeclared name is an error» in so many words. The documents say what a word IS in each
position, and the refusal follows from that for three positions and not for a fourth.

| The position of the word | What the documents give | The verdict |
| --- | --- | --- |
| the left side of `:=`, or under `@` | «`x := value` \| Assignment to an existing place» (`G:1132`); «In CODE `i := 5` writes an existing place» (`H:452`) | no place exists: **refused**, `the name selects no place: nothing declares it` |
| the head of a call | «call syntax requires a callable target» (`H:452`) | **refused**, `the name is no method and no place that holds one` |
| a value a TYPE is asked of: an operand of an operation, an actual of a typed input, the value of a typed declaration | binding finds the source of a name; «An unmarked name does not consult the caller chain at all and uses its ordinary lexical resolution» (`S:2212`); «If a reached operation has no admissible source, its ordinary failure rules apply» (`S:2216`); and no fallback stands behind it: «an unknown name is not automatically converted into a log string» (`H:1772`), «an unknown LMX name is not automatically sent to C» (`H:3372`); «Translation checks known requirements» (`S:2239`) | no source and nothing admitted: **refused**, `the name is not declared` |
| a field where any LMX value stands: a region of DATA, a group, an actual of an `lmx` input | the word is an atom, a value of its own: «In an ordinary stream, `a T b` remain three values» (`S:859`); «does not turn unknown atoms into variables» (`S:886`); the one operator that takes a written identifier says so of itself, «The name may be undeclared» (`H:2249`) | valid text; where the walk does not write an atom as a value it is a **note** |

**D.** So the refusal is not «the name is undeclared» but «this position needs a place, a method or a typed value,
and the word gives none». The five `name` sites are in the walk of an expression whose TYPE is asked, so they are of
the first three rows once the one more look of section 7 has found that the graph holds no declaration, method,
group, TYPE or door of that word.
