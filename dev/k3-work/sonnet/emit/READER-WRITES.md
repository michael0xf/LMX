# R: the Reader writes the graph, no Emit (sonnet for fable_pc and opus, 29 December; no code; not in 234)

The author, 28 December: the builder builds ANOTHER's graph; its working data are its own ordinary LMX data with references, removed by the collector. So no arena is freed as a
whole by a rule of its own, and no second tree of the text is made. In R: the open levels, the names that wait and the pieces of an expression not yet decided are records of the
builder, in the builder's arena, let go by reference; a finished record is made once, in the arena of the graph being built.

**1. What must be known before a record is written.** Its cells' count and its kind. A list, an Array without extent, a group: the count is known at the close, so the record is made
then, after its elements (the Reader already keeps a place for an open list, `ReadState\hold`); each element's `parent` is set by one write at that moment. A cell the builder
decides (a `:` Frame it settles, a literal left as written) is a kept place filled once by the builder; the count with such a pair is decided by the input alone (fifth). A record
that stays as written (a literal no TYPE holds) is made in the graph by the builder then. Not yet known: which of the operators' rewrites can change a list after its close (finder
lists every maker of a record in the Reader and the operators, and what abandons it).

**2. The order of records.** The order is the order of closes, then of the builder's filling: it comes from the text alone. `Emit` walks a hash by address today (fifth), so this
also makes places repeatable. Compilation and start agree only if both read by one method (fifth's common reading, 72.1); R changes that one method.

**3. Peak memory.** Today at the start: peak 101.5 MB, resident at `arena_launch` 47.9 MB; the difference is what stands beside the graph while a piece is read (the largest piece met
326 000 records with 648 000 allocations in the builder's arena, plus Emit's tables of about 32 bytes a record). R removes Emit's tables and the finished records from the builder's
arena; what remains is what is open and waiting. A number needs the finder's list and a count; no estimate yet. A translation reads by the same method, on less text.

**4. The first slice measurable alone, before Emit goes.** The Reader interns the spellings of the text into the owner's tables (today `Emit\spelled`, 0.19 G, and part of
`reserved`): same graph, proved by equal generations and the judge; a refused text must leave no unused spelling, so it waits on fifth's neighbour arena. Then one class of records
at a time that the builder never changes, `Emit` keeping what already stands in the owner (as it does for `behind`), measured after each; `Emit` goes when nothing is left for it.
Which class first is decided by the count of which records the builder replaces (not measured).

**Against A** (`ONE-PASS.md`): A keeps the Reader's tree until the end and saves 0.4 to 0.7 G; R saves about 2 G (all of `Emit` that does not move into the builder; an estimate).
