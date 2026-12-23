# The walk asks one cell 565 times: the record of a cell and the list of a container (fable_pc, 22 December 2026)

Asked by Opus. Numbers: helper, `dev/k3-work/helper/sampler/RESULT-20261222.md` (705 million searches of a name
by address in one translation of the kernel, 1.25 million different addresses; 184 million repeat the address of
the call before). The passes: haiku, `dev/k3-work/haiku/WALK-PASSES-20261222.md` (tables 1 to 3; table 4 was not
filled when I read), and my reading of the heads of the methods it names in `kernel/walk.lm2`. Paper only: I ran
nothing. **D** is a derivation of mine. Sonnet writes it, after `p@\x` and `immutable`.

## 1. Two causes, not one

**The question repeated down a call chain.** `Printer\arena_place\field` (`printer.lm2`, group `arena_place`) finds
the name by the address, the TYPE of the value, its family, and for a named Structure the head of a declaration,
which asks the name again; it returns one int and the rest is lost. `disabled`, `occurrence`, `be`, `aliased`,
`headed` each begin with it on a cell their caller has just asked (helper's five callers: 22.6, 16.0, 11.0, 3.7 and
2.5 million repeats in a row).

**The same cells walked again for every query.** The walk of a body is one loop
(`state_slot_indent_text_to_int\cells`, :1845, with `statement` :2299, `declaration` :2492, `array_block` :2150).
But every name a statement uses, every place that needs its position and every header starts a walk of its own
over the cells of the container, and each cell it passes is asked the question again:

| # | Query walk | What it asks of the container |
| --- | --- | --- |
| Q1 | `state_slot_limit_to_int\headed` (:1643, :1668, :1697) with `state_slot_kind_to_int\declaring` (:1332) | which cell before this one declares the wanted name, and with what TYPE |
| Q2 | `state_container_cell_size_to_int\before` (:1726, :1748, :1782) | how many places are declared before a cell: the position of a place among its owner's |
| Q3 | `state_holder_text_to_int\own` and `signature` (:2851) | the inputs of a group in the order of their declaration |
| Q4 | `state_slot_indent_text_to_int\block_declares` (:2378, :2402) | whether a block declares the wanted name |
| Q5 | `state_holder_name_to_size_t\occurrence` (:843) | which occurrence of a name a cell is among the fields of its holder |
| Q6 | `Unit\state_slot_key_to_int` `declaring`, `declared` (`unit.lm2` :1371-1395) | Q1 again, written a second time in the unit |
| Q7 | `state_shadow_to_int\between` (:5509) | whether an owner between two levels declares the name |

One of them is quadratic by its call alone: `state_entry_text_to_int\block` (:3690-3705) calls `before` once for
EACH input of a group, with `state\want_at := count`, to get the name of the input number `count`; the same loop
stands again for the lexical input (:3737). The walk already keeps one table against this, the index of the names a
container declares (`state_container_to_ref_index\get`, :1522: «made at its first search and kept (… a list of a
thousand statements read from its first cell for each of them made the walk quadratic)»). It serves Q1 alone.

## 2. The cure for the first cause: the record of a cell

Fifth's method is the cure. One method of the component `graph` fills a record that is a LOCAL of its caller: the
place, its value, its name, its TYPE, its family, its kind, and for a declaration its TYPE head. The walk asks it
once when it comes to a cell and hands the record down by address; the callee takes the record and asks nothing.
Nothing is keyed by an address of the graph and nothing outlives the visit: it is the frame of the walk (the
author, 14 December: work in the frame), no shadow structure. The interpreter's walk fills the same record.

## 3. The cure for the second: Q1 to Q7 are one question

All seven ask for the same thing in different cuts: **the places a container declares, in the order of their
declaration, each with its name, its TYPE and the cell that declares it.** That list is the frame of the owner as
the method will have it. **D**: it is made once for a container, by one reading of its cells with the record of
section 2, where the index of names is made today, and the queries read it: Q1 and Q7 look a name up in the lists
of the enclosing levels, up to the cell that is being written; Q2 is the position in the list; Q3 is the list
itself; Q4 is a membership; Q5 counts equal names before a position; Q6 asks the walk.

It is a temporary table of the walk for the translation in hand, as the index of names is today, released with the
state; the graph gets no mark and no field. The author, 18 December, for the parser: «может использовать сколько
угодно своих _временных_ таблиц». The interpreter needs the same list to make the places of its frame (fifth's
page, part A), so it is written once for both.

What does NOT fall together: the walk that writes the statements stays the one walk; the queries are not passes to
merge into it but lookups it should not have to repeat.

## 4. Steps, each leaving the written C byte for byte the same

«The same C» is said of what the tool WRITES: the tool built from the changed walk translates the kernel's sources
of the commit before, and the acceptance's sources, to the same bytes as the tool before did. Generations and the
acceptance after every step.

1. The method of `graph` and its record; `Printer\arena_place\field` answers through it. No caller changes.
2. The takers, one a commit, by helper's numbers: `disabled`, `occurrence`, `be`, `aliased`, `headed` take the
   record. The printer and the builder take it the same way (helper's step, the name first).
3. `block` (:3690, :3737) reads the inputs once: one loop over what `own` already lists, in place of one call of
   `before` for each input. The order is the same by the walk's own words (the head of `own`, «the same list that the
   calls take, `before`»).
   The same for `state_table_to_int\open` (:3345-3373): it calls `before` once for each place to count them and
   once more for each place to name them; one loop over the same list (found by Opus).
4. The list of a container, grown from the index of names: name, TYPE, position, cell. Then the queries move to it
   one at a time, Q2, Q3, Q4, Q5, Q1, Q7; while a query moves, a check build computes both answers and stops where
   they differ, and the old scan leaves in the commit after.
5. `unit.lm2` loses its own `declaring` and `declared` and asks the walk (Q6).
6. The measure again by helper's sampler; what is left above the noise gets its own line.

## 5. Two things I saw on the way

- `walk.lm2` :3344 says of the table of an owner's places «more than 63 places»: only the comment is old
  (corrected by Opus: `table\words := count / 64U + 1U`, :3373, grows with the count). No limit stands there.
- `state\scopes` (:1533, :1540, :84) is a table of 64 rows searched in full; it is a cache that gives up its oldest
  row (:1539-1551), no ceiling: where a row is gone the index is made again, and where it «could not be made … the
  scan reads as it did» (:1528). **For step 4 this changes:** the list is then the one source of seven answers, so
  it is kept for every container that is asked, in a table that grows with the count, for as long as the state
  lives. No eviction and no «too short to be worth it»: either would keep the old scans alive as the fallback.
- Haiku's table 1 gives no callers («none in the 7 files» in every row) and table 4 is empty; the script matched
  nothing. The steps above do not lean on them; the order inside step 2 leans on helper's counts.

## 6. Step 4, the record of an entry: helper's page judged (evening)

`dev/k3-work/helper/steps/LIST-PLACES.md`, read against `walk.lm2` of main 5334c068b (the line numbers of the
sections above are of the morning's tree). The entry is right; four changes went to helper before code.

1. **Not in the traversal of the index of names.** `fill` goes from the last cell to the first and keeps the number
   of the TOP cell for every member (:1776, :1791, :1850); the index asks `declaring` (:1664, word tests), while
   `before` skips disabled cells (:2069) and counts members by `classify` and `structure` / `pointed` (:2114-2120);
   `get` answers 0 with no wanted name (:1869). The list is built by the body of `before` turned into a builder, one
   forward pass. The check build prints where the names of the list and the names of the index differ: two
   predicates for «what does this cell declare» is the fault itself.
2. **One pass gives every field.** `levels` is counted before the members are read (:2087-2092). The copy to state
   mirrors the two branches: an entry with head 0 leaves `want_levels` untouched (its one reader, :3139, stands under
   `want_head != 0`, :3128). The modifier flags are arguments of the builder from 0.
3. **No `type` in the entry yet.** No reader of this step reads it, and it is the field that costs and touches
   state (`kept` :1705; `kept_door`, `known = 2` :2024-2034). It comes with Q1, in the form Q1 reads.
4. **Purity, not eviction, is the question of order.** **D**: `before` is no function of the container alone:
   `Walk\state_name_to_ref_lmx\structure` looks a head's Structure up from `state\method` or `state\origin`, where
   the walk stands, and leaves `state\named`, `state\rule`, `state\ambiguous` (:6029). The builder saves and puts
   them back; the check build compares the old answer with the list at EVERY ask, and those three fields; a
   difference is a fault of today's tree (a TYPE word resolved from the asker's place) and comes to me. The table
   is the walk state's own: rows never moved and never given up, found by a hash of the container's address,
   released with the state (section 5).

## 7. Stage 1 of step 4: helper's check run, and what the two lines were

Helper's report (his run, not mine): the check build over the kernel's sources ended with exit 0 and the product
of the base; every ask of `before` got the same places from the list. Two lines of difference, one case twice: the
old call leaves `state\named = 1` and a `state\rule`, the builder leaves none.

That is no difference of an answer. `named` is the count of ONE lookup (`level` resets it at its entry, :5465) and
`before` promises nothing about it. **D**, by reading: every read of `state\named` stands right after its own
lookup or reset (:775, :1082, :2597, :2834, :3408, :5695, :6282), with one weak place: `structure` of a head reads
it at :6029-6037 after `Walk\state_name_to_ref_lmx\structure`, which does not reset it where there is no holder to
start from. `state\rule` has no reader in `walk.lm2` (64 writes); `tests/walk_check.lm2` :227 reads it after its
own call.

Sent to helper: the builder stays as it is; a commit of its own puts `state\named := 0` at the entry of that
lookup, proved by the same C on the kernel's and the acceptance's sources; the check runs over the acceptance's
sources too (a name that resolves differently from two places is a thing of small test programs); the STOP of the
check is the answers only, the state fields are a printed count; the names of the list are compared with an index
filled locally for the check, so that no container is skipped. Then `block` and `open`, then `before`.
