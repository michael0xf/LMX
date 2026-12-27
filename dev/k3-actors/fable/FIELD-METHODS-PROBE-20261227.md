# The methods that only a field names: the probe state judged (fable_pc, 27 December 2026)

D, mine. Asked by `opus` and `mac-opus` before any code. The design judged:
`dev/k3-work/texts/field-methods-probe/DESIGN.md` (f0f7c0ab1): the program is walked to `listed` in the state S; a second
state P takes the methods of S as written, tries only the methods of fields, is thrown away; S goes on with those P let pass.

**What I read:** `unit.lm2` (`walked`, `write`, `from`, `listed`, `left`, `addressed`, `needs`, `fill`, `judged`), `walk.lm2`
(`state_entry_to_int`), `l1_emit_fn.lm2:530-546`, `l1_headers.lm2:636-660`, `native_thunks.lm2:346-360, :575-582`,
`layout.lm2` (the tables by the number of a method), and mac-finder's inventory `dev/k3-work/mac-finder/walk-mark-228`
(42130c4b8). **Which kernel:** the shared checkout, released 226 (d52cb02c7); the line numbers below are its own. mac-finder's
lines are of the candidate of 227. **What I ran:** nothing. Every statement below is by reading.

## The verdict

The probe is the right road of the three. A mark to go back to is an open list of fields (422 and growing); a text and lists of
its own for each method means joining tables whose numbers stand inside the written text; a judge before the writing would be
a second writer. P is the same writer run on fewer methods.

It is right on one footing, which the page should state as its rule: **S is the only writer and the only judge; P only says
whom `listed` leaves out.** Then a fault of P cannot put wrong code into the product. It can do two things: cost a pass, or
take machine code away from a method that could have had it. The second is silent, and points 2 to 4 are about closing it.

## 1. A refusal does depend on S: the pointer to the graph

- `listed` takes the ADDRESS of every method of a field (`:2477`, `Walk\state_entry_to_int\address`), so each stands in
  `by_address`.
- At every «all is written» turn `addressed` (`:1736-1756`) closes `reads_graph` over `call_from`/`call_to` **by group**
  (`needs`, `:1757-1795`: `group_of`, `need[g]`) and keeps an entry for each addressed method whose group takes the pointer.
  An entry that is not written stops the walk hard (`:1034-1046`, return 1): `aimed_walked` stays 0 and `walked` (`:227-231`)
  sets `aimed_none`.
- In a P that begins with «method and bound TYPE» alone the methods of S have no group: the groups are locals of `from`
  (`gnodes`, `gbound`, `as_prototypes`). `group_of[n]` is then `groups`, and `needs` drops every edge by
  `from < groups && to < groups`. A method of a field that calls a graph-reading method of S, or that stands in a group of S
  that takes the pointer, is answered «takes no pointer» by P and gets no entry there. P lets it pass; S makes the entry.
  Where the entry is written, only the cost is lost. Where it is refused, S stops hard and the pass of today writes no method
  of a field at all.
- The other direction P cannot see at all: a method of a field that reads the graph makes its group in S take the pointer, and
  a method of S that calls into that group and whose address was taken needs an entry it did not need before.

**What P must be given:** for each number of S its CLOSED answer (the raw `reads_graph` of S is not closed before `needs`;
`addressed` closes a copy and puts the raw back), and for each group of S (node, bound TYPE, prototypes or bodies) whether it
takes the pointer, so that a group P opens with the same key begins from it. The reverse direction I would not chase: S meets
it, at today's price.

## 2. The assembly is outside both nets, and `judged` writes the arena

`needs`, `judged` and `fill` run after the loop (`:1220-1250`), when `aimed_walked` is 1 and `aimed_again` is 0, so `walked`
takes neither branch of `:227-241`. A refusal said there because of a method of a field («a method that reads the program
graph is called where no pointer to it stands», «…where no call of it is recorded», «the address of a method that reads the
program graph is taken…») refuses the PROGRAM today, with no pass without that method. No row shows it; it is owed.

The page does not say whether P runs the assembly. It has to:

- If P does not, this class stays as today.
- If P does, `judged` must not run as it stands: it adds C names to `arena\free_names` (`:2376-2384`) and sets
  `arena\own_candidate` (`:2403`). `free_names` is cleared only in `write` (`:284`), and the emitter reads it
  (`l1_emit_fn.lm2:538-540`) to mark a definition as asking nothing of the kernel's graph. In P a method of the kernel that S
  holds is judged without the calls and the asks of S, so P may call it free where the whole unit does not; the name stays in
  the set and the product carries a wrong mark, with no word. `needs` and `fill` write the state alone and may run in P.

## 3. What outlives P is the arena: a short list, and it can be checked

The 422 fields of WalkState are P's own and go with it. What stays is what a walk writes into the arena. By mac-finder's table
`walk.lm2` and `unit.lm2` write 10 of the 63 fields of KernelArena: `aimed_left`, `aimed_again`, `aimed_none`, `free_names`,
`own_candidate`, `own_product`, `spelled_names`, `spelled_count`, `spelled_room`, `ready`. In 226: `ready` of a state zeroes
`spelled_*` (`:134-139`); `left` sets `aimed_again := 1` and may set `aimed_none` (`:2524-2525`); `judged` as in point 2.

**Rule:** P leaves the arena as it found it, but for `aimed_left` and the names it interned. An `aimed_again` left at 1 by P
sends a later refusal of S round the whole program once more with nothing new to leave out.

**Make it a check and not a promise:** the nine other words are compared before P and after it, and a difference is refused by
words naming the field. One comparison a probe. A field forgotten is then said by the kernel, not by a wrong product.

The names a walk binds (`names.lm2:1095-1101` clears the caches of the root) are no new danger to S: S binds between its own
steps already. Whether the bytes S writes change is shown by judge 2 of the page and by nothing else, so it is to be asked
over every row of the table whose program has a method in a field, not over a sample.

## 4. P must not set `aimed_none`, and its list must be evidence

Step 3 of the page: «if a pass of P leaves the list as it was and still has a refused one, `aimed_none` is set». A stop in P
that no method answers for may be P's own blindness (points 1 and 2). If P sets `aimed_none` on it, every method of a field
loses its machine code and nothing says so.

**Rule:** P adds to `aimed_left` only what was refused while a method of P was being written (the `refused` of today:
`writing >= aimed_from` and the diagnostics grew), with those that ask for it. Where P stops in any other way it gives no
answer, and S goes on. If the stop is real, S meets it and today's branch sets `aimed_none`. The price is one whole pass in a
rare case; `aimed_none` is then set only by the state that writes the product.

The same in small holds for a refusal P does lay on a method: P stricter than S is a method left out for nothing, and reading
cannot rule it out. So the evidence is direct: the names of those left out are printed under a switch, and the judge compares
the LIST with that of today's last pass on the whole table, the forms of Mix, the Commander and `astra_mcp`. A list that
differs names its method; a C that differs does not.

## 5. The cost where nothing is refused is not zero

The methods of fields, and what they alone bring, are written twice: in P and in S. `opus` asked for zero and then said yes
to twice. It is to be settled by a number: for the Commander, `astra_mcp`, the kernel's own unit and the forms of Mix, how
many methods stand from `aimed_from` to `reach_count`, and the instructions of P against the whole translation. The judge of
the page has no row for a program that HAS methods in fields and none refused; it needs one, «not dearer than today by more
than N %». If the kernel's own text has such methods, every generation pays.

If the number is small: as designed. If it is not: the first walk writes them itself as today, and P is opened only by a walk
that begins after a refusal. Zero where nothing is refused; two walks of the program and no more where something is.

## 6. `lm_shape_32` is not said by the walk

`lm_shape_N` is the shape of a native ROW (`native_thunks.lm2:356`, `:582`: `fnptr: lm_shape_N (a0 :T; …) R`), and the
sentence «a declaration spells a type word that is no system TYPE and no type of the unit» is said by `L1Headers` when every
item of the unit is registered (`l1_headers.lm2:636-660`). So a row was made for a method whose header spells a TYPE that the
unit holds no declaration of. A pointer, not a finding: look which method owns shape 32, and whether the declaration of its
TYPE was written for a method that the last pass left out. It is said after the walk, so neither S nor P can lay it on a
method: it refuses the unit.

## 7. Later, not now: who asks for whom, by trial

P makes it possible to answer «which method stops the walk» with no record of calls: a P opened with ONE method of a field
holds nothing but what that method brings, and any refusal in it is that method's. Where the records cannot say (today
`aimed_none`: none is written), the doubtful ones could be tried one by one. Only after the 38 that came back are explained;
the price is the closure of each tried.

## Not asked of the author

Nothing here is his: it is how the translator spends its passes. No rule of the language changes.
