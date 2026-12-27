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
