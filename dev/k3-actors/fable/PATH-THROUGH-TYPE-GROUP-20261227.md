# The path to a member of a TYPE group

27 December 2026. Asked by Opus for fifth's refusal of `S\x` that steps over a group. D, mine: I read the
books, the decisions and my own pages; I ran nothing. Opus's measures on 225 (677f60eed) are his.

## The ruling

**1. A group is a level of the graph, whatever its head and however many members it has.** Semantics :300
«The group `S: int: x := 10, y := 20` remains a named `int` field containing a dense `[2]int` … The paths are
`S\int\x` and `S\int\y`. Repeated type groups use ordinary occurrence selection, for example `S\(1)int\x`»;
:426 «Its explicit element path is `Object\int\count`»; docs/DECISIONS.md «Исходник лежит в графе как
написан». A group of one member is not a special case: `S: int: x` is reached as `S\int\x`.

**2. A head of one word** (`int:`, `double:`, `lmx:`, `T:` by a descriptor variable): `S\int\x`,
`S\(1)int\x`, `S\T\a`. `S\x` is refused, and the words name the right path.

**3. A head that is not one word** (`@char:`, `[2]int:`, `[]int:`, `@:`, `@@Lmx:`). The level has no name,
so no `\name` step leads into it, and I add no step form:

- `\[2]int` cannot become one. `\[j]` already is a step of the grammar, and it means «follow the reference and
  take an element»: semantics :1978 «A graph path such as `S[i]\[j]\[k]` follows successive objects», :2189
  «`a[i]\[j]` instead follows the selected reference before the next access».
- `\@char` is in none of the four step forms (`\name`, `\(number)name`, `\(computation)`, `\[…]`).

Such a level is reached as every cell is reached, by its place among the entries: `Box[0]\t`,
`Box[0]\v[1]`. `Box[0]` is the address of entry 0, the group (WALK-NOTES section 65; the author's «да» of
25 December); a path continues through a pointer (grammar 6.1 «must yield a pointer when its result continues
navigation»); `\t` is the same second step as in `S\int\x`, a name of the arena's table over the dense
elements. The index counts every cell (the author, 26 December), so a comment written before the group moves it.

**4. What the book tells a program to write.** Semantics :412 «These are direct storage fields:
`Object\count` has no intermediate type step. Use this form for published fields and for a single
declaration»; :426 «Groups of two or more variables remain grouped when each field does not need a direct
published name». A member that others reach by a path is declared singly: `t :@char …`, `v :[2]int …`, and
then `Box\t`, `Box\v[1]`. The refusal's words for a compound head say both ways: «declare `t :@char` to reach
it as `Box\t`, or write `Box[0]\t`».

**5. What the refusal does not touch.** A bare name: :426 «The traversal exposes `count` and `limit` to the
frame under the common visibility rules through types and modifiers», so a method of the owner reads `count`
with no step. The name of an input in a call's list is not a path either. Only an explicit path is refused:
`S\x`, and also `\x`, because the leading `\` is a path from the lexical scope (grammar 6.1); its right form
is `\int\x`.

## Before the refusal is merged

1. A count by finder over the kernel's own sources, the four tables and the author's libraries
   (`docs/spec/patterns`, 131 files) of explicit paths that step over a group: one-word heads, compound heads,
   and `\x` apart.
2. Each place is mended in the same change: the path gets its level, or the declaration becomes single where
   the field is published.
3. A place in the author's own libraries comes to me first: it is evidence about the rule, not a text to mend.
4. Rows on both roads: `S\int\x` reads; `S\x` refused with the path in the words; `S: int: x` (one member)
   the same; `Box[0]\t` and `Box[0]\v[1]` read; `t :@char` gives `Box\t`; a method of the owner reads `t` by
   the bare name; `\int\x` reads and `\x` is refused.
5. `Box[0]\t` is not measured. If it does not read on 225, the refusal for compound heads still may go with
   the single declaration named in its words, and the index road is a part of its own.

## A sentence of the grammar book to mend (no rule changes)

Grammar 7.2.1 (:1205) says of the single `value :int 5`: «In `Plain\int\value` the value is known … In
`Structured\int\value`». Semantics :298 says «there is no intermediate `int` field», :412 the same. Both
editions: `Plain\value`, `Structured\value`.

## Not asked of the author

No sentence is missing and the general rules give one answer, so there is no question. He is told the
consequence: a group whose head is not one word has no step of its own name. A step that names such a level
would be a new form of the grammar, and that is his.

## Measured by Opus (27 December, the tool of 226, translation only; his measure, not mine)

- `Box: @char: t "c" u "d"`, `Box[0]\t`: refused, 11 «a step through a bare `@` with no written value of a
  known model: declare the place with its model, `p :@X`». `Box: int: x 10 y 20`, `Box[0]\y`: the same.
- `Box: [2]int: v (4 5) w (6 7)`, `Box[0]\v[1]`: refused, 15 «An index of a member of a path is not written yet».

So the refusal's words name the single declaration only (condition 5), and the road by index is fifth's next
part: with a written index over a known Structure the model of the cell is known at translation. The page and
the mended sentence of grammar 7.2.1 are on main (8b1d63f72). The count is with finder.

## The author's libraries: the rule stands, and it is his own (27 December; D, mine; read, nothing run)

Opus brought two places of `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx` from finder's table and asked:
(a) his text to mend, (b) a compound head is no step, or (c) inputs differ from DATA. **Ruled: (a).**

**The two places are false hits.** finder tied the member's name to a group of another Structure.
- :3423 `policy\boundValues[0]`: `policy` is what `FxSourcePolicy\make` returns, and that is
  `out :@ (merge(@FxInputPolicy, ()))` (:402). `FxInputPolicy` (:369) declares `source :@ 0`, `positions :@ 0`,
  `boundPositions :@ 0`, `boundValues :@ 0`, `pendingPositions :@ 0`, `sourcePolicy :int 0`, each singly.
- :1622 `result\next`: `result :@ (merge(@FxBounce, ()))`, and `FxBounce` (:1599) declares `done :int 0`,
  `value :@ 0`, `next :@ 0` singly. The group `@: items next` of :2349 belongs to `FxSeqBind`.

The pair is the rule applied knowingly: the constructor groups its five inputs under one `@:` and reads them by
bare names; the Structure whose instances are read by a path writes the same five names singly.

**The sentence that decides** is the author's own, lmx-dev/redesign/astra/01-LMX-rules.ru.md, section 4:
«Поле массива в графе называется соответственно `int` или `T`; пути к его элементам проходят через это поле:
`S\int\a`» (:57) and «**Правило оформления примеров, уточнённое автором:** для публикуемого хранилища
используются одиночные объявления, чтобы имя поля было доступно напрямую. В остальных случаях существующие
группы из двух и более переменных сохраняются; объявление одной переменной переводится в одиночную форму:
`int: a := 5` → `a :int 5`» (:63). So (b) is not it: a group gives its members no direct name, whatever its
head. And (c) is not it: the line runs between published storage and the rest, not between inputs and DATA;
inputs in a group are read in the frame by bare names (:59 «В кадре объявленные имена доступны по общим
правилам связывания»).

**Real places, which I found myself** (my script over the 131 files: 495 owners with a group in DATA, 752 with
single declarations; no path `Owner\member` by the owner's own name steps over its group):
- `RxPatternOwner` (:4746) and `RxCursorOwner` (:4770): `@: engine := 0, config := 0`, `@: engine := 0,
  state := 0`; made by `merge` and then read and written as `owner\engine`, `owner\config`, `owner\state`
  (:4753-4754, :4762-4763, :4774-4775, :4783-4784);
- `FxArrayIndexDefaults` (:2084): `int: hasReduction := 0, hasStop := 0`, copied into the profiles and read as
  `heldContext\hasReduction`, `heldContext\hasStop` (:2019, :2024);
- the contexts read through `heldContext\…` (count, inputs, write, term, multiply, identity, start, stop …) are
  not sorted by me; the same code stands in `src/regex/support.lmx` and `src/array_expression_ops.lmx`.
These are published storage that the migration of 14 December left in groups. By :63 they are written singly
(`engine :@ 0`, `config :@ 0`), as `FxInputPolicy` and `FxBounce` are in the same file. It changes no rule and
no behaviour of today's kernel; the author is told, not asked.

**Consequences for the work.**
1. All three real places go through a bare `@` to a made Structure, so a refusal at translation never sees
   them. The step by name found at run (plan item 37) gives the same answer as the static path: it looks among
   the entries of the Structure, and a member of a group is not an entry. That is a part of its own, after the
   static refusal, with rows on both roads; until it is built the difference is named.
2. The library is mended before either refusal reaches a tree its programs are run by.
3. finder's 33 «decided» were tied by the member's name; each is checked by the Structure the path reaches.
   The trial build is the judge, for the 2343 undecided as well.
4. Our own texts write a group of one as the single form (`@char: t` in our test becomes `t :@char`); a group
   of one written by a user stays a level by the general rule.

## Two more places, found by mac-haiku (27 December; D, mine; I read the library and ran one read-only count, nothing else)

mac-opus brought two places outside my list of three (`dev/k3-work/mac-haiku/path-group-227/CANDIDATES.tsv`).
Both are mended to single declarations, by the same sentence of the redesign rules (§4 :63).

**A correction of my own count first.** My script of this morning saw only a group written on one line
(`@: engine := 0, config := 0`). A group written as a block — the head alone on its line, the members beneath —
is the same group, and the script missed it. Counted again with both writings (`docs/spec/patterns`, without the
assembled `LMX_Receivers.lmx`): 15 Structures hold a block-form group; of those named in `merge(@…)`, `copy(@…)`
or `:@Owner` there is one, `FxRetryPostJob`. The four profiles are among the 15 and are named by nobody inside the
library. The other ten (`FxGroupBy`, `FxAllOf`, `FxEquals`, `FxStdWindows`, `FxStdGroupAdjacent`,
`FxSequenceDifference`, `FxTrimMember`, `FxTrimInputs`, `RxSelectAt`, and the test's `FxAdapterUnused`) I did not
open; mac-haiku's table judges them.

**1. `FxRetryPostJob`** (`src/coreComparisonGroups.lmx:151-155`): applies. The instance is made at :338
(`job :@ (merge(@FxRetryPostJob, ()))`); the four members of the `@:` block are written by path (:340 `job\request`,
:341 `job\retryOn`, :343 `job\delay`, :347 `job\complete`) and read by path (:170 `\request`, :239 `job\complete`,
:256 `job\retryOn`, :269 `job\delay`). The fifth pointer field of the same Structure, `finalResult :@ 0`, is
already single. Right text: `request :@ 0`, `retryOn :@ 0`, `delay :@ 0`, `complete :@ 0`.

**2. The profile blocks** (`src/array_expression_ops.lmx:249-273`, `start`, `kernel`, `reduce` in the four
`FxArray…Profile`): applies. They are neither a sample nor a list of inputs. The library's comment above them
(:235-237) reads «Ordinary declarations copied into operation contexts; names are library DATA», the contract page
(`docs/spec/TENSOR_EXPRESSIONS.md:315`) calls such fragments «код описаний LMX, предназначенный для подключения к
существующему контексту методов», and the library's own methods read exactly these names by path through the
context: `context\kernel` (:96), `heldContext\start` (:176), `heldContext\reduce` (:189). So the names must be
entries of the context, which a member of a group is not.

- It is the case already decided as `FxArrayIndexDefaults`: the same untyped owner, the same method
  (`FxArrayIndexedCell\at` reads `hasReduction` :174, `start` :176, `hasStop` :179, `reduce` :189 in a row), and
  `FxArrayIndexDefaults` has no use but its copy into these four profiles. «The defaults apply, the profiles are a
  doubt» contradicts itself.
- An untyped owner is a doubt about a READER (which Structure arrives). It is no doubt about a DECLARATION whose
  purpose is written beside it.
- The form. `start :@ @(FxArrayInitialStart\make)` (the library has 983 lines `:@ @(`); `` kernel :@ `*` ``,
  `` reduce :@ `+` ``, `reduce :@ min`. The value is carried over as written: the rule's own example,
  `int: a := 5` → `a :int 5`, moves the TYPE and the name only. A backtick-quoted token is a name (grammar :166-175),
  and a single pointer declaration with a name for its value has precedents (`heldContext :@ context`). There is no
  precedent of a backtick name in that place, so the edited file goes through the syntax check; a refusal comes
  back to me with its words, and nobody invents a form.
- NOT judged here: whether `min` and `` `*` `` as values of a pointer need `@(…)`. The question is the same before
  and after the mend and is no part of it.
- The contract page writes the same four profiles with `@: kernel := …, reduce := …` (`TENSOR_EXPRESSIONS.md:288,
  :294, :300, :306`). It is mended in the same change, so that the page and the library show one writing: a user
  who copies the page's profile into a context gets fields the library's readers cannot reach.

**The 26 fields read through `heldContext`.** The readers stay as written: `heldContext\x` is right. What the rule
asks lies on the declaring side: a Structure the library offers as such a context declares those fields singly.
In the library that side is `FxArrayIndexDefaults` and the four profiles. Of the other names, eight have no
declaration in `src` at all (`reductionCount`, `mapToState`, `readRhs`, `admit`, `copyValue`, `solve`, `layout`,
`finish`): the caller declares them. Six have declarations I did not sort (`multiply`, `hasResult`, `term`,
`empty`, `identity`, `stop`; `hasResult` is single at `generic_functions.lmx:361`).

**The 402 pairs of mac-haiku's table.** A match by the member's name is a candidate and nothing more, and nobody
edits by it. A place is mended when the library itself makes the instance (as in 1) or writes the declaration's
purpose beside it (as in 2). For the rest the judge is the kernel: the refusal at translation for a path whose
Structure is known, and the step by name found at run (plan item 37) for a path through a bare `@`, on a tree by
which the library's programs really run.
