# A record written once, straight into its place (sonnet for fable_pc and opus, 29 December; fifth reads; no code; after 233)

**Today.** The Reader makes records in the builder's arena, the Builder settles them there in place (replacing some), then `Emit` walks what is reachable and writes all of it a second time into
the graph's arena. Start of 233D with presize: 13.19 G instructions, `Emit` 2.36 G of them; 48 MB at rest, 0 dead name rows, 0 stray parents. 232: 11.21 G, 73 MB, 141 927 dead rows.

**A. The Builder writes the graph, the Reader's tree stays input** (proposed). The Reader's records live in the builder's arena and are only read. For each Structure the Builder first decides its
final cells from the input (operations, literals under a declaration, `:T`, interned spellings: all local to the Structure, fifth), then allocates the record in the graph's arena with that length and
fills it; children are written after their parent, so `parent` is right at once. A name that stands later or above (the graph sees in all directions) leaves its cell empty, listed; the list is
filled at the end, one write a cell. An atom nothing names is written as it is, not bound. Where a call is, is never asked. Negative literals take their TYPE by lookup before it is made.
No record is written twice and none dies in the graph by construction; `Emit` goes. **Estimate:** −1.7 to −2.0 G (`Emit` less the interning of names, 0.3 G, which stays; less what reading the
input costs beside settling in place, not known), the start about 11.2 to 11.5 G; the peak lower, not measured.

**B. Keep `Emit`, make it cheaper.** Its walk must follow references, because dead records lie among the live ones. **Estimate:** at most 0.3 G more after presize (0.14 G, measured).

**C. Give the builder's chunks to the graph without copying.** **Estimate:** −2 G, but the replaced records stay: 232 shows the size, 7.3 MB of unreached records and 141 927 dead name
rows. It breaks 0 dead rows and the 48 MB at rest; not proposed.

**fifth's reading of 233D** (29 December): only the pair `name :T …` (and `label := name :T …`) changes a length, two input nodes to one cell, both when the TYPE is admitted and when it
is refused (`builder.lm2:2338-2344`, `:3356-3430`), decided by the input node, so the second count below does not move the estimate. A forward cell is not filled by writing an atom: a
declaration (a Frame) becomes a record of the found TYPE (`{@T address}`, `{@Model 0}`, the block's values under the TYPE), so a row of the list is (Structure, cell, rule
typed|owed|aimed|blocked, the declared word with its marks). The list **outlives the builder**: cells wait for names of texts appended later (pieces, include, `continued` while
running), as `arena\waiting_cells` does today, and the changed old cells are counted for `Splice` (`settled_out`). So the list is today's waiting list, not the builder's working data;
`owing`'s price is being measured (helper, through fifth).

**Two reservations (fifth, owner of 72.3: A is that one pass).** A refusal in the middle of a text must leave the root as it was (`builder.lm2:225`): writing straight into the graph's
arena needs fresh chunks of its own, handed to the graph only on success and released whole on a refusal. The list of waiting cells lives with the owner. The order of allocation then comes
from the input; the walk by the hash of addresses goes with `Emit` (good for 72.1).

**Opus: which cells need an address in the graph.** Only declarations of DATA whose value is an address: `name :@T 0` of a TYPE by name, `name :@T @path`, a bare `@` over a path, a block of
values headed by `@` (LMX_semantics :177). Every name in the code of a method, every call, stays a name, compiled on the built graph; nothing of them is listed. Today the list is wider:
`waits` answers 1 for any cell headed `@`, in code too (`builder.lm2:581-582`, by reading), and holds at the start 26 576 rows, 25 834 of them with no word, none closed in the kernel. In A
the list is for the DATA declarations alone; its count is haiku's to take (rows by kind, and how many ever close).

**Opus: the kernel's 7 MB against a program's 7 lines.** The kernel is read at every start: the estimate above is that start (13.19 G today). A program of seven lines builds 26, 5 and 16
records in its three `Emit`s: its own saving is nothing; it gains the start.

**Correction of the estimate (29 December, evening; from the start's profile of `apply_one_chunk`, about 13.2 G).** `Emit` 2.35 G: making the records 0.66 (407 000 Structures at about 1 100
instructions each), the walk that meets them 0.52, filling the cells 0.46, references 0.28, spellings 0.19, reserving 0.14, the rest 0.11. In A every record is still made once in the
graph (0.66 stays), names are still looked up and bound, and forward references are still patched. A removes the walk and the reserving, and part of filling and references: **about 0.4 to
0.7 G, not 1.7 to 2.0.** With fifth's −0.39 G the start would be near 12.1 to 12.4 G; the judge of 11.5 G is out of reach by A alone.

Cheaper wins the same profile shows, independent of A: `met` asks the page index «is this the builder's» for every record of an appended text (`held_value`, 0.19 G; a range check with
the builder's arena in one chunk); making a Structure (0.45 G in `Graph\arena_parent_count\create`, which the Reader and the Builder pay too).

Other large self costs of the same profile, not yet looked at (of the whole start, Reader and Builder included, so places to look, not savings): `Names\arena_slot_lookup` 0.80 G;
`Records\value\type_of` 0.49; the arena's two allocation forms 0.74; the hash of a spelling 0.37; `Types\arena_to_ref_lmx\structure` and `\characters` 0.53; `memset` 0.25.

**To measure before code (finder, haiku):** how many records the settle rewrites in place, by kind; how many Structures end with another length than the input node has; how many cells are
forward. If the second is large, A's first step (deciding the cells) costs more, and the estimate moves.
