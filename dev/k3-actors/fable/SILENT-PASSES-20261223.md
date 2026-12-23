# Where the translator passes without a word what it cannot write: the first ten places (fable_pc, 23 December 2026)

Asked by Opus after eight silent faults in one day. **By reading alone, nothing run.** Read: `walk.lm2` by its own
phrases («as it stands», «passed over», «any other») and the bodies they stand at; the default branches of
`l1_emit_expr.lm2`, `l1_emit_decl.lm2`, `l1_emit_fn.lm2`, `unit.lm2`, `unit_declarations.lm2` by the same phrases.
Not read whole: any of the files. The programs are the smallest I can write for each place and are NOT run; a place may
be guarded upstream by a check I did not meet. Haiku runs them; a program that is refused with true words strikes its
row.

## What the eight have in common: three shapes, one cause

**The cause: a default given to what was not recognised.** A question about a cell has the answers «it is this»,
«there is none», and «I do not know this form». The code has two exits for the three.
- **A. «None» answered for «unknown».** `void`, 0, an empty text, «declares no place», returned where the cell is there
  and its form is not known. The caller cannot tell and writes nothing.
- **B. The name written as it stands.** A word no reader knew goes into the L1 text, and L1 prints a head no binding
  names as it stands, so two stages each trust the other; the C compiler is the first to judge, and says nothing if
  the name happens to exist in C.
- **C. The cell never reached.** A loop over the cells of a Structure takes those it knows and steps over the rest.

## The places

| # | place | shape | what passes | the smallest program (not run) |
| --- | --- | --- | --- | --- |
| 1 | `walk.lm2:7985-7989`, `named`, `seen = 0` | B | a word that no declaration has is written as it stands («the name of a TYPE, of a Structure or of a door, or the word after a step») | `run:` / `    return: nosuch` |
| 2 | `walk.lm2:8177-8182`, `plain` | B | a Frame that is no call of a method: `head(first, second)`, the head as it stands. A C function is called with no `c.` door | `run:` / `    return: strlen("ab")` ; and `return: nosuch(1)` |
| 3 | `walk.lm2:7619-7632`, the call by the name of a variable | B | «of a TYPE that the walk does not know; its actuals are walked and it is written as it stands»: only a number is refused; a pointer to what is no method is called, the actuals unchecked | `run:` / `    p :@int 0` / `    return: p(1, 2)` |
| 4 | `walk.lm2:4340-4378`, `result_type` | A | the TYPE of `return:` is found only as a word under a run of `@`; a `return:` that is there with a TYPE of another form falls to the last line, `void` | `G:` / `    return: [2]int` / `    f:` / `        …` ; and a `return:` of two cells |
| 5 | `l1_emit_expr.lm2:1239`, `type_text` | B | «any other name is written as it is»: a TYPE name that is no system TYPE and no door reaches C as an identifier | `x :Nosuch 0` in a method, where the walk let the word through by 1 |
| 6 | `l1_emit_decl.lm2:164-178`, `word` | B | «any other word as it is»: the same for the TYPE word of a declaration; only a SYSTEM type that C spells no type is refused | a field `a :Nosuch` in a `layout` record |
| 7 | `l1_emit_decl.lm2:372` | B | «any other name is written as it is» for the name of a declaration | to be found by the run of 1, 5 and 6 |
| 8 | `walk.lm2:9116-9117`, the owners above a callee | A | «an owner that holds no place of its own … hands nothing down: it is passed over, and a caller that stands outside it is no refusal» | a method of a group inside a group that holds only groups, called from another module, the inner method reading a place two levels up |
| 9 | `unit.lm2:1368`, `unit.lm2:1450`, the reach and the frame | C | «any other Structure is a statement or a call, whose cells are visited in turn»; «any other cell is a statement»: a form the walk refuses later is counted here as visited | a call inside a form the walk notes as not written yet, the callee reached by nothing else |
| 10 | `unit_declarations.lm2:3`, `:244`, `:277` | C | a Structure named `layout` or `tls` «that holds methods is a group, whatever its name, and is left alone»; «the cells of a field are not read» | a `layout:` holding one record and one method |

Not counted as faults, though the words look alike: `walk.lm2:8185` (a Mix mark among the operands is passed over: the
author's rule, grammar 2.8.1); `l1_emit_decl.lm2:628-646` (`void` only where DATA has NO `return:` cell: an absence,
rightly a default); `walk.lm2:669` (`include:`, `import:`, `os:` passed over as at the root).

Seen and to be read next, not yet judged: `walk.lm2:2949-2952` (the head comment says only `const:` is a modifier that
holds declarations, while `:2551-2562` now knows `required`, `const`, `context`: the comment is stale, the code may be
right); `walk.lm2:3736`, `:3757` (a TYPE the view does not give: «its record as written»); `walk.lm2:5666` (a TYPE of C
«written as it stands» beside a TYPE word the walk does not know, «which is a refusal»: the right form of B, see below).

## The general mend (D, mine): two rules and one count

1. **A default is given only for an absence, never for the unrecognised.** Where a method asks a cell and no known
   case takes it, it notes the form («not written yet», with the cell) and does not return the neutral value. This is
   the rule the walk already states for itself at `:331`: «any other cannot be told and is not passed over». It is one
   rule for shape A at every place, not a list of forms.
2. **A name is written unresolved only on the far side of a door.** Every name the walk puts into the L1 text is one
   it found: a place, a method (its C name), a TYPE of the closed set, a record of a layout. «As it stands» is lawful
   only where the head or the left side is the door's, `c.`: there the name is the foreign language's and the C
   compiler is its judge (the author, 6 Dec: a foreign name is written as in the foreign language). Everywhere else
   an unresolved name is «the name names nothing». Then L1 need trust nothing: a head no binding names is a door's or
   a fault of the walk.
3. **The count, as Opus proposes, for shape C:** for each method, the cells of its tree against the cells the walk
   took or noted. A temporary set of the walk for that method, given back with it, no mark in the graph. A cell
   neither written nor noted refuses the method with that cell. It names no form, so it also catches a place this
   page missed.

Order: 2 first (it is the shape behind `Holder\model\a` and the cheapest to state), then 1 at the ten places, then 3
as the net. Each as its own commit; the proof of each is that the kernel still translates to the same C (it should
have none of these) and that the row's program is refused with true words.

## After Opus's acceptance (the same day)

Rule 2 and rule 1 at the ten places go to sonnet after `context`. Haiku runs the programs (rows 1-6 and 10 sent as
sources S1 … S10; rows 7, 8, 9 have no program I trust). Rule 3 goes to helper after the present step, since the
visit of a cell is helper's. What «taken» is, as told to helper:
1. Taken: at the cell's VISIT (the one place where the walk comes to a cell to write it and hands its record down),
   when the visit ends with 0. Noted: a note or a refusal names it. Only asked about (a fill to classify, a lookup of
   names, a scan of places): neither.
2. The set: a temporary table of the walk for the method in hand, keyed by the slot's address, given back with the
   method; the table of addresses fifth moves out of GraphTool.
3. The check at the end of the method: one plain walk of the cells of its CODE; a cell neither taken nor noted refuses
   the method with that cell.
4. Passed over by rule, by the writers' own test: a Mix mark, a comment, a disabled Structure. A nested group or
   method has its own count.
5. First a report over the kernel and the cases, then the refusal; the kernel's C byte for byte.
Reading goes on from place 11 when Haiku's results are in.

## Haiku's runs (tool 4974a467b): NONE of the rows is a silent pass

All eight programs are refused by the tool with true words:
1 `return: nosuch` → 11 «the name is not declared»; 2a `strlen` with no door → 15 «call_method strlen»; 2b
`nosuch(1)` → 15 «call_method nosuch»; 3 `p(1, 2)` → 15 «an operation whose operands only a conversion joins p»;
4 `Maker\make()` → 15 «call_result make»; 5 `x :Nosuch 0` → 11 «the TYPE of the place names nothing Nosuch»;
6 a layout field `a :Nosuch` → 11 «a declaration spells a type word that is no system TYPE and no type of the unit»;
10 a method inside `layout:` → 15 «frame_nogroup layout in the root».
**Rows 1-6 and 10 are struck.** The default branches I read are there, but each is guarded before it is reached.
Rows 7, 8, 9 had no program and remain unproved guesses.

**What this says of the audit.** Reading for the words «as it stands» and «any other» finds default branches, not
faults: a default branch behind a guard is no fault. The three shapes still describe today's eight real faults, but
none of my ten places is a ninth. The order «rule 1 at the ten places» for sonnet is therefore withdrawn; rule 3 (the
count of cells taken or noted, as a REPORT first) stays, because it measures and does not guess.

**The next step, in place of «reading from place 11»:** start from the eight faults that did pass. For each, the
line where it passed (the mending commit shows it) and what guard it slipped by; then look for the siblings of THOSE
lines. I ask Opus for the eight commits.

**Lesson.** A place found by reading is a hypothesis until a program shows it; I wrote ten rows and a general mend
before one of them was run. The programs should have gone to Haiku first and the page after.

## The faults that did pass, read from their mending commits: four shapes, not one

1. **A nested walk overwrites the outer one's state** — an index with two paths, b440a2abc. The mend saves and
   restores seven fields of `WalkState` (`path_cell`, `path_owner`, `first_cell`, `first_owner`, `container`,
   `method_ref`, `callee`) at three sites. Every cell was visited; the inner path's answer stood where the outer one's
   was expected. General mend (D, mine): what describes ONE path or expression is a record local to the method that
   walks it, handed down by address (the author, 14 Dec: work in the frame). Each `kept_…`/restore pair in walk.lm2
   marks a field in the wrong place. The count of cells does not see this shape.
2. **A classifier of cells with «any other is …»** — `context` in a module of nothing else, ed384d651; a prototype
   with `return:`, 9cea97ad8. A cell of a known form fell into the wrong class and was never taken. Rule 3 nets it.
3. **The TYPE decides the meaning and the general form was written** — `u := b` of two Arrays, 16fbe9cdd; a char
   Array's text, fc314fc97. Every cell was taken, by the scalar's rule. Net: slice 1 of OPERATOR-BY-TYPE; a TYPE
   family with no branch is refused, never given the scalar's branch.
4. **An absent value given the machine's zero, or read as it lay** — a left-out input written `0`; `missing`. The
   book: html :3521 «the runtime does not invent a type or an initial zero»; :3637 the place «retains the distinct
   `uninit:int` type; ordinary int admission rejects consumption». An admission refusal at translation, told by the
   look the author ordered today (the method's text says which inputs it reads).

Siblings sent to Haiku as programs before any page, 28 in five groups, each a variation of the mended case's own
test: A nested walks (8), B Arrays where a scalar's rule would be written (5), E no value (7), C written values of
Arrays (5), D a modifier block as the only DATA (3).

## The siblings, run (Haiku, tool 518ab7b8d; journal family-run/aud2-1105.log)

Programs first this time, and they found real things.
- **New, a silent wrong value: B1.** `u :[2]int b`, a declaration of an Array from another Array: the C makes `u` and
  fills it with zeros, nothing is copied from `b`; `u[0]` reads 0 where the rule gives 1. The sibling of `u := b`
  one step earlier. Shape 3.
- **Shape 4 confirmed in six forms.** E1, E3: a left-out input that is read is `int lm_d1 = 0;`. E4: a left-out
  pointer input is 0 and the program falls (exit 139). E5, E6, E7: a local declared with no value and read
  (`int a;` then `int b = a;`). E2, left out and not read, is right. D, mine (html :3644, :1437): where no path gives
  the place a value before the read (E5, E6) the translation refuses; where some path does (E7) native L2 is unchecked
  and the interpreter refuses at the read.
- **A false refusal: D3.** `context: int: x y`, a row of the author's own table (html 17.3.1), is refused 11 «context:
  with a name and no TYPE x».
- **A refusal of the wrong kind: B4.** An Array as an input: 11 from the L1 emitter («a head that is no word … has no
  C header form») where it is 15, not written yet.
- Rightly refused as not written: B2, B3, B5. Right values: C2, C3b, C3c, C5, D1, D2. No fault: C3a (a `double` handed
  to an integer input by the row `double → int`). Open: C1 (the element of `[3]char "ab"` past the text reads 0; no
  rule of mine), C4 (the Reader refuses an input with a text as declared value; the source line asked).
- **Group A did not reach its point**: the test's `Box`, held by value with a written Array field, is refused (15)
  before any index. Haiku runs it again with the field filled in `run`.

## Group A reached its point (Haiku, third run, on the declarations of `tests/index_paths.lm2`)

A1 an index inside the index, A2 a call with a path actual inside the index, A4 the indexed path on both sides of `:=`
and of `+=`, A5 a conditional of two paths inside the index, A7 the address of the indexed path read back, A8 a cast
inside the index: all run and give the expected value. A3 dropped (the template has no call of two inputs).
So no live sibling of the nested-walk fault was found by these six forms. The page
WALK-STATE-IN-THE-FRAME-20261223.md stands as the removal of the shape (111 restores), not as the mend of a known
wrong value. Programs: `dev/k3-work/haiku/family/audit/walk/`.

## Rule 3, as it came out (helper, tree 8eee933fc; no change of the common walk.lm2)

My word «visit» was wrong for the translator: the bodies are written by the `state_*` methods of walk.lm2, not by
GraphWalk. What stands:
- **A writer** is a method handed a cell (by slot, or by node) and the text it writes into: 79 by that sign.
- **Taken**: a writer returned 0 for the cell. Two form writers write parts themselves: `block` (the element, its
  name, the head of the TYPE) and `named_path` (the segments of a call's path); four marks for those.
- **The kernel's named methods:** code cells 9016, taken 9016, unaccounted 0.
- **The root** is not closed: 644 cells. Fields of layout records and the places of an owner written by `hidden` are
  in the output through readers the sign does not see (the sign is widened, a rule of the count, written out);
  `include` and `end` are passed over by a rule; 103 unnamed literals are not sorted yet.
- **Where it lives (decided with helper):** a count made by the acceptance on the tool's C, a column «cells neither
  taken nor noted», expected 0. No line of it in the kernel's sources. The marks are anchored by function name; a
  lost anchor fails the count with its own word.
- **What it does not prove:** that what was written is right. The cases do that.
