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
