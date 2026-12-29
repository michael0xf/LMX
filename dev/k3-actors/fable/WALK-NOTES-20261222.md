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

## 12. The sites marked «to read», read (22 December, main 68a601776 and after; asked by the lead)

I read the code around each. The question at every site: can a text the documents allow reach this line?
**Three rows of section 5 are withdrawn here**, and one name that says «refused» is no refusal.

### Settled as refusals, with the smallest source

| Note (line) | The words | The sentence | Smallest source |
| --- | --- | --- | --- |
| `declaration_form`, more than one value (1867) | `a single declaration has one value` | `single_declaration ::= name … ":" type_head [ … expression ]` (`G:1467-1468`) | `x :int`, then two deeper lines `5` and `6`. One line cannot reach it: the value ends where the next begins |
| `call_callable`, the scalar half (5032) | `the name is no method and no place that holds one` | «call syntax requires a callable target» (`H:452`) | a group with `n :int 1` and a method that writes `n(2)` |
| `path_index_held`, the scalar half (5111) | `the item indexed is a scalar` | a Structure and an Array are indexed (`S:165-167`); a scalar record has no elements. **D** | a group with `n :int 1`, a method that returns `Rec\n[0]` |
| `name_type`, the half where nothing declares the word (3569, 5361) | `the TYPE of the place names nothing` | a requirement comes from a TYPE of the closed set, a Structure, a door, «a type variable or a computed expression» (`G:850`); section 11 for the word itself | `x :Foo 1` then `x`, with no `Foo` anywhere |
| `return_values` (1703) | `return: takes one value; several are written as a group` | «Each activation obtains its own result when `return: value` executes» (`H:1265`); «Multiple values required as one right side are written in a group» (`S:1444`). **D** | `return: a b` |

`call_callable`, `path_index_held` and `name_type` are MIXED: one line serves a refusal and a valid form, and the
site cannot tell them today. Each needs one more test before the `refuse`:

- `call_callable`: the cell found by the name is a record of a pointer TYPE → it stays a note, «With
  `fptr :@ getFuncPtr()` the expression `fptr("hello world")` … calls the function obtained» (`S:2473`); a record of
  any other primitive TYPE, or an atom → the refusal.
- `path_index_held`: the member is a Structure → a note (its fields are reached by index, `S:167`); a scalar of the
  closed set → the refusal.
- `name_type`: the base word of the TYPE is declared somewhere (a variable that holds a TYPE, `x :T`) → a note; it
  is declared nowhere (the walk's `undeclared`, as for `name`) → the refusal.

### Withdrawn: no refusal

- **`local_is_a_word` (1830, 1874), corrected by the lead and I agree.** I had it as a refusal by `G:146`. The
  sentence refuses a name «only where the name actually prevents its compilation», and `short :int 1` prevents
  nothing: the C name of a place is the translator's to choose, as it is for `цена`. So it is a note, and the mend is
  the spelling of the C name, not a refusal. That settles `real` and `decimal` too.

- **`path_index_integer` (5105).** I listed it as refused in section 5. It is not. An index of a known TYPE that is
  no integer is another primitive description, and such a value is received «only through a conversion in this
  actor's table and allowed by the Consumer's contract» (`S:501`): the table decides, not the walk and not C. This is
  the author's correction of 17 December of a refusal of mine of the same kind. It stays a note, in plain words «an
  index of another primitive TYPE, received through a conversion». One fault of order beside it: the TYPE of the index
  is judged before what is indexed, so a text key of a Structure member would be told as a wrong index.
- **`array_index_type` (5472).** No refusal, and the name misleads: it is the ELEMENT TYPE of the Array that has no
  spelling for the cast the text route writes. A note: «an Array whose element TYPE the text route cannot spell».
- **`refused: no TYPE by the rules` (6736).** Its name says refused; it is none. The line is reached where the TYPE
  walk ends with no TYPE and the node is no call without a result, no door and no reference to a method. Two things
  arrive there: an operand that has no TYPE, and operands of two TYPEs that C's rule does not join. For the second,
  the same sentence holds (`S:501`): the other primitive is received through the conversion table, so C's constraint
  refuses nothing by itself. A note: «an operation whose operands only a conversion joins». It should lose the word
  «refused» from its name.

### Notes that stay notes, in plain words

| Note (line) | The form |
| --- | --- |
| `lmx` (4019, 4069, 4121) | an operation over a Structure: an operator registered for it (`S:169`), or a group assignment; a Structure as the condition of `?:` |
| `arms` (4136) | the arms of `?:` are of two TYPEs that no rule joins: the receiving place admits each (its own comment) |
| `graph_place_none` (6405), `graph_place_type` (6429) | a place of the graph whose TYPE the walk does not know, or cannot spell: a place declared by a variable that holds a TYPE, or by a computed TYPE |
| `statement_square` (1675) | a square standing as a statement |
| `operand_skip` where the field is a skip (3430, 5278) | a skipped position among the operands or the actuals: «A missing side in operator notation receives `nil` afresh» (`H:3524`); a skipped actual keeps its position (`G:410`) |

### Neither a refusal nor a note: to be passed over

- **Disabled source**, `statement_disabled` (1678) and `operand_disabled` (3432, 5276): «The translator skips such
  names» (`G:632`). It is passed over as a comment is. No text reaches these lines today, since the Reader refuses a
  glued `#`; they are reached as soon as form V6 of READER-FORMS is read.
- **A comment among the operands**, `operand_skip` where the field is a comment (3430) and `operand_comment` (5280):
  a comment is a field kept for printing (`G:623`) and no operand; it is passed over, as a comment standing as a
  statement is already (1668).

### Guards

- `statement_skip` (1680), `statement_comment` (1682) and `statement_mark` cannot be reached: the same kinds of
  field return 0 a few lines above (1668-1672). Dead lines.
- `declaration_form` with no cell at all: no text gives a declaration with nothing in it.

### Not decided by the code or the documents

- **`alias_cycle` (4841).** A text reaches it: two signatures that name each other. I found no sentence that gives a
  cycle of signatures a meaning and none that refuses it. By the lead's word it stays a note until a sentence is found.
### What it changes above

Section 5 keeps: `refused B5`, the four `actual_*`, `required_input`, `return_no_result`, `context_untyped`,
`context_type`. It loses `path_index_integer` and `array_index_type`, and `name_type` and `path_index_held` hold
only by the halves named here. `name` has its extra look in main already (`Walk\state_word_to_int\undeclared`).

## 13. A reading of a place that was declared with no value (asked by the lead for Sonnet, 22 December)

The case: a group declares `one :@int`, nothing writes it, a method reads it and the kernel hands out a word that is
not null; with `one :@int 0` it reads 0. `H:` is `html/LMX_semantics.en.md`.

**What the graph holds.** Neither the declaration kept as `:` and the TYPE, nor a record with storage:

> An uninitialized primitive is represented by a record of a distinct absence type. For example, `x :int` retains the
> `int` requirement, but its graph record contains only a TypeRef to the canonical description of an absent `int`
> value and **zero value bytes**. It contains neither an unspecified integer nor a reserved cell for a future `int`.
> Initialized `0`, initialized null pointer `0`, and uninitialized absence are three different cases. (`H:125`)

So `one :@int` is a record whose TypeRef is the description of an absent `@int`, with no value cell. «An uninitialized
primitive leaf has no value cell to receive such a write» (`H:3165`).

**What the reading is.** A fault of TYPE, the consumption of `uninit:T` where T is asked:

- «Its new place retains the distinct `uninit:int` type; ordinary int admission rejects consumption» (`H:3644`).
- «The type check on use detects an uninitialized `uninit:T` value» (`H:3698`).
- «If no admitted value exists, consuming `uninit:T` where T is required is rejected by ordinary type checking …
  Checks and diagnostics follow the common L2/L3 rules» (`H:3727`).
- Zero is not promised: «the runtime does not invent a type or an initial zero» (`H:3522`); «Without a source
  `uninit:T` remains» (`docs/spec/LMX_semantics.en.md` :2169).

**Whose it is**, by the table «When checks run» (`H:` 9.1.4) and the limit under it:

| Who | What the documents give it |
| --- | --- |
| The interpreter | «Check when an operation is reached»; «reading a local place that has no value yet … The interpreter checks them when it reaches the operation» (`H:1438`). The reading is refused there, at the operation |
| The translator | «Check the affected calls and their data»; «checks known requirements before emitting code» (`H:1448`). It refuses the reading where it KNOWS that no source exists: a local of CODE declared with no value and read before any write on the way to the reading. That is the JVM's own check of a local, so it is inside the author's limit |
| Native L2 while running | nobody's: «Native L2 checks nothing automatically» (`H:1435`). A place of the frame that no source filled is read as it stands, as an automatic variable of C is |

**What the translator may NOT do:** refuse the CALL that leaves such an input out. «An uninitialized optional input
lies on an unread branch: the adapter neither reads its absent value bytes nor rejects the input early» (`H:2745`),
and «Source-graph `uninit:T` does not prove that the active frame place has no value» (`H:3727`). For a place of
DATA the translator cannot see at the reading whether a call filled it, so there it has nothing to refuse.

**The fault Sonnet saw is a third thing, and it is the kernel's.** Sonnet's fact, told after the first lines of
this section: for a place with no value the cell of the group holds the kept DECLARATION, the Structure of `:` and
the TYPE; the native read (`records.lm2`, `owner_index_input_to_ref`: `fields[index]`) takes that Structure for the
storage of a value and hands out its first member, the parent address. So one kind of cell is read as another, for
every TYPE of place.

By `H:125` that cell is wrong in the clean graph. Two things are mixed there:

1. **A declaration whose TYPE is known has a record, value or no value.** With no value it is the absence record:
   the TypeRef of «the canonical description of an absent `int` value» and zero value bytes. The kernel has that
   family already (`types.lm2`: `absent_size`, the description built at :146 and :270 and used for unset extents).
   `one :@int` is finished when the clean graph is built: a record of absent `@int`, no Structure.
2. **A declaration stays as written, `:` and the TYPE, only where its TYPE is not known yet when the graph is
   built** (a variable that holds a TYPE, a computed TYPE): «A computed-type place must obtain its actual type through
   the ordinary declaration rules before typed use; the runtime does not invent a type» (`H:3522`). Such a cell is
   a Structure and no storage of anything; a typed reading of it is refused by the translator, which sees the kind of
   the cell when it compiles (the walk's notes `graph_place_none` and `graph_place_type` of section 12 are this).

**How the read tells a value from none. D, mine.** By the record itself, which begins with its type. The fill of an
input that a call leaves out reads its place of the graph at every call (the author, 20 December). Source 3 of the
order is «A ready initial value or retained computation description», source 5 «The ordinary unresolved or
uninitialized state» (`H:3518`, `H:3520`). Where the record at the place is an absence, source 3 does not exist, and
there are zero value bytes: a fill that reads «the value» would read what stands after the record. So the fill asks
the record first: its TypeRef is the absence description → no source, the place of the frame stays as it was; else
the value is read. This is no automatic check and raises nothing: it is the reading of a `{type value}` record. One
comparison of two addresses, on the path where the input was left out and the read is «soft» already.

**Why at run time and not only at compilation.** The translator does see, when it compiles, that the cell is an
absence. But the place may be published into before the call, and «compilation has no relation to publication in
the graph» (the author, 20 December): the record at the slot is then another one («Physical indexed replacement … 
changes a reference in storage», `H:3165`). What the compiled code may rely on from compilation is the place and its
TYPE; whether a value stands there now is read at the call.

**Then in native L2** nothing more happens, and that is right by the limit: the frame's place that no source filled
is read as it stands, an automatic variable of C. What must never happen is what happens today: a cell of another
kind taken for storage.

**For Sonnet, in the order of worth:**
1. the Builder finishes a declaration with a known TYPE and no value as the absence record of that TYPE, for every
   TYPE of place, and the fill of a left-out input asks the record before it reads (a case: a group with `one :@int`
   and a neighbour place after it, a method that returns `one`; the same with a value published into the place
   before the call; the same for `n :int` and for a pointer to a Structure);
2. the walk's refusal «the place is read before it has a value» for a local of CODE where the walk sees it in one
   pass (declared with no value, read with no write between), with these words; a place of DATA is never refused so;
3. nothing in native L2 at run time.

## 14. Two answers of 22 December (sent to Opus)

**A graph field `link :@Model 0`.** The builder owes the record, and it is the destination's: `{@Model 0}`.
`html/LMX_semantics.en.md` :179 (every determined primitive of an initializer is stored as `{type value}`), :197
(«When a direct initializer has a known destination type, the builder … creates the destination's value record»),
:101 (a pointer's description is canonical). **D**: `Model` is a Structure of the graph being built, so the
builder finds it itself; a declaration read before `Model` waits in a temporary list and is finished when the
build ends. Where `Model` is not in that graph, the declaration stays as written with the finished `0`, and :181
applies (the automatically assigned type is converted by the one who brings the TYPE).

**`take\go("text")` into `x :int` in native L2.** The compilation owes the refusal as the absence of a route in
the conversion table: :229 («Without such a route, the conversion is rejected»), :1712 («A statically known
incompatibility in a call's data is diagnosed when that call is compiled»). :1429 and :1434 speak of the code that
runs. Nothing more is owed by L2.

## 13a. An Array declared with no value has no absence record (22 December, on sonnet's finding)

`a :[4]int` and `a :[4]int [0 0 0 0]` are the same zero-filled instance in the graph, and that is what the
documents give. `html/LMX_semantics.en.md` :1506: «If no permitted source supplies a value, a primitive input
remains uninitialized. An Array already has a constructed descriptor.» :1847: «a materialized Array has its own
descriptor in `value`, not an `uninit:Array` payload.» :1901: a dense Array's elements «occupy one contiguous
block», values of T with no record each, so an element cannot carry an absence either. The absence record of
section 13 is of a primitive (:125) and of a pointer; an Array place always has its value, the descriptor.

**D**: the elements nobody wrote are zero. No sentence promises the zeros in so many words; they are what the
author's measure gives: «Interpreted L2 and L3 check no more than the JVM does» (:1434), and a JVM array has no
unwritten element, only zeros. So neither the walk nor the interpreter has anything to tell apart here, and no
mark for the whole instance is made.

## 15. The numeral stays in the graph beside the place; the translator takes nothing from its own machine's widths

Found by Coder's first Windows run (`dev/k3-work/coder/WINDOWS-FIRST-RUN-20261222.md`, point 3) and his probe: for
`a :ldouble 0.1` the emitter receives the translating machine's long double, named `a`; `h :ldouble 0x1.8p+2` is
printed `6.0L`; the Windows tool writes `1.8446744073709552e+019L` for `18446744073709551616.0L`.

**WITHDRAWN the same day (see «The decision as it stands» below).** My first shape: the reception of a numeral into a typed place does not replace the numeral's record. The
declaration keeps its value field as the Reader built it (the atom named by its spelling, with the numeral's own
record); the destination's value record of `html/LMX_semantics.en.md` :197 is made from it where the place is made:
by the C compiler for a native local, by the builder on the running machine for a place of the running graph. Three
consumers need it: the C text compiled on the target (introduction :27), the imprint's commands, and toLmx (:199,
«`7` and `0x7` remain different names»). The sentence: :193 «While an expression awaits selection of a numeric
representation, its numeral remains a typed spelling in the graph».

The emitter prints the spelling with the suffix of the place's TYPE, or the numeral as written with a cast where its
own suffix differs (`e :ldouble 0.1f` is `(long double)0.1f`, :172). The TYPE is told by the TYPE, not by `sizeof`.
A bare numeral beside a `ldouble` or `float` operand is printed right today (Coder's check).

**The wider line.** `ldouble` is the first TYPE whose representation is the target's; `long` and `ulong` are the
same. Wherever the tool computes at such a width a value that reaches the C or the imprint, the text depends on
where it was written: the typed fold («by the widths of the target», `fold.lm2`), `Types … held`, a `sizeof` the
tool evaluates itself. One reader is to list those places before the Windows text is called one text.

**Owed elsewhere:** toLmx prints a value the program computed through the host's `printf` (`printer.lm2`,
`numbers.lm2`); digits by integer arithmetic, read back to the same bits, belong to the Writer's line.

## 16. The table of the signs and the start of a binary (fifth's cycle, 22 December)

Every binary that holds the Reader starts by commands that build the part of the graph its C reads before any text
can be read, the table of the signs in it; then the stub's fromLmx reads the text with that table and the graph it
builds replaces what the commands built, while the process has one thread. The author's sequence:
`LMX_blog/2026-12-20-kernel-graph-built-by-commands.md` :6. **D**: the imprint is a property of the product, not an
option of a recipe.

### The decision as it stands (Coder's narrow shape, agreed)

My first shape went beyond the author's text: `html/LMX_semantics.en.md` :185 gives a settled place its value
(«A directly named leaf `x` with record `{int 4}`»), :197 says the builder «creates the destination's value record»,
and formatting is never kept (the author, 7 December). toLmx owes the value's canonical spelling, not the numeral.

What stands: it is the walk's existing rule, a declaration whose value is not known when the graph is built stays
as written. In a graph built to be translated, the value of a place whose TYPE has the target's representation
(`ldouble`, `long`, `ulong`) is not known, so that declaration is the kept Frame and the emitter prints the numeral
beside the place's TYPE. Conditions: the class is named by its property in `types`; the builder is told by its
caller whether it builds a text for any machine (the tool) or the graph of this machine (the stub's start, where
everything settles, :197 in full) (**D**); such a kept declaration in the imprint's part is «not written yet».

`float` and `double` stay settled, so their text comes from a machine value, and it is the same on every machine
only by digits made with integer arithmetic from the value's bits. So that printer IS needed for the C text; my
«(b) is not needed» is withdrawn. One printer in `numbers`, used by the emitter and by toLmx.

### The decision, final (after Opus's hole: the walk answers 15 at a read of a kept graph field)

Both shapes above are withdrawn. The author asks that a text written on one machine compile and run right on
another (`LMX_blog/2026-12-20-kernel-graph-built-by-commands.md` :28; introduction :27); he does not ask that every
machine write the same text. That demand was mine, and it alone produced the kept declarations and the builder's
input. No declaration is kept for its TYPE; the builder settles as `html/LMX_semantics.en.md` :197 says.

What is left is printing: the floating TYPE told by the TYPE; one printer of a machine floating value by integer
arithmetic in `numbers` (no host `printf`); for `ldouble` the digits that read back to the same value at the widest
long double the kernel knows (64 bits of mantissa), whatever machine prints; the held bytes never more than
`sizeof`. A property, said and not mended: an `ldouble` constant of a carried text was read at the precision of the
machine that wrote the text. `long` and `ulong` need nothing; the «wider line» is a note, since every carried text
is written on WSL.

A lesson for me: before a shape, ask which sentence demands the property it serves.

## 17. A path reads the place; the number through a path is `immutable`'s, not `const`'s (22 December, on Opus's question)

The walk's «flat route» (`kernel/walk.lm2` :7374-7387) prints the literal for a path to a place of a group of
literal values and answers «not written yet: constant_written» to a store or an address of it. It is no reading of
the documents:

- `html/LMX_semantics.en.md` :928 «An explicit path reads the selected field … `D\x` addresses the original graph»;
  :1450 «An explicit graph read or write in the program becomes the corresponding memory operation»; the author,
  20 December: «_компиляция не имеет никакого отношения к публикации в граф_».
- `const` gives the number for the binding, the name (:1448, :191), not through a path: :1556 «`const` protects a
  binding … A direct `\` path accesses the graph, following the selected slot's write rules»; :2284
  «`D\const\value := 8` can update an initialized int graph value».
- `immutable` «Protects the value through every reference» (:1548, 9.3.2). A place of an immutable value cannot
  change, so the translator may print its number: an optimisation, the dependency stays the read of the place.

**The order (D):** (i) the walk reads the mark `immutable`: a path read of an immutable primitive place prints its
number, a store into it is refused by rule; the flat route still stands; the seed is refreshed. (ii) The kernel's
groups of codes are marked `immutable`. (iii) The flat route and `constant_written` leave; every other place is read
from memory, its store and address are ordinary.

**To settle on paper before (ii):** whether a modifier's node stands in an explicit path (:1558 and :2284 write the
step `const`; :933 speaks of the lexical lookup of a name). If it does, the mark must sit above what the kernel's
paths name, or every use changes. If the three sentences leave it open, it is a question for the author.

## 18. The table of the signs: fifth's half page judged (evening)

`dev/k3-work/fifth/SIGNS-TABLE-HALFPAGE-20261222.md` (a19696458). Approved: one group of rows of literals in the
module `Operations`, one reading site, the imprint a property of the product, step 0 (force the imprint on every
case and count the refusals). Two answers.

**(1) The table's address does not stand in the canonical arena's root.** A slot every Thread reads is data that
enters a Thread by a common root. Our contract says otherwise: «Other data and physical references enter the …
`lmx_thread` arena under its explicit construction contract» and «there is no hidden shared R0 context»
(`docs/spec/LMX_semantics.en.md`, the sentences quoted on 21 December); the author, 6 December: «У нас межу
аренами читаются только неизменяемые independent: immutable». **D**: the stub's own Thread reads the table in the
part its commands built, by the ordinary read. A Thread made later is given it at its making: the maker already
builds the child's graph itself (`parser_service.lm2` :33-38, an empty graph today) and puts into it the reference
of the immutable branch the child's code reads, the original reference, no copy. One method for it, used by the
parser's and the interpreter's services. The branch is written `independent: immutable`; a form of that which is
not written yet is reported, not dropped. Nothing is «put again» after the text is read.

**(2) One rule for every product:** the part is what its C reads, then the text where the product reads one. A
smaller part for a product that reads its text is an optimisation and waits (the author: «надо различать
зависимость и оптимизацию»). Step 0 also measures its cost on one small case: commands, bytes of C, seconds.

Asked besides: the five cells of a row and the bits of `uses` declared in LMX at the table.

### 18a. The obstacle fifth brought: a compiled read goes by numbers, not by name

«Under the same name» was too little: a compiled read of a graph place is a constant path of field numbers from
the root (`GRAPH-POINTER-20261221.md`, section 2, point 4), so an empty child graph with one named cell is not
found by it. Fifth's two options, my answer:

- **(a), the child's root with the slot of `Operations` holding the whole module: not lawful** while the module is
  `immutable:` only. Its `parent` is the maker's root, a physical chain into the mutable graph of another arena;
  `independent` (parent 0) is what cuts it, and the module cannot be independent, since its methods name other
  modules upward.
- **(b), shells down the path with `signs` alone referenced: yes.** `signs` is `independent: immutable`. The
  shells are the merge of the used graph in its smallest form («copies the complete used graph with required
  references and lexical chains to a zero parent», our contract): copies owned by the child's arena, with the
  count of fields of what they stand for, the given cells at their own numbers, the other slots absent. **D**: the
  maker builds them by walking its own graph, so the numbers agree by construction. One method for every service.

Owed on fifth's page before code: what the hidden graph pointer of the child's compiled code is (a general entry
takes `parent` of the Structure its body is bound to, 0 for a root made with no parent), and what a read of a place
that was not given does, with the list of graph reads reached from the service's entry shown to be `signs` alone.

### 18b. Fifth's page on the child's graph (c082ad5fa), and the interpreter's two graphs

Agreed for the parser's service: the child's node stands under the shell root by its `parent` link only (no cell,
so no number is taken), the body bound to it, so the general entry's climb by `lexical` gives the root the maker
gave. A read of a place not given aborts aloud; every slot not given holds the absence record, none holds 0. The
list of graph reads reached from the entry is made by a script over the product's C and kept as a check with an
expected set (`Operations\signs` alone today).

**D, the interpreter.** Its Thread stands in the arena of the program it interprets and owns that graph. That
graph is data. The interpreter's compiled methods are a projection of the KERNEL's graph, and their numbers of
fields mean the kernel's root; with the body bound under the program's root, a compiled read of a graph place
would take the kernel's numbers into another program's graph (another version of the kernel's sources, or none).
So «no shell for the interpreter» stands only while the listing from its entry is empty; if it names a place,
that entry is given the kernel's part like the parser's and the program's graph comes as an argument, which is a
decision to bring to me first.

## 19. ONE-WRITER slice 4: the least signed value (Coder's measurement)

The Writer equals the Printer over the kernel except one `prototype:` frame (block against brackets, C the same)
and one real difference: the folded least int, `(-2147483647 - 1)` by the Printer and `-2147483648` by the Writer.
Decided for the numeral: the first is a group over an operation and reads back as another graph than the record
it came from (`html/LMX_semantics.en.md` :2830-2832); it is C's rule of constants (C99 6.4.4.1) leaked into the
writer of LMX. The C spelling moves to the L1→C writer, by TYPE and value for every signed integer TYPE (the
least longlong is the case C cannot write at all). Proof: C of generation 2 byte for byte, since the spelling
moves and does not change; the three expectations rewritten by script and read back.

### 18c. `independent`: who cuts the link, and why the module cannot carry it (late evening)

Opus proposed `independent: immutable:` over the whole of `operations.lm2`; fifth tried it in a scratch tree and
found that `independent` does nothing today (the module's parent is the `immutable` node; no kernel code cuts).
My word, from `html/LMX_semantics.en.md`:

- **The builder cuts, at the building of the declared value.** «`independent` constructs a root with parent = 0,
  retaining its fields and internal links. It does not change an existing object's parent» (:1585); «When executed,
  `independent` cuts the constructed value's outer lexical link» (:242). Not the maker at the giving (that would
  change an existing object's parent), and no rule of the imprint's own: its commands and fromLmx reproduce what
  the builder made.
- **The module cannot be independent.** «External names reached only through the removed parent link are
  unavailable» (:1587), and the methods of `Operations` name other modules through the root. The scratch tree
  translated only because nothing cuts. `signs` alone stands under `independent:` / `immutable:`.
- **The giving checks.** Both qualifications and parent 0, refused otherwise: «failed qualification is refused
  rather than disguised by a copy» (:2431). The child's collector treats the reference as an external terminal
  (:2923); fifth checks what it does today before anything is given.
- **The author's own road** is an Array of branch references supplied to the root Message (:2919-2921). **D**: the
  shells are that explicit supply shaped on the compiled path. Fifth: the shells need no change of the translator,
  the Array would need another kind of compiled read; so shells, with both sentences on his page.
- **The one-line `independent: immutable:` over a block is another graph, and the Reader is right**: nested forms
  within a line do not change the line's level (`html/LMX_grammar.en.md` :460), the block is an anonymous
  Structure beside the empty `immutable` (:310, :458, :515). The source is written in two levels.

No `independent` stands in a kernel or test source today (my grep), so the builder's change is proved by the same
C of generation 2 before `signs` goes under it, then by a test of the rule itself.

### 18d. The shells withdrawn (night)

Sections 18a and 18b gave the child a mirror of the path («shells»). Withdrawn before any code. No sentence asks
that a child read the table by the same compiled path as the maker; that was my wish for one reading site, and it
grew a mirror method, absent slots and a node under the shell root. The lesson of section 16 again: before a shape,
ask which sentence demands the property.

**The form (D).** The root of the graph the maker gives IS the author's table of references («an immutable typed
Array of translation-known branch references … explicitly suppl[ied] to the root Message»,
`html/LMX_semantics.en.md` :2919-2921): one named cell for each given branch, `signs` today, holding the original
reference. The service's entry takes it from its own root by the kernel's ordinary lookup of a cell by name and
passes it to `Operations table` as an input; in the stub's Thread the caller leaves that input to its graph place.
The kept listing says for every child entry: compiled graph reads, none. If fifth shows the shells are smaller in
the code, they stand.

**Needed in any case: `graph_place` goes by holders.** Fifth found that the translator builds a path by climbing
`parent`, which stops at an independent root. A path to a place is the chain of holders by which the name was
resolved (`D\const\Inner`, :1558); `parent` is the lexical link and differs from the holder exactly at an
independent root (:1585). The walk keeps the holder of what it resolved; the other climbs (imprint, graph_part) are
sorted into «holder chain» and «lexical chain».

**The collector** stops at an address of another arena today (fifth, reading `collection.lm2`): no mend first, a
test with the code.

### 18e. Step 0 of the table (fifth's run, b779161c6), and what the part must hold

Fifth forced the imprint on 223 cases, so that a product reads no text: 216 pass. Three «part NOT MADE, exit 14»
with no reason (holder_field, pointer_field, pointer_field_zero). Four red at run: pointer_return,
walk_v3_p1_explicit and its control (134, a field read through an address of a graph Structure is not in the
part), running (50, it walks the whole graph). All seven pass where the text is read. Cost on data_rows: C +8%,
TinyCC 22 to 23 ms, 673 commands of which 669 make empty slots.

Fifth asked: mend, or a refusal at build for a binary without a text. **Mend.** The gap is not of test programs
only: `Operations table` obtains `signs` and walks its rows, and by today's rule the part holds the cell and not
the rows.

**D, the rule.** The part is what the reached C reads by path, and for every graph Structure whose reference the
reached C obtains, that Structure whole, downward. Where the reached C climbs from a graph reference, the
Structure climbed to is obtained too; where that cannot be bounded, the part is the whole graph, which is always
a correct part (the author: «надо различать зависимость и оптимизацию»). No build is refused for it; the abort at
a slot not given stays as the last defence. Every «not made» names its place and form.

Order given: the three «not made», the closure rule with the seven cases forced, `independent` in the builder and
`graph_place` by holders, then the table.

### 19a. Section 19 corrected (night): the test is «reads back to the same record»

My reason in section 19 was half wrong. `(-2147483647 - 1)` does read back to the record: reading back is the
Reader and the builder, and the builder «stores all fully determined primitives in `{type value}` records»
(`html/LMX_semantics.en.md` :180-182). It was the one spelling of that value inside the C99 model of numbers, not
a leak of C. Coder's finding that showed it: as a source, `x :longlong -9223372036854775808LL` answers 15 on both
tools, while the same without a suffix passes and `-9223372036854775807LL - 1` folds.

**D, the test:** a record written by the Writer, read and built, is the same record, TYPE and value.

- In a declaration that writes the TYPE the bare numeral, with no suffix: the destination gives the
  representation (:197).
- Standalone, the spelling alone carries the TYPE, and a bare `-2147483648` comes back with a wider TYPE; there
  the form is `(-max - 1)` with the TYPE's suffix, int included.

Asked of Coder before he shares slice 4: whether the places where the two writers differ are declarations or
standalone values, compared by the TYPE of the record read back.

Stands from section 19: the L1→C writer's rule by TYPE and value. Found by it (Coder): the former tool wrote
`-9223372036854775808LL` into C for a folded initial value, which C99 cannot type. For a later step, my reading:
a decimal numeral whose suffix names a TYPE that does not hold it is an error of the numeral (grammar 1.3,
«values outside the range»), not 15 «not written yet».

### 19b. Measured by Coder, and the rule as it stands

All three records are standalone (`run: -2147483647 - 1` as a statement). Coder's measure by the walk on a
standalone source line: `-2147483648` builds `{int}` (the sign is the number's; my «a wider TYPE» was wrong for
int), `2147483648` builds long, `-9223372036854775808` builds long, the two suffixed forms are refused. The last
two are facts of LP64.

The rule, by TYPE and not by the table of the machine that writes: int by its bare numeral on every target; the
least value of long and of longlong always `(-max - 1)` with `L` or `LL`; every other value by its numeral with
its suffix. The text is carried between machines, and long is 32 bits on Windows, where its least value written
bare would build int.

## 20. A reference to a method in a graph place (Opus's question, night)

Sonnet asked what a table that is not immutable keeps for `first :@Op @(M\add_one)`; Opus answered: the address
of the method's node, never a C address. Confirmed from `html/LMX_semantics.en.md`: «The body address identifies
the Structure and retains its native descriptor» (:2232); `sys.native(@C)` «obtains its descriptor from the
Structure-address-to-native-descriptor table» (:3384); «a dynamic call selects a suitable existing variant»
(:3382); «old machine addresses are not copied» (:2847); «Two pointers holding the same C address use the same
parent» (:869).

**D, where the two representations meet.**

1. The node is needed for the call itself: a call through a reference gives the target its lexical reference,
   `parent` of the Structure the body is bound to, and a bare C address has lost the Structure. With the node as
   the value, the refusal of `GRAPH-POINTER-20261221.md`, section 3, second row, goes.
2. One representation by TYPE, in the frame as in the graph: a pointer to a callable of LMX is the node's
   address. A compiled call through it is the dynamic call (descriptor, entry, `parent(node)`); a direct C call
   where the target is known is the optimisation, not another value.
3. C addresses live in the descriptors of the call tables and in values of C's own TYPEs. Node to entry is the
   explicit query; there is no way back, so the two TYPEs do not convert silently.
4. Owed on sonnet's page: by which TYPE the walk tells an LMX callable from the kernel's entry TYPE (the alias of
   a signature is a C function pointer today, and the kernel passes `@(…serve)` to `Calls\arena_graph_body\put`
   as one), with the count of each kind in the kernel.

### 18f. The part is closed under the references of its own contents (23 December, night)

Fifth's three «part NOT MADE» cases. First reading: a TYPE `@Model` names a Structure the class has not made, so
make the targets first; my widening to «every Structure first» was withdrawn at its price (three places of the
tool, every product's C changed). Then fifth's run did not finish (more than 1 GB, stopped by him): the class is
written from the part, GraphPart copies cells but keeps each record's TYPE, so `@Model` still targets the ORIGINAL
Model and making it first pulled the original program in.

So it is the closure rule of 18e, in its full form. **D: the part is closed under the references of its own
contents.** The target of a TYPE of a record in the part, a value that is the address of a graph Structure, a
cell that refers to a Structure elsewhere, a reference the reached C obtains: each takes the Structure into the
part at its own path, whole downward, once, through one map original to copy, and the reference is directed to the
copy (a TYPE by interning it again with the copy as target). The author's sentences: merge «directs the copied
reference to the established copy of Model. It does not retain the original mutable Model» (`html/LMX_semantics.en.md`
:2424); «One map preserves sharing and cycles» (:2937). Whole, because «A user Structure serves as its own type»
(:223) and the text of the part must read back with `:@Model` resolved.

The writer's refusal by name for a target not under its root stays as the check that the part is closed. Asked:
the cost of closure in commands and bytes for three parts, and the count of Structures taken by each kind of
reference printed at the end of the tool's run.

### 20a. Sonnet's page judged (`dev/k3-work/sonnet/METHOD-REFERENCE.md`, 23 December)

His count of the kernel: 9 aliases of a signature, each `@(Module\group)`, so the form of the alias cannot tell an
LMX callable from a C entry; 8 places take a method's address (1 for `pthread_create`, 3 for
`Calls\arena_graph_body\put`, 4 kept or handed at an alias TYPE).

- **:869 supports D.** With the sentence before it: an occurrence keeps its parent «regardless of … the address
  of a shared native function» (:867), and «Two pointers holding the same C address use the same parent» (:869).
  A native function may be shared by occurrences, so :869 is true only if the address in the pointer identifies
  the occurrence, the node.
- **(i), not (ii).** An alias of a signature is an LMX callable, a node; a C address stands at a C function TYPE.
  The representation does not follow `immutable`. The kernel's nine aliases ARE C entries (the descriptor's entry
  TYPE, what `pthread_create` takes) and say C's TYPE; a call through one stays a C call with no lookup.
- **`@(M)` with the method named** is known to the translator: the node at an LMX callable TYPE, M's entry at a C
  function TYPE. `sys.native` is for a value that is a node, at run.
- **Order:** the kernel's aliases and takes first, C of generation 2 byte for byte; then the record `{@Op node}`;
  then the call through a node. The relation node to entry is bound by name each time a graph is stood up (:2847);
  a node with no entry stops aloud in a native Thread (:3384).

Owed on his page before the sweep: how a C function TYPE of a signature is written, from the forms the kernel has.

### 18g. The table without `independent`: a copy for the children (23 December)

Fifth wrote the builder's cut (parent 0 under `independent`) and held it: the translator climbs `parent` for
HOLDING as much as for names (his count: `walk.lm2` 117 uses, `unit.lm2` 30), so with the cut no block under
`independent` translates. He offered (A) sort every climb, (B) the tool's graph keeps `parent` and only the
running graph is cut.

**Neither now.** I had sent him into the builder for a thing the table does not need: sharing the rows by
reference is the optimisation, the dependence is only that a child has the rows. **D:** `signs` stands under the
module's `immutable:`, and a child is given a COPY in its own arena at its making, as the named cell of the root
the maker gives. Nothing is read between arenas, so the author's «только неизменяемые independent: immutable» is
kept by not reading. `html/LMX_semantics.en.md` :2431 forbids disguising a failed qualification as a copy where
retention was asked; here it is not asked. 18c's cut, the giving's check and the collector's terminal are not
needed for the table.

**The cut, later, as its own step: A, not B.** B gives the builder a mode and makes the translated graph differ
from the running one, and ends the day compile works on the live graph. Opus's form, confirmed: the author,
6 December, an independent Structure has parent 0 and the walker owns its history, so the walk holds by the chain
it came down, with no second parent field. The split to write: the few methods that resolve a name upward stop at
parent 0 (:1587); every other climb is holding.

### 19c. Marks of Mix in the Writer (Coder, 34f9251fa)

Coder's case: 149 records and 14 sources (the six places of grammar 2.8.1, lines at column zero, a blank line
inside, quoted words): 162 equal, 0 refused, 1 different. The one: a comment before the mark's `}` keeps its
trailing blank, while at a line end the Reader drops it. Decided (A): a comment has two ends that the grammar
treats as one (2.7), so its text ends at its last character that is not a blank at either; it is the Reader's
line, by the trimming the line end already uses. The gate stays at 163, 0, 0.

## 20b. The C function TYPE of the kernel's aliases (answer to Sonnet, 23 December)

A C function TYPE is written as the alias itself moved into the C registry (`sys.c\layout:`, its third kind), not as
an L1 spelling with the formals typed a second time: the formals of a signature are never written twice. One alias
first, with the C of generation 2 byte for byte; then the other eight. At the end a search finds no alias of a C
entry left in ordinary DATA.

## 18h. The stub's start (answer to fifth, 23 December)

Fifth's finding: the rows of the signs translate (48), but `Operations table` reading them stops the tool in
`Stub start` — the stub reads the program's text with the Reader before any graph stands, so the Reader would read
the table from the graph it is building. Answer, the sequence recorded on 22 December:
1. every product carries its start part, with or without the recipe's line;
2. `main` builds the part by commands and holds the graph pointer as a local it hands to `start`.

Conditions: nothing global (html :3376: no permanent global pointer to the root); the Reader's array of signs filled
from the part is released with that reading, before the graph built from the text replaces the part, and the test
has a second reading after the replacement that takes its rows from the new graph. Children as settled: a copy at
their making, passed as an input.

Two findings of fifth go to the walk's owner through Opus, with source lines: a default that reads the graph cannot
be left unfilled from another module (the translation fails without a word); a default that calls a method answers
15. Until they are mended, callers in other modules pass the rows explicitly, with a comment naming the form.

## 18i. Who gives a Thread the rows; no copier of one table (answer to fifth, 23 December, on 4b944d58a)

Fifth: the table stands, but a kernel Reader call made directly in a Thread not given the rows aborts
(«the graph holds no place for the input signs»); `tests/parser_service.lm2` does so in an executor's R0. Asked:
does every maker give `signs`, the Executor included, or is a direct read no promise?

The author's sentence decides (html/LMX_semantics.en.md:2862): «A child actor inherits its parent's conversion
table. Other data and references … are supplied explicitly when creating `lmx_message` or `lmx_thread`. An ordinary
L3 Thread can use the same facilities as R0 when given the necessary values.»

- A direct read in a Thread not given the rows is no promise; the abort with words is right and stays.
- The Executor does not learn `signs` (a rule in the common place serving one interaction: the sign of a crutch).
- The Reader has one form, rows as an input; the Thread's entry passes what its maker gave. No lookup inside it.
- The test is the maker of its launch: it supplies the rows and passes them. Fallback only if no existing road
  carries a value to that turn: the direct reads on the main Thread, their dumps compared in the turn.
- D, mine: language reading has one road, the service (`sys.fromLmx`; `sys.compile` the same when it comes).

Found while reading: fifth copied the rows for a child with a copier of his own in `operations.lm2` (five cells a
row, numbers by bytes, above 1,000,000 refused), because graph_part's closure copier works inside one arena. The
general copy between arenas exists and the making of a child calls it: `kernel/child.lm2:22`
`GraphTransfer\source_destination_graph_eternal_roots\copy`, TYPEs localised at `graph_transfer.lm2:129-137`.
Asked: the maker gives the child the graph it is to have through that copy; the private copier leaves before the
merge; a failure of GraphTransfer on the rows is a finding about GraphTransfer. Opus asked to hold the merge.
Open, one line owed on fifth's page: why graph_part's copier is not GraphTransfer with one arena.

Lesson for me: on 22 December I wrote «a copy at their making» without naming the operation that makes it; the
kernel had one. Name the existing operation when ruling a copy.

## 18j. The general copy brings every ancestor whole; the table waits (fifth's answer, 23 December)

Fifth tried the road of 18i and it stops: `kernel/graph_transfer.lm2:344-349` copies `old\parent` as a value, so a
branch brings the whole program graph above it, and `context_source\find` scans all pairs; a two-row group did not
finish in 120 s (his run). My «the general copy exists» in 18i was said from the signature, without reading what it
does with the parent.

The site's sentence (html/LMX_semantics.en.md:2422, 14.3.3): «Merge copies the complete used graph, including
required references and lexical chains to a zero parent. … Required copied ancestors do not become extra visible
result fields.» D, mine: an ancestor is copied as a link of the chain — what the copied material refers to and the
way down to it — not with its unrelated cells. graph_part's closure follows this rule inside one arena. So one deep
copier: the closure's rule, GraphTransfer's two arenas and TYPE localisation, a map by address that is no scan.
Sent to Opus; the slot is Opus's.

Chosen with fifth: (a) the table waits whole in his folder. Not (b), rows landed beside the calls that build the
same table for the services: two sources of one table. The common kernel loses nothing (table by calls, as today).
The other road, `independent: immutable` rows given by reference with no copy, needs the walk's climbs sorted first.

Lesson: before naming an existing operation as the road, read its body for the one property the road needs.

## 18k. The two red rows of the imprint (answer to fifth, 23 December)

`running_imprint` (exit 50) and `climbed_parent_imprint` (exit 1): a product that carries only its part reaches
further than its paths, by its Thread's root or by `parent` then `storage`. Fifth: no narrow static rule exists (the
kernel reads `parent` about 250 times), and any «climb → whole» puts the kernel's whole graph into its binary.

Decided from the author's words, not asked of him:
- the part is «та же самая част которая необходима для старта бинарника» (21 Dec); the rest stands up from the text.
  A product with the part and no text has that graph and no other; a reach past the paths is outside the promise.
  Nothing to detect, nothing to refuse.
- the tool «принимает готовый LMX граф … и создает LMX код который уже строит точную копию исходного графа»
  (20 Dec), and «далее кто хочет может ее использовать». A recipe line that gives the root is the tool's general
  case, so it is no new rule. The two tests carry the line.

Conditions sent: the line names the graph given (nothing = the computed start part; a path = that Structure) if it
costs the same; no detection; the root given skips the closure's second pass; one of the two cases compares the dump
of the graph built by commands with the dump of the same graph read from text, byte for byte; the kernel's own row
and its 1288 cells do not move; the two «gaps» of 18f are struck as gaps on fifth's page.

## 21. A declared value that names another input (Sonnet's half page, 23 December)

Sonnet's page `dev/k3-work/sonnet/DEFAULTS-OF-SIBLINGS.md`: a declared value that uses another input, left out at a
call, is refused today (15 `input_source_named`); one that only calls a method or takes a path works across modules;
the kernel has none of either. Proposal (Opus's way): one C function per such declared value, the caller puts the
named actuals into locals, calls it, then the method. Question: may it name only inputs declared before it?

The site (html/LMX_semantics.en.md):
- :865 «If the graph holds an expression with a variable, a call or a user-defined operator, the method evaluates it
  only when the initial value is needed.»
- :1167 «In `j :int f()` the graph retains the call `f()`. Entering the method does not trigger it. It runs in the
  frame if the initial value of `j` is needed.»
- :355, :3514-3522 (the sources of an own place; «A computed initializer is an available source even before it
  runs»), :2708 («presence and unevaluated state»).

So the callee computes it, in its frame, on need. The question about order has no ground: every input is a place
there, a declared value may name any of them, and «arguments left to right» was struck by the author on 20 December
and is not on the site. D, mine: a call that leaves out all the inputs of a cycle is refused as ambiguity.

Not to implement now. The caller-side plan is another semantics (at the caller, at every call). The faithful native
form needs a «not yet computed» state per such input in the frame and a filling read; the kernel uses the form 0
times. By the author's word of 20 December on heavy decisions in the documents, it is put to him first. Today's
deviation recorded: a declared value that calls a method is written at the call in the caller's text, so it runs at
every call. Asked of Sonnet only: the words of refusal 15 say the native translator does not do it yet. The
interpreter meets the rule in its frame first.

## 18l. The root line withdrawn; what becomes of the two red rows (23 Dec)

Fifth's measurement: with the root given, a test program's graph is the whole kernel, 325,628 cells, a commands class
of 15 MB; its translation did not finish in 600 s (559 MB), against 18-50 s for the kernel.

- **B by root is withdrawn (D, mine).** The author: the commands serve «в ядре только для запуска самого бинарника
  ядра»; «обычную программу поднимает уже работающее ядро через fromLmx». No row waits for a translator of such a class.
- `running_imprint` (acceptance_cases.tsv:249) leaves the table. A known-red row promises a green one; none is promised.
  Without the text its reach (the Thread's root) is outside the promise (A); with the text row :42 checks it.
- `climbed_parent_imprint` (:250) becomes the row of the tool's general case: the line names the Structure
  (`ClimbedParent\Outer`), it goes straight to the writer, toLmx of it is compared by bytes. Known red until merged.
  A path and a file name do not share one field told apart by a guess (`imprint: "root"` was a magic word).
- Open: graph_part.lm2 `arena_cell_to_int\closed` returns 0 for a non-null pointer cell. If a `@char` place with a
  declared string inside a path-read Structure is refused, the part has a hole for ordinary data; a pointer inside the
  part brings its target (html/LMX_semantics.en.md:2422). Asked fifth for the fact.

**Lesson.** Before ruling «give it the whole», ask how large the whole is. I ruled B without the number of cells.

## 18m. The hole in the part, confirmed (fifth, 23 Dec)

graph_part.lm2 `arena_cell_to_int\closed` answers 0 for any non-null pointer cell, so `name :@char "abc"` inside a
path-read Structure refuses the whole part. Ruling (D, mine, on html/LMX_semantics.en.md:2422 «including required
references»): a pointer inside the part brings its target as a reference to a Structure does; no kind is refused that
the writer writes. It is the question the one copier answers too, so both ask it in one place. Order: Opus's.

## 22. Helper's cost page (23 Dec): verdict

`dev/k3-work/helper/PROGRAM-COST-DATA-ROWS-20261223.md`: 19.3 s for a 17-line program, 0 % in its own functions.
- Place 2 (system TYPE getters «search by name»): not so; types.lm2:1354-1445 are field reads. The cost is the number
  of calls. Nothing to build.
- Place 3 (names of cells): no name fixed in the cell (one table address->name, the author 18 Dec; no shadow
  structures, 7 Dec). The cure is WALK-ONE-QUESTION steps 2-4. No guard «read the list only if it is not being built»:
  the making of the list must not call a query that reads it.
- Place 1: see KERNEL-TRANSLATED-ONCE-20261223.md.
- Asked: ten heaviest functions by self time with self %, inclusive %, calls, and the graph's cell count.

**Lesson.** A page's cause («each call searches by name») is checked against the code before its cure is weighed.

## 18n. One canonical for the process (23 Dec, answer to fifth)

`Executor … open` makes a canonical of its own (executor.lm2:62); the rows of the signs' table are in the program's
arena; the one copier refuses two canonicals (graph_transfer.lm2:92), rightly.
Ground: html/LMX_semantics.en.md:221 «The translator and interpreter run in separate L3 Threads and use the
process-wide type tables.» A canonical is those tables. The author, 18 Dec: no actor becomes «независимое приложение
в котором "все свое"».
Ruling (D, mine): the canonical is made at the process's start (stub.lm2:29) and given to `Executor open`; who makes
releases, so the Executor's close releases its two arenas only. Asked: how two lanes create a name or a TYPE in one
canonical today; the opener's Thread comes under the same discipline.
Not built: a copier across canonicals (one kind of interaction only). Another process is reached by toLmx and fromLmx
(html :143, «Restoration in another context finds or creates shared canonical type descriptions»). Rows handed over
unread cannot work: their TypeRefs point into the other canonical.

## 18o. The signs' table is needed by every Thread that reads or prints (fifth's trace, 23 Dec)

Fact: the built `sys\fromLmx` goes `L1Graph bytes read → Reader read` in place, in the calling Thread; the writer reads
the table too. So not the parser's children alone need the rows.
- Withdrawn: my D of 18i, «language reading goes one road, the parser service». Printing goes through no service.
- Ruling: fifth's (2). `signs` alone is `independent: immutable` and reaches a Thread by reference, no copy (the
  author, 6 Dec; html/LMX_semantics.en.md:2428-2431). The table waits for the cut. Refused: every maker copying the
  rows in (the Executor would know `signs`); moving `sys\fromLmx` and printing to a service as a condition.
- How a Thread comes by the reference: by the site's letter (:2862) explicitly, «when given the necessary values»;
  the door is `eternal_roots` of `Child … create` with the shells of 18a (b). The same sentence has a child INHERIT
  the conversion table; whether the signs' table is inherited likewise is the author's line. **Asked of the author.**
- Stale, for Opus: layout.lm2's root field «the Thread of the context's parser service, which sys\fromLmx asks»
  against the trace.

**Lesson.** Before ruling who needs a table, list its readers. I named the Reader and forgot the writer.

## 18p. 18o withdrawn: fromLmx and toLmx are the services' work (the author, 18 Dec; shown by Opus, 23 Dec)

LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md: «ТАБЛИЦА ИМЕН ИСПОЛЬЗУЕТСЯ ТОЛЬКО В fromLmx toLmx,
А ЭТО ДЕЛАЮТ СИСТЕМНЫЕ УТИЛИТЫ КОТОРЫЕ САМИ В СВОИХ L3 THREAD»; «НЕ СУЙТЕ В КАЖДЫЙ АКТОР ВСЕ ЯДРО»; «Можно independent
immutable какие-то части -- делайте, нельзя --не делайте пока, отдавайте через message».
- Withdrawn: 18o's ruling (the `independent` road, the table waiting for the cut) and my question to the author.
  «Printing goes through no service» had no ground: the author names toLmx beside fromLmx.
- Standing again: 18i, «language reading goes one road, the parser service»; printing goes the same road. An ordinary
  Thread asks by a Message. layout.lm2:69 is right; sys.lm2:17 (reading in place) is the stale shortcut.
- The rows are ordinary data of the services, given at their making by the one copier. Nothing inherited.
- The stub reads in place at the start. The tool being those services in one Thread is today's stage, not a rule.
- Conditions (D, mine): no switch inside `sys\fromLmx`/`sys\toLmx`, they always ask, and a context with no service
  reference refuses truthfully (html :2862); one ask of one shape, by the one copier both ways; the service is made
  once for a context, not per Thread. Hand-over of ownership in place of a copy: later, when a measure asks.

**Lesson.** The author's blog is searched for the SUBJECT (fromLmx, toLmx, services) before a question goes to him.
I searched the site and my notes and not `LMX_blog/`.

## 18q. The copier and an address no arena of the source holds (answer to fifth, 23 Dec)

Opus's order: such a pointer is a value, carried as it is; an address ANOTHER live arena holds stays refused. Fifth:
the copier cannot tell them apart; `GraphTransfer arena_address find` looks in the given arena, the ancestors' arenas
and the canonical one. Ruling (D, mine), fifth's D: no test beyond `find`. One question of a pointer cell, three
answers: the material being copied holds the target (it comes too); an arena the destination may read holds it (the
reference is kept); neither (a number, carried unchanged: `q :@ 4096`, `x :@int 5`).
No refusal in the third: it cannot be told without reading the chunk lists of running Threads (the author, 6 Dec; no
locks but mail); carrying is not reading, and the limit of checks is on the operation that uses the pointer (html
:1436-1438); and a service's Thread reference given to a child (:2862) is lawfully an address of another live arena.
Condition: the choice is by `find` alone, never by the cell's TYPE or the look of the number.

## 21a. The author's answer on a declared value of an input (23 Dec)

Verbatim: «Да, вычисляется в кадре при вызове». Asked: whether the site's «only when the initial value is needed»
(html/LMX_semantics.en.md:865, :1167) is his requirement, given the «not yet computed» state it costs native code.
My reading (D, mine): computed in the callee's frame, at the call, for an input the caller left out; «needed» is «not
supplied». No lazy state; not on the caller's side; the unfilled inputs are the frame's first statements in the order
of their declaration (C's order of statements); one that names a later unfilled input reads a place with no value yet
(html :1437). Relayed to Opus (for LMX_blog and the site's wording) and to Sonnet.

## 21b. The declared value of a left-out input: the author's rule, final (23 Dec, in Opus's chat)

Verbatim: «делайте правку только транслятора, он должен генерировать методы заранее так чтобы не вставлять туда
неиспользуемые вызовы …» and, 10:24, «Вы при трансляции просто вставляете необходимые вызовы в началае нативного метода,
никаких спец инициализаторов нет как и нет теневых графов и тп».
Rule: the method's text says which inputs it reads; for those the caller left out, their declared values are
computed at the beginning of the native method, in the order of declaration; for the unread, nothing. 21a was nearly
this, with the unread ones too many. My page with guards at the first read is withdrawn
(LAZY-DECLARED-VALUE-20261223.md now holds the five lines). The interpreter follows the same rule.

## A group returned and a group assigned (24 Dec; coder's half page dev/k3-work/coder/RETURN-GROUP.md; D where marked; nothing run)

coder: `return: (x y z)` and `(a b c) := f()`. Two ways in C: (1) the method gives back a Structure and the
assignment reads its cells; (2) the receivers' places are handed to the method as hidden inputs and `return:`
writes them. Is a third needed, and which of the two?
**The book answers: (1), and nothing third.**
- 8 (html/LMX_semantics.en.md:1270): «DATA can describe a structural result in a nested return block … This is a
  description rather than shared result storage. Constructing the returned value belongs to evaluation of the
  return expression; transfer itself preserves exact reference identity.»
- :1272: «Group assignment can consume that value's elements under its assignment contract without an implicit copy
  or a special sole-argument rule.»
- 12 (:2322): the assignment «obtains and retains every demanded RHS value, then checks count, shape and admission
  before the first store … Matching is positional».
- 11.4 (:1886): «Storage for any returned local value is provided automatically»; the author, 20 December
  (LMX_blog/2026-12-20-returned-local-storage.md:6, :12): «зачем явно-то? Зачем явно если в языке сборщик мусора?»,
  «в арене на endturn в любом случае должен запускаться сборщик мусора».
- The author, 19 December (LMX_blog/2026-12-19-l1-grammar-is-lmx-semantics-is-ours.md:16): «В L2 я не помню никаких
  вложений по значению сожней чем примитивы, тольо массивы присавиваются копированием storage».
So the result of `return: (x y z)` is ONE value, a Structure made when the return expression is evaluated, in
storage the language provides, handed over by its reference; the assignment takes its cells by position, checks
before the first store, and copies no group in between. The same value serves every other receiver (`g := f()`,
`h(f())`, `f()[1]`).
**Not (2) as the meaning (D):** the method would write the caller's places before the assignment has made its
checks, and one method would have a second shape for one kind of caller. It is allowed later as an optimization
that keeps both sentences (the author, 20 December: «я не запрещал оптимизировать. Просто надо различать
зависимость и оптимизацию»), measured first.
**What the cells hold (D):** what the expressions gave at the `return`: for a primitive its value in a record of its
own, not the callee's local (the book's `(8 99 99)`, :1873); for a Structure or an Array result its reference
(«preserves exact reference identity»).

## 22. An anonymous Structure of one thing: who removes it, and the places that ask how a field was written (24 Dec; asked by Opus; nothing run)

finder's tables: dev/k3-work/finder/GROUP-KIND-BRANCHES.tsv (774a97463, 76 places outside the reader),
ONE-THING-GROUP.md and ONE-THING-EXCERPTS.txt (1d3e163f5). I opened the lines quoted here.

**The author, 24 December, in my chat, word for word:** «в чистом графе это все лежит в общем структурном виде, только
класс случаев со сложной головой отличается тем что в голове хранится она "как есть" и в ее структуре уже идут
ожидаемые поля -- но опять в том же структурном виде»; «группировщик и вычислитель expression как может не снимать
что-то?»; «то есть он ведет себя как всегда по общим правилам поэтому я не понимаю вопроса».
**The books:** grammar (html/LMX_grammar.en.md) :352 «A group stays one field even when it is the only field
supplied to a Frame»; :723 «The runtime removes single-element wrappers … it does not change the source graph»;
:1244 «The parser retains every group». Semantics :118, :513, :624 (step 5), :1138 «The grouper processes each
actual expression within its own region and removes single-element wrappers»; :575 «A declaration supplied as the
actual form is instead retained as DATA»; :1850 «`held :@ (group)` … creates a pointer to the written anonymous
Structure»; 6.2.1 «The selected method determines whether to obtain a value, select a place, read fields or retain
an expression».
**So, with no new rule:** the graph keeps every written anonymous Structure; the builder folds none (finder, part
4: it does not). Removal is the grouper's, when an expression is evaluated; a consumer that keeps a written
Structure as DATA (`:@ (…)`, a signature written in place, the left side of a group assignment, a piece handed to
a call) does not ask for it.
**In the code:** the general path does it (walk.lm2 `grouped`, about :9349, and its twin in the text pass). The
method at walk.lm2:2450 is NOT the general one: it is the `name :@ (…)` declaration's and keeps a declaration by
design. D: one method «the field as grouping leaves it» (step 5: until an atom, an empty or a multi-field
anonymous Structure), called by every consumer that takes a field as CODE.

| Place | What it does | Judgement |
| --- | --- | --- |
| finder's class (a), 17 rows, and walk.lm2:11924, :12228 | remove one level (or all) by hand; two of them refuse a second level | faults of implementation: call the one method |
| walk.lm2:313 | the lookup of names looks into the first cell of a container when it is an anonymous Structure, «the init of `for: (i :int 0)`» | fault: a branch for one form; goes when the scan of declarations made by statements takes each field through the method |
| `cast`: interpreter.lm2:2233, walk.lm2:9661, :14275 | demand that the TYPE field BE an anonymous Structure; `cast: int x` is refused | fault: a consumer that asks how a field was written; the TYPE is the first field as grouping leaves it |
| walk.lm2:12836, interpreter.lm2:273 | a path step that is an anonymous Structure is a computed slot (semantics :2108) | no fault: a name against an expression, not a writing |
| builder.lm2:524, :548 | `@(3)`, `[](2)`: a count inside a TYPE head | no fault: the author's «сложная голова как есть» (semantics :1962, :2056) |
| walk.lm2:7616 | a signature written where its alias stands | no fault: a written Structure as DATA against a name |
| builder.lm2:1013; interpreter_post.lm2:88; unit_declarations.lm2:440, :470; walk.lm2:2692; the rows marked «membership» | walk an anonymous Structure as the holder of its members | no fault |
| writer.lm2:926 and the Writer's other rows | choose how an anonymous Structure is written out | no fault: the writing is the Writer's |
| walk.lm2:11791 | no test of the kind | not a row |

## 23. The three writings read and run; a Structure twice, a Structure absent (24 Dec; nothing run by me)

**haiku's check** (dev/k3-work/haiku/EACH-READ.md, 7f199e850; tool of befda36a8, TinyCC): every head line of `each:`
is read, in a method and at a root. `for` summing 0 to 5: 15 in the short writing and 15 in the block writing (tool
exit 0 both). The reader's graphs of the writings differ only in anonymous Structures that the grammar itself orders:
a written `(…)` is kept (:1244); after a head line that has fields, the deeper lines are ONE anonymous Structure
beside them (html/LMX_grammar.en.md :310 «After `a: b` an anonymous Structure containing the text sits beside `b`»,
:540), while under an empty `x:` every line is a field. The consumer takes the fields by their order and then the
body, where an anonymous Structure is a block of statements; so the loop is the same. My withdrawn suspicion on `for`
is now refuted by a run.
**`cast` confirmed as section 22 has it:** `cast: (int) x` gives 7; `cast: int x` is refused, exit 15 («a form is not
written yet: cast»). And one reader case not judged yet: `return: cast:` with `int` and `x` on deeper lines gives
`cast` no fields and an anonymous Structure `[int x]` beside it under `return` (exit 11), though `y := cast:` with the
same lines gives `cast` its two fields. The rule for two short heads on one line is asked of finder.
**The author's two criteria** (no Structure twice for no reason; nothing written absent from the graph), against
finder's dev/k3-work/finder/DUPLICATES-AND-ABSENCES.md (1d9abf4a4; parts B and C selective, by his own word):
- Heads: through address→name. A declaration is ONE cell, a Structure named by the declared name, its cells the
  colon, the TYPE as one value, then the value; «The declared name comes from the table, never from an atom beside
  the value» (builder.lm2 about :1413). No part of a head stands a second time among the body's cells.
- Twice, two candidates, both a Structure made on demand to answer a question and left to the collector:
  builder.lm2 about :719 `plain` with walk_text.lm2 :15-30 (a second declaration with its `@…@word` TYPE as one
  word, bound to the same name, only to have the Writer spell it); builder.lm2 :1354-1383 `arena_name_to_ref_lmx\head`
  (a new Structure of a colon name's parts at each ask). D: both are faults of implementation; the text is spelled
  from the cells that are there, and a head asked often is answered without making a Structure.
- Twice by the language's own order, no fault: the copy of a letter's graph (graph_transfer, exchange), the copy
  of an Array's storage at assignment.
- Absent: nothing found that drops a written Structure; finder's rows are names that denote no Structure of the tree
  (a C door's name, `Thread`, `Message`) and what the walk writes into C. Not a proof: the search was by words.
- The guard that exists: tests/pair.lm2, graph → `sys\toLmx` → Reader → graph, cell by cell, 171 sources and a
  corpus of 1815 marks. It catches a loss in writing or reading. It cannot catch what the builder drops, for that is
  dropped both times. D: one more check for the second criterion: over the same sources, every atom and literal of
  the reader's material is found in the clean graph (a count by kind for each source is enough to begin).
**The reader case of `return: cast:` is the grammar's own, no fault (finder, TWO-HEADS-ONE-LINE.md, 6c891568e; lines
opened).** html/LMX_grammar.en.md:461: «Nested forms within a line do not change that line's own level. The next
indentation is relative to that level, so extra colons do not allow a nesting level to be skipped»; :310 «After
`a: b` an anonymous Structure containing the text sits beside `b`». The accepted record of the old P0 says the same:
parser-stream-reference.txt `chain_empty`, `a: b:` with a deeper `c` gives `a[ b[], [c] ]`. So under `return: cast:`
the deeper lines are `return`'s, beside the empty `cast`; under `y := cast:` the line has one head, and they are its
body. The block writing of that return is `return:` / `cast:` / `int`, `x`, each one level deeper.
**Correction to «Twice, two candidates» above (Opus and coder, 24 December; I had read the second method without its
caller):** only `plain` was a maker of a second Structure, and it is gone since join 195.
`Builder\arena_name_to_ref_lmx\head` has one caller, the settling of a declaration (builder.lm2:1408), once for each
declaration, and the Structure of the parts it makes becomes the TYPE's cell itself; it stands nowhere twice and is
not made at each ask. So by the author's first criterion nothing known is left.

## 24. `copy` and `merge` written in DATA: where the result stands (24 Dec, evening; asked by Opus for examples; nothing run)

Read: the book 14.3 to 14.3.2, :932, :961, :1700, :2333, :2877; the held patch
dev/k3-work/examples/held/copy-merge-body.patch (87d91e5cb) and its case; builder.lm2 `exposed` (an `import` stores no
result: a lookup through the cell at use).
- **The held patch stays held:** it replaces the Structure's storage, so the written call leaves the graph (against
  :2415 «The `copy` syntax stays in the source graph» and the author's «no Structure missing»), and it performs the
  operation in the builder (against :2415 «Inspecting the source or parsing it does not perform the operation», :961).
- **The book never reads `Copied\x`:** e112 and e114 are declarations with prose; the case's reads by an explicit path
  are examples' own.
- **Two readings; the sentences do not decide.** (A) the result stands in the graph beside the written call, and
  `Copied\x` is a field: needs a place for an operation's result, lookups through such cells, a writer that prints the
  call and not the result; none of it named by the book. (B) the «new receiving slots» are the slots of the frame of a
  call that uses Copied as its DATA; the stored graph stays its one written cell: :2877 «Local activation values
  neither replace initializers nor become published fields merely because execution occurred», :1700, :932.
  **I hold (B)** (nothing new in the graph or beside it) and put it to the author; until he answers nothing is
  written and e112, e114 stay «not written yet».
- Either way: `Copied\x := v` is a store into the shared record, seen through Original too; only a replacement of the
  slot «affects only it» (14.3.1).

## 25. `context:` in the CODE of a method (the book's e121; 24 Dec, evening; asked by Opus for sonnet; nothing run)

sonnet's form: a hidden formal of the METHOD's level, after the group's, filled by the call through the same
`context_source`. The question: is a hidden formal right for a line that may be reached late or never, or is the
value taken from the caller where the line is reached?
**The sentences** (html/LMX_semantics.en.md): 17.3.1 «In DATA it occupies an argument position. In CODE it creates a
local»; 17.3.2, the sources of an own place in order, the fourth «A matching caller value if contextual lookup is
permitted», the fifth the uninitialized state; 17.3.5 «Translation binds each name to a place or call input. Native
L2 receives addresses»; :3671 «A future declaration is not hoisted before its source position».
**Both, fitted together (D):** the hidden input is the mechanism for native code, and it carries the ADDRESS of the
caller's selected place, not its value. The local is created and filled where its line is reached, by a read through
that address; a line never reached reads nothing; a caller with no matching place hands 0 and the local is
uninitialized, no error at the call. An input in DATA keeps the value at the call (an input is filled at the call).
One mechanism: `context_source` finds the caller's place; a DATA input reads it at the entry, a CODE local at its
line, an outer declaration (17.3.3, e120) uses it as the place. With `context: x :int 5` the own default wins and
nothing is read from the caller.
**Cases, native and interpreted equal:** e121 gives 31; `x := 9` after the line leaves the caller's x; the line in an
`if:` not taken with no `x` in the caller gives no error; the caller's place changed between the call and the line
(17.3.3) and the local receives the changed value.

**The author's answer to section 24 (24 December, in my chat, word for word):** «Разумеется это только кадр! Граф лежит
как написан только бещ форматирования!! И все остальные: merge, import это только кадр! include это тоже кадр!
(Проверь последнее -- нет ли противоречий)»
**So reading (B), and wider:** the stored graph is what was written, without formatting. `copy`, `merge`, `import`
and `include` are stored operations: the written cell stays, the result exists only in the frame of the consumer;
nothing of a result goes into the graph, hangs on the cell or is kept beside it; an explicit graph path reads the
written cell. examples' builder patch is dropped; e112 and e114 become cases whose reads go through a call. `import`
as the kernel has it (a lookup through the cell at use) is right already.
**The contradiction found on `include`:** one sentence in four places, html/LMX_grammar.en.md:1093 and its Russian
twin, docs/spec/LMX_grammar.en.md:1114, docs/spec/LMX_semantics.en.md:216: «`include` inserts the named file into
the current source … the name is a Structure of this text». His words of 16 December
(LMX_blog/2026-12-16-dot-only-without-include.md) already had «вносит в namespace кастомную структуру». An `include`
of a C header is no contradiction (the cell stays, the translator prints the directive). Proposed wording sent to
mac-opus and shown to the author.

## 26. The author's patch to his book, 6052fbc2d, read for changed rules (24 Dec, evening; asked by Opus)

Every changed sentence of html/LMX_semantics.en.md (170 added, 48 removed) and of the guide (110, 35) against its
old text. **One rule changed its meaning, the one decided today:** 7.6.1, «All operations use this common argument
sequence … Placement and group count do not change the argument-matching algorithm» became «For ordinary calls the
position of a form and the number of groups leave argument matching unchanged … Control forms take fields directly
from the graph», with «Why can `if` omit these brackets?» and the guide's «What if the body is just one
assignment?». The rest is wording, links, figures, examples. Two sentences left without a twin, neither a rule of
its own: «the stream itself is not one expression»; «No universal type exists for every numeric spelling». Line
numbers moved by up to 120: quotes of the book by line on my pages before this hour carry the old numbers.

## 27. `arr :[]Model [@Model @Model]`: which Structure stands in the Array (24 Dec, late; mac-opus's question; nothing run)

**The book decides:** html/LMX_semantics_guide.en.md 6.2, under that very line: «References to Model retain the same
target». So `arr[0]\n := 5` changes `Model\n`; nothing for the author. No contradiction with «An ordinary `[]T`
stores values of T directly» (html/LMX_semantics.en.md:2008): for a Structure T the value in a slot is the Structure,
held by its address as every slot holds a child; `[]@Model` has a pointer as its element, a place that can be turned.
**The reading (mac-opus's, taken):** an element of `[]Model` is a Structure of the TYPE Model; the written list says
which: `@Model`, that very Structure (no copy, no new parent); `Model` bare, a new instance from the group of its
contents (the kernel today: 5, 7, Model 7); no list, new instances. `arr[0] := Other` is a group assignment into the
element, so in `[]Model [@Model @Model]` it writes into Model itself; in `[]@Model` it turns the pointer. Today
`[@Model @Model]` for `[]Model` answers 15, «not written yet».

## 28. The count before `owed` and `aimed` leave, and a judgement of mine turned (24 Dec, late; helper's runs)

helper's trial tool without the two steps: 68 of 68 named rows pass; the C of a method's own pointer declaration is
the same on both tools; the shapes are the same 336 signatures numbered in another order; two prototypes of the
`owed` fallback for Thread and Message go. decl_zero_root (`link :@Model 0` in DATA, `return: link\value`): refused 15
today, a stop at run with the trial. **I called that «worse» from helper's one line without opening the case; Opus
was right:** it is a read through a null pointer, which the book checks at the operation, while running; today's 15
was the missing form and only the trial's words are wrong. **The order (Opus's, taken):** the two steps leave the
builder in one share with the ordinary words of a null pointer, after the whole run shows no new red (refusals
compared by words); the store `\x := v` and the read of either kind follow as their own share, a store into such a
field answering «not written yet» until then.

## 29. The author's second patch of 24 December, 0cb1bfd28, read for changed rules (asked by Opus)

Every changed sentence of html/LMX_semantics.en.md (39 added, 15 removed) and of the guide (128, 32) against its old
text. **No rule changed its meaning.** The public label: the same, the «no fallback names» now in the example («A
call through `chosen` cannot use `n`»). What signature matching transfers: the same; the clause «hidden autofill
does not rescue that selection» is gone here and stands in 17.3.10. Name lookup: «by their original bytes», the
same. «The form `a := value` names the receiving place» (7.6) is gone, its meaning kept by its neighbours.
**For the call by a row:** «After explicit arguments have been supplied, omitted inputs follow the method's own names
and rules»: the thunk must tell which positions were omitted; an omitted input is never a zero.
**New checkable answers** (for examples): CoordinateProbe a second time 9797; a reversed slice write fails the shape
test even with equal values; `f(1, a := 2)` fails; the guide's OneBranch 7 and 14, WindowPixel 1 and 0, AdvanceIndex
123, Positions 74, PointRefs 85, HeaderProbe 2. For the frame value, the guide: «Edit an initializer in the graph
and direct reads and interpretation immediately see the new record. A running method retains the value already in
its frame.»

## 30. The `context:` chain A → B → C in compiled code (24 Dec, late; sonnet's question; nothing run)

Two ways: (1) the closure at translation, a hidden formal handed on by every method on the path; (2) a lookup when
the place is needed. **The book, 17.3.4:** «B needs no forwarding declaration for a name it does not consume …
Ordinary binding works without a static transitive closure of free-name requirements. The translator may collect
those requirements in advance solely to optimize a particular region if it proves that no other calls are possible
there. The optimization preserves the selected places, the order of effects and the point of diagnosis. Without that
proof, ordinary binding applies.»
- (1) is the allowed optimisation, for the region of direct calls; its conditions as cases: the nearest available
  caller place wins (B's own `x`, reached before the call, before A's; the supplier may be ordinary); an address is
  handed, nothing read at the call; no place anywhere: 0 handed down and the failure where the use is reached.
- (2) is the ordinary binding and stays owed for a call through a reference. Until then a method that takes a
  context input, its own or handed on, carries a mark in its row and a call by the row answers «not written yet».
  Its keys, when written, are constants of the translation, never spellings looked up at run.

## 31. mac's mend of the interpreter_check race, read (24 Dec, main 2b1527bec)

Read by me: the diff of `interpreter.lm2` against mac's BASE 9dc9f361c, `dev/k3-work/mac/RACE-INTERPRETER-CHECK.md`,
the case `InterpreterCheck\argument_expected_to_int\idled`, the one line of `tool.lm2`. I ran nothing; the numbers
below are mac's (macOS): generations equal, 75 of 75 neighbours, the case 5 of 5 green and 5 of 5 red with the two
cells left 0.

The mend is variant (a): the program's root and the list of tests stand in two cells of the graph of the
interpreter's Thread (`Interpreter\arena_root_tests_asker_to_ref_lmx\started`), so the collection of an empty turn
finds them by the ordinary road. No flag, no pause. A cell and not the root as the graph itself: the graph carries
the Thread's body, and the root's `parent` header stays 0 (`parent` is a header, not containment). The raw fill
through `(cast: (@@) graph\storage)` is the kernel's own idiom (deliver.lm2:81, door.lm2:492). The case decides by
the existing mark `arena\collected`, not by a clock. Accepted for 205.

Two points, D (mine):

1. The cells are filled AFTER `Thread\arena_parent_child\add`, because the registration's walk
   (`Reparent\child_proposed\preflight`) over a program with its kernel did not end in a case's time. That order
   keeps the walk from seeing what the cells hold; it is right only if the walk would answer ok. Asked of mac: one
   line saying that with the cells filled before `add` the small programs of `interpreter_check` pass. The order is
   a scaffolding: fill-then-register returns when the walk is linear.
2. The square under that walk (`arena_items_value_append`) is a fault of its own: any Thread registered with a
   large graph meets it. Sent to Opus for a row in the plan (a measure, then a visited mark).

Not to be copied into kernel code: the case reads `own\collected` bare from another lane; a test with a bound may.

## 32. A correction to my reading of 1118e79e0 (24 Dec)

In `AGENT-API-20261223.md` I listed the check of `owner.lm2`'s `binding\install`
(`Records\value\type_of(cells[0]) != Types\arena_item\absent(arena pointer)`) among the lines the removal of the
builder's steps `owed`/`aimed` threatens. Wrong. fifth's fact (read in code, admission.lm2 `arena_type\uninitialized`,
types.lm2 `absent`): a declaration with no value, as the port's inputs `handle :@` and `operation :int` are, is made
by admission as an empty record whose TYPE is `absent(T)`, T kept; `owed` does not make it. So the check stands
after the removal. It does read a cell as a record without asking; a note in the file is enough. Told to Opus by
letter. Not run by anyone: how such a declaration prints through `sys.toLmx`.

**mac's answer to point 1 of section 31 (his runs).** Filled before `add`, the preflight answers ok on small
programs: `interpreter_check` 5 of 5, 300 runs on six lanes, `interpreter_random_s1-3`. For a program with the
kernel in the graph the answer is not known: the walk did not end. Asked of Opus: whoever mends the walk reports
that answer; an `owner_refused` there comes back to me as a design question.

## 33. Correction to section 28 (25 Dec)

The condition «a store into such a field answers "not written yet" until written» is withdrawn: the book refuses a
named store into a declaration without a ready value (14.1.1, frame-and-graph-assignment; docs/spec :1352-1360).
The whole of it is on COMPILED-CODE-AND-THE-GRAPH, section «WITHDRAWN: the store writes a record into a
declaration».

## 34. `sys.changeParent` and a ring of parents (25 Dec; asked by helper on Opus's sljit line; D; nothing run)

The fact (helper): the interpreter's `moved_under` (interpreter.lm2 about :3256) checks only that the first operand
is a pointer to a Structure, so a write can make a Structure its own ancestor; the model find's walk up then stops
only by its cap of 64.

Sentences: html/introduction.en.md:31 «Nested structures form a **lexical forest**, a collection of trees»;
html/LMX_semantics.en.md:2380 (13.6) «writes only Struct's parent header … A subsequent ordinary call of Struct
takes its DATA from the resulting parent»; :2580 «lexical chains to a zero parent». 13.6 names no refusal: the rest
is mine.

- The writer keeps the invariant, in one place: in the interpreter and native L3 the change walks from the new
  parent up to 0 and refuses by words if it meets the Structure (itself included). The same form as
  `Reparent\child_proposed\valid` for Threads (reparent.lm2:48-53). `moveField` goes through it (:2382).
- Native L2 checks nothing: `S->parent = P` stays one store; the builder uses it so.
- No reader gets a ring guard. The cap of 64 is a silent limit, not a protection: it goes or becomes a stated
  limit with a refusal.
- The case is a refusal case of the interpreter; 13.6 gets one sentence through mac-opus.

Also agreed with Opus the same hour: a literal `0` at a pointer TYPE (`link :@Model 0`) is a primitive known in
advance, made a record by admission as `x :int 5` is; if it stays a declaration once `owed` is out, that is a
fault of the removal.

**Addition to section 34 (the same night; mac-opus's find).** The rule is the author's own, said in the next
paragraph of 13.6: «The operation combines an element store, `sys.changeParent`, and an occurrence lookup in the
former parent. … Checked modes refuse a move into the Structure itself or a descendant; native L2 does not add this
check automatically.» I had cut my reading of that paragraph short. So no «D» on the refusal itself. mac-opus's
mend of the interpreter (dev/k3-work/texts/forest, 39de8f958, apply.py; case interpreter_forest; no run of the
generations yet, by his own line) and the sentence for the book (html-review/change-parent-13.6.md) are read: the
first form taken, the Russian with the author's verb «запрещают»; it goes to html/ by Opus, no question to the
author.

## 35. The registration's walk on a whole-program graph REFUSES (25 Dec; speed's measure; D where marked; nothing run by me)

The open half of section 31 is answered. speed (a scratch copy of join204, case test_in_data, the program's root in
a cell of the new Thread's graph BEFORE `Thread\arena_parent_child\add`): the preflight answers `owner_refused`.
6 375 271 list appends, 35 s even with the list search replaced by a table; unmended it does not end. The refusal
is for six references that leave the chain, all into one arena that is neither the program's nor canonical and has
no root and no Thread context: one Structure of 36 cells and five values of the kind `pointer`. The maker of that
arena is not found yet. An ordinary Thread service: 2 items, 14-20 us, ok.

The sentence: html/LMX_semantics.en.md 15.7.2 (:3117) «every eternal-branch owner used by that Message or its
descendants must remain the using Message itself or an ancestor in its new Message chain. Otherwise the former
supervision chain would no longer guarantee the owner's lifetime.»

- (D) A reference from a Thread's graph into an arena that has no owner at all is a fault of its maker; the
  walk's rule stands. speed looks for the maker (the holders' names, the door that opened the arena).
- (D) mac's mend stays in 205: the six references were there before it; it removes the sweep. Its note and
  comment must give the true reason of the order «register, then fill»: the walk refuses, not only is slow.
- The order turns back when the maker is mended AND the walk is affordable; affordable means bounded by the
  program's own cells (above `kernel_end`, with THE-START share 3), since a table in place of the list search
  still leaves 35 s.

**SECTION 35 IS WITHDRAWN (25 Dec, the same hour).** speed corrected his experiment: he had put `arena\root`, the
arena's own bookkeeping record (KernelRootFields), into the Thread's graph, not the program's root; the six
refused references are that record's fields into the arena the Stub opened. So the refusal, the «ownerless arena»
and the 6.4 M items say nothing of a program's graph, and all three of my points in section 35 fall. Section 31
stands as it was: the preflight's answer on a whole-program graph is not known; speed re-runs with the program's
root. Mine to remember: I judged on the first number, before the holder names.

**speed's re-run with the program's root (25 Dec; his run; no judgement yet, by his own ask).** `answer\root` handed
to `checked` as mac does, filled before registration, case test_in_data: `owner_refused`; 6 375 314 items; 47 s on a
loaded machine. The six refused references are again cells 30, 36, 40-42, 56 of the arena's root record
(`arena\root`, KernelRootFields, 57 cells, nameless), pointing into the arena the Stub opened. The walk reaches
that record in one step: it follows the PARENT header of the first item it takes (a 26-cell record). He is finding
what that first item is. To hold against it when the line comes: 15.7.2 «The check concerns `Thread.parent`, not
structural `Lmx.parent` or lexical visibility», and `parent` is a header, not containment (13.6).

**speed's line (25 Dec; his run) and where it stands.** The walk's first item is the new Thread's own record (26
cells) whose `parent` header is `arena\root`; the Thread's graph (2 cells) and the program's root (715 cells,
parent 0) come after. So the walk climbs from the Thread's record into the arena's bookkeeping record and its 57
cells (name indexes, type tables), meets six references into the Stub's arena: `owner_refused`, 6 375 314 items.
The program's graph is not what refuses. main's tool with an empty graph: ok, 2 items, 35 us (another tool AND
another graph).

Read by me, reparent.lm2 :265-320: `scan` starts at `message\graph`; for each Structure it follows the `parent`
header (:290), then the cells. Leaning (D, not ruled): following `parent` is right (the lexical chain is used:
13.6, and merge's «lexical chains to a zero parent»); the faulty side is a kernel record whose `parent` holds the
arena's bookkeeping record, since a lexical chain ends at 0. Asked of speed before a ruling: the control on the
same tool (graph of 0 cells, and of 2 cells both 0), and the chain of the first steps with who writes each header
and who reads the Thread record's `parent`.

**speed's two facts (25 Dec; his runs, the same scratch join204 and case).** Controls: a graph of 0 cells — ok, 2
items; of 2 cells both 0 — ok, 3 items; neither climbs into `arena\root`; only the filled graph does. Who writes
the header: the Thread record gets `parent = arena\root` in `Message arena_description_count create`
(message.lm2:102); the Post box, Service and DeliverService records and `arena\root\types` likewise (post.lm2:30,
service.lm2:32, deliver.lm2:137, types.lm2:359). The graph's own parent is 0 and the program root's is 0. He
withdrew «it climbs by the Thread record's parent»: his trace named the first item that refers to `arena\root`,
not the step that put it on the list; the real step is being traced. So my leaning above is not confirmed either:
the way in is something reached from the program's root or the tests. No ruling until his trace.

## 36. The registration's walk: the real road, and the ruling (25 Dec; speed's trace, his runs; nothing run by me)

The road, traced by the place each item came from: Thread graph → program root → `immutable` → Types → the method
`arena_type_record_negate` → a written number (18446744073709551616.0) → its value record → the PARENT header of
that record: a 22-cell record → its PARENT: `arena\root`. The walk then goes through the arena's own tables (the
6.4 M items) and meets six fields of the root record that point into the Stub's arena: `owner_refused`. Any graph
that holds such a constant takes this road; an empty one does not (controls: 0 cells — ok, 2 items; 2 cells both
0 — ok, 3 items). The Thread's record is not the way in.

**Ruling.** The book 13.6 («A subsequent ordinary call of Struct takes its DATA from the resulting parent») and
:2580 («lexical chains to a zero parent»): `parent` is the lexical parent. (D) So a chain of parents from anything
in a program's graph ends at 0, never in the arena's bookkeeping; the walk (reparent.lm2 :290) follows `parent`
rightly and gets no stop for `arena\root`; the fault is the maker that writes a bookkeeping record into the
`parent` header of a written constant's value record.

**Owed:** speed names the maker and the 22-cell record; if all value records carry a description as `parent`, it is
a convention and comes back to me. **The check:** the same experiment then answers ok with items of the order of
the program's own graph. Only after it does mac's order turn back to fill-then-register. Not in the row: the
kernel's own records made under `arena\root` (message.lm2:102, post.lm2:30, service.lm2:32, deliver.lm2:137). My
first plan row («a visited mark in `arena_items_value_append`») is replaced: the square was a symptom of walking
the whole arena.

**Beside it (25 Dec):** haiku reported a trial «the row address → int of the conversion table does nothing»: 116
of 116 on the base, 114 of 116 with the row off (cast_places refused 11; conversions FAIL 32). I have no record of
ordering it; asked him who set it. By itself it shows the row is load-bearing and guarded by two cases.

## 37. The row «address → int» of the conversion table (25 Dec; Opus's trial through helper and haiku; D; nothing run by me)

The trial (conversion_table.lm2:226 made to do nothing; generations equal): 116 of 116 families on the base, 114
with the row off — cast_places (refused 11) and conversions (FAIL 32, conversion_table.lm2:81), both asserting the
row itself. The full 204 run is in progress.

No sentence of the book wants the row. :1983 is the other direction («`p := 16384` checks address 16384»); :257 is
the mechanism («Without such a route, the conversion is rejected»); :237 («keeps the low bits») is between integer
types; :170 («Addresses, atoms, and opaque resources have separate contracts») keeps an address out of the numeric
chain. The row puts an address into a 32-bit `int` silently: the cause of `return: int` giving a TYPE record's
address as a status.

**Verdict (D):** the row may go if the full run shows no red beyond cases that assert the row itself, and if an
explicit `(cast: (int) p)` still translates with the row off. Then conversion_table moves `bare → int` to its «not
admitted» list and cast_places' int line gets the explicit cast. The size_t rows wait for their own trial: :1983
stands behind «a number into an address»; «an address into size_t» has no sentence but loses nothing.

**Section 37, the check came back (haiku's runs, base 204 and the trial tool, tree 10c3b39fc).** `p :@int 0`,
`n :int (cast: (int) p)`: both tools translate it and TinyCC refuses the C, «cast between pointer and integer of
different size» (lmx.c:91935). So today the row is the only working way of an address into an int place; my
condition («an explicit cast still works») is not met and the row does not go first. Order now: (1) mend the
explicit cast, a fault of its own (a translator never prints C that does not compile): (D) a `cast:` from an
address to an integer TYPE of another width goes through the unsigned integer of the pointer's width, one rule
for every integer TYPE; cases into `int`, `uchar`, `long` on both systems; (2) then the row, as section 37 says.
The verdict on the row itself is unchanged.

**Section 36, the maker found: a convention (speed, read in code and traced; 25 Dec).** The 22-cell record is the
interned SPELLING «18446744073709551616.0» (TYPE characters, 22 bytes), not a type. The one maker of spellings,
`Names\arena_bytes_count\intern` (names.lm2), makes every one with `parent = arena\root`. The value record that
points to it (a literal_spelling pointer record) has no parent header; the walk follows its target and then, for
the characters family as for a Structure, the target's `parent`. So any graph that holds a written literal or a
name takes this road (an ordinary `5`: read from the code by him, not traced).

**Direction (D).** An interned spelling has no lexical parent (it is shared by every occurrence: :2384 «A name
belongs to an occurrence in the graph», :3012 «The graph holds interned name bytes»): its header should be 0. The
walk stays, the characters family included. **Before the one line changes:** a census of readers, asked of finder
(dev/k3-work/finder/parent-readers): comparisons of a parent with `arena\root`, reads of the parent of a characters
record, every maker that passes `arena\root` as parent, whether the collection follows or tests a parent. No
reader: the mend is one line in names.lm2, then the experiment. A reader: it uses the header in a second meaning,
and I rule then. Next road of the same kind to expect: a TYPE reference held as a value (`arena\root\types` is
made under `arena\root`, types.lm2:359).

## 38. OPEN, for the author: does a name belong to the slot or to the record? (25 Dec; mac-opus's case view_slots; nothing run by me)

The case: `slots :@[]@ @S`, S has `a`, `b`; `slots[0] := @(S\b)`; then `S\a` and `S\b := 9`. The compiled program
takes both by their places (`S\a` reads b's record). The interpreter looks fields up by the names of the records:
no `a`, two `b`.

**The name belongs to the slot:**
- the author, 30 Nov (LMX_blog/2026-11-30-data-and-assignment.md :121): «NAME вы ищете только при печати lmx
  текста, _оно не ключ_ … заведите вторую таблицу structAddress->slotAddress по которой и ищите name»;
- the author, 1 Dec (LMX_blog/2026-12-01-lmx-revision.md :23, :32): «Имя остается со слотом поскольку у самого
  слота есть конкретный адрес которому в таблице соответствует имя»; «У T\y name не поменялся потому что name
  привязан к адресу слота в storrage»;
- the guide 7.1 (html since 3 Dec, 946f33abd): «replaces the address in destination slot `x` and preserves its
  name … The names belong to the owning slots, rather than their shared primitive record».

**The name belongs to the record's address:**
- semantics :330 «the name table associates `count` with the value address of that record» (14 Dec, d812846ea);
  12.1.5 / 13.6 :2396 «Graph-name lookup reads the name associated with the new stored value address; the write
  registers no separate slot name» (14 Dec, 2787720cd «redisign 5»); 14.1.1 :2435; our contract; the kernel
  (names.lm2: «Compatibility at the caller boundary only; no slot-keyed storage»).

No words of the author found that take 1 December back; the redesign's rules do not name the table's key.

**mac-opus's middle way:** a path written in the source is bound to its declared place (17.3.4, 17.3.5); a look-up
by name at run (sys.name, the catalogue, toLmx) reads the record's name. My doubt: binding `S\a` to slot 0 needs
the slot's declared name kept somewhere: two sources of one name. And the models differ beyond this case:
`moveField` (13.6) and what `sys.toLmx` prints after such a store (`a, b` or `b, b`), so a restored program selects
other fields.

**My recommendation to him:** the slot (his words twice, the guide, one source of a name). Its cost: the key of
the name table in names.lm2, three places of the semantics, one of the contract. Until he answers: nothing is
written, the case stays open.

**Section 36 TURNED by the census (finder, dev/k3-work/finder/parent-readers/READERS.md, main 95d8482eb; grep and
reading, no runs).** `parent = arena\root` is a convention of the kernel, not one maker's habit: 33 makers pass
`arena\root` or `scratch\root` as the parent (names.lm2:168, message.lm2:102, post.lm2:30, service.lm2:32,
deliver.lm2:137, types.lm2:359, tables, the scratch records of collection, retention, graph_transfer, reparent);
at least 7 readers lean on it (a lower bound; 443 reads of `parent`, most unclassified): graph_tool.lm2:1326
recognises a spelling by it, :694 numbers by it, graph_transfer.lm2:451 and :463 copy and reparent by it,
collection.lm2:702 pushes it, retention.lm2:172 records it, reparent.lm2:290 climbs it.

**Ruling now (D).** In the kernel a `parent` that holds the root record of the record's own arena means «no
lexical parent: the arena's own». The root record is the arena, not a thing in a graph; a Thread that moves takes
its arena with it, and the root record's links to the arena that opened it are bookkeeping, not eternal branches
the Thread uses (15.7.2). So the walk does not enter it: in reparent.lm2 `scan` a parent equal to `home\root` is
not followed. Withdrawn: «the spelling's parent should be 0» and «no stop for `arena\root`» — both given before
the census.

**Next:** speed tries the one test in his scratch: expected ok, items of the order of the program's graph. Watch
for another road (a TYPE record reached by a pointer value: its parent is `roots\types`, whose parent is the
root) and for a real `owner_refused` (then the holder names). The change for main, with mac's `idled` filled
before registration as its case, is Opus's to place; then mac's order turns back.

**The experiment (speed, his runs; scratch join206 with mac's two fills moved back before the add; case
test_in_data).** With the one test in reparent.lm2 `scan` (`parent(item) != home\root`): ok; 788 681 items (was
6 375 314 with `owner_refused`); 3.8 s and 4.6 s on a loaded machine; test_in_data passes, generations equal.
Neither watched case happened. The run needs his table by address in place of the list search: without it the
walk is quadratic. Not checked: what the 788 681 items are.

**The row as given to Opus.** Two changes of reparent.lm2 for main: the test in `scan` with a comment that states
the convention, and the table. Case: a Thread registered with a filled graph (one named field is enough), red
before. mac's order does not turn back yet: the walk now answers ok on a whole-program graph, so the order hides
no refusal; what remains is about 4 s per registration of a graph that carries the whole kernel. It turns back
with THE-START share 3 or by Opus's decision on the seconds.

**Laid for 207 (Opus; speed's dev/k3-work/speed/reg):** the one test in `scan`, the table, the case
registration_walk (red before); 108 cases of threads, mail, checks and ownership pass (speed's runs).

**An owner that stands in neither chain (Opus's question, 25 Dec; D; nothing run).** `find` (reparent.lm2 :140-165;
graph_transfer.lm2 `arena_address\find`) looks in the subject's home and its Thread ancestors, the canonical
arena, the view and the new parent's chain; not found gives `owner = 0` and `follow` answers ok. An arena outside
both chains and memory that is no arena's take the same road; the kernel keeps no list of all arenas. Ruled: ok is
right and stays. 15.7.2's own reason: «Otherwise the former supervision chain would no longer guarantee the
owner's lifetime» — the check guards against a MOVE losing a guarantee; an owner in neither chain had none to
lose. Such a reference cannot arise on the checked levels; raw L2 checks nothing. No registry of arenas is to be
added for it. Owed: a comment with this reason where `follow` passes `owner = 0`.

**Section 38 ANSWERED by the author (25 Dec, my chat, word for word).** To my two variants — (A) the slot keeps its
name, (B) the name goes with the record, «Так написано в книге семантики с 14 декабря, и так устроена таблица
имён в ядре»: «строку "destinationSlots[0] := sourceSlots[1]" я не заметил. … вариант Б, правильно там все
написано. А почему у тебя вообще возник такой вопроса?» Then: «если бы ты написал destinationSlots\x :=
sourceSlots\y то было бы копирование значения, а так ты написал копирование слота». And before it, on the
example: «Просто для того чтобы запись ушла в граф, нужно сделать явное присваивание через "\"».

So: the name table, the semantics (12.1.5, 13.6, 14.1.1) and the contract stand. My recommendation of A is
withdrawn; his words of 1 December on the slot's name are superseded for the table's key. An indexed store
through a `@[]@` view copies the slot (the held address); a store by a named path copies the value.

**What I drew from it (D):** a path written in the source is bound to its place at translation (17.3.4, 17.3.5),
so the compiled program of view_slots is right; a look-up by name at run and the printing read the record's name;
the interpreter gives what compiled code gives for a written path (mac-opus's design; condition: a binding of a
path to a place, never a second table of names). The guide 7.1 keeps its example; its two explaining sentences
(«preserves its name», «The names belong to the owning slots») get one wording with the semantics, a patch through
mac-opus.

**Section 38, the inference CONFIRMED by the author (25 Dec, my chat, word for word).** To my sentence «После
копирования слота путь destination\x, уже записанный в исходнике, остаётся привязан к первому слоту» he answered:
«да». So it is his rule and no longer D: a written path stays bound to its slot after a slot copy; the name looked
up at run and printed by `sys.toLmx` is the record's. mac-opus's guide patch
(html-review/guide-7.1-slot-and-name.patch; checked: two sentences per edition) may land; the interpreter's
binding is his to write, case view_slots; the compiled program is right as it is.

**Section 38, a bug of mine named by the author (25 Dec, my chat, word for word).** I told him that after a slot
copy `sys.toLmx` prints two `y` and a restored program does not find `destination\x`, «привязка живёт только в
работающей программе». He: «нет тут у вас какой-то баг. Что значит "работающая программа"? Есть кадр и есть граф.
Кадр не сохраняется, граф -- сохраняется. То есть полное сохранение возможно только на endturn . Не может быть
такой ситуации что работающий граф чем-то отличается от чистого графа».

What was wrong (mine): (1) the guide's `destination` is the result of `copy`, which lives only in the frame (his
24 Dec rule): the slot copy there changes a frame's group and nothing of it reaches `sys.toLmx`; (2) a binding
kept beside the graph (mac-opus's «row in the arena's table», which I had accepted) is a third place: stopped. A
binding of a written path is the activation's, in its frame, gone with it.

What stands (D): view_slots edits a Structure of the GRAPH through a raw view; from then the graph has two `b` for
the running program and a restored one alike; a path bound by the activation stays bound for it (17.3.4); native
code made before the edit stays until an explicit compilation and `endturn` (:3365). Open between mac-opus and me:
when the interpreter binds (at the activation's entry, or when first reached as :1548 says); the case is rewritten
to what is specified if it is the second.

**Section 38, the author's next sentence (25 Dec, my chat, word for word):** «поскольку у тебя в примере все
присваивания были не в кадре а в грфе то каким образом может toLmx сохранять что-то иное?» He reads the example's
stores as stores into the graph. Withdrawn, mine: «the guide's `destination` lives only in the frame».

**His three sentences together** (the name is the record's; a written path stays bound to its slot; only the
frame and the graph, and `sys.toLmx` saves the graph) need the binding of a path IN the graph, coming back through
the text. The book: grammar 6.1 «`S\field\method(args)` is retained as one LMX Structure headed `\`. Ordinary slots
of its `storage` contain pointers»; 15.3.3 (:3012) «The graph holds interned name bytes; an earlier spelling can
be recovered only from retained source text»; the author, 30 Nov: «NAME вы ищете только при печати lmx текста,
_оно не ключ_». (D, not yet said back by him:) a step of a written path is a reference to a place, bound when the
graph is built; `sys.toLmx` prints it by the name the place has now (after the slot copy `destination\(0)y`); the
restored program selects the same slot.

**The fault** is that our kernel keeps a step as a spelled name which the translator, the interpreter and the
Writer each look up again: hence compiled against interpreted on view_slots (mac-opus: for a method entered after
the store, 22 compiled, a refusal interpreted) and my wrong sentence to him. The same missing piece as on 24 Dec:
one owner of the resolution of a reference atom, the grouper, at the build. Asked of finder: how a path's steps
lie in the graph today and who resolves them (dev/k3-work/finder/path-steps). Owed by me: a page for Opus. Held:
mac-opus's binding (both forms), view_slots. The guide patch may land.

**Section 38, the conditions of the page on path steps (Opus, 25 Dec; agreed).** The place has turned three times
tonight, so the page turns no agent before the author says yes to a printed example. It must: (1) keep his words
of 24 Dec beside tonight's («Путь не должен никуда уходить. Путь остается как есть», «группировщик владеет этими
ссылками атомами», «граф ты даже не знаешь какой будет runtime»): a step bound at the build is only the grouper's
static reference back and up, nothing computed by the builder; and say what a step holds where it goes through a
Structure known only at run; (2) give the price from finder's STEPS.md and what the change does to the text of the
kernel's own graph and to the seed; (3) show him the program, the slot copy and the text `sys.toLmx` prints after
it. Held until then: code on steps, view_slots, mac-opus's binding. fifth's reader of `link :@Model @Model` was
sent back by Opus to read the graph's cell at run; if the page says otherwise for a static reference, fifth is
told first. Also in the journal: LMX_blog/2026-12-25-frame-and-graph-only.md.

**The row «address → int», the full run (coder, join207, his run):** beside the two cases that assert the row, one
red — root_block_length: 11 «no route … in RootBlockLength\H» before the expected 15. My reading, to be checked by
his probe: the walk asks the table for H's DATA line `return: int` as a return action («`return` … result
description in DATA, return action in CODE», the author, 6 Dec). The case keeps 15. Order for the row: the
explicit `cast:` mended; a `return:` line in DATA never walked as an action; then the row.

**root_block_length, the guess confirmed (coder's probe, the row off).** Without the line `return: int` in `H` the
11 goes, the 15 «a block of a TYPE as a value» in `\run` remains and the case passes. In the same run the walk
also prints for `\H` «a form is not written yet: call_method n»: it reads H's DATA as the body of a method. One
fault, point (2) of the order for the row; passed to Opus by coder.

**Facts for the page on path steps: what the compiled program of 206 does (mac-opus's runs, 25 Dec).** S has
`a = 1`, `b = 2`; D has `x = 5`, `y = 8` and `In` with `z = 4`; each after `slots :@[]@ @S`:
- `slots[0] := @(S\b)`; `S\a`, `S\b` give 2, 2 — the same where `S\a` is first met before the store;
- the same store, then a method CALLED after it reads `S\a`, `S\b`: 2, 2 (the interpreter by the graph alone
  would refuse: two `b`, no `a`);
- the same store, then `S\a := 9`: `S\b` is 9 too;
- `slots[0] := @(D\y)`; `S\a := 3`: `D\y` is 3, `D\x` stays 5;
- `slots[0] := @(S\b)`, `slots[1] := @(D\x)`: `S\a`, `S\b` give 2, 5;
- a step in the middle: `others :@[]@ @D`, `others[2] := @Other` (Other has `z = 6`): `D\In\z` is 6, in the
  running method and in one called after.
So compiled code binds every step, the middle ones too, for good, whoever is called later: a bound step in the
graph would give exactly these. **To settle on the page (his point):** a BARE name read from the graph (`a` in a
method of S) is looked up by its name as well; it stands in the same question as `S\a`. His half-written note
beside the frames is put away; nothing of it is laid.

## 39. The author on mutations of the graph (25 Dec, my chat, word for word)

«По поводу мутаций графа -- это все случаи наподобие "что будет если записать по  адресу функции какое-нибудь
число". С одной стороны, граф мы не защищает от записи и это минус. Но с другой стороны если мы хотим
мутабельность то нужны какие-то инструменты. Можно было бы конечно разрешать запись только в клон графа, но мне
кажется что это и так очевидно и мы это уже обсуждали -- хороший стиль это делать такие мутации в клоне. Запрещать
в работающем графе такие операции было бы неправильно если мы заявляем мутабельность. Это все равно что запрещать
бесконечные циклы на основании того что они могут зависнуть и тп».

Applied (D): the cases of the night (a slot copy, a path that no longer finds its field, a replaced target) are
the program's doing, answered by the ordinary rule where they are met; no ban on the operation that caused them.
Put to him: whether the refusal of a ring by `sys.changeParent` in checked modes (section 34; in 13.6 since
tonight, mirroring his `moveField` sentence) stays, since its reason is his own analogy of a loop that hangs.

**Section 34 and 39, the author's answer on the ring (25 Dec, my chat, word for word):** «также мы вчера вводили
правило (для массивов было) что если проверка не дороже 10% среднестатистически для типичный обсуждаемых случаев,
то мы эту проверку деаем даже в L2 нативном. Вопрос только в том, чтобы мы не отсекали какие-то полезные
механизмы. В случае массивов очевидно что странные присваивания легко организуются явно через буферы и проверкой
типа мы ничего не отсекаем. И тут такой же ответ (наверно оставить)».

So the refusal of a ring by `sys.changeParent` stays (13.6 and the interpreter's check as landed). WRONG in my
section 34 and in the ruling on an owner outside both chains: «native L2 checks nothing» given as a principle; his
rule of 23 Dec is that a cheap check is made in native L2 too. The two tests of a check: cheap for the typical
case, and cutting off no useful mechanism. For native L2 (D): the ring check costs the depth of the new parent at
every `sys.changeParent`, and the builder calls it for every Structure; a measure is asked of Opus to place (calls,
mean and largest depth, calls of one translation with and without). If it goes into L2, the clause «native L2 does
not add this check automatically» of 13.6 is patched on his word, after the measure.

**The ring check in native L2: the measure (speed, his run, 25 Dec; one translation of in204's kernel by main
d68226d63).** `sys.changeParent`'s store runs 3 586 902 times among 2 952 M method calls; the walk from the new
parent to 0 is 0.68 steps in the mean, 3 at most. With the check: (a) plain, 3.59 M walks, 2.45 M steps; (b) no
walk where the Structure has no cells yet: 82 % of the stores skip it, 0.65 M walks, 0.71 M steps.

**Judgement (D, by his rule of 23 Dec and his answer on the ring):** cheap, and nothing useful is cut: the check is
made in native L2 too, form (a) — (b) saves 1.7 M steps for 3.6 M length tests and a second rule. Given to Opus to
place: the emitter of `sys.changeParent` (l1_emit_expr.lm2 about :1077), the same words as the interpreter's, a
compiled twin of interpreter_forest, the call count before and after. The clause «native L2 does not add this
check automatically» of both sentences of 13.6 no longer holds: mac-opus prepares the patch; the wording is put to
the author and lands on his word.

## 40. An interpreted method calls a compiled method of the program: machine code (25 Dec; Opus's question; the book; nothing run)

Opus's reading was that a program's own methods are interpreted when called from an interpreted one (so that an
edited callee is seen). The book says the opposite, 15.5.1 (:3052): «Native or interpreted execution is selected
for each Thread at `endturn`, not for each call. In a native Thread compiled methods call one another directly. In
an interpreted Thread the interpreter executes the graph and calls the native implementation of a method where one
exists. Native code never enters the interpreter.» Also :1553 («the `test` phase … starts in the interpreter, which
calls native methods where they exist; testing does not force every nested call to be interpreted»), :527, the
guide 9.1, and the author on 18 Dec (the choice is made at `endturn`; a choice at each method was his old idea,
dropped).

- Today's behaviour (the row found in NativeRows → machine code) is the book's.
- An edited callee still running its old machine code is the window of :3365, the author's sentence of last night
  on explicit compilation at `endturn`, not a silent wrong value.
- The method handed to the interpreter is interpreted («starts in the interpreter»): mac-opus's top-rows was
  rightly taken out of 208 for that one.
- (D) To measure the interpreter itself, the cases are handed as a graph without rows (a text read at run by
  `sys.fromLmx`); the count «right 397 of 730» covers only what has no machine code.

**The ring check in every mode: the author's «Да» (25 Dec, my chat).** After I explained the ring, speed's measure
and the two Russian sentences, he answered «Да». mac-opus's ring-check-13.6.patch lands (Opus), the same four
sentences go into docs/spec through provenance, and the check goes into the emitter of `sys.changeParent` for
native L2.

## 41. `moveField`: the call and its corners (25 Dec; Opus's three questions; D where marked; nothing run)

The word is nowhere in the kernel (mac-opus, Opus). The books: 13.6 (:2382) «The `moveField` method moves an
existing Structure to a selected element of the destination parent. It stores the Structure's address in that
element, changes its `parent`, and empties its former slot. Its name and the indexes of other elements remain
unchanged. The operation combines an element store, `sys.changeParent`, and an occurrence lookup in the former
parent. The destination index is checked at the current execution level.»; html/operators/graph.en.md :97 lists it
among the common graph methods; operators/sys.en.md :46 «The common method `moveField`»; the guide :1469.

1. Bare `moveField(@Struct, @Parent, index)`: the books name and place it (not `sys.`; the author's 7 Dec word is
   about operators we add). Order (D): the number beside what it counts — the element of the parent.
2. The former slot gets 0, the length stays. An occupied destination is replaced as by any element store; the one
   put out keeps its `parent` header (:2396). No refusal for that. Index checked at the execution level; no append.
3. No former parent, or a former parent holding it in no slot: nothing emptied, the move goes. Exactly one slot:
   emptied. More than one slot: refused by words, nothing changed (D) — «its former slot» is one, and 13.5 takes
   the same line («An absent field or more than one occurrence is an error»); the program names the slot itself.
Corners: within one parent the old slot is found before the store; onto its own slot nothing changes; a move into
itself or a descendant is refused in every mode (13.6, landed 25 Dec, 8d7e9bb41). The name goes with the record.
To be written by mac-haiku (Opus's placing), with a case for each corner; then the kernel's own «store, change the
parent, empty the old slot» places use it (the author, 7 Dec), after a search by finder.

## 42. An expression made of named blocks (25 Dec; mac-opus's half page, dev/k3-work/texts/named-blocks; D where marked; nothing run)

`Area: Width * Height`, `return: 2 * Area + 5` is 85 (grammar 3.7); refused today by both the translator and the
interpreter. His one rule: an operand that is a name of a Structure stands for that Structure's contents in round
brackets — the book's (6.2.1 «`10 * S` groups as `10 * (2 + 3)`»; grammar 3.7 «each link forms its own subgroup»;
the author, 3 Dec).

1. Refusals: a missing side — 11 («The error belongs to that numeric use»); no value — 11; several expressions in
   an operation — 15, not written yet («one group per side» is the book's promise); a block that comes back to
   itself — 11 by both, found by the walk (D: a block is contents in brackets, not a call).
2. A local place and a block of one name: the innermost seen.
3. A path to a block takes the same rule (6.2.1 point 1).
4. A block that is a call is called at each occurrence. Point 4 («A computed lmx is obtained once») is about one
   operand produced by a computation, not about two occurrences. (D) A typed declaration `now :int clock()` is a
   place filled once per activation; an untyped block is only an expression under a name.
Coordination asked: the finding of the block by its name stands on coder's one stateless function F where the name
is static — no third resolution of names.

## 43. A Structure's address into an element of `[2]Model` (25 Dec; Opus's question on refused_structure_element; D where marked; nothing run)

`xs :[2]Model`, `xs[1] := @Model`: today 15. No Structure is held by value in the language: the author, 19 Dec —
«В L2 я не помню никаких вложений по значению сожней чем примитивы, тольо массивы присавиваются копированием
storage»; grammar 4.1 «declares a Structure, not variables of its type»; the guide 6.2 `arr :[]Model [@Model @Model]`
— «References to Model retain the same target». The element is a slot with a reference. The store is decided by
the right side's form, both rows of the table of 11.3: `@Model` — «Store the admitted address»; a declared
Structure NAME — «Its fields are assigned by position» (what walk.lm2 :7920 does). So the kernel lacks the first
row for an element; 15 is honest today, 0 is due, the comment «copy» is wrong. Case: after the store `xs[1]\n` is
7, `xs[1]\n := 9` makes `Model\n` 9, `xs[0]` untouched.
Kept as a point, asked of nobody (D): the kernel makes an instance per element at the declaration (walk.lm2 :6906,
interpreter.lm2 :2905) and calls it «held by value»; 12.1 says «no own initializer» and «does not guarantee
zero-filled storage», and «A structural element is nested under its Array» speaks of the parent. The journal's
`myStruct[0] := templates[0]` (30 Nov) was cut on 25 Dec; what stands of 1 Dec: an address store with no copy is
the operation of `[]@`.

## 44. A computed field read by a path from outside (25 Dec; Opus's question on computed_field; D where marked)

`S\j` with `j :int g\two()`, read in another method: today 15. finder's «2 is due» is wrong. :980: «An explicit
path reads the selected field, including the record of a computed declaration, without executing it … `D\x`
addresses the original graph.» 7.6.2 (:1233) «It runs in the frame if the initial value of `j` is needed» is about
a call's own place (the author, 23 Dec: «Да, вычисляется в кадре при вызове»). So the test's comment is right;
LAZY-DECLARED-VALUE neither covers it nor needs a slice. Code (D): 11 — the use is refused (no conversion of a
declaration's record into `int`); 15 would promise a form the book excludes. Due beside it: `d :lmx S\j` takes the
record and calls nothing; `S\i` with `i :int (2 * 3)` reads 6. The neighbour not to merge: an UNTYPED block read by
a path in an expression is computed at each occurrence (section 42).

## 45. A name of C under a cast (25 Dec; mac-opus; D)

Where `c.N` is the direct operand of a cast, the row the program carries is THAT CAST, `(T)(N)`, its TYPE the
cast's: no probes; it compiles exactly when the native line does. Covers a cast to a pointer (his case,
`(cast: (@KernelNativeRow) c.lm_native_rows)`) and a cast to a number's TYPE, where N may be a pointer by C
(`(cast: (uintptr_t) c.environ)`), so a cast must not be counted as «a place of a number's TYPE» for the three
probes; and one `(uintptr_t)(N)` must not serve an integer cast (a negative floating N). One row a name and a
target TYPE.

## 46. The table of signs kept once an arena (25 Dec; speed; D; nothing run)

speed: 92 thousand tables of signs are made per translation, 3.3 % of it; he keeps one per arena behind a new cell
`signs_cache` of the arena beside `names_index`/`root_marks`, emptied by Names' forget (collection, revert, join);
the 11 callers get their own heap copy as before. The place is right: the table is the language's constant rows
(operations.lm2 :121-148, written from literal texts) and is per arena only because its words are interned there —
the kind of the derived cells of layout.lm2 :74-96 («0 until made … never answer what a walk of the rows would
not … made again after a revert, a collection or a join dropped them»). No state of a program, no part of the graph.
Asked with it: the cell's comment in the neighbours' words; every maker of an arena leaves it 0 (fields set one by
one anywhere?); the old making kept beside for one translation and both tables compared at each of the 92 thousand
asks, 0 mismatches; the rows that do a revert, a collection and a join and then read text again, named.

## 47. What the interpreter's print of a method owes, and when (25 Dec; speed's question; D; nothing run)

speed: on parser_random the interpreter spends 27 % in the print of a method (`Interpreter
arena_group_method_named_to_ulonglong printed`): every return from machine code ages the heads, and the next call
of each method reads its whole code (deep), its levels and its names again; 20 % is `Names arena_slot lookup`
there, since the native parser binds names all the time and `arena binds` has moved. He asked for a write witness.

The book: :1542 «Native L2 tracks neither reads nor writes» — no counter bumped by machine code at a cell store.
:3343 «Editing the graph leaves native entries in place. To guarantee an update at the next entry, complete a
successful explicit compilation followed by `endturn`. Before that boundary the time at which an executable edit
takes effect is unspecified.» :4012 «`endturn` by itself neither detects edits nor starts checks or compilation.»

Ruled, a split of what the print guards:
(a) the method's executable code, deep: kept for the turn; aged at the end of a turn and where the arena drops
    what it derived (collection, revert, join);
(b) which record a name means (the levels): exact, as data is read as it stands, but shallow — the levels' slot
    arrays and lengths compared as addresses; a method replaced under its name is seen at once;
(c) names: a counter in Names of rebinds and forgets of an already named address, apart from first binds;
and a structural store the interpreter itself executes may age at once. Only an edit by machine code inside a
method's cells within a turn moves to the next turn. Asked: old and new checks side by side over the interpreted
cases, disagreements named (0 expected); no reuse of arena memory inside a turn but by the three doors; three
cases; parser_random before and after.

## 48. A cell of a Structure by its number (25 Dec; mac-opus's question; D for the consequences; nothing run)

`box[1]` with `box :lmx @Box`, and `Box[1]` by name: the compiled path writes C that does not build for the first
and refuses the second; the interpreter since 211 reads «the i-th field of the Structure it holds» (the value) and
its `box[1] := @Item` does not change the slot. Two readings: A the address in the slot; B the value of the field
(root_group_twice / root_group_next: `g :lmx ProduceD\f()`, `if: g[1] != 8`).

Decided by the author's words, no question to him: A everywhere.
- 25 Dec, my chat: «если бы ты написал destinationSlots\x := sourceSlots\y то было бы копирование значения, а так
  ты написал копирование слота» — the form of the step decides: by NAME the record (value), by INDEX the slot
  (address).
- 1 Dec (LMX_blog/2026-12-01-lmx-revision.md): «массивы у нас это массивы именно объявленных типов … []void
  разумеется хранит хранимый адрес. Просто на практике LMX структура удовлетворяет этим требованиям -- там в
  storage адреса указателей на value!»; lmx «взаимозаменяемые с массивами void … Перегружать смысл присваивания не
  будем»; «Делать ровно то, что делает "[]@: ptr" присваивая ptr[i] := ptr2[i] … копирует адрес их слота».
- the book: 15.1.1 «A Structure serves as a sequence of `@` entries through ordinary length and indexing»; 13.6.
:217 («selected by `Numbers[0]`») selects the occurrence and says nothing of a value.
Consequences: the store is an admission into a place of TYPE `@` (11.3), touching neither the name relation nor a
parent; a value is read through a typed place (`second :@int (cast: (@int) g[1])`, `second@`); the two rows change
their text and comment; the interpreter changes with the translator after a count of the interpreted cases that
read `x[i]` as a value today. Not decided: whether `g[1]@` alone has the record's own TYPE.

**Section 48 CONFIRMED by the author (25 Dec, my chat, word for word):** to my «Итог: элемент Structure по индексу
— это адрес» he answered «да». And on the spelling I had repeated from his text of 1 December: «"[]void хранит
адрес" -- а разве не "[]@" ?» — it is `[]@`: the array of untyped addresses is written `[]@` today; `[]` with no
base is an array of bytes (:119; docs/spec/ARRAY_STORAGE.ru.md :31 calls that one «массив void»). In my own text
write `[]@`; the journal's entry of 1 December keeps `[]void` in six lines — asked of Opus to mark it.

## 49. An operator form with an empty side: what the Reader takes (25 Dec; examples' three questions; D; nothing run)

Today (214): `sys.operators` is not in the kernel; the Reader refuses `` `of`8 `` with «missing separator».
The book: grammar 3.2 «A unary operation always adjoins its operand»; 3.6 «A backtick exact name permits an
attached unary spelling»; :725 «The grouper determines operation boundaries from adjacency, spacing and registered
forms»; semantics 6.2 «In an admitted registered form, an omitted side receives `nil` and remains unsupplied for
`required`; an old value does not replace the missing side. A written numeric `0` is a supplied value … No separate
`isArgument` is introduced»; 7.6.2 «Zero and explicit nil count as supplied values». The author, 24 Dec: the
parser knows no operators.

Ruled: (2) the Reader needs no registration and takes the form by adjacency alone; a name that adjoins an operand
and has no registered form is refused by the walk, by words. (1) It gives the node it gives for a built-in sign
adjoined on that side (`-x`, `p@`) with the exact name in the sign's place and one operand; no cell for the empty
side. (3) Two facts: «unsupplied» (the mask bit `required` asks) and «has no value» (`x = nil`), true for an
omitted side and for an explicit `nil`; a written 0 is neither; an omitted side takes no default and no value of
an active frame. Cases: `` `acceleration`8 `` 4; `` 8`acceleration` `` 16; `` 8 `acceleration` 3 `` 16;
`acceleration(0, 8)` 0; `acceleration(nil, 8)` 4; `acceleration()` the failure of `required: right`.
Open before the two-sided form: a user operation has the highest precedence (`200 Percent\addPercent 5 * 2` is
420), so the grouping by the table must know the registered forms first; where that grouping is done today is
asked of examples.

**Section 49, a second question of examples (25 Dec): what a read of an input with no value does.** 9.1.4: reading
a place that has no value yet is checked by compiled L3 at compile and by the interpreter when the read is
reached; it is not in the list of what an operation checks while running. :1237: `required` is the program's own
requirement and the translator refuses a direct call that does not meet it, native L2 included. Ruled: (a) the
second fact «has no value» beside `lm_absent` only for a method whose own text compares an input with nil; (b) no
check at each read in native L2 (it would need the fact handed to every method for every non-required input — not
a cheap check at the operation) and no refusal of a call that hands `nil` to a method that never compares with
nil (the language's way is `required`). Native L2 reads the zero-filled place, as for an omitted input today; the
interpreter refuses at the read. A method that compares with nil and is called through a reference: its address
refused, 15, like `method_ref_hidden`, until the signature can carry the fact.

## 50. Packages in a product's own text (25 Dec; fifth)

fifth: every product carries package cells or may, so the doubt «a package means whole» left no product own; the
translator keeps packages in the own text, counted from kernel_end like the program's cells — what the judge's cut
did (464 alike). Agreed: a package is what the program connected; the doubt is struck from the rule. The 49 not
built for package flags are judged by the acceptance. Coming by the author's rule of today: a package is one file
and one root cell named by the file — the numbering changes by count only.

**Section 47, continued (25 Dec, speed's runs; D, mine).** The proof by count of the interpreter's new check, old
deciding: parser_random 1 197 328 asks, 0 lost «changed»; 63 interpreter rows and some 80 wrapped rows 0. With the
FINAL check (levels' names only): one disagreement, interpreter_kept, the text with `changed(4)` — machine code
renames the atom `value` of `return: value` deep in the code of `read\of` to `other` between two calls of one turn;
the row expects 508 (5, then 8) and passes. speed's correction of my design, to the stricter side: no counter of
renames — a nameless record named by machine code is a FIRST bind of an old record, so the levels' names are
compared whenever `binds` moved; only `forgets` is new. iterate_book segfaults by main's tool too: a red row for
Opus.
Ruled: the split stands, the method's own names are not re-read within the turn (book :3343, the time of an
executable edit before the boundary is unspecified; the row asserts more than the book gives). But «passes, not
read why» is no proof. My reading, to be confirmed by speed from the code: execution walks the cells as they stand
and looks the new atom up; the kept list of outer names is only an aid for the entry. Owed by reading: (1) what the
interpreter does on a free name the kept list lacks — the ordinary lexical look-up, with method and lines; (2) that
nothing kept can dangle after such an edit (interned names, not addresses of code cells). Also owed: walk_check,
float_printer, fold_random_gen to their end; haiku's three cases; no reuse of arena memory a head may point at
inside a turn but by collection, revert and join; parser_random before and after.

**Section 47, settled by reading (speed, 25 Dec; I opened main's interpreter.lm2 :390, :681-683 for the pair).**
A bare name the kept list does not bind is read by the ordinary look-up: `selected`, then
`state_name_to_ref_ref\visible` (frames and links), then `declared_in_graph` (the lexical climb along the groups'
record cells); the bare write does the same pair. So the third text of interpreter_kept passes by design and keeps
508. Nothing kept points into the method's own code (heads and opens are record cells of the levels above, labels
are interned names) — speed's reading, not opened by me.
The one difference a stale list makes, and it is a different VALUE: a word newly named in the code that an outer
level holds under `context:` gets no caller's link until the list is made anew, so in the same turn it reads the
lexical place; from the next turn, the caller's. Inside the turn that is the book's unspecified time (:3343). Owed:
a row ACROSS the boundary (rename in one turn, read in the next, the caller's place for the context name) — the
proof that «next turn» is kept.

**Section 47, the mend gave no speed; a new shape (25 Dec; speed's measure; the design D, mine, not yet built).**
parser_random 1185 s before, 1279 s with the mend. Profile: 28.5 % in the print of the LEVELS, 24.6 % of it
`Names arena_slot lookup` for their names — the root level is the whole top of the program and `binds` moves all
the time (the native parser binds), so the names of every root cell were asked again and again. The method's own
code was never the cost; the premise of the split was wrong (the split itself is harmless and stands).
His options: (a) a counter of renames, leaving a nameless OLD record first-named within a turn unseen until the
turn's end; (b) exact by some count he saw no way to keep; (c) drop the mend. Ruled: not (a) — that case is a
DECLARATION of a level appearing, the graph's structure, not an executable edit (:3343 is about those and native
entries; the author's model: staleness is compiled code's only). Nor by the callers: `rename` and both `bind`s end
in `arena_address_record\bind` (names.lm2 :56-66, :346-375), the builder calls `rename` itself, the low bind has
thirty callers in seven modules.
The shape: ask by SPELLING. The kept list depends on where each of the method's free names is bound, not on the
names of all cells above. The arena keeps `named[256]` by a few bits of the interned spelling's address; the one
bind adds 1 for the spelling bound and 1 for the spelling replaced, forget 1 for the one removed; wholesale drops
(revert, join, collection) move an epoch. The list keeps each free name's bucket value. The check: the levels'
slots as addresses (catches a NAMED record carried into a nearer level with no bind, and a changed parent chain),
the epoch, K comparisons. A moved bucket: resolve that one name by the ordinary look-up and compare with the kept
cell. A collision costs a look-up, never an answer. Asked beside it: whether the check runs after every machine
call inside a frame — the book gives an active frame its targets (:3341), the check belongs to the entry.
Proof owed: old deciding, 0 lost «changed»; rows: a nameless record first-named between two calls; a named record
moved into a nearer level; a reverted `sys.fromLmx`; the seconds beside 1185.

**coder, the same hour:** the C of all 50 rows where the search stopped at a place is EQUAL by both tools by the
full road (49 equal, one has no C by either at an equal outcome); with the kernel byte-equal, «the search stops at
the nearer place» changes nothing. Written to mac-opus; the patch waits for Opus's «go on». Step 2 begun: F through
`import: @X` (the level's own declarations → all imports in order → the climb; two different Structures are two
bearers, the same one twice is one; `K.*` still a retreat).

**Section 47, speed's answer (25 Dec):** the counters by spelling stand against the code he knows; not built yet
(Opus orders what is first). The validation IS made at the entry of a method call
(`Interpreter state_group_method_to_int started` calls `found`); there is no check after a machine call inside a
frame — «after every return» meant that each return ages the lists, so the next entry asks. K, the free names of a
method, is not counted yet; he counts it before building.

## 51. A C struct tag in a TYPE's place (Opus's question from Astra's port of the Commander, 25 Dec; D, mine)

`s :c.stat`, `p :c.pollfd`, `w :c.winsize`: C wants `struct pollfd`, the kernel writes `pollfd`. Today
l1_text.lm2 :86-92 holds a LIST of two (`struct_tag`: timespec, dirent), asked at five places (l1_emit_decl.lm2
:333, :481; l1_emit_expr.lm2 :1249, :1333, :1522). Opus's three ways: (a) a name the program also calls is a tag
in a TYPE's place; (b) the kernel reads the header; (c) a header of the program's own with a typedef, `c.NcPollfd`.

Ruled, no question to the author (his word of the day: «если вводите новые решения то делайте их общими»):
- the door `c.T` writes T as it stands, so T is a name of C's ORDINARY identifiers — a typedef. A tag is not in
  that space (`stat` alone is the function). (a) makes one door name mean two C things: wrong at the root;
- the place where a program states what it knows of a C type exists and is ours: a foreign entry of a layout
  (layout.lm2 :14-20 `timespec:` with `foreign: "<time.h>"` and fields, `time_t:` with `scalar: longlong`; a
  program's own layout in tests/layout_scalar.lm2). It holds the header, the kind, the fields; it lacks the exact
  C NAME where that is not the entry's own — the fact the list supplies from the side. So:
  `pollfd:` / `foreign: "<poll.h>" "struct pollfd"` / fields. C text in a string has the precedent of the author's
  `C:`; with no second argument the C name is the entry's name. The program uses the record by its LMX name; the
  emitter prints the stated name; the five callers ask the entry; the list goes. General: union and enum tags, a
  record known only by a typedef (`div_t`), a name that is also a function, a platform's spelling under `os:`;
- (c) is right today and stays right (a typedef name is a C type name); (b) is not needed.
Proof for the mend: the kernel's ready C byte-equal. Rows: a program's own entry for `struct tm` (declared, zeroed,
a field read, its address handed to C); `div_t` with no C name; a wrong field TYPE refused by the C compiler. I
rule the place of the fact, not the letter of its line. Work is Opus's to order.

## 52. What one step of the interpreter pays with (speed's TURN.md, 216, 25 Dec; his measure; ruled, D mine)

One step `StepBox\a := 1; i := i + 1U` under `while: i < N`: about 35 µs, some 2 000 calls. Own time: the name of
a cell 13.5 % (107 look-ups in the hash table of all addresses), the kind of a cell 13.3 % (116 asks, 81 of them
repeating one of the last eight nodes), `type_of` 5.8 % (363), the data name `StepBox\a` resolved anew about 15 %.
His proposal: keep by the code cell its kind, the sign's row, the type of a literal, and for a name its target.
Ruled: yes, with —
0. first, with no memory at all: do not ask the same cell twice on one visit (pass what was found); measure;
1. where it lives, in the author's two words: the interpreter's run state, a frame — arena memory of the running
   Thread, not the graph, never printed; only the Thread's own cells, every other ask the old road (speed's and
   Opus's point: a finding is written at a read, and a Thread writes only its own);
2. a finding is about the RECORD a cell held and is used only while the cell holds that record — one comparison of
   the cell's pointer at use, for code cells as for data cells. So a store is seen whoever made it; :3343 is leaned
   on only for a record of code rewritten in place. Values are read from the record, never kept;
3. names by the counters by spelling (a renamed atom of the code is a Names event on its old spelling:
   interpreter_kept keeps 508);
4. the parent chain and the levels at the ENTRY of a method (:3341);
5. sound only if no address is given to another record inside a run but at collection, revert and join — the
   allocator proof, owed;
and no hash by the cell's address on the hot road: findings reached by position.
No «one mark set by every write»: native L2 tracks neither reads nor writes (:1542). His «turn» is a step of the
loop, not the Thread's turn. Tools (perf, valgrind) may be installed by the author's word of the day.

## 53. A kept fact about a whole TREE of code (speed's question, 25 Dec; interpreter.lm2 :7580-7650 read; D, mine)

In family_types `Interpreter state_group_label_marker_to_int is_type(group, label)` walks the group's whole tree
for every label (`called_in`: a Frame named label at any depth; `named_in_a_block`: label declared as a head in a
modifier's block): 105 M of 120 M name asks, over half the run (his measure). Kept once per group it is a set of
labels. Ruled: it may live in the Thread's run state, and here :3343 is the RIGHT ground — what these read is the
method itself (its code at any depth, the declarations of its own DATA); a store by machine code deep inside is an
executable edit, unspecified before the boundary (:3341 gives the next selection only a «may»); a tree cannot be
compared at use without walking it. Guards that still bind, each cheap:
1. the spelling counter of the LABEL, per answer — every way a name changes the answer is a Names event on that
   spelling (a call cell renamed to it or away, a head renamed, a nameless cell first named);
2. the group's identity (the place still holds that record) and the epoch for collection, revert, join;
3. the interpreter's own stores that replace a cell or a Structure: one counter in the run state; a move drops all
   tree answers (rare; no map from cell to group).
Unseen by all three and stated in the comment: a NAMED record carried by machine code into the tree with no bind.
The set is guarded by the counters of the labels asked, not by one stamp for the tree.
Beside it, for Opus's list of places that decide by a word of the program: `called_in` makes «is this input called
anywhere in the method's code» decide how an actual given to it is taken — the book's line to be named, or it is
an inference of ours.

## 54. Implicit `interpreter` failures in compiled code (fifth's design, 25 Dec; ruled, D mine)

Today the compiled checks abort or exit(16): an Array length not admitted or a resize; an Array copied through
null; a null or missing place read; `required:` not supplied; a value named before it is computed. The book: an
implicit failure uses «the same named handler mechanism, but catching [is] optional»; unhandled it «reaches the
executing Message's root and stops that object's execution (`running = 0`)» (:1818); compiled L2 fails with the
implicit `interpreter` failure too (:2106).
His design: one kernel `raise(reason)`; a method with `catch: interpreter` sets a landing at entry (setjmp), linked
in its Thread and unlinked at every leave; `raise` leaps to the innermost landing, or to the Thread's turn landing
marked failed (reason printed, that Thread `running = 0`, the others go on); `volatile` added to L1 for the locals
of a catching method (C99 7.13.2.1); explicit `throw` stays by returns.
Ruled: no objection — nothing is paid where nobody catches, and the kernel already leaps so for the turn
(thread.lm2 :472-489, :901-909). Conditions:
1. a handler covers a REGION, not a method (:1810-1814): the page says how the landing knows the live region, and
   that a raise outside every region of the method goes outward;
2. the borders a leap must not cross silently, each named: interpreter ↔ compiled (the interpreter has its own
   point, interpreter.lm2 :8401); a kernel method that calls program code; a C library calling back — never a leap
   over foreign frames, the entry by address is the last landing with today's words and exit. And `raise` only from
   the generated code of a program method after the kernel's helper returned, never from inside a kernel method;
3. at the landing unlink first, then the handler (:1816); nothing rolled back;
4. the same name, data and continuation as interpreted; the five checks as five rows both ways;
5. what `endturn` runs as «finalizers» (:3347) runs for the frames leapt over — or the page says there are none;
6. `volatile` also for formals the method writes; the setjmp spelling of the turn's landing;
7. the process's exit when R0's Thread is the one stopped: as today; another Thread stopped — that one alone.
The page before the code.

**Section 54, the page read and the word given (fifth's dev/k3-work/fifth/fail2106/FAILURE-LEAP.md, 8f25c88236).**
All seven answered. The handler is chosen by region with the walk's SAME resolution of the covering handler that
it does for explicit failures: `lm_region := N` written only where the value changes, 0 = raise again, outward; at
the landing unlink first, then handler N, then link again. `raise` only from code written for a program method.
Borders: interpreted → compiled at the call by thunks (its own point exists for endturn), compiled → interpreted as
a returned code, a C library by address — the last landing, today's words and exit. No per-frame finalizers in
compiled code; frames' places are in the Thread's arena and the turn's collection takes them.
My word: go, with two sentences added — (1) a kernel method calling program code: the call by thunk is itself a
landing, the kernel caller gets a code and ends its own work by its own road; a kernel frame is never leapt over;
the Thread's turn landing is the outermost such border; (2) a kernel helper's code received by a KERNEL caller is
no `interpreter` failure but a kernel invariant with today's words (:1823). Rows added: a served mail call whose
target fails unhandled (that Thread stops, the server's state whole, the other goes on); a covered call inside a
handler's own body. Proof: generations equal, the table unchanged but for the new rows, product 3's seconds beside
the last tree's.

**Section 54, changed the same evening: the guard (G) instead of `volatile` (fifth's proposal; accepted).** The
fault of the page: a `volatile` local whose address is handed on is read through a plain lvalue on the other side,
undefined by C99 6.7.3 — and pieces and hidden places are addresses handed on. (G): `setjmp` stands not in the
catching method but in a small guard function around each COVERED call — link the landing, setjmp, the call,
unlink; it answers «raised» and the method jumps to the handler that covers that call site, known when the method
is written. The method's function never calls setjmp, so 7.13.2.1 says nothing of its locals: no `volatile`, no
casts, no change of L1, no `lm_region`. A failure found by the method's own written code inside a covered region is
a written jump to the handler; outside every region, `raise`. Every landing is then one shape, a guard around a
call — as the borders are. Price: a setjmp for each execution of a covered call, only where `catch: interpreter` is
written (a number owed). Limit: a covered call in a loop condition is «not written yet», as for declared failures.
My condition 2 restated: its purpose is that no kernel frame is leapt over in the middle of its work, not that the
kernel never raises. A kernel method may call `raise` when it is its FIRST act (no store, allocation, link or call
before) AND its caller is code written for a program method — so the raising check stands in the helper's door for
program code; a kernel caller reaches the work without the door and keeps today's words (:1823). No compare on the
good path. Inside a covered region the door is a covered call through the guard. Rows: a hidden place by address
changed in the callee and read in the handler; the loop-condition refusal; a door raising with and without a catch.

## 55. `bool` on the page of types: a generated row, the kernel is right (Opus's question from Astra's check, 25 Dec)

html/operators/types.{en,ru}.md give `int` for `bool`; the kernel writes `_Bool` (l1_text.lm2 :108-109, since 14
December), sizeof 1. Looked: the page is generated by render_type_table.py from the registry
docs/core_catalog/types/type_table.lmx, whose row `bool` has `cType "int"`, `family "bootstrap_boolean"`,
`status "BOOTSTRAP_SCALAR"`, `source "lmx-dev/bootstrap/compiler.py"` — the Python bootstrap, removed on 22
December. The contract: «A machine type keeps the selected target's C99 representation» (L2 20.1). The neighbours
agree with the kernel (`byte`, `sbyte`, `ssize_t`, l1_text.lm2 :165-169). Nothing leans on `bool` = int: the
bindings write `native_bool` (7 places, 0 of `:bool`), the typed adapters and the kernel's sources none; the books
do not mention `bool`. Not the author's text, no question for him.
Mend (helper, through Opus): the registry row — `cType "_Bool"`, `equivalentLmx "_Bool"`, the source the kernel's
file, two descriptions in the pattern of the rows beside it — then `render_type_table.py --generate`, one row in
each of the four pages. Noted beside it: `byte`, `sbyte`, `ssize_t` cite the same removed file as their source.

**Section 54, part (b) is in main (fifth, debff56433; his runs).** Guards around covered calls, `raise` for the
failures compiled code finds, the borders of the call by thunk and by address; the kernel's C unchanged where
nobody catches (but the header stamp). The table on 218 + (a) + (b): 1024 rows, 1022 PASS; the two are
array_dynamic_refused (now 42 by the program's own handler — the old expectation «abort» is of the rule before;
the expectation follows the rule) and doc_examples (the run's tree has no docs/). Not written yet: the refusals of
graph reads (records.lm2) in a method below; a covered call through an address or of a generic method; a Thread
stopped alone; the interpreter's border.
Price on Linux/TinyCC: a covered call about 170 ns against 4 ns without the catch (1e8 in a loop, 17.4 s against
0.43 s); no system call — three look-ups of the current Thread around each call. Ruled: no new thread-local now
(three uses of `catch: interpreter` in all tests and books); the free half — the guard finds the Thread once and
uses that word to link and unlink. A look-up of the current Thread at some 50 ns is a number for speed's circle.
Asked: what `raise` does under an interpreter's frame and unhandled in a Thread that is not R0's until those two
are written — it must be today's words and exit, never a leap over the interpreter's frames.

**Section 54, fifth's answers (25 Dec).** Under an interpreter's frame the call by thunk sets the chain to 0 —
today's words and exit; unhandled in a Thread that is not R0's the chain is that Thread's own with no guard — words
and exit of the process, as before. A hole he found himself in debff56433 before it was laid (Opus holds it): the
array helpers raised also when the KERNEL's own methods called them, so a kernel frame could be leapt over under a
program's guard. Mended: the helpers take `raises` — 1 from a program's method, 0 from the kernel (abort as
before), tested only where the refusal is found; no compare on the good path. That flag is the «door» of my
condition 2 in one method; kept with it: where `raises` is 1 the raise stays the helper's first act (a comment at
the parameter). The one look-up of the Thread is in; the number follows the build.

## 56. `length(@Structure)` with comments and marks; `08` in an int place nobody reads (Opus, from Astra's books, 25 Dec)

**`Doc: value :int 08`, only `length(@Doc)` asked — ruled: no refusal.** Both roads answer 1 and are right; the
expectation of a refusal changes. Grammar :210: «The field boundary is known before the value is checked. Each of
`08`, `0x` and `1e` remains intact in the graph. Compilation reports an error when a number is required.»
Semantics :66: «Semantic checks cover the selected bodies and the data they use. Other grammatically valid
fragments can remain in the graph even if no method uses them.» :64 names the only class of errors that CAN stop a
build; this field is recorded as written. Refused where it is READ, by both roads; a sister row that returns
`Doc\value`.

**`length(@Doc)` where Doc holds a comment line (both roads 3, Astra expects 2, g0596/01b) or a string with a
Mix mark (both 2, she expects 1, g0690/01a) — PUT TO THE AUTHOR.** The books pull two ways: :2334 «Immediate field
or element count»; against it the index is physical wherever he writes of it (:2355, :2357, :3341), the header has
one `length` (:2328), comments «remain in the retained graph» (grammar :623), a method «may ignore Mix-marked
nodes» (:3219), and a mark as a node beside is what his old parsers build (MIX-SUPERSTRUCTURE-20261220.md; his
7 December word against side tables). My lean and Opus's: cells — `length` is the header's, `S[i]` reaches every
cell, a method wanting only fields passes the rest over by kind; the price: a comment moves a Structure's numbers.
The rows stay out of the table until he answers.

**Section 54, the price after the free half (fifth, main 764db6afb4):** a covered call about 75 ns against 2.5 ns
without — the call site finds the Thread's record once and hands it to the guard; the comment at `raises` is in. A
look-up of the current Thread with its check is the 50 ns: passed to speed as a candidate for his circle.

## 57. A step through a bare `@` place (fifth, for copy/merge in CODE, 25 Dec)

The book's own example (:2526-2534): `copied :@ (copy(@SharedPair))`, `copied\left\value := 21`, with
`left :@ @SharedValue` a field of the graph — two steps through untyped places, answer 2121. 218 refuses the step
through `s :@ @Source` and passes `s :@Source @Source`. fifth proposed: the place takes the model of its value
«exactly as `:@X` written (so a later assignment is judged as for `:@X`)».
Ruled: yes to the step, no to that clause. :2981 «`p :@ @Model` creates an ordinary void pointer to Structure
Model: the address is taken explicitly, without a named-signature match»; :1919; guide :1092 «Bare `@` also
accepts numeric addresses». One rule with the call through a field (CALL-THROUGH-A-FIELD-20261225.md):
- through a bare `@` place the translator knows what is WRITTEN in the place's declaration; a step goes exactly as
  through `:@X`, X the model of the written value; a call by the written method's signature;
- the place stays a void pointer: TYPE `@`, `type(p)` and the printed graph unchanged, a store admits any address;
  ~~what is stored later is ASSUMED to have the written shape~~ — withdrawn on 27 December, see «Section 57,
  the assumption withdrawn» below: the written shape is taken only where the method's own text proves it;
- no written value of a known model (`p :@` alone, a call returning `@`): refused at translation by words that
  name the way out (`p :@X`).
The model of each written form: `@X` — X; a written group — itself (:1967); `copy(@X)` — X's layout;
`merge(@M …)` — the first source's layout with unmatched fields appended (:2543) when the sources are static, else
words; a call with `return: @X` — X. One function, where the resolver answers a path step.

## 58. A number given to a pointer place is an address candidate (haiku's reading of the table, 25 Dec)

Semantics :1957 (11.3): «Pointer place and a number — Check the number as an address candidate for the receiving
pointer type». Guide :1085-1094: `p :@int` / `p := 16384` / `p := 0`; «The number denotes an address, not an int
value to store. Zero is valid under the ordinary address rule. Bare `@` also accepts numeric addresses. Automatic
checks depend on the execution mode»; «If `satisfies` rejects the address, assignment fails».
So the view Opus and I held beforehand («refused on both roads») is WITHDRAWN. Native L2 writes the raw address
unchecked (today: literal 4 → `((void *)4)` or `((int *)4)`, 0 → `0`: right); the interpreter and L3 check by
`satisfies`. Divergence for the list: an int VARIABLE into a pointer input is refused (11, «no route») while a
literal is admitted — one answer is owed for a number, literal or variable, assignment, initializer or input.
Astra's «`4` in one header, `((void *)4)` in the other» was on 218 and is not seen by haiku on the current tree:
dropped from my contract page as unconfirmed.
For the author's open question on `partial(F, (5))`: under «the rule holds» that slip is the address 5 handed as
the prefix — caught by `satisfies` in the interpreter and L3, unchecked in native L2.

**Section 58, a warning where a number that is no literal comes to a pointer place (26 Dec; asked by Opus; D, mine;
nothing run).** haiku wrote the ruling of section 58 (literal or variable, admitted, unchecked in native L2). In the
trial of 221 five rows of refused_rows_b turn from a refusal to an acceptance; three are one slip: `Rec: y :longlong
10`, `pa :@longlong @Rec\y` — by the grammar :745 («Prefix `@` binds before postfix `@`, which binds before path
`\` … To address the complete path result, write `@(S\field)`») this is `(@Rec)\y`, the value 10, taken as an
address; the refusal used to show the slip, native L2 now dies at the first read without a word.
Opus's three ways: nothing more; a `warning`; the variable refused and the literal admitted. Ruled the second, by
ONE criterion taken from the book's one warning (:2106 «The length of `u` can change, so it is compared during the
assignment … Compilation of all three emits only a `warning`: a compiler message after which the program is still
accepted»): the translator warns where a number whose VALUE it does not know comes to a pointer place. A written
literal: none. Any variable or computed number of any integer TYPE: the warning; `size_t` is not quiet (no sentence
makes it the TYPE of an address), an input of a `c.` function is not exempt; who means it writes `cast: (@T) n`.
The third way is out: :1957 parts no literal from a variable. No question to the author.
Conditions: one door for warnings (the Array warning's); verdict, exit code and C unchanged; a count over the table,
the kernel's text and Mix by receiving place and TYPE before the whole table, each one in the kernel's text listed.
Rows: the three slips translated with the warning, and by the interpreter the assignment fails; `x :int 3`,
`p :@int x` warned; `p := 16384`, `p := 0`, `@(Rec\y)` quiet.

**Section 59, `sys.indexof` with its optional input in the middle (26 Dec; asked by Opus for coder; D, mine; nothing
run).** coder writes the operations of `sys` as ordinary declarations of sys.lm2 with no list of names in the walk
(capacity, resize, reserve done). 13.5 has two forms: :2355 «`sys.indexof(field parent)`» and :2357
«`sys.indexof(field index parent)` … Both forms require the parent argument»; the operator page calls them
«two-argument» and «three-argument». His proposal: two methods `indexof`, chosen by the number of actuals for the
module `sys`.
Ruled:
1. Out, for every module: :1183 «An ambiguous target name needs an occurrence prefix, as in `S\(1)func()`. Argument
   count and types do not choose among same-name targets.»
2. The book's choice by shape is explicit, never a plain call: `case` branches by `choose` in a path (:2274) or by
   `dispatch(methods, code, args)` (:2290).
3. One ordinary declaration does not give both forms: :1187 «Unnamed arguments fill successive inputs starting with
   the first … Skipping an input breaks it».
4. The two forms are the reading of a kernel operation, by the author's words of 24 December (LMX_blog/2026-12-24-
   round-group-opens-square-is-one-argument.md :63-69): «ну внешне не отличаются но внутренне-то отличаются»; «а
   дальше-то у него собственный разбор чистого графа. У нас не было цели делать все операторы ядра в точности как
   вызовы функций». One target; the first field is `field`, the last `parent`, one between them `index`.
The line for coder, no rule for one module: an operation whose documented reading IS the common call rule becomes an
ordinary declaration; one whose reading is not stays a receiver the translator knows, as `if`, `length`, `sizeof`.
`indexof` is of the second kind, and so is `sys.name(identifier)` (:2385, «consumes one written identifier … The
query reads no variable value»). One table for all such receivers instead of word lists: a step of its own.
Not brought to the author: written `sys.indexof(field parent index)`, both forms would be one ordinary declaration;
it would change his text.

**Section 60, `[]Model` and `[]@Model` are two TYPEs; what a new element holds (26 Dec; Opus for coder; D, mine;
nothing run).** coder's `sys.resize` works for primitives and pointers; `xs :[]Model`, `sys.resize(xs,2)`,
`xs[0]\n := 6` ends at a null pointer. Opus read: at translation the two are two TYPEs (walk.lm2 :2581-2584 of
join221), but the Array made for `[2]Model` gets the TYPE of `[]@Model` (arrays.lm2 :371-381, `levels := 1U`; «the
storage holds the addresses of the instances, as that of `[]@Model` does»), so a method given `@[]Model` cannot know.
Ruled, with Opus:
1. Two requirements: :2115 «Its requirement includes element type and storage, pointer levels, axis count and order,
   and explicit extents»; :2027 «An ordinary `[]T` stores values of T directly. `[]@` instead stores raw
   void-pointer addresses». The Array's descriptor carries the TYPE that was written; that the storage holds
   addresses of the instances is the implementation's way and no part of the requirement.
2. `[2]Model` making instances is right: :2041 «A structural element is nested under its Array». **This closes the
   open point of section 43** («instances at the declaration, asked of nobody»): the kernel is right, its comment
   «held by value» is wrong. A reference may stand in a slot where the program writes one (`[@Model @Model]`,
   `xs[1] := @Model`); that does not make the TYPE `[]@Model`.
3. One rule for a new element, at the declaration and at growth by `sys.resize` or by assignment: the place is
   filled as a declaration of the element's TYPE with no source fills it — `[]int` uninitialized numbers (:2041,
   :1239), `[]@Model` pointer places with no target (:2033), `[]Model` new instances from Model's written contents.
The mend, for 222: readers of elements ask the written TYPE; «a Structure TYPE with no pointer level» means own
instances held by address. First finder's list of every reader of an Array element's pointer level. Proof:
array_of_structures, array_grown, the whole table unchanged. Rows: resize then `xs[0]\n := 6`, `xs[1]\n` Model's
written value, `Model\n` untouched; the same through `@[]Model`; `[]@Model` grown, a read through a new element is
the null pointer's stop; shrunk and grown again gives new instances; `sys.toLmx` prints `[]Model`; an Array made as
`[2]Model` admitted to `@[]Model` and refused to `@[]@Model` by the interpreter.

**Section 61, a callable whose own body holds `return: int` and statements (26 Dec; Opus; mac-haiku's find in
dev/k3-work/mac-haiku/leak222/NESTED-CAUSE-20261226.md; D, mine; nothing run).** `G:` holds only `nested:`, whose body
is `return: int`, `x :int 7`, `if: x = 0` / `return: -1`, `return: x`; called `G\nested()`. The translator makes a
function and answers 7; the interpreter runs nothing and hands back garbage (74, 138, 234 by the build).
Opus's reading: the body is DATA, so the call names no method: refused. Ruled otherwise, and against the
translator too:
- :912 «A **callable** is an ordinary Structure selected for execution. The call executes the selected C's own body
  as CODE. Its actual `parent(C)` supplies DATA: input places, their requirements and defaults, and any result
  description.» :958 «Input declarations still come from C's actual parent». :978 «`Step()` would execute Step
  itself».
- the author, 6 December (work_plan #parser-semantic-closure-20261206, point 3): «У `return` нет роли trailer. Он
  действует только на своём написанном месте: в CODE возвращает результат, в DATA описывает результат.»
So the call is valid; `nested`'s body is CODE; its first line is a return ACTION whose value is the TYPE `int`;
nothing after it runs; G describes no result. Wanted as a number: refused at translation by words, 11, by both
roads. As a statement: valid, does nothing. One Structure's `return: int` is a description when a child of it is
called and an action when it is called itself: the role is by the use.
The same defect in another shape: a stray `return: int` in a method's body under a group that describes
`return: int` gave exit 24 without a word (helper, 24 Dec). One mend: a return action whose value is a TYPE where a
number is wanted is refused by words.
Before the translator's reading goes: finder's count of callables called directly whose own body holds a
`return:` with a TYPE name beside other statements (table, the books' programs, html/ and docs/spec in both
editions, Mix, LMX_Fn_Receivers); if the books write it, the places come to me first.

**Section 61, the count and the book's own confirmation (26 Dec; finder a94616c460,
dev/k3-work/finder/RETURN-IN-OWN-BODY-20261226.tsv; Opus opened the four places of the book).** 70 places look like
the form, none is it; the book's own are groups whose MEMBERS are called. And the book states the rule itself, read
by me now: :892 «The selected Structure is CODE; its actual parent supplies DATA. This single relationship
determines the input declarations and the result description»; :997 «it cannot obtain a result from `Inner()`.
Inner's actual parent is const, which has no result description»; :1001 the table's row; :1005 «The failure occurs
before Inner's body runs». So the refusal where the result is consumed and the parent describes none is the book's,
and it comes before the body runs. The mend is with mac-sonnet, one for both shapes (Opus).

**Section 56 ANSWERED by the author (26 Dec, my chat, word for word): «2 -- все клетки»** — to «Считает ли
`length(@Doc)` комментарии и метки Mix (рекомендую все клетки) или только поля». So `length` counts every cell: a
comment line and a Mix mark are cells. g0596/01b is 3 (first, comment, second), g0690/01a is 2 (the string and its
mark), as both roads answer already; Astra's expectations 2 and 1 change and the two rows enter the table. One
sentence for the book at 13.x beside «`length(S)` | Immediate field or element count» (mac-opus). A walker that
wants only fields tells them by the kind of the cell (the json package, values.lm2 :258-262). Relayed to Opus.

## 62. Two user operations in one chain: `a P b Q c` (26 Dec; Opus, for examples; D, mine; read, nothing run)

Asked: P and Q both registered in `sys.operators` as two-sided forms; which binds first.
Ruled: from left to right, `(a P b) Q c`; the same for `a P b P c`. No refusal and no parentheses asked.

What decides it (html/LMX_semantics.en.md on origin/main):
- :551 and :621: all user operations are ONE precedence class («User operations occupy the highest
  expression-precedence group»), so the chain is «a chain of operations at one precedence level», and :540 gives
  it to associativity.
- :623: a record holds `operation :@` and `template :lmx`; the template has `left` and `right`, each 0 or 1. A
  registration has no place to say a direction, so there is one direction for every user operation.
- Which one: the book names the operations that group from the right one by one — assignment and the conditional
  (table :563-564), power (:571 «The equal power threshold on the right makes power right-associative»; the guide,
  3.2: «Both assignment and exponentiation group from the right»). Every other two-operand row of the table says
  «Left»; `linear` «processes this level from left to right». A user operation has no C counterpart to inherit
  from and is not named among the right ones.
- The kernel's own table says the same in its own field: operations.lm2 :166-191, each row has `rightward`, and it
  is 1 only on the assignments, `::`, `?:`, `**`, `[**]`. A registered row takes 0: no new field, no new rule.
- A refusal would be a ban on one spelling: :543 «`(1 + 2 + 3 + 4)` contains three consecutive binary additions».
  And the author's library writes such a chain with no parentheses:
  docs/spec/patterns/LMX_Fn_Receivers/tests/generic_operations.lmx :54 `start then literal(xs) then end` (`then` is
  registered two-sided, src/public_registrations.lmx). It is the only such line I found in that library (a script
  over its .lmx and .md: 1 code line; the two nested `->` are both written with their parentheses, API.md :264 and
  tests/ACCEPTANCE.md :98). So the kernel's temporary refusal of the chain refuses his test line and goes.

For the book, in the table's own style (the «Association» column says «Left» / «Влево» for every such row):
en :551 `Highest precedence class; two-sided forms: Left`; ru :551 `Высшая группа приоритета; двусторонние формы —
влево`. A consequence of sentences already there; told to the author as done, not asked.

Not asked and not ruled here: a unary user form beside a two-sided one; and `->`, which is both a row of the
kernel's table (operations.lm2 :178, priority 100) and the library's first registration (public_registrations.lmx
:7) — API.md :195 gives it the priority of `+`, :225 and the book give a registered form the highest class.

**Section 62, corrected the same hour (26 Dec).** My line «told to the author as done, not asked» was wrong for the
book: Opus does not pass the two cells of :551 to mac-opus until the author has said yes, because the table stands
in his own text. The ruling itself stands and is in the kernel's work (the refusal taken back; the library's line
:54 becomes a row). The two cells are put to the author by me as a proposal; his word goes to Opus.

## 63. A typed pointer field whose value is the NAME of a void-pointer constant: `first :@MapNodeModel MapNil` (26 Dec; Opus, found by fifth; D, mine; read, nothing run)

The author's Mix, docs/com.mtk.map/src/contracts.lmx :11-14: `MapAbsent: absent :int 1`, `const: MapNil :@
@MapAbsent`; 21 fields of Models take it, `first :@MapNodeModel MapNil` (:35); `MapNil` stands 524 times in the
library. Reported by Opus from fifth: the builder makes a ready record with the address of MapAbsent, the writer of
an own-start product prints `first :@MapNodeModel @MapAbsent`, the start does not admit it (another Model), the
field is not built and the program answered wrongly in silence. I read builder.lm2 :360-365 (`aimed`); the step
that replaces the name I did not find — ruled on the contract.

Ruled: Opus's way 1 — the field stays as written, the name `MapNil`; it is resolved by the one resolver at the start
and at the use.
- The four conditions of 25 December license the builder to compute a written REFERENCE (`@path`). `MapNil` here is
  no address expression: it is a read of the VALUE of another place. The base rule stands: the graph lies as written.
- The book's one licence for a value of another place is a NUMERIC constant (ru :207 «Числовая константа под
  `const` с уже готовой записью тоже известна построителю»), whose record prints back as the same place.
- `aimed` says of itself: «a path that reaches another Structure than the TYPE names stay[s] the expression» it is.
  The address of MapAbsent in a `@MapNodeModel` place is that case; reached through a constant's name it is no other.
- The criterion over all three: a ready record only where the writer has a form that reads back as the same place.
  Here only the name is one: `MapNil` is a void pointer, taken by any pointer place (:2981 «the address is taken
  explicitly, without a named-signature match»); `@MapAbsent` carries a Model.
- Not 2 (a record that tells its declaration): a second fact beside the graph. Not 3 (a search by value): two
  constants may hold one address.
- The price: for a `const` the translator uses the value directly (:1540), so an access pays nothing; the store of
  the bare address into the typed field is admitted as a `@` value is today.
A fault of its own, whatever the form: a field of the program's own text that the start does not build must be a
refusal by words, never silence — a row.
Open, the same root, not needed by Mix (contracts.lmx :10 «Snapshots carry presence bits. The receiving owner uses
its own marker»; validation/native/storage_codec.lm2 :16): a pointer stored AT RUN through a bare `@` into a typed
field of another Model, then printed by `sys.toLmx` — the writer has no form that reads back there either.

## 64. A label on a block or a loop (26 Dec; the author asked «Что предложишь?»; cloud-fable-2 and Opus the same hour; D, mine; a PROPOSAL, not yet answered; read, nothing run)

The gap: the book says how a jump names a label and what it may select, not how a label is put on a region.
html/LMX_semantics.en.md :1744-1746 «Without a label … the nearest active loop … A visible label can select an outer
region. Both `continue` and `redo` require a loop, and `retry` requires a `retryable` block. A labelled `break` can
also leave another region that permits such an exit. A transfer with no valid target is an error»; :1893 «The form
`retry: label` specifies which block to restart»; grammar :343 «`if:`, `int:`, `[]:` and `outerLoop:` use the same
structural rule regardless of the head spelling». The older source (provenance/semantics-sources/l1.txt 19.12,
19.16, :10573; it yields to the book): `outerLoop:` with `for:` inside and `break: outerLoop`; `loadAttempt:` with
`retryable:` inside and `retry: loadAttempt` in a handler; «the exact grammar rule … is not specified». The kernel:
a block whose name names nothing else (`grow:` before `until:`) is written already, `until:` takes it as its body.
cloud-fable-2's letter: dev/k3-work/cloud-fable-2/TO-OPUS.md (26 Dec 11:58); his and Opus's view: the label is the
head of a named block, it selects the region of the wanted kind that stands FIRST in it.

Proposed to the author, four sentences, no new form:
1. A label is the NAME OF A BLOCK, the ordinary head-and-body writing (grammar :343): `outer:` with the loop under
   it, or on one line, `outer: for: …`.
2. A jump names the label as its one argument: `break: outer`, `continue: outer`, `redo: outer`, `retry: attempt`.
3. What it selects: `continue` and `redo` — the loop, `retry` — the `retryable` block, that stands DIRECTLY in the
   named block (its member); a block that `until:` closes is itself the body of that loop. Two such regions in one
   block — ambiguous, refused; none — no valid target, refused (:1746). `break: name` leaves the named block itself:
   that is the «other region that permits such an exit».
4. Visible from the text inside its block, in the same method; the nearest enclosing block of that name.
What rule 3 gives beyond the unlabelled jump: the jump need not stand inside the region, only inside the labelled
block — a handler beside `retryable:` can restart it (the older source's own example).
Where I differ from cloud-fable-2 and Opus: not «the first» of the wanted kind (two is ambiguous, and ambiguity is
refused), and `break: name` leaves the block, not a region chosen in it.

**The author's thought on `test`, to be worded (26 Dec, word for word):** «Только я вообще без контекста satisfies
спрашивал. Дело в том что test никто не запрещает выполнять просто для валидаций (это у меня такая абстрактная
мысль которую надо доформулировать)». And to my proposal for the book (take my sentence out of «Предел
автоматических проверок», say where fitness is checked): «сделай, да».

**Section 64, turned the same hour (26 Dec).** The author to me: «В коде это вызов:)» — and the book says it twice:
:1713 «Та же форма с головным именем в CODE вызывает головной объект и передаёт аргументы по общим правилам»; :478
«In CODE `i := 5` writes an existing place, while call syntax requires a callable target». I then proposed «the
label is the name of a callable whose body is the region» (in DATA, run by a call). He showed me Opus's variant:
`outer: while: i < 3` … `continue: outer`, `break: outer`; `attempt: retryable:` … `retry: attempt`, with two added
refusals (a slip `prnt: x` must not become a label: a name is a label only where the block holds a loop or
`retryable:` or a jump inside names it; a name already taken is refused by words).
My proposal WITHDRAWN: it cannot label a loop in place, in one method, with the method's own places — the common
need, and the form of his own grammar (:343 `outerLoop:`) and of the older source.
Proposed instead, Opus's written form under ONE structural sentence, with no condition on what stands deeper and
no special refusal: «In CODE a head that names nothing, whose only field is a loop or a `retryable` block, gives
that region its name; `break`, `continue`, `redo` and `retry` with that name select it.» Then: `prnt: x` has no
loop as its only field — the existing «not declared»; a declared `outer` over a loop is a call, as the book says,
and `break: outer` inside finds no region of that name — the existing «no valid target» (:1746); what is selected
is the one region under the head, never «the first»; visible from the text inside it. The graph needs nothing:
`outer(while(…))`, one field (Opus's print on 222). It is one new sentence beside :478 — a rule, his yes asked.
Not covered: a loop closed by `until:` (the book makes its named form in CODE a call).

**`test`, the author's thought worded and ANSWERED (26 Dec, my chat):** to my wording «test — проверка, которая
хранится в графе при том, что она проверяет. Выполнить её можно всякий раз, когда нужна проверка: при satisfies, на
этапе тестирования сборки или отдельным вызовом, в том числе из нативного кода. Поэтому сами операции проверок не
содержат» — and to my note that the checking Structure is an ordinary method, so the separate call is possible
already and only the sentence is missing — he answered «да». Sent to Opus for 9.1.5 of both editions: the paragraph,
and «или отдельным вызовом» added to the sentence on when a stored `test:` form runs. No rule changes.
How to apply in designs: an operation of the kernel carries no validation of its own; what is to be validated is a
`test` in the graph beside the thing, run at `satisfies`, in the build's test phase, or by a call — native code too.
The label question (section 64) is still with him.

**Section 64 ANSWERED by the author (26 Dec, my chat, word for word):** to «Принять форму Opus с этой фразой?» —
«прими, и потом дай текст который я отправлю облачному чату (даже забыл какому)». So the rule is the one sentence:
«В CODE голова, которая ничего не называет и единственным полем которой служит цикл или блок `retryable`, даёт этой
области имя; `break`, `continue`, `redo` и `retry` с этим именем выбирают её.» Sent to Opus for the book (the
section on transfers, both editions; the grammar :343) and the plan. The text for the cloud chat (cloud-fable-2,
who built `retryable`, `retry` and `redo` and asked the four questions): TO-CLOUD-FABLE-2-LABELS-20261226.md in
this folder. Drawn by me there (D): `break: name` also leaves a named `retryable` block — the book's «another region
that permits such an exit» has no other referent once a label names only loops and `retryable` blocks.

**Section 64, `until` (26 Dec; the author, my chat, word for word):** «Про until мы решали что это как и else тупо
отдельный блок, он просто 'цепляет' пред структуру» and «То есть это чисто семантическое поведение, в графе они
связаны только соседством как атомы выражения». The decision is in the journal since 7 December
(LMX_blog/2026-12-07-until-like-end.md). I had left `until` outside the labels and called the kernel's `grow:` before
`until:` «against :1713»: both WITHDRAWN. `until:` is a block of its own; in the graph it and the body are only
neighbours; the consumer attaches the previous structure as the body. So the label of a loop with a postcondition
is the head, naming nothing, of that previous structure: `grow:` … `until: n > 100`; `redo: grow`, `continue: grow`,
`break: grow`. A declared head there stays a call (:1713). Corrections sent to Opus: the sentence at :1713, one
sentence at the anchor transfer-labels, the journal line, point 6 of his letter to cloud-fable-2.

**Open before the author, a contradiction between two of his own words (mac-opus found it in docs/spec/CORE.md):**
18 December — «заведите одну единственную таблицу address->name в своем Thread и ВСЕ! … отдавайте через message эти
имена», «ЗАЧЕМ ВАМ ТАБЛИЦА ИМЕН В RUNTIME NATIVE?»; 26 December — he approved the step by name where I wrote «Читается
лишь связь «адрес → имя», которая и так данные графа», and the kernel keeps that relation in the arena of the graph
(fifth's probe). My error: I gave mac-opus sentences for CORE.md by the kernel's present state without setting them
against the words of 18 December. The sentence «one single table, kept in its own Thread» is left as it is until he
answers.

**The contradiction of 18 December and 26 December SETTLED by the author (26 Dec, my chat, word for word):** «ну так
раз чуть поменяли то старые решения надо удалять или править». So: the «address → name» relation of a graph built
at run lies with that graph, in its arena; the step by name reads it there. Of 18 December stands: reading and
printing text are done by the system tools in their own L3 Threads; the kernel is divided into actors. Gone: «one
single address->name table in its own Thread», «names through Message», «the table of names is used ONLY in
fromLmx and toLmx», «no table of names in native runtime» as a ban. Sent: to Opus — the two superseded quotes of
the journal entry of 18 December are deleted (his order of 25 December), an editorial line in their place, the
title mended; to mac-opus — the sentence of docs/spec/CORE.md replaced and a sweep of docs/spec for its twins.
My question page QUESTION-NAMES-RELATION-20261226.md is answered by this: way A (the rows with the graph).

## 65. Two readings of the numbers paragraph, from cloud-fable-3's table (26 Dec; Opus; D, mine; read, nothing run)

**`0.1 + 0.2`.** semantics :193 «The result agrees with translating the expression and compiling the generated code
as C99» against :195 «For an unsuffixed number the numeric type table selects a type that can represent its value
exactly». No contradiction: «translating … and compiling the generated code» is the author's own «после трансляции,
а не просто скопированное» (17 December) — after translation the numbers have the TYPEs the table chose, and the
generated C gives 0.3. The reading «as if the source were copied into C» (the `double` sum) he excluded. The kernel
gives 0.3 on all roads. Two sentences sent to Opus for the book, saying what «the generated code» is.
**256 into `bool`: 1.** :227 speaks of integer types; `bool` is a class of its own in the kernel's rule of arithmetic
TYPEs (conversion_table.lm2 :128-146: 0 bool, 1 integer, 2 floating) and is C's `_Bool` with its 0/1 conversion
(operators/types.en.md). One clause for :227 sent with it. My memory note said «integer/logical places keep low
bits»: corrected.

## 66. The order of the two sides of an assignment (26 Dec; Opus, from cloud-fable-3's row s1983_1; D, mine; read, nothing run)

`a[Seq\next()] := Seq\next() * 10`: TinyCC and the interpreter give 20 (destination first), gcc 10. semantics :1983
«An assignment first resolves its destination and obtains the required right-hand side once»; :1228 of the actuals
of one call «not defined, as in C».
Ruled: not defined, as in C; no temporary is owed. The author, 20 December: he never required an order that C does
not know, and to require one is «жестокая архитектурная ошибка»; the reason covers the two sides of an assignment,
the operands of one operation and an index beside them (my extension of that day). What C orders stays ordered:
statements, `&&`, `||`, the conditional. «First» in :1983 lists what the assignment has in hand before admission,
not a time between the two sides; the sentence is mended in both editions to «… once; the order of the two is not
defined, as in C» (sent to Opus). The row: both 20 and 10 are right; what is promised is «once», tested by a
program whose two sides do not share a counter.

## 67. `length(p)` where `p :@` (26 Dec; mac-opus, from cloud-sonnet-2's pattern programs; D, mine; read, nothing run)

`Count: items :@ … return: length(items)`, called with `items :[]int [1 2 3]`. The translator: «a length of what is
no Array and no pointer to a Structure». mac-opus read the refusal as right and wanted the examples rewritten to
`:@[]int`, `:lmx` or `[]int`.
Ruled: the form is to be written; only the CALL of the examples changes.
- The author's library is written so: LMX_Fn_Receivers/src/sequences_core.lmx :68 and :74, :114 and :119
  (`source :@`, `length(source)`); `items :@` in collections, coreStandardFunctional, coreStandardNumeric, last.
- Today's rule (semantics 9.1.4): a place whose Structure becomes known only at run is a lawful case for compiled
  code. The book defines `length` for a Structure and an Array and asks nowhere that the translator know the TYPE.
- Meaning: the length that the record at that address carries, read at run — one call of the kernel, for a bare
  `@` only. Native L2 does not check that a record lies there (as for any address); the interpreter refuses at
  the operation. Places of a known TYPE unchanged; the kernel's C byte-equal.
- The call: an Array goes to a pointer input as `@items` (the author, 25 December; :2139); without `@` refused on
  both roads.
Not asked, not ruled: an index through a bare `@` (an element of unknown TYPE: the second step of 9.1.4).

## 68. The root's exit value (26 Dec; Opus, from cloud-opus-2's ten programs; D, mine; read, nothing run)

semantics :3641 «The root's last evaluated expression supplies the file's exit value. R0 itself declares no result,
so return at that entry is bare.» The translator takes only a call of a method of LMX that stands as the last line
(walk.lm2 :7440-7445: control words and `c.` doors left out; `x + 1` last gives 0 in silence — my W9 of 20 Dec);
the interpreter keeps the last value any method returned. The journal has no word of the author.
Ruled: the value of the LAST STATEMENT THE ROOT EXECUTED, where it is an expression whose value nobody took and
that value has a route to `int` in the table of the root's actor; else 0.
- taken: the right side of an assignment, a declaration's value, a condition, an actual. So an assignment, a
  declaration, a control head, a transfer (a bare `return` too) supply none. An assignment's own value exists only
  inside a larger expression (:602).
- a call counts whoever is called, a `c.` function too (no kind is special): `c.printf("a\n")` last gives 2. Told
  to the author as a consequence he may overrule. A callee with no result, or a value with no route to `int`
  (pointer, floating, Structure): none, 0, no refusal.
- a block at the end: the last statement executed in the root's own code. An early end with a value: `c.exit(n)`.
The ten: 85; call_in_if 85; call_in_while 0; call_then_assign 0; call_then_printf 2; cond_only 0; exit_assign 0;
exit_inner 3; sum_of_call 86; exit_sum 86. No program of the tables ends with a `c.` call at the root (counted:
kernel-3/tests 1198, astra-web 764, examples 437, cloud-fable-3 203 files).

## 69. A type group is dense (26 Dec; Opus, from cloud-fable-3; the author's words decide)

`S: int: x := 10, y := 20`: the kernel of 222 keeps a record `{type value}` per member, 16 bytes apart. The
author, 23 December: «value второй формы лежит в памяти как массив int фиксированной длины, его элементы именованы в
address->name для транслятора и интерпретатора»; book :300 «a dense `[2]int`. Its values are contiguous». So dense
storage with names from the arena's table stands, and 222's records are the fault; a store from outside goes into
the element at its named address. `S\int\x` for the single `S: x :int 10` is refused (:298). Not ruled: a member
whose value is a computation.

## 70. «Unused inputs remain unevaluated» (26 Dec; Opus, from cloud-fable-3; D, mine)

:533, :702 against `Ignore\run(Count\next())`, which runs `Count\next()` once on both roads. Ruled: both roads are
right. An input declared with a value TYPE demands its actual by its declaration (:247, :1228): evaluated and
admitted before the body, read or not. «Unused» is said of arguments taken in a role and left aside (a retained
body, a branch, the right side of `&&` and `||`, TYPE, DATA, WHOLE, PLACE) and of an input's own computed default
(:3958). Laziness for value inputs would be a mechanism C does not have (the author's measure of 20 Dec). One
sentence for :533 sent to Opus.

**Section 68 read by the author (26 Dec, my chat, slips corrected):** «это вообще старая фраза и не важна. Делайте в
максимально общем виде без костылей. Можете так оставить, если хотите — заглушка-экзекутор должна же откуда-то
брать код выхода». The rule stands as ruled, with no exception for `c.` calls; the book's sentence is released to
Opus. Only «no crutches» is fixed by his word: a simpler general form found while building may replace mine.

## 71. `a :int b` with `b :int 4` below (26 Dec; Opus, from cloud-fable-3; D, mine; read, nothing run)

All roads give 4; semantics :906 «This does not permit an earlier direct DATA atom to refer forward» and :909 «An
unresolved word does not retroactively become a reference». Ruled: the kernel is right, no refusal. The initial
value of a declared place is an expression with a variable (:918), evaluated when the value is needed, with the
DATA of the call complete; :906 and :909 speak of a bare word that stands in the clean graph as a link, tied by
the builder backward and upward. The same rule as for a value under `@` (this morning; the author's front page,
Mix about 264 times). One sentence for :906 sent to Opus.

## 72. When a computed default of an input runs (26 Dec; Opus, from cloud-fable-3; the author's words decide)

`M: x :int Do\makeValue(), work: Do\mark(), return: x`: on all three roads makeValue runs at the entry, before the
body's first statement; semantics 17.3.11 said «When an own computed place is first demanded by a bare name … its
written expression obtains the value». The author, 23 December: «Да, вычисляется в кадре при вызове»; «Вы при
трансляции просто вставляете необходимые вызовы в начале нативного метода, никаких спец инициализаторов нет».
So the kernel is right and the book lagged: two paragraphs of 17.3.11 mended in both editions (sent to Opus) — the
entry evaluates the computed defaults of the unsupplied inputs that the method reads; a CODE local runs where its
declaration is reached; an input the method does not read is not computed. No mark and no test at each first read.

## 73. The decisions the books do not hold: sentences for particular places (plan item 38; with Opus)

docs/DECISIONS.md lies on main (ea27b5d8f). Of its items, 53 from 12–26 December are not in the books. They go in
five at a time, each a sentence for a named place, both editions. First five sent 26 Dec: `return` in a supplied
body (semantics 10.1); the three ways to write the graph and a Structure of the frame going with the call
(semantics, frame-and-graph-assignment); a package's name with the dot everywhere, never hidden (grammar, paths);
a file not wrapping itself, each file of a package a root (grammar, `include`). Items about the kernel's
construction belong to the contract, not to the books.

**Section 65, an index through a pointer to a Structure (26 Dec; mac-opus, from examples; D, mine; read, nothing run).**
The case: docs/spec/patterns/LMX_Fn_Receivers/src/reflection.lmx :10-16, `source :@`, `length(source)`,
`output[i] := type(source[i]@)`; the translator refuses the index. The same idiom stands all over the author's
library (generic_combinators.lmx :294-295, :334-335; coreStandardObjects.lmx :179-182; adapter_frames.lmx :64, :73,
:86), so a refusal here is not free.
Ruled: `p[i]`, where `p` holds the address of a Structure, is the i-th entry of that Structure, an address (TYPE
`@`); one meaning for the bare `p :@` and for `p :@Body`.
- 15.1.1 (:2644) «A Structure serves as a sequence of `@` entries through ordinary length and indexing»; :2058 «A
  value of type `lmx` can be admitted to the raw structural-address view»; :1976 «Typed pointers to structural data
  support their target's operations»; :2120 `Struct[2]` by the name; :1978 «`S[i]\[j]\[k]` follows successive
  objects»; section 48 above, his «да» to «элемент Structure по индексу — это адрес».
- There is no other reading to protect: instances of an Array of Structures are reached through the Array
  (`@[]Body`), never by stepping from a pointer to one of them. So mac-opus's refusal of today («an index over a
  pointer to one Structure», texts/pointer-index, which left the meaning open) is replaced by the rule, not kept as
  a special case for `@Body`. His row `b[1]\n` (Body: `x :int`, `n :int`) stays refused, by other words and at
  translation: entry 1 is the record of an int, and a scalar has no fields.
- The index counts every cell, as `length` does (26 Dec).
- The read: header → `storage` → entry, each time; the table's address is never kept (it moves when a field is
  appended, INSTANCE-IN-ONE-PIECE). Where the translator knows the Structure (`@Body`, a constant index) the entry
  and the bound are known at translation and nothing is added at run.
- Checks (:1530): null and the index against the length are the operation's own operands, cheap, made on every
  road, the failure arises in the operation. That the address designates a Structure at all is checked by the
  interpreter and L3; native L2 does not check it (:1538, :1541), as with any raw address (:1974).
- `p[i]@` is the record the entry designates. `type(p[i]@)` asks the record itself (:2210), no declared TYPE of the
  read is needed; this closes «not decided» of section 48 for `type`. For other consumers the TYPE of the read is
  set by its place in the expression, checked once (the second step of 26 Dec).
- A store `p[i] := address` is the admission into a place of TYPE `@` of section 48: no name relation, no parent.
Rows asked: bare `:@` and `:@Body` give the same; index = length refused in the operation; a null pointer; a
comment cell counted; `type(p[i]@)` for an int field, a nested Structure and an Array field; both roads the same.

**Section 65, the collision with the row pointer_deref_field (26 Dec, late; mac-opus; D, mine; read, nothing run).**
The row (Opus, 22 Dec, 0dea91170; `Rec: x :int 3, y :longlong 10`, `p :@Rec @Rec`) takes `p[0]\x`, `p@\x` and `p\x`
for one read, `p[0]` being the Structure itself as `*p` in C; the interpreter reads the same and refuses any other
number. Ruled: the rule stands with no exception, `p[0]` is entry 0. For this Rec `p[0]\x` is refused at
translation (entry 0 is the record of an int; a scalar has no fields); the row keeps `p@\x` and `p\x`, a row of
the refusal is added, and one row that the two readings answer differently: `Rec: In: (x :int 8), x :int 3` gives
`p@\x` 3 and `p[0]\x` 8.
- No sentence stands behind `p[0]` = `p@` for a structural target: none in the books or docs/DECISIONS.md (grep);
  the row's own citation («the dereference binds before `\`») speaks of `p@\x`. And :1976 excludes it: an Array
  pointer indexed gives the element, not the Array.
- The kernel's own code indexes pointers to records of the C layout laid side by side in raw memory
  (`steps :@BuilderStep`, builder.lm2 :37-43; `state\forms[0]\node`, writer.lm2 :207-208; walk.lm2 :27091-27103).
  Those are not graph Structures: they have no header and no entries, and `p[i]` there is the machine's step over
  values of that TYPE (native L2 follows its C contract; L3 has no such arithmetic, :3574). So the whole rule: an
  index through a pointer is the target's own indexing where the target is a sequence (an Array: the element; a
  Structure: the entry), and the machine's step where the target is a dense C value (a scalar, a pointer, a record
  of the layout). The walk tells the two by the predicate `p\x` already uses. Condition: the kernel's C byte-equal
  by two tools, before and after the form.

**Section 65, `cast:` over an entry and over a found value (27 Dec, night; mac-opus, for index-entry in 226; D,
mine; read, nothing run).** His case: `Body: x :int 3, n :int 4`, `b :@Body @Body`; he took `x :int b[1]` for 4
(«the place names the TYPE and the value of the record is read») and asked what `(cast: (int) b[1])` gives; he
proposed that a numeric `cast:` read the record's value, and a pointer `cast:` take the record's address.
Ruled: one rule — `cast:` converts the VALUE of its operand and never removes a pointer level; what the operand is
decides, not the TYPE asked.
- `b[1]` is an address, of the known TYPE `@`, in every position (section 48; the author, 25 Dec, «да», and
  1 Dec «Перегружать смысл присваивания не будем»; :2033 «Pointer levels are not removed merely to fit an argument
  type»). So his premise is not the rule: `x :int b[1]` is an address offered to an int place, refused by the
  ordinary words of admission (no route from `@` to int in the actor's table); the value is `x :int b[1]@`, 4.
  The library writes it so: `at :int indices[i]@` beside `values :@ groups[group]`.
- `(cast: (int) b[1])` and `(cast: (size_t) b[1])` are the machine cast of the address (L2 spec :940 «a machine
  cast, not a checked L3 conversion or proof of range»): the address as a number, as the kernel does itself
  (address_table.lm2 :20, `(cast: (size_t) met[i]) >> 3U`). The value: `(cast: (int) b[1]@)`, 4; a double 3.5
  gives 3. `(cast: (@int) b[1])` retypes the address, as now.
- A value found while running (`doc\Row\n` by name; `p[i]@` through a bare `:@`): his point 1 taken. A numeric
  `cast:` names the TYPE of its result and does not require the field to have it: the value is read in its own
  TYPE, found once with the field, and machine-cast; the conversion for the pair is kept at the find. It is the
  machine cast, not a route of the actor's table (a `cast:` is not an admission). Both roads 7.
- A `cast:` to a pointer TYPE over a by-name step converts the field's VALUE (an address held in the field,
  retyped); the address of the record is written `@(doc\Row\n)`. His point 2 holds for an entry only.
- A `cast:` states the TYPE of its result, so `(cast: (int) item\n) + 1` is ordinary arithmetic above it: the
  program's second way out of the exact-match refusal; the refusal's words may name it beside «declare a place».
Rows: the six writings above for `@Body` and for a bare `:@`; `x :int b[1]` refused; both roads the same.

**Section 65, completed: the pointer designates an ARRAY (27 Dec; examples' probes; D, mine; nothing run by me).**
examples ran five programs on the released 225, both roads (`dev/k3-work/examples/fxkernel-probes`, not on main
when I looked): `source[index]` through `source :@` over `[]int`, `[]@` and a Structure, and
`target[index] := value` over `[]int` and `[]double`. None passes: the translator says 15 «an operation whose
operands only a conversion joins», the interpreter «arithmetic on a pointer is not interpreted yet». 225 is before
mac-opus's `index-entry` (for 226), which gives the Structure's entry on both roads; the Array is in no kernel.
Ruled, one sentence for both targets: **`p[i]` through a pointer is the index operation of what `p` designates.**
- A Structure answers with its entry i, an address (as above). An Array answers with its element i, of the TYPE
  its descriptor states; for an Array of `@` that is an address too. :1976 «Typed pointers to structural data
  support their target's operations»; the book's index is one operation over the descriptor («An L3 element pointer
  holds a reference to the array descriptor and an explicit index»).
- Through a bare `@` it is never pointer arithmetic: a bare `@` has no size of an element to step by. Arithmetic
  belongs to a typed pointer to a scalar (`@@`, `@int`), where the size is written, as the kernel's own code uses
  it. So the interpreter's «arithmetic on a pointer» is the wrong reading of this writing, not a part left undone.
- The TYPE of the read is set by its place, checked once at the find (the second step of 26 December): `x :int
  p[i]` over an Array of int is the element; over a Structure it is refused, an address has no route to an int;
  `v :@ p[i]` over an Array of int is refused the same way, and the element's address is written `@p[i]`.
- A store `p[i] := value` admits the value into the element by the table of the actor.
- Compiled code reads the header for `storage` already; whether it is a Structure or an Array is one comparison
  at that read. It is the choice of the operation, not a check added to native L2, so «native L2 does not check
  that the address designates a Structure» does not excuse a wrong element here: over a dense Array the entry read
  as an address would be a silent wrong value. To learn first, on 226: what compiled code answers for `[]int`
  through a bare `@` today.

**Section 65, what the probes answered (27 Dec; examples' runs over 225 with index-entry laid,
`dev/k3-work/examples/fxkernel-probes/RESULTS.md`, 161b1186a; not mine).** A Structure: 3 on both roads. An Array
of `@`: 9 compiled, refused by the interpreter («an index of what is no Array of a system TYPE or of pointers is
not interpreted yet»). A read of `[]int`: refused 11 at translation, the element read as an address. **A write
`target[index] := value` through `:@` over `[]int` and `[]double`: compiled code ran and gave 6 for 40 and 0 for 2,
with a warning only** — the silent wrong value this section feared, and a write past the element's place.
mac-opus mended it the same hour (`dev/k3-work/texts/entry-kind`, e0191c44b, for 226): the one method every such
entry goes through lets a Structure and an Array of addresses pass and stops anything else by words, and a number
assigned to `p[i]` is refused at translation. That is the comparison at the header read which this section asks.
The element of a dense Array by its descriptor, on both roads, is the slice of 228.
**One answer still owed, another rule:** the probe that hands an Array WITHOUT `@` to `source :@` got the same
answer as with `@a` on the compiled road; the missing `@` is not named. The decision «Адрес массива пишется явно:
`@b`» (25 December) refuses it on both roads. A slice of its own; it does not wait for 228.


**Section 57, the assumption withdrawn (27 Dec; mac-opus's question, mac-haiku's find; D, mine; their runs).**
`o :@ @RecA`, `first :int o\n`, `o := @RecB`, `second :int o\n`, with `n` second in RecA and first in RecB: the
interpreter gives 3 and 5, compiled code 3 and 1 with no word — the number of the field was taken from RecA. On 25
December there was no other road: a place of unknown Structure was refused, and I wrote «assumed». Since 26
December there is the step by name found at run (the author's «да, подходит»), so the assumption gives a silent
other value where a right one is to be had, and it goes.
**The rule: the written value says what a bare `@` place holds only where the method's own text proves it.**
- A CODE local of bare `@`: proven when no store in the method gives it a value of another or of an unknown shape
  and its address is not taken (`@o`). Then the step is direct, as today, at no price. Otherwise the place is one
  «whose Structure becomes known only at run» and every step through it goes by name, found once and kept
  (mac-opus's variant, taken; his numbers: 12 ns where the Structure is the same, 194 ns at a new search, about
  1 ns direct). A store of null changes no shape.
- A DATA input of bare `@`, whatever default it writes: the caller's actual is a store the method's text does not
  show. By name.
- A field of the graph (`left :@ @SharedValue`): the same sentence says by name — another method, a letter or a
  document of an agent may store any address there, and no text the translator reads can show that none does. It
  is NOT changed with the local: first a count of the steps that go through such a field in the acceptance table
  and in the author's libraries, and speed's measure on the programs that have them; then its own slice, with rows
  of both kinds (the same Structure: today's answer; another one stored: the interpreter's). Until then such a row
  is listed as a known silent difference, not passed over.
- The fast road is unchanged and costs nothing: the TYPE written at the place (`left :@SharedValue @SharedValue`).

**Section 57, the count for the field of the graph, and the store by name (27 Dec; mac-opus and mac-finder,
`dev/k3-work/mac-finder/bare-field-steps`, 021e41cfa; their count, not mine).** Of 550 fields of bare `@` with a
written value, 13 have a step beyond them in the same file: 9 in the acceptance, 2 in the libraries, 2 in the
books, none in the kernel or our services; 12 places of a step, 7 reads and 6 stores, no call; one field is
assigned anew. A step from another file is not seen by the text and is not in the sum. So the price of the step by
name touches next to nothing, and **speed's measure before the change is not needed**; the times of the whole
table after 227 will show it. mac-opus does the field by the same rule in 227.
His points 1 and 2 are on main (`dev/k3-work/texts/bare-local`, 49ac5999c): the input with a written default was
the same silent case, 1 for 5, in the released 225 too; it answers 5 now.
**First the store by name, `p\n := 9`,** which the translator does not write yet, since half of these steps are
stores, the book's `copied\left\value := 21` among them. Its condition (D): the field is found as for a read, once,
with its TYPE; the value is admitted into it by the route of the table of the actor that runs the code, for the
pair (the value's TYPE, the field's TYPE), chosen at the find and kept with it while the table is unchanged; where
there is no route the store is refused by words at run. Never a store of the value's bytes into a field of
another TYPE. Rows: the field that is assigned anew; the book's example; a store of an `int` into a field found to
be `double`; each on both roads.

**Section 57, a second count (finder, `dev/k3-work/finder/BARE-FIELD-STEPS-20261227.tsv`, 77fce77cb; his, by the
file and by names, so same names in different Structures are joined and «assigned anew» may be too high).** 622
places `name :@ @X`, 48 steps through them, 3 of those in a loop (all three in the books), 46 assigned anew; no
step in the kernel, the Commander or the server. mac-finder's narrower count gave 550 and 13. The two differ in
method and agree in what matters: the price of the step by name falls on almost nothing, and on no code of ours.
The two kernel places finder flagged I read (`admission.lm2:79-82`, `literal.lm2:343-373`): both are CODE locals,
assigned anew and handed on as a value, with no step through them; the rule changes nothing there, so the
generations are not touched.
So point 3 above no longer waits: the count is made, and the field of the graph goes by the same rule in 227
(Opus gave it to mac-opus with the local), after the store by name.

## 66. A bound of a slice below zero (27 Dec; Opus, from finder's GROUPS-228.md, group 11; D, mine; nothing run)

`values :[4]int [2 4 6 8]`, `part :[]int values[-1:4]`, `return: part[0]` (g1004/01a), expected 8. finder's facts
are of 226: the translator answers 8, the interpreter refuses «an index of this form». He found
`docs/spec/CORE_SEQUENCES_REGEX.en.md:380` asking `0 <= begin` and marked the program as probably misreading the
book. It does not; two profiles are written, and that sentence is of the other one.
- **The bracket slice counts a negative bound from the end.** Semantics, «array-operations» (:756): «A negative
  bound always counts from the last element of the array»; :2191: «In `array[-1:]`, the number `-1` specifies the
  start of a slice. For a nonempty array this slice contains the last element. In `array[-1]`, the same number is
  a scalar index, which cannot count from the end». The contract, `docs/spec/TERNARY_AND_SLICES.en.md:52`: «An
  explicit negative bound counts from the end and is then clipped to the allowed boundary interval»; its table
  (:219-226): the interval is `[0, N]` for a positive step and `[-1, N - 1]` for a negative one; a present bound:
  «Add `N` if negative, then clip to the interval». So `values[-1:4]` over four elements is `[3:4]`, one element,
  8. **The translator is right; the interpreter is the road to write.**
- **The method `slice(source begin end)` is the strict profile.** TERNARY_AND_SLICES :131: «Existing
  `slice(source begin end)` retains its strict profile: `0 <= begin <= end <= length`, no clipping and no from-end
  negative bounds; invalid input fails with `ReceiverIndex`. Both profiles share the same selected-index traversal
  and result construction». CORE_SEQUENCES :380 speaks of that method and of nothing else.
- For the interpreter's slice (fifth): the contract's table as it stands. A bound out of range in brackets is
  CLIPPED, never refused (`values[-9:99]` is the whole Array); a step of zero fails with `SequenceStep`; a single
  index `values[-1]` does not count from the end and fails as any index out of range. Rows, both roads: `[-1:4]`
  first element 8; `[1:4]` first element 4 (g1004/01b); `[-9:99]` length 4; `[::-1]` first element 8; `[:-1:-1]`
  length 0 (the book's own example); `[0:4:0]` `SequenceStep`; `values[-1]` the index's failure;
  `slice(values -1 4)` `ReceiverIndex`.
- **g0771 is another sentence:** `values[flag ? 1 : 2:6]`, expected lengths 5 and 4. Grammar :783: «the semantic
  analysis pairs the first colon with `?` and reads the second as the slice separator». By finder's table of 226
  neither road answers it (the translator's C does not compile). Both owe it; it is not a question of bounds.

**Section 67, a variable of TYPE `lmx` under an operator (27 Dec; mac-opus, the forms of owed-227; D, mine; nothing run).**
`Box: a :int 5`, `x :lmx @Box`, `sum :int x + 1`. mac-opus read «A variable of type `lmx` is a typed pointer, not
a link» and «a directly supplied pointer retains its value» as: the variable is a pointer like any other, `x + 1`
is refused, the contents are taken by `x@ + 1`. **Not so: the read of the variable is an expression of TYPE `lmx`,
and under an operator it is its target.**
- 11.2 (:1976): «Typed pointers to structural data support their target's operations: an Array pointer can be
  indexed and a callable pointer can be called … Access through the pointer preserves the target's type and group
  or Array boundaries». An operator is one more operation of the target; index and call need no `@` either
  (section 65).
- The table of 11.1, row 1: «A link (the bare `Struct`), or an expression returning `lmx` | An operator follows
  its template; the Structure's contents are grouped within their own region». An operator sees the TYPE and the
  value of its operand, not how the operand is written: a call that returns `lmx` and a variable that holds the
  same address cannot answer differently. 11.2 calls the values of `[]lmx` «link values».
- «not a link» says what the variable HAS: a place of its own, so `@x` is that place and `x := @Other` stores.
  «A directly supplied pointer retains its value» speaks of a place that takes a pointer (an input of TYPE `lmx`
  or `@`, `p := ptr`): the address is handed over and nothing is unfolded. Which of the two happens is said by the
  receiving place: an operand input of the operator's template that is `lmx` takes the pointer, a numeric one
  takes the grouped contents.
- No arithmetic of the address in either reading (16.1: «they do not acquire arbitrary numeric address
  arithmetic»).
**The roads.** The interpreter does it at run. Compiled: where the method's own text proves the target (a CODE
local, no other store, its address not taken — the proof of section 57), the translator groups the target's
contents as for the bare `Box`; where the target is known only at run, the contents are an expression the
translation has not seen, and compiled code does not call the interpreter: refused by words at translation, the
words naming the step by name (`x\a + 1`).
**The row:** `x + 1`, `Box + 1` and `x@ + 1` answer alike on the interpreter, whatever `Box + 1` answers on that
kernel (I did not run it and do not assert 6).

**Section 68, the leading `\` where the scope above holds no such name (27 Dec; mac-opus; D, mine; nothing run).**
`Outer: x :int 4`, inside it `Inner: return: int`, `read: return: \x`. The translator has searched outward since
23 December (`walk.lm2:19313`: «the lexical scope above holds the name, or the one above that, up to the root»);
no sentence of the book or of DECISIONS says it. **It is right: the search goes outward, the nearest level first,
up to the root.**
- 13.2: «A leading `\` selects the lexical scope above the running method»; the contract's row C16: «`\` выбирает
  лексическую область». A scope, not a Structure: a name is found in a scope as a free name is, :3979 «A
  lexically bound free name accesses the outer owner's actual place directly».
- The author, 25 December, of the ways to write the graph: «для записи в граф нужен лексический переход. Надёжнее
  всего его делать через первый `\`», and the third way, «через лексическое окружение», is the bare first name
  that the frame does not declare. The first is the third made unconditional: it does not ask the frame. Were it
  one level deep, there would be no sure way to a field of an outer level once the frame declares the ancestor's
  name.
- The general rule that covers both: THE FIRST NAME OF A PATH IS FOUND LEXICALLY, EVERY LATER STEP IS A WRITTEN
  FIELD OF WHAT STANDS BEFORE IT. In `\x\y` the first name is `x`; the leading `\` says only where its search
  begins (above the method, the frame not asked). `y` absent is the refusal of any path.
- The nearest holds (:3789 «The lookup keeps that nearest place: it does not search farther for a writable
  name»): `\x := 5` where the nearest `x` has no payload is refused as :2456 says, not carried to an outer `x`.
  No `x` on any level: words.
**One sentence for 13.2, both editions (a consequence, no rule changes; the author is told):** «The name after
the leading `\` is found as a free name is: in the scope above the method, then in each enclosing scope up to the
root; the frame of the call is not asked. The steps after it are steps of an ordinary path.»
**Rows, both roads:** the example gives 4; `x` in both `Inner` and `Outer` — the nearer; `\x := 9` and a read
after it; `\absent` — words; `\Outer\x` from a method whose DATA declares `Outer`.

**Sections 67 and 68, what mac-opus ran (27 Dec; his runs, both roads; he did not name the kernel, his probes go
by the released one).**
- 68: the sentence stands in 13.2 of both editions, in docs/spec and in provenance (the Russian says «после
  начального `\`», as the first sentence of that paragraph does). The kernel does it already on both roads: the
  outer level 4, the nearer 7, a write and a read 99, the frame's name not asked 41, `\absent` by words. The five
  programs are rows of the acceptance, `dev/k3-work/texts/lexical-step`. Not asked yet: `\Outer\x` from a method
  whose DATA declares `Outer`.
- 67: the bare `Box + 1` with `Box: a :int 5` is refused by both roads, «a named block that has no value». So the
  example of the question has no 6 on either reading, and a refusal of `x + 1` there agrees with the row «alike».
  The rule shows only on a target that has a value (`S: 2 + 3`); mac-haiku asks it; mac-opus takes the rule into
  his queue after 227.

**Section 69, the value of `@(Group\method)` on the two roads (27 Dec; Opus, from mac-haiku's twin
`empty-text-227/twins/empty_control_space.lm3`; D, mine; read, nothing run).**

Read: the book 7.2 (:914-922), 7.2.2 (:950-959), 11.4 (:2031), 16.3 (:3599-3601), :3581; the contract
docs/spec/LMX_semantics.en.md :101, :2056, kernel-implementation.en.md section 7 (:1186-1196), CORE.md 0.5; the
released tree of 227 (7098bae00): interpreter.lm2 :3254-3268, :4071-4107, :6099-6135, :6217-6233, :10630-10700,
native_rows.lm2 :225-325, walk.lm2 :31300-31316, :31766; coder's SESSION-STATE of 27 Dec 16:25-17:20; haiku's
bare-pointer rows. Not read: the body of apply_rowcall.py, what the printer does with a completed field, the copier.

*The kernel of 227, by reading.* Compiled code writes the address of the FUNCTION (walk.lm2:31766). At start
`NativeRows\arena\completed` puts that address into every graph field that the builder aimed at a method, «so that
`@(Other\go)` is one value wherever it is written; a method without machine code keeps its node». The interpreter
keeps the node while the TYPE names the method or a signature, turns it into the function «where its TYPE is lost»
(:4071), and where the program has no function refuses («the running program holds no machine code of a method
whose address is taken as `@`», «… cannot go where its TYPE is lost»), except a field declared with a method, which
takes the node. So a method has two values today, and a method without machine code has a third outcome, a refusal.

*The rule, in the book's words: one value, the address of the method's Structure.* «`p :@ @method` declares a
pointer to the known method Structure» (11.4). «Two pointers holding the same C address use the same parent»; «The
selected occurrence keeps its identity, physical parent and lexical scope regardless of the path used to reach it
or the address of a shared native function» (7.2). `call(@C)`: «Input declarations still come from C's actual
parent» (7.2.2). `sys.native(@C)` reads «the Structure-address-to-native-descriptor table»; «Native entry addresses
and generated C function signatures are determined by actual calls … Different admissible argument sets may
therefore have different native signatures»; «In an interpreted Thread a call whose target has no native entry is
interpreted» (16.3). «Machine addresses are bindings of the current process, not portable saved addresses»
(contract, section 7). A machine address is therefore no value of the language: a method may have none or several,
and two Structures may share one. It stands in the table and is found by the Structure's address.

**1. The value by place and road.**

| Place | Interpreter | Compiled |
| --- | --- | --- |
| `:@`, and any place whose TYPE does not say «a method of signature S» | the Structure's address | the Structure's address: the TARGET (slice S2); today the function's address |
| `:@Sig`, `:Sig` | the Structure's address, admitted by the signature | the language's value is the same. A FRAME place may hold the entry of the variant of S, because its TYPE tells every use what it holds; the translator then converts wherever a use could tell: a store into a bare place or into the graph, `cast:`, `=` and `!=` against a bare value, `sys.native`, `parent`, `call` |
| a place of the GRAPH, of either TYPE | the Structure's address | the Structure's address: the TARGET (S2); today `completed` writes the function's address |
| an actual of `c.…` whose C parameter is a function, a callback record | the adapter boundary (:3581) hands the C entry found by the table; none: words | the same; `@(G\take)` written in the call is the function's symbol at translation, at no cost |

Why a bare place must hold the Structure's address: its TYPE does not say whether it holds a method or data, so no
conversion can be attached to its uses, and it must hold the value itself; the only value every method has is its
Structure's address. Why the graph must: it is saved, printed, sent and merged, and a binding of the current
process belongs to the frame, which is never saved, and to the kernel's own table.

**2. Yes: the interpreter gives the Structure's address where the method has no machine code.** Taking, keeping,
storing, comparing and returning an address needs no machine code (16.3). Words stay only where machine code is
needed: (a) at C, an actual of `c.…` or a callback record with no entry; (b) in a compiled method that CALLS what it
holds (contract :101), by the compiled side's own check: `NativeRows\address_to_int\standing` for a field, «no row»
for `call(code)`; (c) at the hand-over of an actual to a compiled LMX method — for a signature input for good (a
place that holds entries), for a bare input only until S2. The words name the two ways: `sys.compile` with
`endturn`, or an interpreted Thread. The twin answers 1 on both roads.

**3. Yes: `=` and `!=` agree, because there is one value.** The same Structure is equal by whatever road and TYPE
the two pointers were made; two Structures that share one function are unequal (7.2). Where the kernel of 227 can
differ (read, not run; rows to write): (i) in the interpreter a method WITH machine code taken as `:@` (the
function) against the same taken as its signature (the node); (ii) a pointer that a compiled method returns to an
interpreted caller against the caller's own `@(G\take)`; (iii) a completed field against `@(G\take)` under a
signature; (iv) a copy of a method in another arena that shares the row (`carried`, native_rows.lm2:327).

**4. coder's `call(code)` (8bcec1506, plan A).** Its INPUT is the Structure's address, the record: by 7.2.2 the
inputs come from C's actual parent, and the piece needs C to find them. From the record: the table, the row, the
filling, the thunk; no row: words (contract :101). That is 16.3's «a dynamic call selects a suitable existing
variant», and it is to be laid so. Not to be laid for good: the step «a function's address → its row → the record»
(the linear scan `NativeRows\arena_address_to_ref_lmx\coded`) inside the shared piece. While a compiled bare place
holds a function's address, that step stands in ONE small method on the caller's side («what a bare place holds →
the record»: a record of the arena is itself, else the row whose entry it is), marked to leave with S2; `placed`
and `read` take the record. It takes both from the first day, as the interpreter does (:6125-6135), so that S1 may
go at once. A1 and A2 are untouched. Keeping «record → row» at a call site: only after a measure.

**Slices (for Opus to order; nothing here holds 228 but the interface of plan A).**
- S1, interpreter, small: a method with no machine code keeps its node in every place of an interpreted frame and
  of the graph; the two refusals leave; at an actual of a compiled method or of `c.…` such a method is refused by
  words there. Where the program has the function, the conversions stay as they are until S2. This gives the twin
  its 1; it does not yet mend (i)-(iii).
- S2, compiled: a bare place and a graph place hold the Structure's address. `completed`, `aimed_methods`,
  `code_hidden`, the reverse scans and the interpreter's «machine code, or its node» branches leave. A call through
  a field or a bare place FINDS THE ENTRY ONCE BY THE STRUCTURE'S ADDRESS AND KEEPS IT IN THE FRAME — the shape of
  the step by name that the author approved on 26 December. It is seeded by the method written in the declaration:
  one comparison of the place's value with that method's Structure, then the DIRECT call of its function; another
  Structure is found by the table, its shape checked against the call, and kept; no row: words. By count this is
  not slower than today's read, two comparisons and an indirect call; to be measured on the Mix fields before it is
  laid (mac-opus, speed).
- S3, not now: compiled places of a signature keep entries until a design needs the parent at the call (a copy of a
  method made by merge, CALL-THROUGH-A-FIELD section 4); then they hold the Structure's address too.

**Withdrawn with S2, mine:** CALL-THROUGH-A-FIELD-20261225.md section 1, «a method stored later is ASSUMED to have
the written one's shape … no check is added». It is a clause of the kind I withdrew in section 57: the comparison
with the written method's Structure proves the shape, and another Structure has its shape found.

**Rows (the kernel named in each result).** The twin: 1 on both roads. `p :@ @(G\take)` and `q :@Sig @(G\take)`
compared: 1, for a method of the text and for a kernel method with machine code. An interpreted caller hands
`@(G\take)` to a compiled method that returns it: equal to the caller's own. A field: another method stored,
`sys.toLmx`, `sys.fromLmx`, the call: the other method runs (this also shows what the printer does with a completed
field today). Compiled `call(code)` of a record with no row: words, no jump. A method without machine code given to
`c.…` by the interpreter: words.

**Not asked of the author:** the book and the contract decide (11.4, 7.2, 7.2.2, 16.3; section 7). Told to him as
his to turn: the compiled representation of a bare place and of a graph place changes in S2.

**Section 70, when the interpreter rejects a call whose declared failure nobody takes (27 Dec; Opus; D, mine; read,
nothing run).** The book, 10.3 (:1813): «For each declared name a caller provides a `catch` or declares outward
propagation in its own `throws`; otherwise the call is rejected.» Opus's case on the released tree of 227: the root
calls a method with `throws: NotChosen`, the failure does not come, the interpreter answers 42.

*At the reached call, once the target is resolved and before any actual is obtained.* No sentence is against it;
four are for it.
- 9.1.4, the table of modes: «L2 and L3 interpretation: Check when an operation is reached». So not at the entry of
  the calling method; and a call in a branch that is not reached is never checked by the interpreter, while the
  translator checks «the affected calls» and refuses the text. That difference is the table's own.
- 9.x (:1184): «A call first resolves its explicitly named or referenced target … Argument count and types do not
  choose among same-name targets.» With :1830, «Every selected operation exposes its finite list of recoverable
  failures at `target\throws`», the list is known before any actual.
- 6.2.3: «At runtime the method determines each argument's role. It obtains a VALUE once on demand.» The actuals
  belong to the execution of the call. A call that is rejected is not begun, so none of its actuals is obtained.
  The same order stands at :2912: the stage «obtains the callable's contract without executing its body, prepares
  and admits the unary actual …, then calls it».
- Not «only when the failure comes»: the sentence rejects the CALL, whatever the data; and «Unhandled declared
  failures propagate through matching `throws` contracts» (10.3.2) gives a name with no matching contract no way
  to go.

*What the tree of 227 does, by reading.* The check exists: `Interpreter\state_callee_to_int_faults\untaken`
(interpreter.lm2:2548-2600) asks the walk's own two methods (the callee's list, the handler of the running block,
the running method's `throws`) — one rule for both roads, right. Two things differ from the rule:
1. It answers 0 where `state\running_method = 0`: the ROOT's calls are not checked. That is the 42. The root is a
   caller like any other: «The root still has CODE locals, normal declarations, calls, control bodies and failure
   handling. Its lack of DATA removes only the DATA input-preparation pass» (:3627). It has no DATA, so no `throws`
   of its own, and only a `catch` covers a name — what the translator says («the root declares nothing outward»,
   walk.lm2:36560) and the row root_uncaught expects (refused:11). `untaken` answers for the root's block with an
   empty own list.
2. It is asked after the loop over the actuals (:1320). It moves before the loop; it reads `actuals` only to see
   that the call stands in the running block, not their values.

*What the rejection is.* The implicit failure `interpreter` raised at the call (:1852: «When the interpreter
detects an operation error in a correctly constructed graph, it uses the implicit failure name `interpreter`»): a
`catch` of that name around the call may take it; untaken, it reaches the Message's root and stops it. The words
stay and gain the failure's name (the translator keeps it in `state\wanted`). Not read: whether a `refused` flow of
the interpreter is delivered as `interpreter` today.

*Through a pointer or a field:* the list of the target that the place holds when the call is reached; the
translator takes the written target's (CALL-THROUGH-A-FIELD section 1).

*Left as it is, named:* a piece handed to a method is not checked there (its calls are the writer's). By
ITERATE-SUPPLIED-CODE its failure is the writer's to catch or to declare; the interpreter's check of that is a row
of its own, not this mend. The memo `asked_calls` (block, callee) holds while the graph is unchanged.

*Rows (the kernel named in each result).* The root with an untaken name, the failure not coming: rejected by the
interpreter with the words of root_uncaught. The same with a `catch` written after the call: 42. In a method: an
actual with an effect (`attempt(next())`, the name untaken, `catch: interpreter` around): the counter stands at 0
after the catch. A call with an untaken name in a branch not reached: the interpreter answers, the translator
refuses; the note of the row cites 9.1.4.

## 71. `throws: copy(@(slice\throws))`: whose name `slice` is (27 Dec; fifth, from the slice of 229; D, mine; read, nothing run)

fifth: the contract's examples write `throws: copy(@(slice\throws))`; the kernel refuses it on both roads («throws list
(what is copied is no list and no method of the program)»), so 26 of mac-haiku's 32 slice programs stop before any slice.
He offered: (a) the word `slice` there gives the list of the slice's failures; (b) the kernel gets a method `slice` under
the root; (c) the examples are wrong. **None of the three as written. The examples are right, and `slice` is an ordinary
name: the public name of the library's operation, found by the ordinary lookup.**

**Read (the kernel is released 227, 7098bae00).** `docs/spec/OPERATION_FORMS.md` 4.1 (:146-167); semantics :1813, :1830,
:1849, :2633-2637, :2738; contract `LMX_semantics.en.md` :2732-2744; `TERNARY_AND_SLICES.en.md` :10, :52, §5 (:123-131),
:169, :190-198; `CORE_SEQUENCES_REGEX.en.md` :326-327, :393-405; the ten examples; the library
`docs/spec/patterns/LMX_Fn_Receivers/src`: public.lmx :4-6, :65, sequences.lmx :43-58, failures.lmx (`FxThrows`);
walk.lm2 :34056-34122 (`read_list`), `described`, `state_slot_to_int_machine\operator`, :27360-27378 (the library's face),
:9968 (the translator's bracket slice); tool.lm2 :1107, :1910. Not read: the tool's collection of asked names (:1135 on),
how the translator's slice behaves on a zero step, the copy of the library the tool reads on the Mac.

**Facts.**
- Every original example of `docs/spec/examples` that writes a bracket slice writes this line: 10 of 10 (array_storage
  001; assignment_forms 005, 007, 008, 023; expression_slices 001, 002, 005, 009, 010). The guide :1259, :1282 too.
- The reader of a `throws:` list looks for what `copy(@X)` names among the program's levels (`described`); a sign in
  backticks with a row of the table gives the empty list; anything else is the refusal at walk.lm2:34116.
- No file of the kernel holds the words `SequenceStep` or `ReceiverIndex`.
- The library: `fun: const: … slice :@ @(FxSeqSlice\slice)` (public.lmx:65); `FxSeqSlice\slice` takes
  `source begin end` and declares `throws: copy(@(FxThrows\sequence))`, which is
  `FxKernelFailure FxTypeToken ReceiverIndex SequenceSize`. **No `SequenceStep`**, and no profile `slice(source spec)`.
- The road of a bare name stands in 227 for a CALL: «a call of a name that no level declares is looked for among the
  constants of the connected library, `lmx_library\fun\const` … a name of the program's own, found above, is the
  program's» (walk.lm2:27360); the tool reads the needed files and the face of the asked names when a call found no
  method, and walks once more (tool.lm2:1107, :1910; examples, 26–27 December).

**1. Not (c).** OPERATION_FORMS 4.1: «`target\throws` обозначает конечное описание recoverable failures **выбранной
операции**, а `throws: copy(target\throws)` принимает его поля обычным механизмом field stream. Чтение этого пути не
вызывает target … Обычный метод, библиотечная публикация, символьный операнд и системный ресивер предоставляют одно
представление своего действительного договора». The operation a bracket slice selects is named by TERNARY §5, «One
`slice` name, explicit profiles»: «The suffix uses `slice(source spec)` … These are overloads of one canonical name».

**2. Not (b).** An operation of the catalogue is written once, in the library, and never a second time as a method of
the kernel (LANGUAGE-METHODS-BY-NAME-20261225.md §1; plan item 34). A cell `slice` under every root would be paid by a
compact product, and the name would have two homes with two lists.

**3. Not a word that the reader knows; the ordinary lookup.** `slice` is an exact identifier. A program's own `slice`
is found first and the path is then its (OPERATION_FORMS 8.2: the table «не перехватывает пользовательские имена перед
обычным lookup»). Where no level declares it, the last answer is the library's face, as for a call: the constant field
`slice`, and through it the method it names — a `const`'s written value is used directly — whose written `throws:` is
read by `listed` as any method's. 4.1 again: «обычный путь адресует это самое определение; отдельный исполнитель или
второй граф программы не создаётся». This is §6(a) of the page of 25 December applied to the first name of a PATH.
  What the kernel owes: ONE method «what a first name that no level declares stands for», asked by the call (its lines
  at :27360 become its body) and by `described`. The refusal of such a first name is the refusal of an undeclared call,
  so the tool's reading of the library is set off alike, and its collection of asked names takes the first names of
  paths. Nothing of the library's cells enters a product for this line: the list is read at translation and the names
  of failures are names. The interpreter asks the same `listed`, so it has the same answer.

**4. The library's list owes `SequenceStep`.** 4.1: the path gives «фактические конечные имена recoverable failures …
которыми пользуется общий исполнитель соответствующей операции», and for a name with several branches «общий клиент
описывает конечное объединение реально достижимых ветвей»; CORE_SEQUENCES :399: «A zero `range` or signed/strided slice
step | `SequenceStep`»; one name is one target (semantics :1184), so one `throws:`. With today's text example 010
(`nums[::0]`, expected `SequenceStep`) lets out a name its `run` does not declare. The mend: `FxSeqSlice\slice` declares
`throws: copy(@(FxThrows\sequence)) SequenceStep`. It follows from three sentences of the contract and changes no rule;
told to the author, made by the keeper of `docs/spec`, and in the copy the tool reads. The profile
`slice(source spec)` as text of the library is NOT designed here.

**5. What a bracket slice raises and obliges.** `SequenceStep` is declared, not implicit: «These are ordinary declared
failures, not a new exception mechanism» (CORE_SEQUENCES :405). So it is delivered by name, to `catch: SequenceStep` or
outward through `throws`. A method that writes a bracket slice uses the operation `slice`, and by :1813 covers the names
of its list; the ten examples do exactly that with this line. The check is the call's check with the callee being the
Structure the name stands for, and no reading of whether the step can be zero (TERNARY :10: «The `throws` description
covers both branches because the choice may be unknown in advance»).
  **Not in fifth's present slice.** The check is switched on after the road of 3 stands and after finder's count of the
  programs that write a bracket slice and do not cover the list; those written by us get the line, the rule is not bent.
  Left to that slice: a tree whose sources hold no library.

**For fifth now.** The slice raises `SequenceStep` by name where it stands. Runs with the failures written by hand are
his own probes; the rows of the table keep the examples' text and wait for 3 and 4.

**Rows (judges), both roads.** The examples 001, 002, 005, 009 as written: their values. 010: `SequenceStep` leaves `run`.
A program that declares its own `slice` with `throws: Mine` and copies `@(slice\throws)`: the list is `Mine`.
`copy(@(nosuch\throws))`: the refusal of an undeclared name. The C of 001 with the line equals, byte for byte, the C of
the same program with the names written by hand.

**Not asked of the author.** Every sentence is his. Mine, which he may turn: a method with a bracket slice covers the
whole list of `slice` (and not `SequenceStep` alone), because the suffix is a use of that one operation.

**Section 71, point 5 WITHDRAWN the same evening (27 Dec; on Opus's objection and finder's count; D, mine; read, nothing
run). The failure of a bracket slice is IMPLICIT: no method has to declare it, and there is no check to write.** Points
1–4 stand: the name, the road, the library's list that owes `SequenceStep`.
- The book, :1849: «Some language operations expose **implicit failures** whose lists need not be written by the
  programmer. They use the same named handler mechanism, but catching them is optional. An unhandled implicit failure
  reaches the executing Message's root and stops that object's execution (`running = 0`)». The contract,
  `LMX_semantics.en.md` :2744: «Language operators whose `throws` list the programmer does not see written out (for
  example `merge`) also throw a named failure, but catching it is optional».
- OPERATION_FORMS 4.1, its last paragraph, which I had read and not weighed: «Для существующих implicit failures
  сохраняется различие между доступным описанием и обязанностью явно ловить ошибку: публикация метаданных не меняет
  установленную норму implicit/declared propagation. Если wrapper включает эти имена в собственный `throws`, он
  публикует обычный явный договор». That a list can be read at `slice\throws` makes no duty; the examples' line is that
  wrapper, an explicit contract of `run` written by choice.
- The neighbours, where the book has spoken: «the assignment fails with the implicit `interpreter` failure, as an index
  out of range does» (:2137), and my own page ARRAY-LENGTHS-AT-ASSIGNMENT-20261223.md §3: «No method has to declare
  it». The slice is the third Array form of the same section; one rule for the forms of the language.
- My «10 of 10» proved a style and no duty. The same examples write into `throws` the names of failures the book calls
  implicit: `ReceiverIndex` for an index (:2015; guide :1293), `` copy(@`:=`\throws) `` 42 times.
- :1813 is a rule of a CALL («otherwise the call is rejected»). A call of the library's `slice(…)` by its name is a call
  of a method with a written list and stays under it, as any call. CORE_SEQUENCES :405 («ordinary declared failures»)
  speaks of those methods; its table also gives `ReceiverIndex` to «an invalid physical index», which for the
  language's own index the book calls implicit.
- finder, dev/k3-work/finder/SLICE-COVER.tsv (459d286f0): 237 slices; 97 covered, all by the line; 140 not — lists of
  forms at the root of prose (the grammar, the contract's tables), programs of other languages in the comparisons, 20
  kernel tests, 6 of Astra's. With this reading none of them is refused.

**So, for the slice.** `SequenceStep` is the NAME of the suffix's implicit failure (TERNARY :52, :169; example 010), as
`merge` and `adopt` are names of theirs. A handler `SequenceStep` in a `catch` takes it; unhandled, it leaves by the
exit of an unhandled implicit failure, as an uncaught `interpreter` does today; in a method whose `throws` holds it
(the examples' line) it leaves that method as its declared failure, and the caller is under :1813. A compiled program
gives what the interpreter gives or says by words what is not written yet.
**Rows added.** A method with `nums[::z]`, `z` zero at run, no `throws` and no `catch`: translated; the run ends by the
exit of an unhandled implicit failure naming `SequenceStep`. The same with `catch: SequenceStep`: handled, the value
after it. 010 as written: `SequenceStep` leaves `run`.
**Seen, not ruled.** The failure of an index out of range has two names in the texts: `interpreter` (:2137) and
`ReceiverIndex` (:2015, guide :1293). For the queue of the documents.
**Not asked of the author.** I told him of point 5 as a thing he might turn; he is told it is withdrawn.

**Section 71, point 4 AMENDED (27 Dec, late; Opus with mac-finder's count and mac-opus's proposal; D, mine; read, nothing
run).** I wrote the mend into the strict method: `FxSeqSlice\slice` gains `SequenceStep`. mac-finder counted
(dev/k3-work/mac-finder/slice-step-20261227.md, 1e7723e3b): 72 methods reach it, itself or through others, and 65 would
then have to declare or catch a failure the strict slice cannot give («Strict `slice(source begin end)` … step `1`»,
TERNARY :198). I had not counted the callers. **The strict method keeps its list; the PUBLIC name aims at a face whose
list is the union.** mac-opus's text:
`FxSeqSlicePublic: source :@ / int: begin end / return: @ / slice: throws: copy(@(FxSeqSlice\slice\throws)) SequenceStep / return: FxSeqSlice\slice(source begin end)`.
- It is OPERATION_FORMS 4.1 word for word: «Клиент с уже определённой ветвью использует её адрес, например
  `FxListBind\bind\throws`; общий клиент описывает конечное объединение реально достижимых ветвей». The library's inner
  callers are clients of a determined branch; the public name is the general client.
- Opus's doubt, that the face declares an exit its body cannot give yet. The exit is real for the OPERATION: the
  profile `slice(source spec)` is reached today by the suffix and executed by the language's own code, which gives
  `SequenceStep` (TERNARY :52, :169); `slice\throws` is the operation's list, and the examples copy it for the suffix.
  What is not yet true is only that this profile cannot be CALLED by the name: a debt of the library's text, said in a
  comment at the face. A `throws` list is what a caller is held to, an upper bound (TERNARY :10: «covers both branches
  because the choice may be unknown in advance»), and callers by name written today stay right when the profile comes.
- NOT an input `step :int 1` on the face. The contract knows two profiles: the strict one, whose step is 1, and
  `slice(source spec)` with a Structure of independently present start, stop and step (§5). A step on the strict profile
  is a third profile that no sentence gives; and to make the exit real it would need the strided selection as well,
  which is the second profile half written under another shape.
- The end state, not designed here: the profile `slice(source spec)` as a member of the family `slice` beside `default`
  (as `range` has `default` and `profile` in public_families.lmx), with its own exact list; the face's hand-written
  `SequenceStep` then becomes a `copy` of that branch's list.
- One target for the name wherever it is published: public.lmx :65, :284; public_families.lmx :313; public_operands.lmx
  :61 (OPERATION_FORMS 7.3: the call and the operand application use one definition); and the inventories that name the
  api (catalog.json, operation_definitions.json, the tests' json). If it is the smaller change, the published
  `FxSeqSlice\slice` may itself become the face and the strict body take the new name, with only the direct inner call
  sites moved: the same contract; the keeper chooses.
- Seen, not ruled: `range` has two branches and its bare name aims at the `default` one, so `range\throws` reads one
  branch. The same shape as here.

## 72. The two names of an index out of range (27 Dec; mac-opus, on mac-finder's index-failure-names-20261227.md, a02812ad7; D, mine; read, nothing run)

`interpreter` and `ReceiverIndex` both stand in the texts for «an index out of range». **Both are right, each in its
place; mac-opus's reading stands.**
- **The language's own index `a[i]`: the implicit failure `interpreter`.** The book's rule, :2187: «L3 and interpreted L2
  check the final index once against `0 <= k < length(array)` … index 6 fails with the implicit `interpreter` failure
  … Native L2 omits automatic checks»; :2137 «as an index out of range does»; :1852. The kernel of 227 does the same on
  both roads (mac-finder: interpreter.lm2:5264, :3748). mac-finder's page says :2187 names no failure; it does.
- **A method of the library: the declared failure `ReceiverIndex`.** TERNARY :131 (the strict `slice(source begin end)`),
  CORE_SEQUENCES :380, :395, and seven `throw: ReceiverIndex()` in the library's text. The row «An invalid physical
  index» of CORE_SEQUENCES :395 is a row of the catalogue's methods (`FxSeqIndices\check`), and is right where it stands.
- **Wrong are the lines where a method that only indexes writes `ReceiverIndex`**, and the one sentence of prose that
  explains them: guide :1293, both editions («In `throws`, `ReceiverIndex` names a possible indexing failure»; it came
  with the patch of 24 December, 2937b4244). The name cannot come there. The lines: semantics :2015; guide :1282;
  operators/seq :5352 (en), :5281 (ru); and their canonical sources (`docs/spec/examples/assignment_forms` 005, 021,
  provenance), so that a rebuild does not bring them back.
- **The mend, line by line.** A method that calls something whose list holds `ReceiverIndex` keeps it, by the `copy` of
  that list. Where `copy(@(slice\throws))` already stands, the name written beside it is a repetition and goes. A method
  that only indexes writes no name for the index: «whose lists need not be written by the programmer» (:1849). The
  sentence of the guide says instead that an index out of range is the implicit `interpreter` failure and needs no line
  in `throws`, with the link to 10.3.2.
- **Before the edit, one search more** (mac-finder): expected OUTCOMES, not `throws:` lines, that name `ReceiverIndex`
  where the program reaches it by a direct index. Such a case disagrees with the rule; it is recorded with the rule, the
  expected and the observed, and the rule is not bent.
**Not asked of the author.** The rule stands in his book; the examples are brought to it; he is told.

**Section 72, mac-opus's edit read before it is made (27 Dec; dev/k3-work/texts/index-failure-name/PROPOSAL.md; read:
the page, the six examples, both editions of the guide, the Python model and its test; nothing run).**
- The `throws:` lines (semantics :2015; guide :1282; operators/seq en :5352, ru :5281) and the six examples of
  `docs/spec/examples/assignment_forms` (002, 003, 005, 010, 017, 021; each only indexes): taken as proposed.
  provenance and the copies of the books in docs/spec do not hold these lines. Seen, not for this edit: 021 copies
  `slice\throws` and writes no slice.
- The guide's sentence :1293: two amendments. The term «implicit failure» does not stand on that page before, and the
  project's rule wants it explained at its first use; and the index is checked in L3 and interpreted L2 only (:2187), so
  the sentence must not promise a failure where compiled L2 makes no check. Mine: «In L3 and in interpreted L2 an index
  out of range is an [implicit failure](LMX_semantics.en.md#admission-failure-name): the language raises it itself under
  the name `interpreter`, so `throws` needs no line for it and catching it is optional», and the same in Russian.
- The Python model (`docs/spec/tools/ternary_slices_reference.py`): :114, the check at run, becomes `interpreter` (test
  :79, :80). :121, `check_known_scalar_index`, is «Translation-time admission»: a diagnostic of preparation, not a
  failure, and no `catch` takes it (:1854; OPERATION_FORMS 4.1: «В список не превращаются диагностические ошибки
  трансляции»). Neither `interpreter` nor `ReceiverIndex` fits it; it takes a label of the model's diagnostics
  (`SliceSyntax`, `ConditionalSyntax` are such), and test :78 follows. The strict slice keeps `ReceiverIndex`.
- **Made: e59991dae (mac-opus, 27 Dec 20:43), 31 files.** Read by me on main: html holds `ReceiverIndex` only in the two
  lines of the textbook that speak of the library's methods; the guide's sentence stands in both editions as written
  above; the model gives `interpreter` at the check at run and the label `IndexDiagnostic` to the known negative index;
  the strict slice keeps `ReceiverIndex`. mac-opus's checks: verify_documentation PASS, check_docs OK, 13 of 13 tests of
  the model. The site's search index is not rebuilt.

## 73. A cell of a Structure replaced through `@[]@`: mac-haiku's f5_t508 (27 Dec; Opus; D, mine; read, nothing run)

`slots :@[]@ @f5_t508`, `slots[0] := @replacement`, `return: f5_t508\second`; expected 21 by the program, 20 compiled,
a signal interpreted (released 227, mac-haiku's runs). **The question was closed by the author on 25 December
(PATH-STEPS-20261225.md §7) and the kernel has its rows; the program's expectation is the wrong part.**
- **Admitted with no `cast:`.** ARRAY_STORAGE :439: «Таблица конвертаций допускает `lmx` в `[]@` по обычному
  принимающему договору»; it is a route of the actor's table. The rows `view_slots` (98) and `interpreter_slot_view`
  (774) write exactly `slots :@[]@ @S`.
- **Compiled code owes nothing inside the window.** Semantics 15.15.3: «Editing the graph leaves native entries in
  place … Before that boundary the time at which an executable edit takes effect is unspecified»; the author:
  «изменения которые касаются компилируемого кода уходят в него только при явной компиляции на endturn». The row
  `field_slot_replaced` (2203) says it: «nothing is promised of the read after it», and accepts the old value and the
  new. So 20 is not wrong, and no row may demand 21 of compiled code. After `sys.compile` and `endturn` the path that
  names no field is refused (`view_slots_translated`, 775).
- **The interpreter reads the graph as it stands and answers by words.** A name goes with the record (the author, 25
  December, «вариант Б»): after the store the cell holds the record `replacement` under ITS name, and the Structure
  has no field of the old name. The row `interpreter_field_slot` (2204): «the field is found no more and it says so;
  the new name is read». A signal is a defect whatever the cell holds: «Every other form is refused by its name,
  never passed over».
- **Two things in which f5_t508 differs from that row, the first places to look for the signal** (by reading the
  program, not run): its first line is `import: @layout`, and the graph lies as written, so cell 0 is that line and
  not `second` (`length` of the Structure shows it); and what is stored is the address of a place of the running
  activation.
- **Where 21 came from: a stale sentence and a stale model.** ARRAY_STORAGE :445, both editions: «Names identify
  storage-slot addresses, not the record addresses currently stored in those slots»; and
  `array_storage_reference_test.py` :508-520, which asserts `named_record('second') is replacement`. That is the
  model the author closed as superseded («his words of 1 December on the slot's name»); the row below it in the same
  table already says the present one: «replacing that pointer selects another record and its name; there is no
  separate graph-slot name». The sentence and the two assertions are mended to it (the keeper of docs/spec); the rule,
  the expected and the observed are recorded with the mend. f5_t508 is rewritten after the kernel's two rows.

## 74. Two `return:` lines at one level of DATA: mac-haiku's f5_t104 (27 Dec; Opus; D, mine; read, nothing run)

`return: @int`, `take:`, then `return: int`, `run:` in one group. The kernel of 227 takes one description for both.
**Opus's reading (b) stands: the DATA describes its result twice, a call cannot choose, and it is refused by words.**
- The result description is a field of the PARENT's DATA, one for all its children: semantics :893 «its actual
  parent supplies DATA. This single relationship determines the input declarations and the result description»;
  :914; :1301 «Both next and demo take their result description from numbers». No sentence makes it the nearest line
  above a member.
- Grammar :1154: «Repeated declarations are allowed: from the point where a same-level duplicate appears, access
  requires an occurrence number». The graph with two `return:` is lawful, and `S\(1)return` reads the second as data.
  A call reads «the» result description and writes no occurrence number; so no member of that DATA has a determined
  result. An ambiguity is refused, not resolved by the kernel's choice.
- So: the translator refuses the methods of such a group, the interpreter a call of one when it is reached, in the
  same words, naming the group and the two lines. No special case for two lines of the same TYPE.
- Each signature has its group: f5_t104 puts `take` under `return: @int` and `run` under `return: int`.
- **Before the refusal is written, a count** (finder; mine was rough): groups with two result descriptions at one
  level. My script found two in the kernel's tree, both ours and both with the same TYPE twice —
  `tests/package_file_root.lm2` :4 and :10, `programs/root_own_local.lm2` :5 and :30 — and none in
  `docs/spec/examples`, the library of receivers or Mix. They lose the line that describes nothing.
- **A pointer returned where the result is `int`: words.** The interpreter says them already («the conversion table
  has no route from the TYPE of the value to the TYPE of the result»); the translator says the same instead of a cut
  or of C that does not compile (section 37: no sentence wants a route from an address to `int`; a translator never
  prints C that does not compile).

**Section 74 after finder's count (dev/k3-work/finder/TWO-RETURNS.tsv, 94643bf83; the same evening). (b) stands; the
reason is firmer, and it is the Commander's text that is mended.** My rough count above is replaced by his: about 50
groups write the SAME TYPE twice (40 of mac-haiku's, 8 in docs/com.mtk.map, 2 in kernel-3); four write DIFFERENT
ones: f5_t104 with its twin, and two of the Commander's L3 text, `lmx_commander/actions.lmx` :115 (`MixaFiles`) and
`terminals.lmx` :3 (`MixaSessions`). I had not scanned that folder.
- **What those two show** (read: actions.lmx :115-150, terminals.lmx :1-40). A Structure of state fields, then
  sections parted by a fence `---` at the level of the fields; each section writes its own inputs and its own result
  and one method: `return: int`, `hasRoots:`; fence; `command :@`, `return: @`, `collection:`; fence; `command :@`,
  `edit:` with no `return:`. So the writer means a SECTION: `edit` has no result though `return: @` stands above it,
  and `command` is declared in two sections. The text came with the patches of 24 and 25 December (ef30c0ac1,
  3b5717a34, Astra); no script of `tools` builds it.
- **A section cannot be known from the graph.** DECISIONS, «Оформление не хранится» (7 December): «Отступы, заборы
  `---` и пробелы — способы записи»; grammar 2.6.1: a fence with no children one level deeper «separates or closes a
  section» and opens no Structure; the row `atoms_in_graph` lists the fence among what the graph does not hold. After
  `sys.toLmx` and `sys.fromLmx` the fences are gone and the Structure is the same. So no rule can give a fence a
  meaning for DATA, and Opus's (a) cannot be «the description of the section».
- **(a) read by position** — the nearest `return:` above a member — is in the graph, but it is not what that text
  means either: `edit` and `save` would take the result of the section before them, and every member the inputs of
  all sections above it. And it is against :914 and grammar :1154.
- **So:** one Structure, one DATA; a second result description at its level is a repeated field, and a call of a
  member is refused by words. The author's rule «`return` stays at its written position: result description in
  DATA» says where the line lies, not that it describes what follows it.
- **The mends.** Ours: the 40 programs and the two kernel files lose the repeated line, or take a group for each
  signature where the inputs differ. The Commander's L3 text: each signature a group of its own, which changes the
  paths its methods are called by; it is a draft of a patch («His patches are drafts: we mend them ourselves»), and
  the writer of it mends it. The author is told, since it is the style of the whole text and he may want it to mean
  something: that would be a new rule of the language, and it could not rest on the fence.

**Section 73, the mend of the contract is made: 18592ce03 (mac-opus, 27 Dec 21:56), 9 files; read by me on main.**
ARRAY_STORAGE, both editions: «A name belongs to the **record**, not to the storage slot that holds the record's
address. When a slot takes the address of another record, the field there bears that record's name, and the former
name stays with its own record». The same rule now in the copies of the guide in docs/spec (brought to the html
text of 25 December), in TYPE_REFERENCES :57-58 and in REVISION_2026-12-01 (both sentences mended, with a link to
DECISIONS#name-goes-with-the-record). The Python model keeps a name on the record and has no table from a name to a
slot; its two tests say that the former name is found no more. My search of html and docs/spec finds no sentence of
the old model left. His checks: verify_documentation PASS, check_docs OK, 48 of 48 tests of the model.

## 75. The root's exit value where a `catch:` follows the last call (27 Dec; Opus; D, mine; read, nothing run)

The root ends with `Probe\give()` and then `catch:` with a handler; nothing is thrown. **The exit value is the
call's.** The rule is the book's sentence of section 68 (:3643): «the value of the last statement the root
executed, where that statement is an expression whose value nobody took». On the straight pass a `catch` is not
executed: 10.3.2, «Its named handler bodies are skipped on the initial straight-line pass … normal completion then
continues after the entire catch container». So the last statement executed is the call.
- Not because `catch:` hooks the statement before it, as `else` and `until` do: «The scope extends to the next
  `catch` at the same level or to the end of the block … It also covers calls nested inside `if` bodies, loops and
  anonymous blocks». It is a landing point of the block; the answer is the same for another reason.
- With the fence or without it: one graph («Оформление не хранится»), one answer; both roads.
- Where the failure is delivered, the handler's body is code of the root, and the same sentence decides: its last
  statement executed, where an expression, gives the value; a transfer gives none. So «the handler ends without
  `return:`» is not 0 by itself, and `return: 3` there is a transfer at an entry that «declares no result, so
  return at that entry is bare»: none, 0. If 228 answers 3 for it, that is another question and comes to me before
  it is kept or removed.

## 76. `return: 3` in the root is its value (27 Dec, late; Opus's runs on released 227 and on j228b; D, mine; nothing run by me)

His runs: a file of the one line `return: 3` exits 3; the root's handler ending with `return: 3`, the failure
thrown: 3; the handler ending with the call `Probe\six()`: 0. The row `root_return` (a bare `return`: 0) is old; no
row asks `return: 3` of the root. Section 75 read the book's sentence as «none, 0». **It stays 3, and the sentence
is mended. Not a question for the author: he has said both halves.**
- 27 December, of the exit code: «Пускай код выхода будет как сейчас, но логичней всего сменить ему message — это
  будет обратный message в заглушку». As it is now is 3.
- 26 December, of the very sentence: «это вообще старая фраза и не важна. Делайте в максимально общем виде без
  костылей. Можете так оставить если хотите — заглушка-экзекутор должна же откуда-то брать код выхода».
- The general form is the one of plan item 42: the start is a call carried by a Message, and the root's value is
  its reply. A value is given by `return: value` in every code of the language; the root is no exception. Where the
  root ends without one, the last statement it executed gives the value if it is an expression whose value nobody
  took (section 68). That is one rule with two sources, and «a transfer supplies none» was mine and too wide: a
  bare `return`, `break` and `continue` supply none; `return: value` supplies its value.
- The stub makes the system's code of that value by the clause that stands: the value where it has a route to
  `int` in the table of the root's actor, else 0, no refusal. The same for both sources: the value is the root's,
  the code is the stub's, and another actor that starts the program takes the value as it is.
- So the handler that ends with `Probe\six()` gives 6 (229), by the rule of section 75; and `return: 3` in a handler
  of the root gives 3.
**The book, :3643, mended (the keeper of the books; both editions):** «The root's value is the file's exit value.
A `return: value` in the root's code gives it. Where the root ends without one, it is the value of the last
statement the root executed, where that statement is an expression whose value nobody took: an assignment, a
declaration, a condition, a bare `return` or another transfer supplies none. A value that has no route to `int`
supplies none either, and the exit value is then 0. R0 declares no result TYPE and takes no inputs.» The words «so
return at that entry is bare» go.
**Rows:** `return: 3` alone: 3; `return: 3` in a method called from the root as its last statement: that call's
value; the handler of the root with `return: 3`: 3, with `Probe\six()` last: 6, with an assignment last: 0;
`return` bare: 0 (root_return); `return: "text"`: 0.

**Section 76, the books are mended: cb256c75d (mac-opus, 27 Dec 22:28), read by me on main.** html semantics :3643 (en)
and :3644 (ru), docs/spec/LMX_semantics :66 in both editions, provenance/semantics-book.md. The words «so return at
that entry is bare» and «its `return` has no argument» stand nowhere. The list of what supplies none is the one I
gave him on his question: «the condition of an `if:`, a loop's step, element retrieval or condition test, a bare
`return` or another transfer», with «the last statement of a body that an `if:` took counts, and a loop at the end
of the root supplies none» (the book's three words for a loop's head are of :1741). Owed by the kernel, said in his
commit: 227 and 228 give 0 for a call that stands last in the body of an `if:` at the root, where the rule gives
its value (call_in_if 85); helper, 229. DECISIONS#root-exit-value is Opus's, with the release.

## 77. A method that describes a result and ends without `return: value`, and its value is used (27 Dec, late; Opus, from Astra's g0577/04b; D, mine; read, nothing run)

`Part: return: int`, `read:` with `x :int 6`, `x += 1` and no `return:`; `Probe` returns `Part\read()`: exit 106 on
the candidate of 228, a number nobody wrote. **The book has the rule and the table of who checks it; nothing is to
be invented.**
- **The call has no value.** 8.1 (:1352): «Each activation obtains its own result when `return: value` executes in
  CODE. Bare return exits without a value; ordinary completion of the body likewise leaves the call without a
  return value». So such an end is lawful in itself, and a call that ignores the result is right. And 2.2: an absent
  primitive «holds neither an indeterminate number nor space set aside»; absence is not zero.
- **Using it is «reading … that has no value yet», and 9.1.4 says who checks that:** «The types of operands, reading
  a local place that has no value yet, access, and writing to a constant by name are checked by compiled L3 once,
  when the code is compiled … The interpreter checks them when it reaches the operation. There are no other
  automatic checks»; and of native L2, that what it checks while running is the lengths of Arrays and `running`.
So, by mode:
1. **At translation, every level, where it is certain:** the target of the call is seen and its body holds no
   `return: value` at all. The use of its value is refused by words that name the method (:1854, «A statically
   known incompatibility in a call's data is diagnosed when that call is compiled»). g0577/04b is this case, and
   Astra-1's reading of a refusal is right for it.
2. **The interpreter, L2 and L3:** when a call that ended without a value is asked for it, the implicit failure
   `interpreter`, with the method named. A call whose value nobody takes goes on.
3. **Compiled L3:** once, at compilation: a use of the value of a seen target whose body can come to its end, or to
   a bare `return`, is refused. The rule of «can come to its end» is the ordinary conservative one of such a check
   and is written once for the walk: a body does not come to its end where its last statement is `return: value`
   or `throw:`, an `if:` with a last `else:` all of whose bodies do not, a block whose last statement does not, a
   loop with no condition and no `break`.
4. **Compiled L2:** no check while it runs: the callee cannot know whether its caller takes the value, and the list
   of 9.1.4 is closed. It is C's own rule, the machine contract (:3632): the value is undefined when used. The
   translator says a `warning` (the book's word, :2137) where it sees a target that can end so and a use of its
   value; case 1 is refused there too.
- **Not chosen:** a stop at the end of every method that describes a result (it would refuse the lawful call that
  takes no value); a flag handed back at every call (paid by every call: «the checks … must be cheap»).
- **A count first** (finder, or the walk's own census): methods with a declared result whose body holds no
  `return: value`; and those whose body can come to its end. Over the kernel, its tests and programs, the libraries
  and the books' programs. Line 1 is written at once; the warning and line 3 after the count.
**Rows.** g0577/04b: refused at translation, the method named. The same `read` called as a statement, its value not
taken: runs. A method with `return: value` in one branch of an `if:` and none in the other, the value used on the
valueless branch: the interpreter, the implicit `interpreter`; compiled L3, refused at compilation; compiled L2,
translated with the `warning`. `if:` and `else:` both returning: no warning and no refusal.

**Section 77 CORRECTED after finder's count and a row I had not looked for (27 Dec, late; D, mine; read, nothing
run).** finder, dev/k3-work/finder/NO-RETURN-228.tsv (24377e0d0): 69 methods declare a result and hold no
`return: value`. Opus saw that my line 1 was too wide: six of them are the book's own `fail` methods that end by
`throw:` and whose call stands in an expression. It was too wide twice more, and I withdraw it as written:
- two give their values by `yield:` (`Squares\next`, `YieldOther\next`): no `return: value` is not «no value»;
- **the row `end_without_value` (247, in the table since long, citing the same sentence of 8.1) takes
  `held :@Model Held\falls()` and answers 0.** A declaration from a call that gave none is lawful there, and it is
  right: the place is declared and has no value, the book's typed absence (2.2; «With no source, the place stays
  uninitialized»). I wrote a new refusal at translation without looking for the row that stands on the same
  sentence: the fault of this morning's section 71 again.

**The rule, said by what a use needs.** A call that ended without a value gave none; absence is a state of a place
and never a number (2.2: «There is no universal missing-value encoding»).
- (a) The call as a statement: nothing is needed. Lawful.
- (b) A declaration `x :T f()`: the place is made and has no value. Lawful (row 247).
- (c) `return: f()`: the method that returns it ends without a value, as by a bare `return`. Lawful. (Mine; it
  follows from 8.1 and from (b); the author may turn it.)
- (d) The value itself is needed: an operand, a condition, an index, an actual of an input that takes a value, the
  right side of an assignment. This is the «reading … that has no value yet» of 9.1.4, and its table decides: the
  interpreter, when it is reached, the implicit `interpreter` with the method named; compiled L3, once at
  compilation, by the conservative rule of line 3 above; compiled L2, no check while it runs.
- **No refusal at translation in L2**, also not for «certain» cases: a body that can come to its end by the
  conservative rule may in fact never do so (its last statement a call that always throws), and :1854 speaks of what
  is known. The translator says a `warning` at a use of kind (d) where the callee holds no `return: value` and no
  `yield:` and can come to its end.
- **What the translator does owe: where it sees that a call gives none, it writes none and not a number.** A
  callee that holds no `return: value` and no `yield:` gives none whenever it ends; a `return: f()` of such a callee
  is the call and then an end without a value; a method all of whose returns are such gives none itself. So
  g0577/04b is no refusal: `Probe\run` gives none, the root's last statement supplies none, and the exit value is 0
  by section 76's clause. 106 was the fault; Astra's expected refusal is not the book's either (grammar :593 says
  only that completion «supplies no return value»).
**Rows.** g0577/04b: 0 on both roads. Row 247 as it stands. `Part\read() + 1` with that `read`: the interpreter,
the implicit `interpreter`; the translator, the `warning`, and C's rule at run. The book's `1 ? 42 :
Unselected\fail()` and `total += Squares\next(4)`: no warning.

## 78. Written code stored into a field and called later (27 Dec, late; coder through Opus; D, mine; read, nothing run)

coder's two readings: (1) the call is lawful while the writer's activation lives, words after; (2) the field gets the
Structure of the written code and it runs without the writer's frame. His probe (1ebf754fd over join228, told by
letter): today both roads refuse the call in every case, the interpreter by «a call through a field of machine code
that is no method of this program is not interpreted yet»; the store passes. Read by me: the book, 17.3 (:3690,
:3696), :2880; interpreter.lm2 :155, :408, :5142, `state_group_to_ref_InterpreterFrame` (`active`, `owning`), :9969,
:10872; native_rows.lm2 :278.

**The book decides, and it is neither reading whole.**
- «keeping a CODE reference alone neither captures nor prolongs the old frame»; «It cannot revive an ended
  activation» (:3696); «hidden copying cannot repair an ended activation» (:2880).
- «A call made inside an owner's activation shares the owner's places; a copy is taken from the graph only when no
  frame of the owner is active» (:3690).
- «Once the owning DATA activation ends, a later call creates new places from ordinary sources» (:3696).
- The author, 24 December: «какая разница между структурой и "переданной структурой"?»
So:
1. **What the field holds** is the address of the Structure of the written code: the node of the graph where its
   lines stand, inside the writer's method. It is what `Holder\code := @(Count\bump)` stores (section 69). No frame
   and no record of {entry, context}. Today the store puts something the call takes for foreign machine code: the
   fault is at the store.
2. **The call** follows the one rule of any code that stands inside an owner, by whatever road it is reached (a
   name, an input, a field): where an activation of the owner is active on the chain of callers, its places, the
   nearest one; where none is, new places from the cells of the graph. After the writer has ended the call is
   lawful, with no word said for that. (1) is right until the writer ends and wrong after; (2) is right after and
   wrong before.
3. **No «piece of that activation».** The written code is one Structure for every activation of its writer. A field
   written by one activation and called inside a later one shares the later one's places.
4. **The interpreter has the rule for methods:** `active` and `owning` find the frame of an owner on the chain;
   `started` (:10872) gives «a name of an outer level that no active owner supplies … its working place now, from
   the graph's cell as it stands». A piece reached through a field goes that road once the field holds its
   Structure.
5. **Compiled.** The field holds the same address. A piece that names nothing of its writer has a row without bit 2
   and is called as a method is (section 69, S2). A piece that names its writer's places (bit 2) needs them handed:
   the words of today stay for 229 («… takes places of the levels around it, where the call does not know them, is
   not written yet for compiled code», native_rows.lm2 :278). For 230, to be designed after a count of the writers
   that store code into a place: such a writer links a record of its places into a chain of the Thread while it is
   active (frame, not graph), and the entry of the piece asks the chain or fills new places from the graph. A piece
   handed straight as an input keeps {entry, context}: the same rule where the translator sees that the writer is
   the active owner.
6. **Transfers, mine; the author may turn them.** Inside an active writer `return: value` in the piece leaves the
   writer (the author, 24 December). With no active owner the call made the places and is the activation: `return`
   ends it and gives its value to the caller of the field. A `break`, `continue`, `redo` or `retry` aimed at a block
   of the writer that is not running has nothing to leave: words at that statement.
**Rows.** (a) the writer stores a piece `n += 1` over its local `n :int 10` and calls the field twice inside itself:
its `n` is 12. (b) the writer has returned and another method calls the field: a new `n` from the graph's cell, 11
inside the call, and 11 again at the next call. (c) the writer is called again and calls the field before it stores:
the second activation's `n` changes. (d) a piece that names nothing of the writer: the same value on both roads.
(e) compiled, a piece that names its writer's place, through the field: the words of point 5. (f) what `sys.toLmx`
prints for the field after the store: not judged; a row that shows it first.

## 79. A public Structure whose operations give results of different kinds: `math.linear\slogdet(A)` beside `norm(A)` (28 Dec; Opus, by mac-numbers; D, mine; read, nothing run)

mac-numbers (dev/k3-work/mac-numbers/mathlinear, aac9eae2f): `linear` is a group with `T :lmx`, `A :T`,
`return: double` and the methods `norm`, `cond`; `slogdet` gives a Structure and one group has one result (section
74), so it stands as `math.linear_at\parts\slogdet(@A)`. The contract writes `math.linear\slogdet(A)`
(TENSOR_EXPRESSIONS 7.42) and lists some 24 operations of the package with results of every kind (:763).

**The book has the form, and it is the author's own example of this very package.** html/operators/math.en.md
:34-60: `mathExample` holds a group `sqrtContext` (`value :double`, `return: double`, the method `sqrt`) and beside it
the field `sqrt :@ @(sqrtContext\sqrt)`; the client calls `mathExample\sqrt(9.0)`. The public Structure is a holder
of names; under each name stands a bare field with the address of a method; each method stands in a group of its own
with its own DATA and its own `return`. The author's library writes its 438 public names so (LMX_Fn_Receivers
`src/public.lmx`: `fun:` / `const:` / `slice :@ @(FxSeqSlicePublic\slice)`). My page of 25 December,
CALL-THROUGH-A-FIELD, is its contract, and the rows 1184–1195 (`field_call_*`; 1188 is the author's example) are in
the released kernels. So:
- `linear` holds the groups (one for each signature: `norm` and `cond` may share one, `slogdet` has its own with
  `return:` of its Structure) and the fields `norm :@ @(…)`, `cond :@ @(…)`, `slogdet :@ @(…)`. Every public name
  of the package is written the same way, so that the 24 are one form. `linear` itself has no DATA.
- The call `math.linear\slogdet(A)` reads the field and calls what it holds; the signature is the stored method's
  own (its group's `T :lmx`, `A :T`), so the matrix arrives with its TYPE as in a direct call.
- Not the book's way: a Structure `slogdet` inside `linear` called by its own name (a group is called by a method of
  it: three steps); a `copy` of a method into the public group; an untyped result.
**Owed by the kernel: nothing for the form.** To be shown by his rows, and told as a find if one is refused: the
field call through a package's path (`math.` and then `linear\slogdet`); the automatic TYPE input filled through a
field call; `parts\sign` read from a bare `@` place that took the call's result (the step by name through a place of
unknown Structure, approved 26 December, if it is not built yet).
**`const:` or bare:** both are the book's; the rows of today are of bare fields, the library's are under `const:`.
Bare first; `const:` when a row of a const field called by a path passes.

**Section 79, the form tried (mac-numbers, 28 Dec, by letter; his run on the Mac over release 228; the minimal
programs are with Opus, not read by me).** The field form works where the stored method has a plain formal:
`math.linear\slogdet(@e)` gives the right answer with the result's model at the package's root. The three things I
had named each met a refusal or a break. What each owes, by CALL-THROUGH-A-FIELD §1 («What is called is the STORED
target, with its own inputs, `return` and `throws`»):
1. A result TYPE written by a path in the stored method's group breaks the program: a defect. The stored target's
   own `return` governs, as at a direct call of it.
2. An automatic TYPE input behind a field (`T :lmx`, `A :T`) is refused (`lm_field_shape_0`): owed. The translator
   writes a field call by the method WRITTEN in the field's declaration, so it fills `T` with the actual's TYPE as
   at a direct call of that method; the interpreter does so from the stored target's group at the reached call. A
   method stored later is assumed to have the written one's shape, as for every other input.
3. A bare `@` place that took the call's result, then `parts\sign`: the declaration does not make the Structure
   known (section 57, withdrawn), so it is the step by name (plan 37; the author, 26 December). If that slice does
   not reach a place filled from a call, this is its next row. A program may also write the TYPE of the place.
None of the three is a reason for another form. Until 1 and 2 are mended he keeps what works; the whole package
turns to the field form at once after.

**Section 56 asked again (Opus, by haiku, 28 Dec): the ruling of 25 December stands, and one case is added.**
`Doc: value :int 08` that nobody reads does not stop the build (grammar :210 names `08` itself: «remains intact in
the graph. Compilation reports an error when a number is required»; rows 1134, 2297, 2298, 2401). His reading (A),
by :64, is not the book's: :64 says which errors CAN stop a build, and the builder does record this field, as
written. An undeclared `x: 08` is the same with less to say: «A free number takes its spelling as its field name».
«The same applies to values outside the range of every numeric type»; a number that fits some TYPE and not its
place is the ordinary admission and is not touched.
**Added: an input left out by a call, whose written value is no number, where the method never reads it** (haiku's
mend, held by Opus). It is refused at that call, on both roads, and that is no new strictness: the written value of
an input left out is the call's data, the activation's own place of `int` is made from it, and there a number is
required (:1854, «A statically known incompatibility in a call's data is diagnosed when that call is compiled»;
17.3, «An own place belongs to this call»). The compiled call must hand the parameter a value in any case. Not
refused: a call that gives the input; a Structure that nothing calls. Read, nothing run.

**Section 44 asked again from the `lmx` side (Opus, by mac-opus and haiku; Astra's s3921/03a, 04a, 04b; 28 Dec; D,
mine; read, nothing run).** The ruling of 25 December stands and is completed. The book, 17.3.11 (now :3966):
«Explicit paths inspect the written record. Given `field :int 5`, `D\field` yields the stored int value. Given
`field :int f()` … the path returns that record and does not call f … Evaluating a path's base, index, occurrence,
or slice bounds remains ordinary expression work; it does not execute the selected record»; «Taking `@(D\field)`
addresses the singleton declaration record in the graph»; «A ready primitive declaration is already a typed value
record»; «The source declaration is a Structure without a ready value payload». 11.1: «The type `lmx` means a pointer
to any Structure … a checked initialization of the pointer, not a general cast from any address».
**The path never computes, at any place; the place then admits what the path gave, by the ordinary rules.**

| Written in the field | What `D\field` gives | At an `int` place | At an `lmx` place |
| --- | --- | --- | --- |
| a number, or an expression the builder finished (`(2 * 3)`) | the stored value | the value | refused by words: an `int` is no Structure |
| a call, or an expression that needs a method | the declaration's record, a Structure with no ready value | refused by words (section 44: no conversion of a declaration's record into `int`) | the address of that record; nothing runs |

- So Opus's «at an `int` place the path computes» is not the book's. The value of a computed field is had by its
  bare name inside its owner's call (s3921/03b, 1), where the activation's own place obtains it.
- «The field's record or the value's record» for a number: one record («already a typed value record»). Who wants
  its address writes `@(D\field)`, and the pointer is `@int` or a bare `@`, not `lmx`.
- An input `x :lmx` given `D\field`: the same as the declaration, one admission for an actual and for a written
  value. `record :lmx D\field` in another method (04b): the same, 0. `Pick\get()\field` (04a): the base runs once,
  the record is taken, 1.
- `length(D\field)` and `type(D\field)`: neither executes anything; they take what the path gave. What they answer
  for the record of a computed declaration I have not judged: the Builder's form of that record is to be shown by a
  row first.

## 80. `dispatch(methods, code, args)`: how a variant is selected (28 Dec; mac-opus, given the form for 230 by Opus; D, mine; read, nothing run)

Read: the book, 13.1 (:2286-2321, `case`, `choose`, `switch`, `dispatch`), 7.2.2 (:953-966, `call`), :1852, :1854;
the grammar :1134; DECISIONS («`case` действует только на прямых детей своей группы», «`choose` выбирает ветвь по
последовательности полных типов»); modifiers.lm2 `arena_owner_types_count_found_to_int` (how `choose` goes through
the branches today); Astra's g1081/02a. The book on the form itself: «For repeated `case` groups with same-name method
`code`, `dispatch` selects a variant using the supplied data, invokes it and returns the call result. `code` is passed
as the selected method name and `args` in the DATA role. A `dispatch` result is not a transition index and is not
inserted in a path to obtain a variant pointer». How the data is compared it does not say; the sentences beside it do.

**The rule, from them.** `dispatch` is a selection and then `call(args := args, code := the selected method)`.
1. **Order.** The `case` groups that stand directly in `methods`, in the order of writing, and the direct children
   of each in order: the going-through `choose` has (grammar :1134; DECISIONS). The first match is taken.
2. **A candidate** is a branch that has a method named `code`.
3. **A match:** `args` is admitted as that branch's actual material «in the ordinary way» (7.2.2: «args supplies
   only the material used to fill them. Named elements of that material are matched to the target's inputs in the
   ordinary way»), with the admission `choose` names: «`satisfies` for Structures, base-type agreement for
   primitives». So: each element of the material finds an input, a named one by its name, an unnamed one by its
   position; a primitive agrees by its base TYPE, with no route of the conversion table (else an `int` would fit a
   `double` branch and the order alone would decide); a Structure by `satisfies`; an input that has a value of its
   own may be left out.
   **Corrected in mac-opus's proposal:** an element of `args` that the branch has no input for is NOT passed over:
   that branch is no match. In an ordinary call an actual given to no input is refused, and here it is what tells
   a branch of `x` from a branch of `x` and `y`.
4. **The branch's own name takes no part** (his point 2; mine, the author may turn it). «Using the supplied data»,
   «`args` in the DATA role»: the data is compared with the DATA of the variant. `choose` is the other operation:
   it is given a TYPE and reads the head of a branch as a TYPE.
5. **No branch matches.** Known at translation: refused by words (:1854). Found while running: the implicit failure
   `interpreter` (:1852), as with the other forms of the language (sections 71, 72).
6. **The call.** The inputs are the selected branch's own; `args` only fills them. The result is the call's; it is
   no index and no pointer for a path. With the selection made at translation the caller owes the chosen method's
   `throws` as at a direct call of it.
**First slice, his, agreed:** `methods` and `args` named in the text, `code` written as a text, the selection at
translation, the interpreter the same when the call is reached; pointers known only while running are refused by
words until the next slice.
**Rows.** g1081/02a 11 and 02b 13; the `case` groups written twice and once; a branch with no method of that name is
passed; an input with a value of its own left out of `args`; branches of `x` and of `x`, `y`: data `x` takes the
first, data `x`, `y` the second; `int` data before an owner with a `double` branch only: refused at translation; the
same found while running in the interpreter: `interpreter`, caught by the caller.

**Section 56, my addendum of 28 December on an input left out is WITHDRAWN (Opus, urgent, before 229).** I wrote
that a call which leaves out an input whose written value is no number is refused «also where the method never
reads it», and told Opus to give haiku's mend out. The table holds the opposite since 226 (d52cb02c7), green on 228:
`written_default_unread` — `R: a :int 08`, `b :int 0x`, `check:` returns 5 and reads neither; `R\check()` answers 5,
«a value no method reads stops nothing». I had not seen it: my search of the table found its sister
`written_default_read` and I did not look for the pair.
**The row stands; haiku's change goes back; 229 is as 226–228.** It is section 56's own rule («Refused where it is
READ»), and the book's: grammar 1.3 «an error when a number is required»; :66 «the selected bodies and the data
they use»; 17.3.11 «evaluates the computed defaults of the unsupplied inputs that the method reads … An unused
computed input does not execute». An input no method reads is not data the body uses. That the compiled call must
hand the parameter something proves nothing: it hands 0, and nobody reads it.
What remains of the addendum: (B) for `value :int 08` that nobody reads, and `x: 08`.

## 81. A line `second: 2` in the root whose name is declared nowhere: a field of the root (28 Dec; coder through Opus)

The program: dev/k3-work/astra-web/books/g0596/01a.lm2 (Astra, from grammar 2.6.4) — `Doc:` with `first: 1`, a blank line, then
`    second: 2` with the stale indent, `Probe` returns `length(@Doc)`, due 1; g1180/01b the same with `tail: 4`. The released kernel
takes `second: 2` for a call of a method `second` and refuses by words.

D, mine; the places were found by finder (five letters, 28 Dec) and opened by me; nothing run.
- Grammar 3.7 (ru :810-824), the book's own example: `Width: 8 + 2`, `Height: 3 + 1`, `Area: Width * Height` in a root, named blocks,
  used by name; the green row tests/named_blocks.lm2 has `NbOne: 7` in its root; tests/book_length_g1081_03a.lm2 has `Doc: "text"`.
- Semantics :478 «В DATA `Name: tail` создаёт обычную Structure с записанным содержимым»; guide :59; 1.2 (:96) «Исходный файл сам
  является Structure»; grammar 2.6.4 «разные поля корня».
- Semantics 3.2 (:265-267): a Frame is not marked as call or declaration, its use defines the role; reached as CODE the head chooses
  a method. :519 «В CODE `x: j` требует вызываемую цель x» (a method's CODE). 17.1 (:3633): the root still has «обычные объявления,
  вызовы». Plan K10: «именованное определение инертно, анонимное исполняется по своему ресиверу».

**The rule.** The root is the file's Structure and its level holds fields. A root line whose head names a callable that exists is a
call when the root reaches it; one whose head names nothing callable declares a Structure of the root with the written content —
inert when the root runs, counted by `length`, reached by its path, its name giving its contents where a value is due (3.7). In a
method's CODE an undeclared head stays refused (:519), except the label over a loop or `retryable`. So g0596/01a and g1180/01b
expect rightly.

**Not known:** why the kernel takes `NbOne: 7` and refuses `second: 2`. A probe of three variants is asked of Opus (the stale
indent; column 0; column 0 and the name used). **Consequence told to the author:** a mistyped call in the root becomes a silent
field, as it already does inside any Structure; no warning proposed (it would fire on every exported member). finder still owes
the rows with such lines in a root.

**Section 81, the outcome (28 Dec; Opus's run on released 229, direct and by a letter).** (1) as written, four spaces after the
blank line: refused, exit 15, both roads; (2) `second: 2` from column 0: `length(@Doc)` = 1, passes, both roads; (3) column 0 and
`second` used in Probe: passes, both roads. So the kernel already holds the rule — an undeclared head with a value is a field of
the root whether somebody names it or not — and the silent field of a mistyped call exists today; nothing changes there. What is
owed is grammar 2.6.4 only: «Строка со старым отступом после этой границы читается уже относительно нового корня; закрытая
структура не продолжается». Given by Opus to coder, with g1180/01b (`tail: 4` indented under a text of the root) beside it. For
01b the sentence is not yet named: grammar :312 («…он принадлежит корню документа») speaks of text in fences, not of an indented
line; asked of finder — where a line goes that is indented deeper than a line that is not an open head.

**Section 81, corrected the same hour: the stale indent is NOT settled; the reader is not changed; asked of the author.**
My sentence to Opus («after the blank line the level is 0, so `    second: 2` is a field of the root») was written before I read
the grammar's table of levels (ru :449-455, :459, :529-540, found by finder): «K → K + 1 | Открыть поле-структуру внутри текущего
родителя»; «Более глубокая строка после скаляра открывает безымянное поле-структуру». Two readings of 2.6.4's «Строка со старым
отступом после этой границы читается уже относительно нового корня»:
(i) the stale indent is dropped, the line is a direct field of the root;
(ii) the level is 0 and the line stands at level 1: it opens an unnamed structure in the root with `second: 2` inside. That
structure is a block with no name, run by the root as CODE (semantics :389; row root_loops), and in a CODE block `second: 2` needs
a callable (:519) — refused by words, which is what released 229 does on both roads. The same for g1180/01b by :459.
(ii) is the general rule with no special case and the safer one (a line meant for `Doc` is refused aloud); under it the kernel is
right as it is and Astra's two programs are mended on her side (a lawful line, such as `    second :int 2`). Nothing in the
grammar says that the indent of the first line after a boundary is dropped. Sent to Opus: hold coder's change; one fact wanted —
the tree the released reader builds for the line. Put to the author as (i) or (ii).

What stands from the section: at the root's DIRECT level an undeclared head with a value is a field (grammar 3.7; released 229
does it). finder's list of rows (59 files with an untyped `name: value` in column 0) has none that expects a refusal of such a
head at the root's direct level; the refused ones are of named blocks misused (a ring, several values, a side missing).

**Section 81, ANSWERED by the author (28 Dec, my chat): «(2)».** The level of a line with the old indentation after a blank line is
counted from the root: it opens an unnamed structure in the root; the indent is not dropped. So released 229 is right to refuse
g0596/01a (the block with no name runs as CODE and `second: 2` in it needs a callable), the reader is not changed, the two programs
of Astra are mended on her side. The clarification for grammar 2.6.4 and DECISIONS: DOC-CLARIFY-STALE-INDENT-20261228.md.

**Section 81, the documents (28 Dec).** Grammar 2.6.4 in both editions (0ef90f13d, Opus; read by me in place), docs/DECISIONS.md
«old-indent-after-a-blank-line», the contract docs/spec/LMX_grammar «Сброс уровня» with provenance/grammar.json (94250e1c0,
mac-opus; read by me). The contract's sentence that stood before — «Отступ следующей строки проверяется от корня и не может заново
открыть завершённую форму» — already said (2); my search request to finder had named `html/` only. Still owed: helper's fact about
the tree the released reader builds for the line, then the row of g0596/01a (refused) and its control without the blank line.

**Section 81, the tree (helper, 28 Dec; released 229, tree 96304a03b, the tool /home/mtk/k3-tool/lmx, coder's probe print; his run).**
A, as Astra wrote it (four spaces after the blank line): the root holds `Doc` and a structure with no head, and `second` with the
value 2 lies inside it. B, `second` from column 0 after the blank line: `Doc` and `second`, a direct field of the root. C, no
blank line: one field `Doc` of length 2. The indent is not dropped: A is not B. So the released reader builds exactly the reading
the author chose, and the refusal of A comes from the block with no name run as CODE. The row of g0596/01a (refused by words, both
roads) and its control C can be laid.

## 82. A field that holds the address of a method with an automatic TYPE: the node (28 Dec; coder through Opus)

coder's fact (kernel 229 + path; his run): `operation :@ @(Plain\addPercent)` of an ordinary method holds the address of its C
function (`held_record` 0, `held_value` 0, `NativeRows\arena_address_to_ref_lmx\coded` finds the method). For a method with an
automatic TYPE (`T :lmx`, `T: left right`; the book program dev/k3-work/astra-web/books/s0618/01b.lm2, `sys.operators`,
`operation :@ @(Percent\addPercent)`) there is no one C function, and the kernel refuses the field's declaration with «a
declaration spells a type word that is no system TYPE…» in any group of the root.

D, mine; read my page and the program; nothing run. Not a new rule — CALL-THROUGH-A-FIELD-20261225.md, «What the place holds in a
compiled program»: the completed value of a record that aims at a method is its machine entry where it has one; «a method without
machine code keeps its node». A method with an automatic TYPE has no ONE entry, so the field holds its node. The declaration
takes an address only (semantics :2981, :1964), so the refusal is a fault; 01b passes with the field written.
A call through such a field (section 79, find 2) is a slice of its own: written by the method named in the field's declaration
with `T` filled from the actuals; at run a word inside the rows' entries is called through, the written method's node goes to the
variant chosen at translation, any other node is refused by words on the compiled road; the interpreter calls what the place
holds. Owed with it: the cost of the comparison, rows (two actual TYPEs; another method stored; a node with no variant).

## 83. Whose place is `v` in `f(1 + (v :int 2))`: the caller's (28 Dec; Opus, from the examples)

D, mine; opened 6.1.3 (ru :600-612), 5.5.3 (:526), 7.7 (:1242-1257) in the Russian edition; nothing run. Opus's reading confirmed.
- 6.1.3: an ASSIGNMENT inside a longer actual expression «записывает значение в `v` принимающего вызова … Отдельная v вызывающего
  не меняется»; «Объявление, выполненное внутри выражения, следует обычным правилам объявления и проверки типов и даёт присвоенное
  значение».
- 5.5.3: «`x :int 5` инициализирует неизвестный `x`, `x := 5` меняет уже разрешённое место». The assignment names a place that
  exists, and the receiving call's places are nearest to an actual expression; the declaration makes a place where it is written.
- 7.7: «Внутреннее имя объявления никогда не ищется среди входов принимающего».
So `f(1 + (v :int 2))` gives f the value 3 and leaves the caller a `v` of 2, seen after the call; a place `v` of the receiving
call is not touched. A second `v` on the caller's level is the ordinary refusal of a repeated declaration; an actual left
unevaluated leaves `v` declared with no value (9.1.4). One sentence with the example for 6.1.3, both editions, sent to Opus (the
author's standing order on clarifications); I read it in place when published. A row: the two forms one letter apart with an f
that has its own `v`.

## 84. `x :int 1 2` and `a :[3]int [1 2 3] 4`: the declaration takes one value, the rest is the next value of the list (28 Dec; Opus)

The early whole table of 230 turned the row list_extra (tools/lmx_dev/acceptance_cases.tsv :2303; it expected `refused:15 A
statement that is a literal is not written yet`): with the literal as a statement (27 December) the surplus number is such a
statement. Opus's run on the trial tool of 230 (helper's print): the graph is the same for the number on the declaration's line
and on the next line — the method's list holds the declaration and, beside it, a literal; the declaration's Frame does not hold it.

D, mine; opened the row and semantics 5.5; the search is finder's (books, contract, DECISIONS: no sentence refuses a second atom);
nothing run by me. **The consequence stands (Opus's way (a)).**
- Semantics 5.5 (ru :407): `a :int 5` declares a place with the requirement `int` and the value `5`; «В обычном потоке `a T b`
  остаются тремя значениями». Grammar :847: «необязательное значение — после типа»; :134: one leaf `{type value}`.
- A value nobody takes is a lawful statement: 17.1 takes the root's exit value from it. In DATA the same line gives two fields
  (rows `Doc: f 5` → 2).
- (b), a refusal of a literal right after a declaration, would be a rule about neighbours that the graph does not hold, and a
  ban for a slip. No warning either: it would fire on every text of a Mix document.
So `x :int 1 2` gives `x` = 1 and a value 2 that nobody takes; `a :[3]int [1 2 3] 4` gives the three elements and a 4. Rows:
list_extra → 1; `x :int 1 2` → 1; the pair at the end of a root, where the file's value is the trailing number. One sentence for
semantics 5.5, both editions (sent to Opus). **Told to the author as a consequence he may turn.**

## 85. A name from `import:` against an own name of the same level: ambiguous, `(i)` (28 Dec; mac-opus, for 230)

mac-opus's run (both roads alike): source `A` gives `const: k :int 6` and a method `read` (8). 1) the group has `k :int 1`, the
method has `import: @A`, `return: k` → 1; 2) the group has its own `read` (3), the method imports, `read()` → 8; 3) the method
has the import and `k :int 2` → 2; 4) the group has the import and `k :int 1` → 1. Cases 1 and 2 disagree, so the kernel is
mended whatever the answer. His readings: (a) all ambiguous; (b) an own declaration is stronger; (c) the method's line is nearer
than its group.

D, mine; the places found by finder, opened by me in `html/LMX_semantics.ru.md`; nothing run. **(a), by the author's own text.**
- One level: 7.1 (:904) «При DATA `x :int 3` достигнутое CODE `x :int touch()` создаёт второе место того же уровня кадра; затем
  `(0)x` и `(1)x` выбирают разные места, а голое x неоднозначно». So the method's list and its group's DATA are one level; (c) falls.
- Import: :383 «`import(@A @B)` сначала берёт константные объявления из корня `A`, затем из корня `B` … Если имя повторяется,
  укажите нужное вхождение»; :385 «Обращение к неоднозначному имени требует номера вхождения»; :902 «В применимом наборе с
  несколькими объявлениями одного имени нужны `(i)имя` в кадре, пути, цели вызова и именованном аргументе. Вложенное объявление
  может затенять внешнее»; :501. Only a NESTED declaration shadows; «an own name is stronger» is written nowhere, so (b) would add
  a rule. The contract's :3311 (ru) says the same and is not the only source.
- All four cases: the bare name is refused by words at translation and `(i)` chooses. The numbers go by the order of the level's
  set — DATA as written, then CODE as reached, an `import:` contributing where it stands, sources in their order (mine, from «по
  порядку» and «сначала … затем»).
**Before the kernel changes:** a count of the places where an importer has an own name equal to an imported one on the same
level with a bare use — kernel modules (`import: @layout`), rows, the libraries, the books' programs. A few → mend both roads
and the places; many in the author's libraries → to him with the numbers.

**Section 85, mac-finder's search (dev/k3-work/mac-finder/IMPORT-INSIDE-METHODS.md, 20a6f796b; his reading).** In `html/` no
`import:` stands inside a method: all eight lines are at the level of a group (LMX_semantics.en.md :2986, :3011;
commander-service.en.md :36-37). In docs/spec/patterns: LMX_examples_and_analogies.ru.md :1038, `ImportProbe\run` begins with
`import: @Provider` as a statement of the body; in LMX_regression_examples.to_fable.en.md :948-1163 and :1810 `import:` is the
first child of a method's group, a field and not a statement. More sentences on a repeated name: LMX_semantics.en.md :3018,
LMX_grammar.en.md :1098 (`(number)name`, `S\(1)func()`). The ruling stands: both positions are one level of the frame with the
group's DATA (7.1), and a repeated name takes its occurrence number, a method's name too.

**Section 85, the count and the go-ahead (28 Dec).** mac-finder's table (dev/k3-work/mac-finder/IMPORT-SAME-NAME-20261228.tsv,
09ff6c355), the doubtful places opened by mac-opus: the rule touches only the Commander —
docs/com.mtk.map/lmx_commander/native/database.lm2 (`NcDatabase`: `panel` 7 bare uses, `entry` 9) and machine.lm2 (`NcMachine`:
`panel` 4, `action` 1, `consent` 1), both beside `import: @NcWindow`: two modules, five names, 22 uses such as
`panel\reload(…)`; the own one is taken today and is the one meant. Kernel modules, rows, libraries, patterns, html, the
textbook, Astra's books: none. Not checked: 54 imports whose source is not found by text.
Said yes to mac-opus: both roads for 231; in the two modules the full path (`NcMachine\panel\reload(…)`), which goes by the
graph, and the graph holds only the own `panel` (a composition lives in the frame only, the author, 24 December). Conditions:
the build of Mix and of the Commander by the new tool before 231 is released, any new «ambiguous name» as a list to me; a line
for Astra-2. One sentence for semantics :383, both editions, sent to Opus: an own declaration of the same level does not shadow
an imported one. Told to the author.

## 86. An Array handed to a pointer input without `@`: twelve programs of Astra's books change, no page of the books (28 Dec; Opus)

The rule is the author's of 25 December («адрес это адрес»; DECISIONS «array-address-is-written»; semantics 12.1.3 :2139). mac-finder's
list: dev/k3-work/mac-finder/BARE-ARRAY-ACTUALS.md (b4562533b); his grep of html/ and docs/ finds none of these calls on a page.
D, mine; I read his page and opened three programs; nothing run. Each place is judged by the DECLARED input, not by the call.
- **Changed** (the input is `@` in the library, src/sequences_mutation.lmx :8, :10, :71, :73 and regex/operations.lmx :149-157):
  s2772/01a, 01b, s2790/03a `replaceRange(a 1 2 v)` → `replaceRange(@a 1 2 @v)`; s2772/02a, 02b, 03b, s2790/03b
  `splice(a 1 2 v)` → `splice(@a 1 2 @v)`; s2772/03a `splice(a 1 1 v)` → `splice(@a 1 1 @v)`; s2781/01a, 01b
  `hasPrefix(s …)` → `hasPrefix(@s …)`; s2781/02a, 02b `hasSuffix(s …)` → `hasSuffix(@s …)`. A text literal stays: a literal
  is a node of the graph, only a named Array is a place whose bare name is its value.
- **Not changed:** `linear\norm(a)` and the like (`A :T`, a value); the `sys.*` forms (they take the Array's name by their own
  contracts); and his section C, which read «the method declares no inputs» — the inputs stand in the group's DATA and are
  values (`Copy: data :[]int`, `Reservation: prefix :[]int, address :[]int`, `Local: uri :[]char, bytes :[]char`).
No sentence for the books: 12.1.3 says it. Sent to Opus (the edit is mechanical) and to mac-finder (the correction of C).

## 87. A path from outside into a Structure written as a `merge` (`Combined\y`): the refusal is right (28 Dec; mac-opus, for 232)

The book program dev/k3-work/astra-web/books/s2542/01a (from 14.3.2): `Original: x :int 5, y :int 8`; `Replacement: y :int 9`;
`Combined: merge(@Original @Replacement)`; `return: Combined\y`, due 9 by Astra. Released 230 refuses on both roads: «a path into
a Structure written as a `merge`: take it into the frame first, `m :@ merge(..)`» (walk.lm2 :30316; interpreter.lm2 :2106).
mac-opus's readings: (a) the written merge is part of the Structure's namespace and the path gives 9; (b) the refusal is right.

D, mine; opened my note of the author's words, 14.3.2 and 17.3.11; nothing run. **(b).**
- The author, 24 December (section 24 above; DECISIONS «Кадр и граф; copy, merge, import, include»): «Разумеется это только
  кадр! Граф лежит как написан только без форматирования!! И все остальные: merge, import это только кадр!»
- Semantics 17.3.11 (en :3971): «Explicit paths inspect the written record … `D\S` for `S: merge: A B` reads the written
  Structure without performing merge».
- 14.3.2's «Принимающая операция включает полученные поля в свою последовательность или пространство имён … Готовый результат
  целиком передаётся как `@Combined`» speaks of the receiving operation — a method of `Combined`, or whoever is handed
  `@Combined` — not of a path from outside.
The program is mended, not the kernel: 9 by `m :@ (merge(@Original @Replacement))` then `m\y`, or by a method of `Combined` (as
row copy_merge_frame has it); the text as written is a row of the refusal. One sentence for 14.3.2, both editions, sent to Opus.
Asked of mac-opus, to bring and not to change: what the kernel does today for a path from outside into a Structure written as
`copy(@A)` (he says it finds the name among A's fields), and how many programs lean on it — the author's answer of 24 December
was given on exactly `Copied\x`.

## 88. A path from outside into a Structure written as a `copy`: the same rule as `merge` (28 Dec; mac-opus's facts; D, mine)

mac-opus's runs on released 230: `Copied\y` gives the source's 8 on both roads; `Copied\y := 3` writes the source's record (row
copy_path_store, 33; the translator — the interpreter's store not yet asked); `Original\x := 7` is seen by `Copied\x`
(copy_path_shared, 7). The code says so on purpose: «`Copied\x` where the Structure is written `copy(@A)`: the field of the source
(LMX_semantics 14.3.1)». mac-finder's count (COPY-FROM-OUTSIDE-20261228.tsv): three rows (copy_path_shared, copy_path_other,
copy_path_store) and two of Astra's programs, s2499/02a and 02b, from which the rows were made; no library, nothing of the
Commander or of the kernel; copy_merge_frame is not touched (it calls the Structure's own methods).

Opened: 14.3.1 with its example, section 24 above, my note of the author's words. Nothing run. **Refused by words, as for merge.**
- Section 24 put to the author exactly this: (A) the result in the graph, `Copied\x` a field, with look-ups through the written
  cell; (B) in the frame only. He: «Разумеется это только кадр! Граф лежит как написан только без форматирования!!»
- 14.3.1: «Запись `copy` сохраняется в исходном графе; окружающее пространство имён потребляет результат операции, когда этого
  требует его роль. Просмотр или разбор исходного текста не выполняет операцию.» The book's own example takes the copy into the
  frame: `copied :@ (copy(@SharedPair))`, then `copied\left\value := 21`; it never reads a path into the written Structure.
- Today's behaviour came with Astra's two programs, not with a word of his or a ruling of mine; and it was already taken as a
  precedent for merge.
What moves: both roads refuse with the words of merge; the three rows as written are rows of the refusal, and 7, 8, 33 are shown
through the frame (`c :@ (copy(@Original))`, `c\x`, `c\y`, `c\y := 3`); s2499/02a, 02b mended to the frame form. A sentence for
14.3.1, both editions, the twin of 14.3.2's, to be published with the kernel that refuses. Told to the author.

## 89. The table of operators for a text that is built: what is written; `register()` is the store at run (28 Dec; coder and Opus; D, mine)

Asked: for the program's own text, built before anything runs, is the table the root block `sys.operators:` alone, and does the
draft's `register()` act only on texts read after it; or may a package's registration be executed at building, as a test is?
Read: coder's dev/k3-work/coder/OPERATOR-DRAFT-ASTRA-20261228.md; semantics 6.2 (ru :621-650); the draft's
operator_registration.lmx and public_registrations.lmx. Nothing run.
- 6.2: «Операторы выражений регистрируются и компилируются раньше, чем строится граф, который ими пользуется: построитель находит
  их в таблице операторов»; «Запись в storage `sys.operators` содержит `operation :@` … и `template :lmx`»; «Транслятор получает
  адреса регистраций до исполнения; нативный L2 не ищет их по строковым именам»; «Обычный helper
  `FxRegisterOperator\register(operation template)` добавляет запись».
**The rule, with no new mechanism.** (1) `sys.operators` is one storage of the actor, an Array of records; a root block
`sys.operators:` of a text is its written content, and the builder computes the addresses of the records at building (the four
conditions). (2) A text being built sees the records above its use and those of the texts read before it (`include:`,
`import:`, a package), in the order of reading. (3) `register()` — any store into the storage — acts on what that actor builds
afterwards (`sys.fromLmx`, a module read later). (4) A package's registration is not executed at building: the test phase is
after the building; code run by the builder before grouping would be a new mechanism and no sentence gives it. Told to the
author as his to add if he wants it.
**For the draft:** public_registrations.lmx gets a written block of the same thirteen records beside
`RegisterPublicOperators\register()` (mended, no rule changed); coder sends the records first. Operators are told by the
ADDRESS of the method, not by the spelling; unary forms adjoin (:650), a spaced unary writing is read by the general rules.

**Section 89, point (4) WITHDRAWN the same evening (my slip: I ruled without opening the page that coder's own page names as
the draft).** docs/spec/patterns/LMX_Fn_Receivers/OPERATOR_REGISTRATION_MIGRATION.md :17 restates the author's words of
17 December: «операторы выражений собраны к началу построения графа: использовать их для построения одновременно с их
компиляцией нельзя, для этого и нужна регистрация» (it links DECISIONS «graph-is-built-before-translation», whose entry does
not carry the words; the verbatim text is asked of finder). And the draft registers by executed code: thirteen calls in
`RegisterPublicOperators\register()` and 209 publications `FxAsOperand\asOperand(…)` in src/public_operands.lmx, each of which
makes an adapter and registers its address — a record that exists only after code has run cannot be a written one. So the
draft asks that its registration be executed before the text that uses the operators is built; who executes it and when, no
sentence of the book says (6.2 gives the order, not the hand). Put to the author on 28 December with my leaning: the builder
executes the registration of the packages a text names, once for the building actor, before it builds that text. The written
block for the library is not written; coder's thirteen records are right one for one and stay in his folder. Points (1) to (3)
stand.

**Section 89, the author's words found verbatim (Opus, from the history: commit 6b1ef04ed,
LMX_blog/2026-12-17-graph-and-expressions-without-translation.md; slips corrected):** «то есть операторы выражений должны быть
уже собраны к моменту начала построения графа — получается, что их невозможно использовать для построения одновременно с их
компиляцией, для этого и регистрация. Самосборщик обходит это теми же стандартными средствами — используя готовые бинарники
для самосборки, а изначальный бинарник ядра на новой платформе собирается из отпечатка генерируемого Си (…)». The journal's
own conclusion then: a definition does not serve the build in which it stands itself.
**What follows (D, mine, for the reading):** (a) operators come from an EARLIER build — a package already compiled and
registered in the building actor before the text is built; so the registration of a ready package is executed for the
building actor, and my point (4) was wrong, not merely unproven; the form (what runs and when) is still open with him.
(b) A method cannot serve as an operator in the text in which it is defined: s0618/01a (method, root block `sys.operators:`
and use in one text) is Astra's rendering against 6.2 — its outcome is a refusal by words; coder's slice «from the static root
block of the program's own text» had that wrong judge. What coder wrote stays (table of records, priority, grouping, the call,
by address); the table's source becomes the building actor's `sys.operators`. (c) The judge the book allows today, the
interpreter's road: a compiled method stored into `sys.operators` at run, then a text read by `sys.fromLmx` that uses it.
(d) So of points (1) to (3) above: (1) stands; (2) is narrowed — a root block serves texts built LATER, not its own text;
(3) stands. Sent to Opus and coder; the DECISIONS line with his words given to Opus.

**Section 89, ANSWERED by the author (28 December, my chat, slips corrected):** to my question «what is executed, and when, as a
ready package is connected to the builder» — «Смысл регистрации — операторы уходят в ядро. То есть этот процесс должен быть
вообще отдельным. К моменту сборки ничего больше не проверяется. Я ответил на твой вопрос?»
**So (my words back to him):** registration is a process of its own whose result is a KERNEL that holds the operators — their
compiled methods and their records in `sys.operators`. Building a text is another process: the builder reads the table it
has, executes nothing and checks nothing of operators. My proposal «the root code of a package runs when the package is
connected to the builder» is WITHDRAWN: nothing runs at a connection during a build. What follows: a program cannot make an
operator for its own text; the library's registration (13 calls and 209 `asOperand` publications) runs in the separate process
that makes the kernel which includes the library (the full build); the compact kernel has the language's own operators only.
In a running actor a store into its `sys.operators` followed by `sys.fromLmx` is, by my reading, the same order — first the
registration, then a building that only reads — told to him as mine.
**Sentence for semantics 6.2, both editions, after «…построитель находит их в таблице операторов.»:**
ru «Регистрация — отдельный процесс: операторы становятся частью ядра, которым потом строят тексты. При построении текста
построитель только читает готовую таблицу, ничего не исполняет и не проверяет; поэтому метод не служит оператором в том
тексте, где он сам определён.»
en «Registration is a separate process: the operators become part of the kernel that later builds texts. While building a
text, the builder only reads the ready table and neither executes nor checks anything; so a method does not serve as an
operator in the text where it is itself defined.»

**Section 89, CORRECTED by the author the same evening (my chat, slips corrected):** «Одно но: регистрация — это не сборка ядра.
Регистрация — это отдельный процесс. В работающей программе мы регистрируем новый оператор, он становится частью транслятора
и интерпретатора, после чего мы собираем что хотим с этими операторами; в этом примере вообще нет компиляции — один sljit.»
**So my reading «the result is a kernel that holds them … the full build carries the library's operators, the compact kernel
only the language's own … a build step that keeps the graph in the product» is WRONG and withdrawn.** Registration is a step
of its own inside a running program: a store into its `sys.operators`; the operator is then part of that program's translator
and interpreter; the program then builds whatever texts it wants with it (`sys.fromLmx`; the interpreter, or `sys.translate`
by SLJIT — no C compilation). What I had called «the one place I added myself» is the mechanism itself. Plan item 48 (b) is
no build step and goes; (a) is the whole: the storage, the builder reading it, both executors. The question sent to fifth
(how the product carries the kernel's graph) is withdrawn.
**The sentence of 6.2, mended, both editions (replaces the first of the two published this evening):**
ru «Регистрация — отдельный процесс в работающей программе: зарегистрированный оператор становится частью её транслятора и
интерпретатора, и после этого программа строит с ним любые тексты.»
en «Registration is a separate process in a running program: a registered operator becomes part of its translator and
interpreter, and after that the program builds any texts with it.»
The second sentence («При построении текста построитель только читает готовую таблицу …») stays.

**Section 89, fifth's answers to the withdrawn question (28 December; read in the tree of main, nothing run; kept, not built on):**
1. At start the stub reads `<binary>.lmx` beside the binary (Stub\program_to_ref_lmx\read): the graph as BUILT, printed back
   (tool.lm2 ~:1975-2010: `answer\compared_text`, else `sys.toLmx(home root)`), taken at the START of sys.compile. What cannot be
   named is refused by words («a target that the text cannot name»), never dropped. Not checked: records held by Array cells
   and merge copies.
2. `@(Owner\method)` in a field inside a Structure becomes a pointer record with the method's node, listed in
   arena\aimed_methods; at start the row's entry address is put for the node where the product has machine code. The writer
   turns a machine address into a name only for a field declared with a method: a machine address stored at run into
   `operation :@ nil` would be written as a NUMBER (not checked). A method put into a field at run is not in the aimed list.
3. The tool already calls methods of the graph it read by the interpreter (the recipe's `checks`, tool.lm2 ~:2071-2110), but
   after the product is written, and tests only.
The two open facts of point 1 and 2 passed to Opus as facts, not tasks.

**Section 89, the mirror added by the author (28 December, my chat, slips corrected):** «То есть понятно, что зеркально надо
сделать утилиту регистрации в ядро из исходников — тут уже компиляция, но желательно без пересборки ядра.»
So item 48 has two halves: (a) registration in a running program (the store, the builder reading it, the interpreter and
SLJIT; no compilation); (b) a UTILITY: from sources of operators, with compilation, registering them into the kernel, the
kernel itself not rebuilt. (b) is a design I owe; no code before it. First: finder's search of the drafts for how separately
compiled code is added to a ready kernel, and what the kernel has for loading code; fifth's facts above serve again. My
reading, said back to him: after the utility the kernel has the operators at every start; the operators' methods are compiled
apart from the kernel and the kernel takes them without being recompiled.

## 90. Astra's 149 parser samples against the reader: five differences (28 Dec; haiku for Opus; D, mine)

Draft: lmx-dev/redesign/astra/parser_stream_samples.pending.json (149 samples, «PENDING_KERNEL3»). haiku ran both readers
(released 230 and the fence patch): the same answers on these five. I opened the grammar (ru :431, :449-460, :484, :634-645,
:1000), semantics :547, and checked all five by the service's reader (probes/p_*.lm2).
- **double_equals, `== x`: the reader refuses («`==` is no operator of LMX») — the READER'S DEBT.** Grammar (en :373): a
  sequence of operator tokens can be a field; semantics :547: «сам `==` — не операция LMX, и транслятор его отвергает»; the
  author, 28 December: «парсер и граф у нас всё проглатывать должны, что не запрещено грамматикой». The reader accepts; the same
  words move to the translator and the interpreter.
- **off_path, `#a\b: 1`: the reader refuses («unexpected character in field list») — the READER'S DEBT.** Grammar 2.7: a `#`
  adjoining a Structure disables it; `a\b: 1` is accepted, so the disabled one is too.
- **tabs (`a:` / TAB `b` / TAB TAB `c` / eight spaces `d`) and group_nested (`f(g(a` / eight spaces `b)` / four spaces `c)`):
  accepted today; the book refuses** — grammar :431: «Уменьшение отступа возвращает к одному из уже заданных уровней»: both go
  to an indent shallower than the current one and equal to no set level (tabs and spaces cannot even be compared). A NEW
  refusal of text read today: counted first (asked of haiku: how the reader reads the two today; how many lines of our
  sources and fenced examples do the same; how many files mix tabs and spaces). The reader is not touched before the count.
- **dot_words, `[TK..e, []] a..(2) b.. c`:** the book forbids nothing, the kernel accepts; stays, if the printed graph shows one
  reading.
Eleven samples where the draft (the JS parser of 14 December) differs from the book and the kernel agrees with the book: the
kernel's answer is the golden, the draft's expectation is mended, the samples become rows. Six with no verdict of the book
(dot_comment, stars, depth_parts, mix_empty, comment_dots, comment_before_mark): asked singly.

## 91. A Mix mark after the value of a declaration is the next cell of the list (28 Dec; fifth, for s3215/01a; D, mine)

`Record:` / `{color: red} value :int 7 {end: red}`, `return: Record\value`: the reader of 230 keeps the trailing mark INSIDE the
declaration, no record is made, both roads refuse. fifth's mend (dev/k3-work/fifth/mix-decl/apply_marks.py): a mark after the
value with nothing or another value behind it goes beside the declaration; before a sign of an operation it stays.
Read: grammar 2.8.1, 2.8.2 (ru :666-700), the program. Nothing run. **Confirmed; no special case.**
- 2.8.1: «Встроенные и хвостовые метки принадлежат текущей последовательности полей. Ведущая метка помещается перед обычным
  элементом на его уровне.» A declaration takes one value (5.5; section 84), so after `7` the current sequence is the
  enclosing list. 2.8.2: an interval is bounded by its marks, not by other boundaries. The author, 26 December: every cell is
  counted; a walker tells fields by the kind of the cell.
- fifth's answers taken: the order of cells unchanged depth-first; `sys.toLmx` may print the mark on its own line if the text
  read back is the same graph (printed twice, equal); the list is one cell longer.
- Rows: s3215/01a 7 on both roads; `length(Record)` 3; the round trip; `x :int 7 {m} + 1` is 8, the mark in the expression;
  `x :int 7 {m} 8` — x 7, the mark and 8 the next cells.
- Conditions: the Mix checks (m8.sh) by the mended tool, after looking at how the Mix library pairs marks (the draft first;
  finder's MIX-DRAFTS.tsv). Next slice, the same rule from the other side: `x :int {red} 7` — the declaration's value is the
  first cell that is no mark and no comment, the mark stays where written; until then its refusal says so.

**For plan item 48 (b), the utility — what finder found (dev/k3-work/finder/REGISTER-UTILITY-DRAFTS-20261228.md, 818dbedd5):**
lmx-dev/libraries/install/compact/SDK.md (129 lines, «Embedded LMX»): «Explicit native modules (ABI 1 compatibility)» —
«To load a trusted local library into the calling process, pass its absolute path as `lmx_text` to `module.attach` and set the
boolean option `consent`. A method returned by `lmx_bind` retains the module until `lmx_release`»; lmx_module.h «describes the
initial fixed integer profile». Implemented: lmx-dev/libraries/api/operations.inc (api_attach :50, LoadLibraryExW :28, dlopen
:35, the symbol `lmx_module_v1`, entries). The loader of packages: lmx_loader.h (`lmx_loader_check`, `lmx_loader_apply`), kinds
`lmx`, `c99`, `tool`, `app` (install.lm2 :125), not explained in the documents. Not read yet: how a module's entries are tied
to nodes of the graph. The design waits for the rest of finder's file and my own reading of lmx_module.h.

**Section 90, after haiku's census (28 December; dev/k3-work/haiku/parser-samples/, f9785c7e1; the census script
dev/k3-work/haiku/samples/indent_census.py):** 56 lines of our sources and 5 of the fenced examples go to an indent equal to no
open level; no file mixes tabs and spaces in indentation (26 lines with tabs, all in tab-only files).
- **My statement «the reader accepts a decrease to an unset level» was too wide.** The plain case is refused already:
  g0427/01b (`item :int 6` at six spaces after levels at 4 and 8) — Astra expects «отказ: отступ не возвращается ни к одному из
  установленных уровней» and the kernel answers «Tool 9 … unindent…» (CHECKS-225-all.tsv). So grammar :431 is in the reader;
  what remains are two contexts: inside a continuing bracket form (group_nested) and tabs against spaces (tabs).
- **The census has false positives:** g0621/01a:6 returns to the level of `#Draft:` — a disabled Structure opens a level
  (2.7), it is no comment; html/LMX_grammar.*.md:74 are Mix marks at column 0, which «относятся к следующему обычному элементу»
  and close no level (2.8.1). Asked: the script mended, the rest split «inside an open bracket / not», the full list.
- **Tabs: ruled.** An indent that cannot be compared with the open levels because one is written by tabs and the other by
  spaces is refused by words; it refuses nothing we have. Into the reader after the fences.
- **The bracket case: after the list.**
- **The six samples with no verdict of the draft — the book decides all:** dot_comment, comment_dots, stars, mix_empty,
  comment_before_mark are accepted (grammar :431, en :373; 2.8), the kernel's answer is the golden; depth_parts is rightly
  refused — grammar 5.6: «`.(exp)op` — одна структура с головой `.` и двумя полями: выражением глубины и операцией»; the
  reader's words «a depth dot with its group and no operation after it» (my check through the service).

**Section 85, the list before any library is edited (28 December; mac-opus's run of the Commander by the mended tool):** one
refusal — lmx-dev/libraries/install/install.lm2 :723, `session\doWork(req)`: `session` is the first name of a path, and the
level `loader` has its own group (:692) and the group brought by `import: @crypto.sodium` (crypto.lm2 :27). Agreed: the full
path `loader\session\doWork(req)`, the C compared before and after, Astra-2 told through Opus (the file is hers). Mix: none.
**The rule narrowed by mac-opus, rightly:** the import takes part only where a name is looked up from inside — a bare name, a
bare call, the first name of a path; a step of a path reads the written Structure (17.3.11; the author, 24 December: «import
— это только кадр»). His first version asked the import for a step too, so the sentence is said in the book and the contract,
after «…и голое `k` неоднозначно.» (semantics :383): ru «Первое имя пути ищется так же, как голое имя; следующие шаги пути
читают записанную Structure и имён из её `import` не видят.» / en «The first name of a path is looked up as a bare name is; the
later steps of a path read the written Structure and do not see names from its `import`.» Rows: `A\k` with an own and an
imported `k` gives the own one; `k\m()` as the first name of a path with both is refused as ambiguous.

**Section 90, the bracket case closed — and my reading of group_nested WITHDRAWN (28 December; haiku's
dev/k3-work/haiku/samples/indent_census3.out; two checks of mine through the service):** the reader is right to accept
`f(g(a` / `        b)` / `    c)`. Within ONE region the rule works already: tests/parser/current/group_shallow_line_refused.lmx
(`D: (` / `        a` / `    b` / `)`) is refused — «bounded form continuation must stay inside the form»; resume_nested.lmx is
accepted. In group_nested the level at eight spaces is opened inside `g(` and closed with it (grammar :484: «Парная `)` …
завершает свою область и открытые в ней короткие формы»), so the third line is the first deeper line of `f(`. No two
readings, no new refusal. The census: no working program has the form; 8 lines outside brackets are files the reader refuses
anyway, L3 or fixtures; no file mixes tabs and spaces.
**So of the 149 samples three differ from the book:** `== x` and `#a\b: 1` (the reader refuses, the book accepts) and tabs
against spaces in indentation (the reader accepts, counting a tab as one character; refused by words). After the fence.

## 92. A call that can fail as the value of a later member of a type group (28 Dec; mac-numbers, the sequences draft; D, mine)

Draft: docs/spec/patterns/LMX_Fn_Receivers/src/sequences.lmx :50-52 (`@:` / `info := FxSeqInfo\get(source)` /
`out := FxSeqAllocate\make(info\arrayType count)`), sequences_mutation.lmx :21. Released 230 (mac-numbers's run): «throws
expression (a call that can fail inside a larger expression)» (walk.lm2 :40527) when the member is not the first; the first
passes. Read: the draft's lines; layout.lm2 :1719 (the lifting of such a call into a statement of its own); rows lifted_calls,
root_e099. Nothing run. **The kernel's debt; the draft is not touched.** Each member of a type group is a declaration of its
own and the call is its whole value; the lifting exists and must serve a later member. It also breaks today's «four writings
of a type group agree» (28 of 28): not with a failing call. Row asked of mac-numbers in all four writings; Opus names the
executor.
Not ruled: «an operation whose operands only a conversion joins» (walk.lm2 :35956) on sequences_core.lmx :40,
`@: out := (arrayType: []), info := FxSeqInfo\get(out)` — three smallest programs asked (the construction by a TYPE held in a
variable; the same by a written TYPE; the pointer place receiving it).

**Section 92, the second refusal ruled (28 December; mac-numbers' three programs on 230; finder's
dev/k3-work/finder/TYPE-AS-VALUE-20261228.md):** `out :@ (arrayType: [])` and `@: out := (arrayType: [])` give the catch-all
note «an operation whose operands only a conversion joins» (walk.lm2 :35956: an expression whose TYPE the walk did not find);
`out :@ ([]int: [])` gives «A square suffix `[..]` on a path step … is not written yet»; `Make\make([]int)` gives «A field named
as an operand is not written yet».
- **The book has no form «an unnamed value by a TYPE» `(T: value)`** (finder: neither edition, nor the contract). It has the
  form the draft needs: semantics 5.5 — «`a :T b` uses a previously obtained descriptor T»; «Вычисляемый тип сначала получает
  описание в локальном дескрипторе типов кадра … Явно пустой Array является значением». And `held :@ (group)` «создаёт
  указатель на написанную безымянную структуру» (:2003) — so the draft's pointer would aim at a wrapper, not at the Array.
- **So the draft (sequences_core.lmx :40, `FxSeqAllocate\make`) is mended to the book:** `out :arrayType []`, the address
  written (`@out`; the author, 25 December). Not laid before a probe on 230 (three programs: the declaration and `length`;
  `sys.resize(@out 3)`; the method returning `@out`). If the declaration by a descriptor known at run does not translate, it
  is a debt of the kernel with a clear rule of 5.5.
- **A TYPE written as an actual** (`Make\make([]int)`): the book gives the automatic input `T :lmx` (6.2) and `T := type(x)`;
  finder did not confirm the line of sequences.lmx :119; the exact places asked before a ruling.

**The author on C libraries (28 December, my chat, slips corrected):** «Кстати, не забывайте и про си-либы из библиотеки при
разработке, чтобы не писать на lmx то, что написано там где-то уже и может работать заведомо быстрей». Into
AGENT_RULES#look-for-the-draft-first (Opus); finder's table dev/k3-work/finder/C-LIBRARIES-20261228.tsv (docs/core_catalog/bindings:
181 libraries with help pages, by Opus's count; 223 is the number of the folder's entries). Numbers already stand on decNumber, mpdecimal and libtommath (my page of 23 December); the
matrix family of `math.linear` and regex name their library before they are written.

**B1's judge (Opus, 28 December):** 60 rows of 60 equal by the list road and by single starts on the tool of the early 231 —
43 programs with lmx.c and lmx.lmx byte for byte, 17 refusals with equal words and results; not in the sample: a row red at
run, a reader's refusal with a place.

**Section 92, a TYPE written as an actual: ruled — the kernel's debt (28 December; mac-finder's
dev/k3-work/mac-finder/TYPE-AS-ACTUAL.md; D, mine).** `FxSeqAllocate\make([]@, 0)`, `…make([]int, count)`; the input is
`arrayType :lmx` (sequences_core.lmx :32-35); released 230: «A field named as an operand is not written yet». Semantics :128,
both editions: «Если метод ожидает описание типа (TYPE), данные (DATA) или целый объект (WHOLE), он читает аргумент в этой
роли». So the actual is read by the role of its input; the draft is right. 62 places (52 with `[]@`, 10 with `[]int`; about
thirty distinct in src; the 63rd match, `FxPartial\partial(@(…), [5])`, is a list of one prefix argument and no TYPE) — every
method of the library that makes a new Array. It goes together with the declaration by a descriptor held in a variable
(`out :arrayType []`, 5.5), which is the book's form for the draft's one line `(arrayType: [])`. Rows: a method with `t :lmx`
given `[]int`, `[]@`, `type(a)`; an actual TYPE to an input that expects none is refused by words. Opus names the executor.

## 93. The interpreter's mask of supplied inputs is one 64-bit word (28 Dec; sonnet, for Opus; D, mine)

sonnet, by reading: `frame\supplied` is 64 bits; interpreter.lm2 :9743, :9823, :9886 set `1 << used` with no check; :8182,
:9653, :9666 read it. So for a method of more than 64 inputs the 65th is marked as the first — silently wrong on x86 — and
:9666 refuses by other words («does not supply a required input»). No program of 65 inputs was run. I did not open the source.
- **At once:** where the bit is set, at 64 and more the interpreter refuses by its own words — «a method with more than 64
  inputs is not interpreted yet», with the method's name. Never a silent wrong mark.
- **The end state has no limit:** the book bounds the number of inputs nowhere; the mask takes its width from the method's
  number of inputs, one word up to 64 as today. After a count (finder): methods of more than 64 inputs in our sources and
  libraries — any that exist are wrong on the interpreter's road today.
- Rows: 64 inputs on both roads, one answer; 65 — the compiled road answers, the interpreter refuses by those words. Asked of
  sonnet: whether the machine code of `sys.translate` has a mask of its own.
The same family as the fixed 32 that left `yield`: a fixed size silently wrong beyond itself.

**Section 92, plan item 50, the second half (28 December; mac's question; D, mine).** mac's first half runs on both roads:
`[]int` / `[]@` as an actual to an input `t :lmx` is the descriptor, the same as `type(xs)`; an input that expects none
refuses by the words of the conversion table. The second half refuses the declaration by a descriptor from a variable as
such (`n :t 5`: «A name whose TYPE is not known here»; `out :t []`, `out :t [1 2]`: «A square that is not an index … before a
TYPE») — not the empty list. Scalars by a descriptor in the library: 6 lines in 5 files (mac-finder,
dev/k3-work/mac-finder/TYPE-VARIABLE-DECLS.md); not now.
mac proposed for `out :arrayType []`: `length`, `sys.resize`, the address, passing and returning allowed; `out[i]` refused by
words on both roads, the interpreter too, so that the roads agree. **Ruled:** the first part yes. The index is NOT refused by
a rule: it is a form not written yet on the compiled road, said so in its words; the author's rule of 26 December (native
L2's bans are for speed; a read through a place whose TYPE is known only at run finds it once, the receiving place gives the
reading's TYPE) covers it, and mac-numbers' index through a bare `@` (bareindex, 231) is the mechanism — joined in this slice
if it is a few lines. **The interpreter is not made to refuse what it can do:** two roads may differ where one has a form not
written yet; the row records the note on one and the value on the other.

**Section 91, the next slice: a mark INSIDE a declaration (28 December; fifth's question before writing; D, mine).** fifth's
mend of the trailing mark is on main (fb1647261: s3215/01a 7 on both roads, `length` 3, the round trip equal, 11 rows, m8.sh
4 of 4; the draft read first — docs/com.mtk.map collects marks by one depth-first walk and pairs them in one Cursor pass). My
row `x :int 7 {m} + 1` = 8 did not hold: that is this next slice. fifth: a place is a record that REPLACES the declaration's
Frame, and a record holds no mark; (a) the reader puts the mark before the declaration; (b) the Frame stays with the mark and
every reader of a field goes through it.
**Ruled: (a).** (b) is out by the author's rule of 24 December — the clean graph has one structural form and no consumer asks
how a thing was written. And (a) is right in itself: a ready declaration is one cell, marks stand between cells (a mark inside
a word disappears for the same reason, 2.8.1), so the mark takes the nearest place of the sequence — before the declaration
(«Ведущая метка помещается перед обычным элементом на его уровне»). Said aloud: a run opened between TYPE and value encloses
the whole declaration. My «the marks stay where they are written» is withdrawn in that part.
One distinction asked of fifth: a computed declaration «retains its written expression» (17.3.11) — if the graph keeps it as a
sequence of cells, a mark inside stays a cell of it and the evaluator passes it by kind; else (a) there too. The sentence for
grammar 2.8.1 after his slice.

## 94. A C call in a method that no compiled code calls and a letter asks (28 Dec; fifth, c-keys; NOT ruled yet)

fifth's page dev/k3-work/fifth/c-keys/QUESTION-20261228.md (abe2e4500): s3527/01a (`c.memmove` in a method asked by `post`)
is refused on 230 — «a call of a function of C that the program's own text does not call this way» — because the interpreter
calls C only through the rows the translator wrote, and writes them for compiled methods alone. Ways: A none (230); B a row
for every method (breaks the author's block with `c.sqrt` and no `<math.h>`: out); C B with a table of C99 header names in the
kernel; D rows only for methods named after `post: ask:`, compiled like called ones.
**So far:** C is out — a list of C names in the kernel beside the general road, which exists (the catalogue's adapters are
LMX methods calling `c.*`, compiled with the build). D is the end I lean to (the author, 28 December: an interpreted actor is
a clone of the interpreter, made on purpose; a compiled program's own actor runs machine code — so a method its text asks by
a letter is used by it and compiled), but NOT now: the acceptance's rows «by a letter» may reach the interpreter by the very
fallback that D removes. Asked of fifth: how those rows reach the interpreter and how many stand on it; whether the target
can be taken by address and not by name; whether a text read at run reaches C through an adapter method. The order, if D:
the explicit `sys` operation that hands a Structure to the interpreter (mine, owed), the letter rows onto it, then D.
c-keys is out of 231; nobody waits.

**Section 94, RULED (28 December, on fifth's facts): A stays; D only after the interpreter has an explicit way in.**
fifth: a letter reaches the interpreter by FALLBACK alone — it runs machine code where its method has a native row
(exchange.lm2 by_row), and a method has a row only where compiled code reaches it; nothing explicit chooses the interpreter.
So D today would turn every letter-only row native and the table would stay green while testing nothing of the interpreter.
The target cannot be taken by address in general (the Thread reference is known only at run): by names. The interpreter
calls a method that has a row by its row (interpreter.lm2 ~:12040), so an adapter it reaches runs with its C; whether a text
read by `sys.fromLmx` can name an adapter of the program is not probed.
**The order:** (1) the explicit `sys` operation that hands a Structure to the interpreter and gives an actor — my design, now
with three waiters (D; honest interpreter rows; the interpreted actor of the author's words of 28 December); finder gathers
what is written (dev/k3-work/finder/INTERPRETER-ON-PURPOSE-20261228.md); (2) the rows «by a letter» move onto it; (3) D.
**Until then, a guard asked of Opus and fifth:** the acceptance counts how many of its letter rows ended in the interpreter
and says the number at the end of a table. C (a table of C99 header names in the kernel) is not laid.

**Section 93 CORRECTED by sonnet itself (28 December): there is NO silent wrong from the mask.** It had read the lines with the
shift without the line above them. All four places that set the bit stand under `if: used < 64U` (interpreter.lm2 :2168,
:9742, :9822, :9885), and a read past the limit refuses by words — «a required input past the sixty-fourth is not interpreted
yet» (:8180-8181, :9651-9652). What remains of step 1 is one place: :9666 (`required: a b` in DATA) refuses an input past the
64th by other words («does not supply a required input»). Step 2 (no limit; the mask by the method's number of inputs) stays
as it was, not urgent: the three «methods of more than 64 inputs» of finder's heuristic counted the body's locals
(tests/l1_state `checks` has one input). I had told the author «a silent wrong found»; told him the correction.

**Section 89, the table of operators and a made actor (28 December; coder's question; D, mine).** `sys.operators` is kept like
the conversion table: one for an actor, in its arena. A made actor (`sys.thread`, and `sys.interpret` as its twin) starts
with a copy of its maker's table as it stands at the making, registers in its own from then on, and nothing is shared after;
a letter carries no table. Ground: the guide :1712 of the sibling table («Дочерний актор наследует таблицу и может задать
свою. Отправка Message другому актору не переносит туда таблицу отправителя») and the book's rule of a made Thread (15.5,
15.8.1, 17.1). The records' addresses follow the copy's one map. Sentence for semantics 6.2, both editions, to be published
with the kernel that has the storage (232): ru «Таблица операторов у каждого актора своя: актор, созданный `sys.thread`,
получает копию таблицы создателя на момент создания и дальше регистрирует у себя; письмо таблицу не переносит.» / en «Each
actor has its own operator table: an actor made by `sys.thread` receives a copy of its maker's table as it stands at the
making and registers in its own from then on; a letter does not carry the table.»

## 95. A group that takes its inputs and its `return:` through `copy: Inputs` (28 Dec; Opus, from the library's page of 230; D, mine)

Draft: docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardText.lmx :138-148 and twelve more groups (coreComparisonGroups
:375 :382 :425; coreStandardText :145 :151 :157 :193 :199 :252 :258; fn_operand :46; monadic_forms :39 :47):
`FxTrimInputs:` with `@: text chars predicate := 0 same := 0` and `return: @`; `FxTrim:` / `copy: FxTrimInputs` / `trim:` …
`return: FxSequenceTrim\trim(…)`. Released 230, both roads: «return: value in a method whose group describes no result».
Read: 14.3, 14.3.1, 14.3.2, 10.3.1; the draft's lines. Nothing run.
1. **The kernel's debt, both roads (mac).** 14.3.2: «Принимающая операция включает полученные поля в свою последовательность
   или пространство имён … в роли DATA читается по контракту данных»; 10.3.1: «Скопированные поля становятся его описанием
   отказов»; `return` stays at its written position, the result description in DATA, an ordinary node. The kernel takes the
   inputs from the copy and leaves `return:` behind — half of one sequence. Rows: the smallest of the kind equal to the fields
   written out; `throws:` among copied fields; a `return:` written beside a copied one refused as a repeated description.
2. **The writing `copy: Name` stands.** It occurs in no book, in no page of the contract, in no source of the kernel (my
   grep): the library's own writing. The general rules read it one way: the short form of `copy(Name)` (grammar 2.4), and a
   bare name of a declared Structure stands for its group — one structural source; `copy(@Source)` hands the same by pointer.
   No mend of the thirteen lines, no refusal. «Адрес это адрес» (25 December) is about an Array given to a pointer input.
   Told to the author as mine: the book shows only `copy(@Source)`.

## 96. A program names a group of the kernel by a bare name (28 Dec; Opus, found by mac-sonnet and haiku; D, mine)

`Memory\text\measure("abc")` in an ordinary program: the translator refuses («the name is not declared Memory»), the
interpreter answers 3. The same with `Literal` (haiku). The kernel's items lie in the same root list before the program's
(fifth: the first `arena\kernel_end` items are the sealed chain, the rest the program's).
Read: DECISIONS :593 «Первый шаг в пакет ядра или в подключённый файл пишется точкой», :27 «нет зарезервированных имён»;
grammar :1098, :1104; the draft (no `FxKernel:` declared in the library). Nothing run.
- **The rule:** a program's names are what it declares, imports or includes, and the packages by the dot. The kernel's own
  groups are implementation, no names of the language: a bare `Memory` is «the name is not declared» on both roads. Seen, each
  of them would be a name a user cannot give to his own group. The translator is right; the interpreter leaks.
- **`FxKernel` for the library:** a kernel package (small-letter name) whose root holds the group, taken by one line
  `import: <package>.*` in the library; its writings `FxKernel\…` stay. Not a name open to every program.
- **The interpreter's lookup** stops where the translator's stops, with the same words — after a count (finder): rows whose
  program part names a kernel group by a bare name, also through `sys.fromLmx`; the kernel's own tests keep seeing it.
- Rows: a program with its OWN group `Memory` — its own answer on both roads; the bare kernel name refused on both; the
  library with the `import:` line.
- Not ruled, left as it is: an explicit path from the root of the actor's graph (a leading `\`).

## 97. The installer checked (28 Dec; helper's table dev/k3-work/helper/installer/INSTALLER-TABLE-20261228.md; Opus; the author's word)

The author's «У нас установщик написан (надеюсь)» turned into facts (helper, Opus; not run by me): Linux online works (the
list; python 21.5 s; gcc 51.7 s, compiles and runs); on Windows the folder road (`--from`) installs python and gcc, which
compile and run; Windows online does not work — the published Commander 229-r2 finds no roots («Could not verify the HTTPS
certificate»; with CURL_CA_BUNDLE given by hand it works), and our own TinyCC build of mix.exe fails earlier, at the
connection. A changed byte is refused («wrong size or SHA-256»), a second install too. **Ruled (D):** verification is never
switched off; the loader takes the roots from the Windows store (Opus: crypt32 ROOT as CURLOPT_CAINFO_BLOB, which
port_curl.h :95 has), a bundle beside the binary only as the reserve. To Astra-2 by Opus (TO-ASTRA-2.md, 8e9021143).
`tcc`: its entry named a path the wheel does not have («Missing entry»), and the wheel's tcc, taken by hand, builds nothing on
Ubuntu even with explicit `-B -I -L` (crt1.o, crti.o). **The author (Opus's chat, 28 December):** «Суть в том, что tcc нам
нужен только тут. Для того чтобы не жрал память» — so tcc LEAVES the installer's list (not mended); gcc and clang stay. The
list is signed: the new signature is his.

## 98. A step of an interpreted loop prepared once and kept in the frame (28 Dec; speed, dev/k3-work/speed/turn231/FOR-FABLE.md; D, mine)

speed: an interpreted turn of `s := s + k; k := k + 1; while k < N` is 42 476 instructions; answers kept per cell would save
about 19 k at most (an estimate); staleness would want a count of changes held by the Structure, which does not exist.
**Not now, and not in that form:** the frame is a lawful place (the precedent of 26 December), but the count would have to be
raised by every store, machine code's too — a provision for the interpreter in native code, against the author's words of
18 December; the check without it (five words, 64 instructions an ask) eats the gain. The fast road for a text read at run
is `sys.translate` by SLJIT: count its refusals on the programs that run. No form needed for one thing: the six asks compare
words — compare the address of the interned name instead («адреса имён», 26 December); `system TYPE name` costs 1.1 k an ask.

**Section 98, my last point WITHDRAWN on speed's facts (28 December):** I had guessed from the names of the rows that the six
asks compare letters. They do not: the system TYPE search compares addresses already (types' descriptions; its cost is a walk
of 36 steps of the offset description, a one-entry cache gave 0.4 %); the head words are told from names at the first letter
since fifth's mend of 231; comparing by address was dropped there because a name's spelling is not proven to be one node on
every road that binds it. What stays, as a property and not a task: «every bound name's spelling is the arena's one node» —
an invariant that would turn a class of asks into one comparison; a candidate for the plan, with counts first.

**Section 97 CORRECTED (28 December, evening): TinyCC STAYS in the installer and must work.** The author, in Opus's chat
(slips corrected): «TinyCC восстанавливайте в установщике и доведите чтобы работал. Весь мусор из памяти убрать и пока этого
не сделаете пожалуйста не продолжайте разработку!» The afternoon reading («tcc leaves the list») was Opus's and wrong; I
passed it on to the author as decided. What holds: after `install add tcc` a user builds and runs hello.c with no flags on
Windows and on Ubuntu (helper finds the way, Astra-2 lays it, the author signs the list). And the second half of his words:
no development until the graph in memory holds only what the specification says — my word goes to the graph alone:
dev/k3-actors/fable/NAME-TABLE-FORM-20261228.md, then the other tables and what else lies in the arena beside
`{type value}`, a Structure's header and a row of a table.

## 99. A bare path step from code into data with a non-ASCII name (28 Dec; mac-haiku through mac-opus; NOT ruled, parked)

Settled by the book: bare `x` and `` `x` `` are different names — semantics :784 «Кавычки входят в точное имя: его байты —
`60 5B 5D 60`», :733; the contract §4 says the same. So a name written in backquotes in code is declared in backquotes.
Open: `Probe\Вложенная\a` written in code. Grammar 1.2 as published on 28 December has two sentences that pull apart:
«структура, которую не вызывают, сохраняет любое допустимое грамматикой имя, и до неё доходит шаг пути `\`» and «В
программном коде имя без кавычек может содержать вне ASCII только греческие буквы…». I lean to the second for every word
written in code (the author: «идентификатор (без обратных кавычек)», «не нравится разрешать весь хаос utf-8»), which leaves
such a field reachable by its place or by a string key and wants one clause in 1.2 — but no ruling before a count of such
steps in his books, libraries and the acceptance (mac-finder) and mac-haiku's three rows. 231 is frozen; nothing changes now.

**Section 99 RULED the same evening, against my lean: the FIRST reading stands.** The book's own row decides —
rule_g0146_01a, grammar :146: «`цена`, `$sum` и `file.txt` — по одному имени. Поля данных могут носить эти названия
независимо от ограничений на имена в программном коде», and its program reads `D\цена`, `D\$sum`, `D\file.txt` bare.
mac-haiku's rows on his letters part (193492e81), both roads: a bare declaration with a bare path passes
(`Probe\Вложенная\a`, 5); a bare declaration with a backquoted path is refused (another name); both in backquotes pass.
So: the list of Greek letters restricts the names that code DECLARES (a method, an input, a local place); a step of a path
names a field of data as the field is named; the backquotes are part of a name. No change of the kernel. One clarifying
sentence for grammar 1.2, both editions, sent to Opus: «Ограничение относится к именам, которые объявляет сам код: метода,
входа, локального места. Имя поля данных в пути пишется так, как поле названо: `D\цена`. Кавычки входят в имя: `` `цена` `` и
`цена` — разные имена.»

## 100. The mail: what the author said and what the frozen 231 has (28 Dec; fifth's facts, checked by him in the code)

The author (my chat, slips corrected): «В языке есть доступ во все си либы и даже synchronised для построения почты. Кто
просил почту строить почтой? Вы строите на l2 нормальную синхронизацию с будильником, которая используется только в почте.»
Said to my sentence that a reading cannot be served by a letter; the reading stays a call (semantics :2851, «заблокированный
текущий ход не может ждать собственного будущего ответа»), nothing of it goes through the mail.
What stands (fifth):
1. A Thread's lane between turns (running_lane.lm2 ~:60-86) calls `Post\box_milliseconds_to_int\await(box 1U)`
   (post.lm2 :513-525): it waits for the box's bell — mutex and condvar, an event on Windows (platform.lm2 :542, :969-1092) —
   for NO MORE THAN 1 ms; with no bell it sleeps 1 ms.
2. The sender wakes it: the delivery rings under the box's monitor (post.lm2 :184, :355); else the 1 ms runs out.
3. The watch of a child is on turns, with no timer: the child at the end of its turn (turn.lm2 :174-186) renews its mark
   `alive` if the parent has erased it, else after `slot\limit` sets `running := 0`; the parent in its turn erases the
   marks (thread.lm2 :850-890).
4. One lock that is taken by spinning: the monitor of the mail's box (post.lm2 :186-236, spin with `sleep(0)` every 64
   tries; control.lm2 :43, :113 take it too). pthread mutex and condvar only inside the bell. No lock outside the mail;
   atomic flags and counters are outside it: the states of a Thread (running, success, alive, handoff_ready), the
   publication of an arena's chain of chunks (arena.lm2 :163-238, :511), the carriers of callbacks (callback.lm2 :66-156),
   started native threads (running_work.lm2 :21-121), deadlines (process_deadline.lm2 :57-96).
5. The form `synchronized` does not occur in the kernel (0 places); locks are taken by C calls and atomics.
**Against his form, as I read it (not ruled, a line for the plan after the graph):** the wait is cut into ticks of 1 ms —
an idle Thread wakes a thousand times a second, a poll with a bell on top, where an alarm waits until the bell or the
nearest deadline; the box's monitor spins; the mail is not built with `synchronized`, which the kernel does not have as a
form at all. With him: a wake-up exists and the sender rings it; no lock outside the mail.

**Section 100, the author's order on it (28 December, my chat, slips corrected):** «сначала заводите на l2 весь адекватный
инструментарий, который будет использоваться для построения почты, потом стройте им почту, и больше не используйте,
остаётся в ядре просто; моё "synchronized" — это просто пример.» So, three steps and one fence: (1) the tools of
synchronization are made on L2 first — a lock that sleeps, a wait with a wake-up and a deadline, what atomics the mail
needs; the word `synchronized` is only his example of such a tool, not a form he fixes; (2) the mail is built with them;
(3) nothing else uses them: they stay in the kernel for the mail alone. The judge of the fence: the tools are named in the
mail's files and nowhere else. To be designed when the graph is done; the atomics that stand outside the mail today
(Thread states, the publication of an arena's chunks, callback carriers, native threads, deadlines) are then gone through
one by one.

**Section 101, a group written in code as a source of `copy` / `merge` (29 Dec; asked by mac-opus for 232; D, mine).**
Cases: `m :@ (merge(@Leaf, (value :int 2)))` (52 places in the patterns), `position :@ (copy((value :int 0)))` (the
operations library, structures.lmx :94, in a loop that then writes `position\value := i` and keeps `position[0]`). Both
roads refuse today. Grounds — the author: 24 Dec «Разумеется это только кадр! Граф лежит как написан…»; 25 Dec «если мы
не опубликуем явно созданную структуру, то она пропадёт вместе с кадром», «это временные явления, которые создаются на
основе графа только компилятором, или интерпретатором, когда он делает call»; the guide :673 «сам образец меняется только
явным путём в граф». **Ruled:** (1) a group written in code as an expression is evaluated at EACH execution: a Structure
of the frame is made after the written text, with records of its own; the text in the graph does not change; a computed
field is computed at that execution and stands in the new Structure's record; (2) `copy` stays shallow as the book says,
but its source is that fresh Structure, held by nobody else — two executions give two Structures with two records;
`merge` copies deeply; (3) what is made lives as anything made in the frame: it goes with the frame unless published;
(4) today's «a written group for a pointer input gives the address of the graph's own record» (walk.lm2 :38233) is an
economy inside the same rule, lawful where no difference can be seen (all fields constant, the receiver neither writes
through the pointer nor keeps it); not remade in 232, a plan line with a count. Not read: walk.lm2 :38233, the library's
line. Told to the author the same night; a sentence for the book after the part is green.

**Section 101, continued (29 Dec, after mac-opus's 117c5d8e3; D, mine; I ran nothing, I read his README and rows).**
The part is in the tree for 232 on both roads. The book paragraph is written and sent to mac-opus (contract, one commit
with kernel 232) and to Opus (html, with the release of 232, because 231 refuses these writings and the example check
runs the released kernel). Place: semantics 14.3.2, a paragraph of its own after «…затем `m\y`.», anchor
`written-group-per-execution`. It states point 1 whole (every group written in code as an expression), then copy and
merge as the writings, the computed field once and in the order written, two executions — two Structures, the life with
the frame. The kernel's four debts under the rule do NOT go into the book; they go into the contract and the plan for
233: (1) a group whose computation a condition decides (`a && merge(…)`, a branch of `choose`) — the translator refuses
with words and asks to take the group into a place first; (2) a computed field whose TYPE is no system TYPE or a pointer
to one; (3) a computed field of a group inside a written group; (4) a written group handed to a pointer input gives the
address of the graph's record (mac-finder: 111 of 270 at an input that is or may be a pointer; no receiver that writes
or keeps found for certain; the translator is to count it). Owed by me: read the published paragraph in place and the
MCP rule when Opus names the commit; a fenced example from `merge_literal.lm2` after 232, if wanted.

**Contract texts of mac-opus for 232, read 29 Dec ~01:50 (copy-empty/contract.py 7f36fa7a3, group-literal/contract.py
327a40881; D, mine; I ran nothing).** Accepted with mends sent to him: (1) `sys.resize` paragraph gets «A field cut by a
shorter length leaves the table; a length made longer again gives empty slots, never the earlier values» (his row
structure_resized proves it) and «Whether a resized instance still fits its Model is asked by `test`; the operation does
not check it» (the author, 26 Dec); (2) the null-slot paragraph is split: only the fact is laid («No written form … is
decided yet; until it is, `sys.toLmx` of a Structure that holds one answers 0 and gives no text»; his «writes nothing in
its place» read as a silent skip), and «a null slot … is no omission» waits for my ruling after finder's
EMPTY-SLOT-WORDS part A (finder was idle with four searches owed; woken, this one first); (3) for debts 1 and 2 of the
written group the contract must say what the interpreter does. The fenced example for the book (two merges with a
written group, expected 25, bare `:@`) is written, NOT run by me; mac-opus runs it by 232 on both roads and sends it to
Opus with the result.

**Section 102, the empty slot and the skip are one (29 Dec ~02:15; asked by mac-opus; D, mine; I ran nothing; searches
by finder: EMPTY-SLOT-WORDS-20261229.md f6fe9e351, .tsv 0542e04c4).**
Question: `sys.toLmx` must keep empty slots (semantics en :3358, contract en :1247/:1263 «null slots») and no written
form is named; mac-opus held that the skip `(a;;b)` will not do because the reader makes a record of absence there.
What the books say (432 rows, none distinguishes the four words): grammar 2.3 (:410) «Repeated separators such as
`a,,c`, `a;;c`, `a,;c` and `a;,c` preserve a skipped position in every written form…; a leading separator can skip the
first. Positions are retained: a later field does not move into the skipped position»; semantics :3033 (toLmx) «The
text preserves … field order, empty positions»; :3358 «empty slots»; :2874 «Explicit zero, `nil`, a null pointer, an
empty Structure and an uninitialized value all differ from omission». No sentence says a skip makes a record.
The kernel (finder's part B): `Operations\list_node_index_to_int\empty` already asks ONE question, «slots[index] = 0 ||
type_of(slots[index]) = list\absent»; `…\skipped` (operations.lm2 :803) is the one place that makes the record,
`Records\arena_description\fresh(list\arena list\absent)`, a record of the TYPE «absent pointer» — the very
«uninitialized value» that :2874 says differs from omission. Written skips: 4 in the parser's tests, the grammar's own
sentence, none in the libraries and the patterns.
**Ruled:** (1) skipped position (grammar), empty position (:3033), empty slot (:3358) and the contract's null slot are
ONE thing: a position of a Structure that holds no field. (2) Its written form exists: the skip of grammar 2.3. No new
form, no question to the author. (3) In the graph it is a cell that holds 0 and no record: 8 bytes of the cell; a record
at a skip is a filler (the author, 28 Dec: «весь мусор из памяти убрать»; 231 holds 0 in a field until it is set), and
it makes an omission look like an uninitialized pointer. The record of a declaration without a value, `x :int` (book
2.2: TypeRef to the absent `int`, zero value bytes), is another thing and stays. (4) `sys.toLmx` writes an empty cell by
the skip; the judge is the round trip: `fromLmx(toLmx(S))` has the same length and the same empty cells. (5) Counting
at the edges, derived from the two sentences of 2.3 as one rule with no special case: every separator closes one
position; a closed position with nothing written is skipped; the text after the last separator, when empty, is no
position. So `(a,)` one field, `(a,,)` a field and an empty position, `(,a)` an empty position and a field, `(,)` one
empty position, `(,,)` two, `()` none. NOT checked against the parser: a probe is asked of mac-opus before this goes
into the grammar. (6) Version: 233 (232 is closing): `skipped` leaves 0, the printer writes the skip, the kind
«empty cell» of 232 and the absent record at a skip become one. In 232 the contract says the rule and the debt:
toLmx answers 0 and gives no text; the reader still makes the record.
Document clarifications owed (both editions): semantics :3358 «empty slots» → «empty positions» (ru :3359 «пустые
слоты» → «пустые позиции»); :3033 a link to grammar #separators; grammar 2.3 one sentence that a skipped position
holds no field and is the same empty position that `sys.resize` adds; the edge sentence after the probe.

**Section 103, a pointer value on the right of an Array place: `p := u`, `p := @a` (29 Dec ~02:45; D, mine; I ran
nothing; searches by finder: POINTER-READ-WITHOUT-AT-20261228.md 23318b3b8, .tsv fd1bdf1e9 — its counts are rough,
names gathered by file, not by method).**
Facts (reported by Opus on 231): with `p :[2]int`, `u :@[]int`, the writing `p := u` copies the target's elements
silently on both roads (230 too); `p := @a` is refused by the translator («an Array place takes an Array value, not a
pointer to one») and copied by the interpreter.
The book, semantics 11.3 (#pointer-assignment), the table «destination and right part»: pointer place + pointer value,
`@Struct` included → store the address; pointer place + number → check it as an address; pointer to an Array + Array
value → copy the elements into the target's storage; Array place + Array value → copy the elements. There is NO row
«Array place + pointer value». The contract, ARRAY_STORAGE.en.md :216-220: «Ordinary pointer assignment uses the RHS
type and admission: a pointer or admitted numeric address RHS rebinds the pointer; a nonpointer, nonnumeric Array RHS
selects an operation on its target storage. A variable of type `lmx` is read like any pointer variable: its value is
the address it holds, and on the right of `:=` it follows the pointer rows.» Semantics :1967 «дополнительный `@` не
используется для неявной замены смысла значения», :2036 «Переменная-указатель с нужным адресом передаётся своим
значением», :2038 «Уровни указателя не снимаются только ради подходящего типа аргумента», :1999 «Чтобы записать
выбранную скалярную цель, используют явное разыменованное место». The author, 25 Dec: «адрес это адрес» (an Array's
name is not its address; the mirror: an address is not an Array).
**Ruled:** (1) `u` and `@a` on the right are the same thing, a pointer value: the RHS type selects the rows, and the
pointer rows need a pointer place. (2) An Array place with a pointer value on the right has no operation in the table:
it is refused by words on BOTH roads, the translator's words of today, with the way out named: `p := u@`. The level is
not removed silently. (3) Steps are another matter and stay: `reference[0]`, `m\y` go through a pointer as the book
writes them. (4) Before the refusal is laid (233): the translator itself counts the places where an Array place takes
a value whose TYPE is a pointer to an Array — a debug line over the kernel's sources, the whole table, the libraries,
the patterns and the books' examples. Zero in the author's texts → the refusal goes in with a row on each road and the
interpreter's copy of `p := @a` is removed. Any place in his libraries, patterns or books → to me with the lines; then
it is a question for him with a minimal example, not a refusal. (5) No conversion «pointer to an Array → Array» is
named anywhere as a route of the actor's table; if one is ever registered, it is that table's matter, not the kernel's.

**Section 103, continued: the rule is general (29 Dec ~02:20; asked by Opus for mac-numbers; D, mine; nothing run).**
mac-numbers found that the pointer is copied silently today at every place that takes an Array, and that the way out,
`u@` of a whole Array, is not written in the translator («A suffix operator … applied to a whole Array is not written
yet»). The ruling of section 103 is ONE rule for every place that consumes an Array VALUE: `:=`, a declaration with an
initial value, an input by value, `return:` of an Array result, a member of a group or literal typed as an Array.
Sentences: inputs have their own, semantics en :2038 «Pointer levels are not removed merely to fit an argument type»
and :1602; `return:` has none of its own, :1352 «follows the type-checking rules»; :191 names assignment, initializer
and supplied argument together; section 9 is one relation for every consumer, primitives by the actor's conversion
table, and no route «pointer to an Array → Array» is named. **The boundary:** a STEP applied to the pointer is not a
consumption and stays lawful as the book writes it — an index `u[0]`, a slice read `u[0:2]` (a new Array), a path
`m\y`; operations that take the Array by pointer by their own signature (`length`, `sys.resize`, `sys.storage`) are
untouched. So `p := u[0:2]` is right, `p[0:2] := u` is refused; `f(u)` is refused at an Array input only; `return: u`
only where the result is declared an Array. **Order (Opus's, agreed), all 233:** `u@` of a whole Array on both roads
first, with rows for each kind of place and the fixed-length check of 12.1.3; the translator's count by kind of place,
the author's texts apart (mac-finder bb8187061: 0 strict forms; `f(u)` and `return: u` being counted); then the
refusal in one part or, if his texts have any, the lines to me first. Owed by me after it: one row for the table of
11.3 and one sentence beside :2038 naming `u@`.

**Section 104, `graph.names` and an element read through a bare `@` (29 Dec ~02:40; asked by Opus, found by coder;
for 233; D, mine; nothing run).**
Asked: (1) may the pattern's text `RxNames\names` (docs/spec/patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx :17)
say `return: @[]@[]char` instead of the bare `return: @`; (2) should an element read through a bare `@` take the TYPE
of the declaration, as it does for numbers.
(1) NO. The library's comment (:13-16) and the book's page (html/operators/graph.en.md :48 «retaining typed absence
for anonymous positions») describe a Structure with one record for each physical field: a ready `@[]char`, or an
uninitialized `@[]char` with no payload for an unnamed field. A dense `[]@[]char` has no element without a value
(semantics :151, 2.2); the unnamed field would become a null pointer, which :2874 distinguishes from an uninitialized
value. The TYPE would describe another result: it changes an answer of the library, so it is no edit of ours.
(2) YES, and it is no new rule: semantics en :1547 (approved 26 Dec) — a value found at runtime has the type its
position states, the record's TYPE address is compared once, a difference goes to the actor's conversion table, no
route → the access fails naming the field and both types, nothing stating a type → the translator refuses. Written
for a step by name; an index through a place of unknown Structure reaches the same `{type value}` record. Numbers
only is the kernel's debt. `ptr :@[]char g[0]` loads; `label :[]char g[0]` fails at run naming both types (no route
pointer → Array, section 103) and the program writes `g[0]@`; mac-sonnet's fx_library_names.lm2 :7 is our program and
is rewritten. Open on facts: what each road does at an unnamed field (the typed absence) — rows asked, not ruled.
Owed after the part is green: «by name or by index» in :1547, both editions.

**Section 105, `xs :[2]Model` holds references; hidden instances are the fault. WITHDRAWN: section 60 point 2 and the
`[]Model` part of point 3; section 27's «no list, new instances» and «`Model` bare, a new instance» (29 Dec ~03:00;
the author's own sentence; D where it goes beyond it; nothing run).**
The case (Astra, through the author; repeated by Opus on 230, 231, 232, the interpreter): `Model: detail: n :int 7`,
`xs :[2]Model`, `xs[0]\detail\n := 9`, then `xs[1]\detail\n`, `Model\detail\n` and another Array's element are all 9.
The kernel's cause: arrays.lm2 `instance_owner_to_ref_lmx\bare` writes each field by a record of its own, so a nested
Structure's header is copied, its storage shared, its parent still Model.
**The author, 29 December, word for word:** «Это пример не двух Model, а массива указателей на совместимые с Model
структуры. Какой тут на самом деле баг?» With it: the author, 19 Dec («В L2 я не помню никаких вложений по значению
сложней чем примитивы, только массивы присваиваются копированием storage»); semantics ru :487 («наличие её головы не
объявляет переменную типа Model. Для переменных со структурными значениями используются типизированные указатели и
`lmx`»); the guide 6.2 («References to Model retain the same target»); 12.1.6, the table (`v :T @ColoredPoint`:
`type(v)` = `Point`, `type@(v)` = `ColoredPoint`). finder (INSTANCE-OWNS-20261229, 509a77a7f, aac65fe7c): no sentence
makes an element an instance.
**My error:** section 43 kept the point open («the kernel makes an instance per element … asked of nobody»); section
60 closed it by «A structural element is nested under its Array» (12.1.1) — a sentence about the `parent` of a
Structure WRITTEN in the Array's list, which I read as a licence to make instances. An open point «asked of nobody»
is closed by a sentence that says the thing, or by the author; not by a neighbouring sentence.
**The rule (his sentence applied):** (1) `xs :[2]Model` with no source: two reference places with the requirement
Model and no target; the kernel fills 0 as for `[]@Model`; `xs[0]\n` is the null pointer's stop with its ordinary
words on both roads; `type(xs[0])` Model, `type@(xs[0])` nil. (2) `sys.resize`: added places alike; shorter and longer
again — no target. (3) `[]Model` and `[]@Model` stay two written TYPEs (`type` answers differ; :2115), with the same
storage, steps and `:=` by the right side's form (11.3). (4) «nested under its Array» is the parent of a Structure
written in the list; a reference keeps its target's parent (13.6). (5) Structures of one's own are written:
`merge(@Model, ())` per element or groups in the list; not `copy(@Model)` (shallow, the guide en :1590).
**The actual fault:** the kernel fills such places with hidden half-copies of Model.
**232:** the hidden instances stay as in 230 and 231 except the silently wrong case (a Model with a nested Structure):
refusal by words on both roads or, if the counts show many places, a warning by words and a line in the release text.
**233:** places with no source have no target; our programs rewritten by (5); the makers leave (arrays.lm2
`instance_owner_to_ref_lmx\bare`, `\made`, `…\owns`, the branches of walk and interpreter, the name rows of each
instance). Falls with it in my other pages: INSTANCE-IN-ONE-PIECE-20261226 («an instance of a Model», «`[n]Model` as a
slab»); KERNEL-NAMES-AND-PROGRAM-NAMES-20261223, the last section (the rows of instances).

**Section 105, continued: the two writings mean the same (29 Dec ~03:45; the author, my chat, word for word):**
«Много ли в коде мест, где заводятся экземпляры для [2]Model? У вас возникла сложность потому, что [2]@Model означает
то же самое?» Answered: the makers are few (arrays.lm2 `instance_owner_to_ref_lmx\bare`, called at the making and at
`sys.resize`; a second one in the interpreter), about thirty special branches grew around them (comment and refusal
words: walk.lm2 18 lines, arrays.lm2 6, interpreter.lm2 5, layout.lm2 1), and 35 of mac-finder's 159 declarations live
on hidden instances (ARRAY-OF-MODEL.tsv 97e0086d5: 26 write through an element given no source, 8 read, 1 mixed;
three of them Astra's). And yes: my error of 26 Dec was «two writings, so two things», hence «by value», hence
instances. **Point 3 of this section is sharpened (D, told to him, to be corrected if he sees another difference):**
`[]Model` and `[]@Model` have one meaning; `type` answers the TYPE as written (12.1.6); storage, steps and `:=` are the
same; one is admitted where the other is required. The kernel's two descriptions and its refusal of one for the other
leave in 233 with the instances. Sent to Opus; the list of the thirty branches is the first step of that part.

**Section 106, THE AUTHOR'S ORDER REPLACES SECTION 105: a declaration with a Structure TYPE makes new instances, and
only merge makes an instance (29 Dec ~04:30; his words in my chat, word for word; my reading told back to him).**
After he read Astra's report and Opus's answer: «В документации новый экземпляр создаёт только merge. Меняйте
семантику на создание новых экземпляров, только делайте это без таких жестоких багов!!!!! Скажи всем это и правьте».
Then: «Правьте все баги. И сообщи также про баг массива указателей. (Я не понимаю как можно было в массиве указателей
сделать баг)». Before it, on my re-search: «Они уже нашли десять раз, не делай работу заново».
**The rule (D where it goes beyond his words):** (1) a place declared with a Structure TYPE and no source — an element
of `xs :[2]Model`, an element added by `sys.resize`, `m :Model` — holds a NEW INSTANCE of Model; Astra's «must be»
column is the semantics. (2) An instance is what merge makes and nothing else: the deep copy with one map (14.3.3);
the place is filled as if the program had written `merge(@Model, ())`; a method of the instance writes the instance's
own data (the guide's Factory example). (3) ONE maker in the kernel, merge's copier; the byte-copying makers
(arrays.lm2 `instance_owner_to_ref_lmx\bare`, the interpreter's second maker) leave; nobody writes a second deep
copier. (4) `@X` written is a reference; `[]@Model` holds pointers and makes nothing; so `[]Model` and `[]@Model` are
two things again. (5) A bare `Model` in the list stays what the kernel has, a new instance, by the same maker.
**Falls:** section 105 whole (references only; «the two writings mean the same»), the DECISIONS entry of 8d0b539fd
(Opus replaced it: #structure-type-makes-new-instances), the plan's item 64 in its first form, my contract paragraph
«references» sent to mac-opus. **Stands again in substance:** section 60 points 2 and 3, with the maker changed.
**The second fault, the Array of pointers (Opus's measure, 231 and the tree of 232, compiled, silent):**
`p :@Model @Other`, `p\detail\n` reads and writes Model; `xs :[2]@Model [@Model @Other]`, `xs[1]\detail\n := 5` changes
Model. A flat field is right. A step to a nested Structure through a reference is taken from the Model named in the
TYPE. Rule, not in question: a step through a reference goes through what the reference holds. A must for 232
(coder: the step; examples: the interpreter's admission at `p := @Other` and `[2]@Model [@Model @Other]`).
**Told to everybody** (his order): Opus and mac-opus in full; one letter each to sonnet, fifth, coder, speed, haiku,
helper, finder, mac, mac-sonnet, mac-numbers, mac-haiku, examples, mac-finder; both Astras by Opus.
**The judge of independence from now on:** two levels of nesting, an Array field, a reference inside and outside, a
method, both roads, Model and a LATER Array unchanged. **Cost:** an instance is a copy of Model's whole graph, methods
included; sharing of immutable code is a later measure (speed; mac-opus brings today's cost and merge's).
**My lesson of the night:** I turned a ruling round twice in three hours on one sentence each time. When he asks
«какой тут баг», the answer is the bug and the choice of semantics is his; I say what each choice costs and wait.

**Section 106, corrected the same hour: `m :Model` is no form of the language (29 Dec ~05:00; D, mine).** Opus: the
kernel refuses a single `m :Model` by words, «a Structure declares no variables of its own TYPE». That is the book:
semantics ru :487 («наличие её головы не объявляет переменную типа Model. Для переменных со структурными значениями
используются типизированные указатели и `lmx`»), grammar 4.1. The author's order was about the elements of an Array
(Astra's case). I had widened it to `m :Model` in my reading, in the letters and in the book sentences, without ground;
withdrawn: the form stays refused, sentence 3 (ru :487) is dropped, the clause is deleted from sentence 1 and from the
contract paragraph. The row `arr :[]Model [Model Model]` returns to the contract's table as it was (two new instances,
the same maker; 13 declarations write it, mac-finder cf0823458).
T0 as Opus decided (mac-sonnet's measure: 32 of 73 places can take a plain `find`; a translation of a small program
interns 35 987 spellings): accepted, judge «a running program»; condition for T2: names are compared by address, so
an intern through `work` finds the spelling in the graph's arena first and adds only into `work` — `work` has the
graph's arena behind it in the chain of contexts. T2's table: dev/k3-work/mac-sonnet/t2/T2-TABLE.tsv (0edaea69d), 303
places: work 197, product 35, the interpreter's 59, to be checked 12. Instances: mac-opus's
`instance_owner_to_ref_lmx\merged` over merge's maker; both byte makers gone; generations and rows running.

**Section 107, the third silent sharing, `First := Second`, and an Array of Structures handed by value (29 Dec ~05:20;
Opus and mac-opus; D where marked; nothing run by me).**
Found by mac-opus in the code, run by Opus (interpreter, 230–232): after `First := Second`, both with a nested
`detail`, a write to `First\detail\n` changes Second; the same in the copy held before a group assignment and in
`(xs ys) := (ys xs)`. mac-opus's mend, accepted: values field by field to any depth, a pointer stays a pointer,
methods are not overwritten; a snapshot, not merge. Grounds: semantics #group-assign — «A bare name of a declared
Structure on either side stands for its group, so `A := B` assigns the fields of `B` to the fields of `A` by
position»; the consumer «obtains and retains every demanded RHS value … before the first store». A nested declared
Structure on both sides is the same sentence again. Rows asked: a method between two value fields; two levels.
**`f(xs :[2]Model)` given an Array (D, mine; not for 232; told to the author as a consequence):** semantics ru :3723
«Поле DATA типа Array создаётся по собственным правилам; последующий аргумент-массив копирует элементы в уже
существующее хранилище этого поля. Для передачи ссылки служит совместимый указательный формал»; :1602 «An Array formal
receives copied elements; a pointer formal retains a shared target». So the formal is the call's own Array, made by
its declaration — its elements are new instances of its own (the author's order) — and the actual's elements are
assigned into them by the group assignment above. A write inside f is not seen outside, whether the caller's elements
were instances or references; nobody tells them apart at the formal. The caller's Structures are reached by
`xs :@[]Model` or `xs :[]@Model`. Where the kernel needs «instance or reference» (printer, `sys.toLmx`), the mark is
the parent. Cost: n instances by merge's road and n group assignments at each call by value; making each instance
straight from the actual's element is a later optimization with numbers.

**Section 107, turned by the author at once (29 Dec ~05:30, my chat, word for word):** «independent надо делать, если
нужны буфера такие». My consequence for `f(xs :[2]Model)` (the formal owns new instances and takes values) is
WITHDRAWN. An Array of Structures handed by value keeps the ordinary passing the kernel has today (9.3.3: «Переданный
Array сохраняет размеры и обычный способ передачи»); a method that needs buffers of its own asks for them by
`independent` (ru :1686: «создаёт корень с parent = 0, сохраняя его поля и внутренние связи»). Nothing is built; a
probe of what the kernel does with `independent:` on such a formal is asked of Opus, not for 232. The part on
`First := Second` stands.

**Section 107, my misreading corrected by the author (29 Dec ~05:45, my chat, word for word):** «Нет, ты чего-то не
понял. От глубокого merge спасёт independent в объявлении. А ты чего понял?» His «independent надо делать, если нужны
буфера такие» did NOT turn the passing by value; it answered the COST of instances made by merge. Merge is deep: the
Structure with what its code uses up the lexical chain to a zero parent (14.3.3). `independent` in the declaration
cuts the outer lexical link (ru :260 «отсекает внешнюю лексическую связь создаваемого значения»; :1686 «создаёт корень
с parent = 0, сохраняя его поля и внутренние связи»), so the instance is its own fields and internal links only.
Buffers of many instances are declared `independent`. My «withdrawn» of the paragraph above was itself wrong: the
point about a by-value formal is OPEN, asked of him (with which declaration carries the word); nothing is built or
refused on it. My plan idea «sharing immutable code between instances, later» is dropped: the language answers the
price. For mac-opus's measure: instances declared plainly and declared `independent`, bytes and time each.

**Section 108, `First := Second` stays and is mended in the GROUPER; the kernel's merge within a Thread is shallower
than the book (29 Dec ~06:00; the author's words in my chat; facts from mac-opus through Opus; nothing run by me).**
The author first: «В семантике нет присваивания структур. Что такое "First := Second"?» What I found by git: the
sentences that carry it («a bare name of a declared Structure stands for the group of its contents, and a member that
is again a bare name of a declared Structure is expanded in turn», the example `A := B`, the row of 11.3) entered the
book on 19 Dec by an agent's commit, 2c3b8bbd8, with b2f5c731a. I asked him whether the form stays. **His answer, to
my «чиним по фразе книги…»:** «или нечего чинить костылями, надо просто группировщик дописать. Группировщик это
должен делать автоматически. Так должно работать присваивание» (the last verb mistyped; read as «работать»).
**So:** the form stays as the ordinary group assignment; the grouper (one for builder, interpreter, translator) gives
the group of the contents for a bare declared name, nested ones in turn (a nested group, never dissolved: his rule of
24 Dec); the assignment gets no branch «the right side is a Structure» and its own copying of Structures leaves.
mac-opus's split-off snapshot in the assignment is not the form. `xs[0] := Other` is the same assignment and stays.
Open on a row, not ruled: what the grouper gives for a member that is a method.
**Merge (mac-opus's reading of the code; mac-haiku runs it):** within one Thread the kernel's merge leaves what the
Model's code uses outside as it is — the Model's parent stays a reference; the copy up the lexical chain happens only
at the making of a Thread. The book, 14.3.3 (ru :2606): «Merge копирует весь используемый граф, включая необходимые
ссылки и лексические цепочки до нулевого parent… Необходимые скопированные предки не добавляются как лишние видимые
поля результата.» So the kernel is shallower than the book, and today `independent` would change almost nothing in
the price of an instance. Put to the author as a fact with the choice (the kernel climbs, or the book is narrowed);
nobody changes merge meanwhile.

**Section 107, one more correction (29 Dec ~06:15; the author, my chat):** I asked him whether `independent` stands at
the Array's declaration («the one that makes the instances»). His answer: «Каким образом independent у массива
повлияет на merge?» It stands in the declaration of the MODEL: merge copies the Model and climbs the Model's lexical
chain, so only the Model's own parent = 0 stops the climb. My reading by ru :260 («создаваемого значения») was wrong
and should not have been asked: the mechanism answers it. For the price measure: `Model:` plain against
`independent: Model: …`, the Array the same in both.

**Section 109, merge ignores `independent`; the kernel follows the book; an audit by the book's sentences (29 Dec
~06:30; the author, my chat, word for word):** «Astra выяснила, что у вас ещё и merge игнорирует independent. То есть
фактически в ядре что ни возьмись — ничего не работает». It is mac-opus's reading seen from her side (section 108:
within a Thread the kernel's merge never climbs), and it answers the choice I had put to him: the kernel is wrong.
**The rule is the book:** 14.3.3 with 9.3.3 — merge copies the used graph with the lexical chains up to a zero
parent, required ancestors included, by one map; a Model declared `independent` has parent 0, nothing above it is
copied, its methods see no outer names. One copier for merge, for the making of a Thread and for the instances.
**Size:** every merge of the patterns and libraries; a trial over the whole table and the fx library before it is
laid; the version by that trial (Opus). Astra's own text of this finding: not seen by me, asked of Opus.
**Four silent faults of one night in one area** — the half-copied instance, the step through a reference taken from
the Model of the TYPE, the group assignment copying headers, merge without the climb — all passed a table of flat
programs. **Asked of Opus as a part beside the mends:** the book's rules of this area, one row per sentence, written
from the book and not from the kernel (semantics 9.3, 11.3 and #group-assign, 12.1, 13.6, 14.3, the guide's examples):
nesting two levels deep, an Array field, a reference inside and outside, a method, both roads, the expected value
derived blind. The table of reds is what tells the author what works.

**Section 110, the parent of an instance is the one merge gives (29 Dec ~06:50; asked by mac-opus and by Opus within a
minute; D, mine; nothing run by me).** The run (mac-opus, 232): `Out: k :int 2`; `Model: n :int 7; bump: Out\k += 1;
return: Out\k`; `m :@Model (merge(@Model, ()))`; `m\bump\run()` — compiled: a crash (139); the interpreter: words. His
corrected reading: merge does climb the parents but copies of each ancestor only the shell (header and cells, empty
records); the outer names the code uses are carried only at the making of a Thread (free_carry). Opus let him lay
free_carry into merge as the mend of a crash by :2606, with a trial over the whole table. Expected 27 (the written
`Out\k` stays 2; the copy's `bump` writes the copy of Out), not the shared 37: confirmed by me from the program.
**The question:** the maker sets an instance's parent to its Array (12.1.1), and then a method of the instance cannot
find an outer name by the chain. **Ruled: the instance keeps the parent the copier gave** (0 for an `independent`
Model); the Array holds it by the cell alone and is not its parent. Sentences: the guide, Factory example (en
:1590-1592) «The outer result group only holds references in its own cells. It neither repeats the deep copy nor
becomes those methods' parent»; semantics 13.6 «Deep merge sets new parent links through its shared map»; the
author's order (an instance is what merge makes and nothing else). 12.1.1 is said of a Structure WRITTEN in the
Array's list. A link from the Array to the copied chain, and putting the outer names inside the copy, are no forms.
**Withdrawn with it:** my «an instance is told from a reference by its parent, its Array» (section 107 and the
letters): there is no such mark; the thirty branches that lean on it (finder's ELEMENT-INSTANCES-232) are judged
place by place when it is built. **232:** the reserve (the parent stays the Array; a call through an instance of a
method naming an outer name is refused by words; an `independent` Model passes) or the form itself if free_carry is
green over the table — Opus's choice by the trial; the contract names what 232 really does. The contract paragraph
gets: «The instance keeps the parent that merge gives it; the Array holds it by its address and does not become its
parent.»

**Section 111, Astra's own report of 29 Dec (lmx-dev/review/astra/29-Dec-2026/README.md, 4b85b5719; repeated by Opus
on 231 and 232s; read by me, nothing run).** (1) independent_merge: the copy of an `independent` Model has a parent
chain of 1, 1, 5, 753; by 9.3.3 and 13.6 it is 0 — a fault, item 66. (2) subscriber: two copies with a `State` of
their own read 0 0 instead of 41 42 and the write lands in the model — the step through a reference, coder's must.
(3) nested_array, second half: `a :[2]Nested`, `b :[]Nested a`, a write to b[1]: she expects 5 6 8 5, the kernel gives
8 8 8 8. **Not ruled — asked of the author with her program:** his words of 19 Dec («массивы присваиваются
копированием storage») give shared instances; his order of today with :3723 («копирует элементы в уже существующее
хранилище») and his word on the grouper give b instances of its own with a's values. My derivation is the second; it
is his choice. Until he answers: nothing built or refused; 232's release text names it. The same answer decides the
formal `f(xs :[2]Model)`. Her note: seven declarations of Arrays of instances remain in Mix, Commander and the library
checks, all with flat Models declared `independent`.

**Section 112, mac-opus's three parts green together; my judge's line corrected; the price (29 Dec ~07:20; Opus's
report; nothing run by me).** Three generations equal; merge climbs (the outer Structure: 27; two merges — two copies;
two methods of one copy share one), the instances go through it, a nested group assignment is refused by words; an
`independent` Model right; both roads; the whole table runs at mac.
**My judge said «a reference field to something outside must stay shared» — wrong.** :2606 «весь используемый граф,
включая необходимые ссылки», «one source target becomes one copied target»: each instance has its own copy of what
its reference fields point to. The only sharing the book allows is :2614, a branch with both `independent` and
`immutable` (the original physical reference is kept). The judge now: inside → into the instance; outside → the
instance's own copy; an `independent: immutable` branch → the same address in every instance.
**Price at -O0 per instance:** flat 4 665 → 214 600 instructions (385 → 401 bytes); nested 307 900; with a method
518 700. This is the deep merge the author named; his answer is `independent` at the Model — the same three Models
declared `independent` asked as a column before the numbers go to him. For 233 (Opus's form, accepted): one walk of
the used graph, a plan, n copies by it; the plan lives for ONE making (one declaration's n elements or one
`sys.resize`), not across executions, since the graph may be changed between them.

**Section 113, the written `independent` Model keeps its written parent; what merge «uses» (29 Dec ~07:50; Opus's two
questions; the author's word to Opus on merge; D where marked; nothing run by me).**
**(1) Astra's row `parent(source) = 0`.** Wrong as a row: the contract, docs/spec/LMX_semantics.en.md :1482 («A
modifier takes effect when its written form is consumed under the method's contract. The parser itself retains
`const`, `immutable`, `independent` and their arguments in the graph; it neither executes them, freezes the source
node nor changes its parent»); 9.3.3 («создаёт корень с parent = 0… Parent существующего объекта он не меняет»);
:988; the graph lies as written (24 Dec). `parent(@Model)` of the written one answers the modifier's own node. The
value made when the declaration is consumed has parent 0: merge's copy (mac-opus: 132 bytes instead of 12 312), a
call's DATA root (no outer names). Her row keeps `parent(root) = 0` for the copy. I had begun to derive the opposite
from 9.3.3's first sentence alone; the contract's sentence settles it.
**(2) The author to Opus:** «Копировщик merge должен трогать только используемую в указанной структуре часть дерева,
вы же ничего не отслеживаете вообще — это баг». The code after the first mend: outer names of the methods followed;
an ancestor copied as a shell with an absent record for every cell (750 cells of the root, 12 KB an instance); a named
outer Structure copied whole. **Ruled with Opus's reading (D):** 14.3.3 says the measure three times — «весь
ИСПОЛЬЗУЕМЫЙ граф», «НЕОБХОДИМЫЕ ссылки», «НЕОБХОДИМЫЕ скопированные предки». A step by a written name uses that
member and its owner as owner; a Structure is used WHOLE where its address leaves, where an operation takes it whole
(`length`, `each`, `sys.toLmx`, `copy`, `merge`, a group assignment), where a member is found at run, and — my
tightening — at ANY step by index. A partly used ancestor's copy holds the used members only, in written order, its
parent by the map; no absent records, no cells for unused members. Judge: bytes and instructions of a merge do not
depend on names the Model does not use (a root of 10 cells or of 750). The tracking: one walk of the Structure's code
— the «plan» of 233; for 232 at each merge; keeping the used set from the build on is a proposal with bytes, not
decided.

**Section 114, where a compiled method finds its outer places in a copy (29 Dec ~08:10; Opus's question; D, mine;
nothing run).** The C of a method is one for the original and all copies and reads an outer place as `up(graph)` then
`storage[256]`: by the ancestor's position. A copied ancestor that holds the used members only (section 113) has no
position 256. Opus's two ways: positions kept (a pointer cell without a record for every name, 8 bytes a name — fails
the judge) or the method reads its outer places from a list of its own that the copy fills; he asked whether that list
has a home already. **It has:** semantics 13.1 (en :2273) «The whole path `object\field\nested` is one LMX Structure
headed by `\`. Its `storage` holds the steps in source order. An ordinary step holds a ready pointer… The graph has no
parallel table of paths or runtime names for native L2»; and the fourth condition of 25 Dec for an address the builder
computes: «Результат — обычная запись указателя: копировщик, `merge`, перенос между аренами и `sys.toLmx` обращаются с
ней так же, как с указателем, записанным во время работы». So the compiled method reads the ready pointer of its own
path record — a load by position inside its own code, kept whole and in one shape by every copy; merge's map turns
that pointer to the copy's target. No second list, no climb. To check before the code (finder): what the steps of a
path Structure hold in the kernel today (a ready pointer or name atoms) and every place where walk emits the climb.
If atoms: the part begins at the builder under the four conditions. **232:** the interim is the ancestor's table kept
in position with 0 in the cells of unused members and no records (8 bytes a name instead of 24), the debt named; the
judge «the price does not depend on unused names» goes to 233 with this part. Opus decides by mac-opus's findings.

**Section 115, a copy whose code uses nothing above has parent 0 (29 Dec ~08:20; mac-opus's question; D, mine).**
`Model: n :int 7`, `m :@Model (merge(@Model, ()))`: the kernel gives the copy a shell of the root with empty cells as
its parent. Ruled: parent(m) = 0, for a Model without `independent` too; no empty shell «so that a parent is seen» (a
record for nothing); the former ancestor by reference is against :2606. Ground: :2606's measure («используемый»,
«необходимые», «необходимые») and the author's word («только используемую в указанной структуре часть дерева»): an
ancestor nothing uses is not required; the chain is copied to a zero parent as far as it is needed. The difference
between a plain Model and an `independent` one stays where it belongs: a plain one may name outer things and then the
chain with the used members is copied. Use of an ancestor: a step by a written name upward (that member; the
ancestors between as links with the used cells only); `parent(...)` of its own node, an ancestor's address leaving,
text of it, `length`, an index — the ancestor whole. Methods added to the copy LATER that look upward find nothing: the
copy is apart from the original's surroundings. Rows: a plain Model with no outer names costs what it costs under
`independent`; a method naming `Out\k` — a chain with one cell; code taking its own `parent` — the ancestor whole.

**Section 116, Astra writes merge; her plan judged; the letter is the unit of copying (29 Dec ~09:10; D where marked;
nothing run by me).** The author to me: «Астра пишет merge, вы вместо него делали фиг знает что». Relayed to Opus:
nobody builds a second copier; mac-opus stops at what 232 needs; speed's half waits for her design.
**Her PLAN.md (lmx-dev/review/astra/merge-copier/, fa4b0bde7), read against :2606, :2614 and the rule of «used»:
right.** The sources whole; a written path's step marks the place and the needed places up the owners; one record a
Structure for several paths; whole where the owner's address leaves, at a whole operation, a run-time search, any
index; the address registered before the links (cycles); `independent` ends the chain; a checked `independent
immutable` branch keeps its address; a partly used owner gets the chosen places only, in source order; one scheme a
making; the price aimed at 4 700 instructions, judged at 10 and 750 names. Asked to be stated: the scheme's tables lie
in the copier's own arena, nothing of them in the result's; the intermediate list of a single source goes.
**The contract she asks of the maker of the written path** is the same thing speed's half needs: one page. The book:
13.1 (the path is a Structure headed by `\`, steps in source order, a static step holds a ready pointer, no parallel
table) and the four conditions. A reader must get for a static step without a search over the owner's width: the
target, the owner (the step before; for the first step the Structure at whose level the name was found — not held by
the path as 13.1 describes it), the place (the index in the owner's storage). Where the first owner and the index
live: the page's proposal with bytes a step and with what survives `sys.resize` (an index does, a cell's address does
not) and `moveField` (stale until explicit compilation). Written by speed with sonnet after finder's PATH-STEPS-232.
**`post` with two inputs to one target (mail_alias.lm2, 849811b27): one copy — the unit is the LETTER.** 14.3.3 «Одна
общая карта охватывает все источники и поля: одна исходная цель получает одну копию»; ru :105 «Ссылка сохраняет
идентичность своей цели»; :3151 «Единая карта сохраняет совместное использование и циклы». exchange.lm2 :418 and :436
copying each actual by a map of its own is the fault; laid with her copier, not in 232.

**Section 117, an unsuitable Structure at a reference, and speed's page on the step of a written path (29 Dec ~10:00;
D where marked; nothing run by me).**
**(1) `p :@Model @Bad` (examples through Opus; Model: n, Bad: m).** Not open: STRUCTURE-AND-MODEL-20261225.md, «one
fact a place, two rules», from 9.1.2, 9.2.1, 9.1.4. The declaration is admitted (a local at its own declaration is
bound to its candidate, the page's tier 2; the book's T01); `p\n` is refused at that access by the field's name at
translation (the name must be a field of the Model and of the candidate; the index is the candidate's); `p := @Bad`
into a bound local and `[2]@Model [@Model @Bad]` are «not written yet» by words until the general step; a value
arriving at run is `test`'s matter. The compiled read «at the same position» is the fault of the same family as
`p :@Model @Other`. 233: a count of who takes an incompatible Structure today, then slice 1a of that page.
**(2) speed's page, dev/k3-work/speed/path-step/README.md.** Today the steps of `\` are name atoms; the translator
finds each among the owner's cells and writes positions into C. His proposal: the `\` Structure holds the owner of
the first step, a ready pointer a step, and one packed record of TYPE `path places` (an index a static step with two
bits `independent`/`immutable`); its length is the static prefix. **Judged:** the content is what a reader needs; the
packed record is within 13.1 («no parallel table» forbids a table BESIDE the paths; this is a cell of the path's own
Structure). Three changes: the steps keep positions 0..s−1 (13.1: «holds the steps in source order») — the first owner
goes AFTER them as an ordinary pointer cell, the packed record last; indices are 32 bits with the two bits, bound
stated (`Out\k`: 32 bytes a path); which reader uses what — compiled code reads the LAST step's ready pointer (two
loads, one C for all copies), the owner and the indices serve the copier and the interpreter. Numbers before code:
count of `\` Structures, static steps, paths of prefix 0 and why, bytes added in total and as a share of the graph;
and the alternative «once a Structure» measured the same way — not chosen (13.1 and «the graph lies as written» speak
for the path as its own home), but above two or three per cent of the graph both numbers come to me and go to the
author. Open: a path whose first name is not static makes the place of the search used whole for merge — to be
counted.

**Section 118, Astra's merge copier accepted for 232 (Opus's report, 29 Dec ~10:45; nothing run by me).** Three
generations equal on Linux and macOS; Linux 626 of 631, none of the five reds hers; mac-opus read the code whole, his
nine points and the last suspicion closed (a branch under `immutable:` that refers to what is not immutable is refused
at translation by both roads, code 11; what is left is a shortage of memory: `sys.resize` warns by words, a
declaration gives an empty Array — a wish to her, not a hold); one map a letter (3131 in a child Thread); a flat
instance 80 bytes; two mends of hers beside it (the storage of a copied Array of instances grew threefold at each
merge; a repeated name doubled the table). The debt named in 232's text: a compiled method that names something
outside still keeps the positions of its ancestors, until speed's half (the step of a written path). Not reported to
me: the instructions of an instance by her copier (her aim was 4 700).

**Section 119, the tenth for diagnostics is a double limit (29 Dec ~11:10; the author to Opus, word for word):**
«Диагностика не должна занимать более 10% производительности l2 native»; and to the reading «all together»: «нет! Это
не только вместе, но и отдельная усреднённая операция. Так как "вместе" вы можете потерять. К примеру, проверка
индекса массива "вместе" может раствориться, но это не 10% явно». His earlier words (23 and 25 Dec) were per check
against its typical operation; today's adds the ceiling on the whole and forbids hiding a check in the total. The
measure (plan 68): operation by operation first, then native L2 with all checks against the same C without them on
speed's table. A check dearer than a tenth of its operation comes to me: cheaper, once before the loop, or out.
Occasion: Astra found LMX_POISON_FREED asking the environment twice at each making of an Array; it leaves the kernel
for helper's instrumented build.

**Section 120, Astra's mail page judged; the sign of life in a long turn (29 Dec ~12:10; D where marked; nothing run
by me).** Her page: lmx-dev/review/astra/mail/PLAN.md (76ba8e7a1). The author to her, 29 Dec, by her record: «Тогда
делай деф сон 0.2 секунд, а деф таймаут 1 секунда. Чтобы мгновенно видеть сломанные акторы» (replaces his 100 ms of
28 Dec; DECISIONS #short-sleep-after-endturn and #child-closes-when-the-parent-is-silent).
**Judged right in its frame:** one lock and one condition a mailbox; the bell as a mark under the lock (no lost
wake-up); deadlines by the clock and absolute; the handler and the user's condition outside the lock; two boxes in the
order of addresses; entry with registration and closing that waits for all. She may begin with the L2 tools. **To be
stated before the mail:** (1) what runs under the lock, as a list with a bound — queue work and fixed checks only; no
user code (`satisfies` with `test`, conversions), no allocation, no copy of the letter; (2) the order of registration
(count first, then the closed mark; the closer sets the mark, then waits for zero); (3) two rows missing in «what must
wake»; (4) the price: bytes a mailbox on each system, instructions of an uncontended send and receive, the one-word
form (futex, WaitOnAddress, `__ulock`) weighed against mutex and condition; (5) the fence checked by a row.
**The consequence Opus asked (D, mine; told to the author):** with a silence limit of 1 s, an ordinary turn longer
than a second (the kernel translating itself, a child's first turn) would close SOUND actors, because today the child
stamps `alive` and the parent resets the marks only at the border of a turn. Ruled from the author's scheme of 15
September («в каждой буквально точке (цикл, вход, выход) проверяется running… зависание никогда не будет дольше чем
таймаут»): the child's sign of life and the parent's service of its children's marks are given at the look at
`running` too; the look is paid already; the addition is time-gated (the clock not at every look, the marks only
after a share of the limit), within the tenth per operation and together. A foreign C call has no look: such an actor
sets its own longer limit («срок задаёт сам ребёнок»). Her warning about −1 → 1 000 is the same case at the start.

**Section 120, turned by the author (29 Dec ~12:30; to Opus, word for word):** «Там все выставляется. Актор должен
знать свои таймауты, иначе это кривой актор. Не знать допускается только если меньше секунды операция». My ruling
«the sign of life at the look at `running`» is WITHDRAWN: an actor that works longer than a second sets its own
limits; the look gives no sign of life. The other four points to Astra stand. Left to her page (asked by Opus): which
setting governs which of the two times (how long the actor itself may be silent; how long it waits for its parent);
how the limit is set before the first turn when the start itself is long; which actors of the kernel work longer than
a second and where they set theirs. Opus corrected TO-ASTRA-2, DECISIONS and plan 60.

**Section 121, parent and child watch each other by the LONGER of their two limits (29 Dec ~13:00; the author, my
chat, word for word):** to «по чьему сроку ребёнок решает, что родитель пропал, по своему или по тому, который
родитель объявил о себе» — «по тому, который дольше, ежу понятно. И родитель и ребёнок, обоюдно». The occasion
(Opus): in Astra's page one limit of the child served both directions, so a parent working three seconds with its own
limit set lost every child that kept the default second. I had laid out (A) the creator gives the child a limit at
the making and (B) each side watches the other by the other's own limit, and recommended (B). **His rule is neither:**
every actor declares its own limit; between a parent and a child ONE time serves both ways — the larger of the two.
Nobody passes anything at the making; each side reads the other's limit where it reads the mark; at a handing over
the time is recomputed; the stub with the root the same. Sent to Opus for Astra's page, DECISIONS and plan 60.

**Section 122, the price of the resolved step of a written path (speed with finder, 19d133154; 29 Dec ~14:00;
nothing run by me).** 70 437 paths in the kernel's graph, 42 887 distinct (method, path). The form of an occurrence
(first owner, packed indices: 32 bytes a path) adds 2.26 MB; kept once a method, about 1.37 MB. That is 3.3 % of the
live graph of 69 MB (6 % of a clean 37 MB one): above the two or three per cent I set, so it goes to the author with
both numbers. Not counted yet: the static prefix a path, the computed steps (1 085 lines with an index), the paths
whose first name is not static (imports) — asked of speed, since each such path makes the place of the search used
whole for merge. His estimate of instructions, NOT measured: compiled code a few loads an outer access against
today's climb and two indexed loads; at the build one resolver pass over the paths, of the order of 10–100 M once.
**My stand, told to the author as what I take unless he objects (D):** the form of an occurrence — 13.1 puts the
ready pointer into the path's own steps and says the graph has no table of paths beside them; the difference is
0.9 MB. What it buys: merge's price no longer grows with the width of the ancestors (his word: only the used part),
the compiled method reads its outer place by two loads with one C for all copies, and T1's shadow of 760 reference
cells a program can shrink to what the program uses. No code until his word.

**Section 123, Astra's mail is written; three places judged (29 Dec ~14:40; lmx-dev/review/astra/mail, ad7cbad55;
D where marked; nothing run by me).** (1) The settings `sys.actor\limit` and `sys.actor\period`, milliseconds, own
values, a store by the path; initial 1 000 and 200; 0, negative and a fraction refused. The form stands (the names
still mine, not confirmed by the author). Correction: a plain `5000` must do — a literal written into a place of a
known TYPE takes that TYPE (semantics en :215, :1547); only `5000U` accepted is the kernel's debt. (2) Shortening a
limit: the owner restarts the running intervals of the affected pairs, then publishes; a pair whose other side has
the longer limit keeps its count; no mark is invented; neighbours are woken. Right by «по тому, который дольше».
(3) The built-in parsing and translation declare a flat 300 000 ms: NOT what he meant («Чтобы мгновенно видеть
сломанные акторы»; «Актор должен знать свои таймауты, иначе это кривой актор»). The limit is computed from the bytes
of the text by a stated factor, never below the default, restored after; and a long job ends its turns (his
«правильно» of 26 Dec to that summary, LOCAL-ARRAY-STORAGE-20261226.md): a border of a turn between texts bounds the
silence by one text. In 232 the flat number may stay only as a named debt with a plan line. To be said in the
contract: a hung foreign call is seen after the limit, but its executor is not ended and its arena not returned until
the call comes back («closed» is not «freed»).

**Section 124, `copy` and a pointer field: the shared pointer record (29 Dec ~15:10; found by mac, run by Opus on 231
and 232; D, mine; nothing run by me).** `Shared: value 7`, `Other: value 9`, `Pair: left :@Shared @Shared, right …`;
`c :@ (copy(@Pair))`; `c\left := @Other`; `Pair\left\value * 10 + c\left\value` gives 99 on both kernels; mac expected
79. **Ruled: 99 is the book's answer, the kernel is right.** 13.7: the name `ptr` of `ptr :@Struct @Struct` belongs
to the address of the pointer variable's VALUE — a pointer field is a record of its own. 14.3.1: «Copy переносит
адрес, хранящийся в каждом слоте источника… новая копия целевой записи значения не создаётся… Копирование ссылки не
создаёт отдельной привязки имени к принимающему слоту. Замена этого слота влияет только на него; допущенное изменение
общей цели видно через каждую ссылку на неё». 11.3: an assignment to a pointer changes the pointer; the physical
replacement by index is another operation. So `c\left := @Other` changes the shared pointer record; to turn the copy
alone, its slot is replaced or `merge` is taken. One clarifying sentence for 14.3.1 in both editions sent to Opus (it
changes no rule; told to the author). For mac's table of the book's rules: expected 99.
Also: compiled `m[2][0]` of a `[2][3]int` reads beyond the Array — lawful (native L2 adds no bounds check; the
author's own example of a check that is plainly above a tenth).

**Section 125, a child is handed over to another parent only between its turns (Astra, b3b9d36eb,
lmx-dev/review/astra/mail/handoff; 29 Dec ~16:00; D where marked; I read 15.9 and Opus's account, not the patch).**
Found by her, in today's kernel too: at a handing over while the child runs on its own executor all 20 000 of 20 000
registrations of the executor were lost and the child read the old parent or for a moment none. Her way: the next
turn of every executor of the branch is reserved through the mail before the graph is checked; inside a turn, in a
borrowed turn or at the end the answer is `deferred` and the driver repeats at the next turn; where the place of the
result stands in the old parent's arena the handing over is refused before the owner changes.
**Judged right.** 15.9: «Его арена, ящик и ход сохраняются; меняются надзор и размещение планирования» — what
changes are cells the child's executor reads while it runs; one arena has one thread and only the mail synchronises,
so the change is served at the border of the child's turn. (1) `deferred` with a repeat is lawful but bounded: no new
«border owed» (a long job ends its turns; the look at `running` gives nothing, by the author's word of today); the
driver repeats until the pair's time has passed (the larger of the two limits) and then refuses by words — the bound
every wait has (DECISIONS). To be stated in her page. (2) The refusal where the result's place is in the old arena is
lawful and better than moving: 15.9 gives the result no new receiver; the words name the way out (take the result or
end the wait first). (3) One int more a mailbox: accepted, bytes to be stated. For 232's release text: the fault
(a child handed over during its own turn loses its executor's registrations) is in 231 and 232 and is silent.

**Section 126, an Array by name as a row of a typed list: `xs :[1][3][2]int [a]` (mac-numbers's page,
dev/k3-work/mac-numbers/list-element/PAGE.md; 29 Dec ~16:40; after 233; D, mine; nothing run).** Both roads refuse it
today («its written extents and the source's differ»). His three ways: A refused with exacter words; Б taken as one
row, elements copied; В only the untyped list of references. **Ruled Б as a consequence:** a bare name of an Array is
its value, not its address (DECISIONS #array-address-is-written, the author, 25 Dec); a place of an Array TYPE takes
an Array value by copying its elements with the shape checked (12.1.3; ARRAY_STORAGE 2.2); a row of a typed rectangle
is such a place (ARRAY_EXPRESSIONS :83 «constructs one flat backing», ARRAY_STORAGE :750 «the grouping of a typed
Array is its axes»). :83's «`[arr2]` holds one whole reference» is said of the UNTYPED list and stays. **Boundary:**
one item fills exactly one position of the first axis and must be admitted to the remaining axes' TYPE by the rule of
assignment; where the remaining TYPE is the element itself (`xs :[2]int [a]`) it is refused with «write
`xs :[2]int a`»; a pointer item is refused (section 103); mixed rows are ordinary. Book: one sentence at :83 and its
twin when the part is green. Told to the author as a consequence.
