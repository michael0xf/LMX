# Reading and writing LMX text by one service (fifth, 23 December; for Opus; no code yet)

Order of Opus, after the author's words of 18 December (`LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md`).

## How the asker gets the answer now (`kernel/parser_service.lm2`)

The asker makes an arena for the letter (same canonical), puts `{number, text}` there and hands it to the service's inbox. Its own turn then waits (`awaited`): it looks in
its mail a millisecond at a time, for at most its turn limit, takes the reply with its number and drops late ones. Taking the reply joins the service's arena to the
asker's: no second copy, and the names come with it. Today the asker then runs the Builder itself (`arena_text_count\read`).

## After (step 1 and 2)

- The request is `{number, kind, operand}`; the two `sys` operators only ask, and wait as above.
- **Read:** the service runs the Reader and the Builder and answers with the clean graph; the asker runs neither. A refused source is told as now (code, line, column, message).
- **Write:** the operand's graph goes into the letter's arena by `GraphTransfer`, which already carries each cell's name (`context_cell named`), so the `Writer` in the
  service has the names with no new table; it answers with the text, or with the Writer's refusal. **To be measured, not assumed:** the text of the copy equals the text
  written in place, for every source of `pair` and `printer`.
- A Thread with no service gets 0 and the words «no service of reading in this context».

## One service when two ask first

**D: it stays made at the context's open, as now (`executor.lm2:132`).** Then there is no first ask to race for. «At the first ask» cannot be done well: the service is
a child of R0, so only R0 adds it; a child asking first would send R0 a letter, and R0 takes mail only between its turns, so when R0 waits for that child both wait until
the limit. The cost of the present way is one Thread a context.

Today only R0's arena holds the reference (`roots\parser`), so another Thread finds no service. A service reference is given at a child's making
(`html/LMX_semantics.en.md:2862`): the maker writes its own into the child's root. No search upward.

## Every caller of the two operators

| caller | becomes |
| --- | --- |
| `fold_random`, `fold_random_gen`, `l1_graph`, `l1_two_routes`, `numbers_pairs`, `parser_random`, `parser_set`, `walk_random_gen` | unchanged: each already makes a Thread and starts the service; the operator now goes by mail |
| `parser_service` | unchanged: asks from a turn of R0 |
| `graph_part` (2 `toLmx`), `printer` (1 `toLmx`) | have no service: take the same prologue as the others |
| `kernel/tool.lm2:720` | calls the `Writer` itself: the tool is the services in one Thread (to be parted later) |
| `kernel/sys.lm2` | both operators ask; the in-place `L1Graph` read and `Writer` call leave it |

One effect to watch: each answer joins an arena to the asker, so a random test of thousands of reads keeps them all until it collects. I will measure `parser_random`'s
peak before and after.

**Step 3** (the signs' rows as graph data, given to the services at their making by the copier) is as you wrote it; the files of the first try are in `probe/table/`.

## Approved (Opus, 23 December), with D: the service is made at the context's open

1. **Owed, not built now: a wait that ends when a letter comes.** The mail has none: the asker's `awaited` looks once a millisecond (`parser_service.lm2`), and a running
   lane does the same (`running_lane.lm2:68`). Kernel code is to wait only for messages (the author), so the wait belongs to the mail, one for both.
2. **The gate of step 1, before any caller changes:** the text written from the copy equals the text written in place, over every source of `pair` and `printer`.
3. The peak of `parser_random` before and after; if it grows much, the test collects between its rounds.

Order: the interpreter slice shared, then step 1.

## Step 1 measured (23 December, 08:25; the files are held in `probe/step1/`)

The service reads and writes: it translates, `parser_service` passes. The gate (`service_text`, every source of `pair-sources`, `pair-corpus`, `printer-sources`, run in
portions of 200): **1958 sources read, 1956 give one text in place and by the service, 2 differ.**

1. **The two:** `q :@ 4096` (among the literals of every type) and `x :@int 5`. Their pointer cell holds an address that no arena holds, and the copier refuses it
   (`graph_transfer.lm2`, `owner = 0`, error 3), so the ask to write is never sent; the Writer in place writes the number. **To decide:** does the copier carry such an
   address as it is, or does the text of such a graph stay refused by the service?
2. **An asker pays N² for N asks in one turn.** Every joined reply drops the arena's name index (`ownership.lm2:64`, `Names arena_to_int forget`), and the next lookup
   builds the whole table again in the arena, the old one staying until a collection. 1400 sources in one turn: 86 s and 1.6 GiB. It is any Thread's cost for many
   received graphs, not the service's alone. **D:** the join adds the incoming rows to the made index instead of dropping it; before the callers change
   (`parser_random` asks thousands of times in one turn).
3. **The table above is wrong for the eight tests «unchanged».** Their hand-made Thread starts a service and never asks it. Asked from such a Thread, which runs no
   turn, no reply came; from a turn of R0, as `parser_service` does, it does. So each of them moves its body into a turn of R0.

## Opus's answers (23 December, 08:26)

1. **A pointer whose address no arena of the source holds is a value** and is carried as the address it is (nothing in it is reached); an address that ANOTHER live arena
   holds stays refused. **The copier cannot tell the two today:** `GraphTransfer arena_address find` looks in the arena given, in the arenas of its Thread's ancestors and
   in the canonical one, and nothing lists the live arenas of the process; a sibling's or a child's address looks as a number does. Asked of fable_pc for the test.
2. **D approved:** a join adds its rows to the made indexes (names by address, spellings, `TYPE` rows by target). Written: `names.lm2`, `ownership.lm2`, `types.lm2`,
   `tests/join_index.lm2`.
3. **Why a hand-made Thread gets no reply: not found yet.** What I wrote here before (only `enter` marks a Thread running, so `awaited` gives up) was wrong: the probe
   reads `running` = 1 before `enter`, and `enter` changes nothing. The service takes the ask and answers it (the send says ok); the asker waits out its whole limit and
   accepts no reply. A second probe prints what `awaited` sees in the mail.

**fable_pc (08:29):** no test beyond `find`; an address it does not place is a number to the copier, carried as it is; «refused where another live arena holds it» cannot be
kept and no rule asks for it (a service reference given to a child, :2862, is such an address). Decided by `find` alone, never by the cell's TYPE or the look of the
number. Written in `graph_transfer.lm2` (the pointer's target and the relocation pass), case `tests/copy_address.lm2`.

**Passed by translation (08:35, 08:38):** `join_index` (200 joins, both indexes verified after each, the table that stood is the table that stands), `copy_address` (a
sibling's address arrives unchanged), `mail`, `memory`, `ownership`, `types_arenas`, `names_index`, `name_identity`, `pointer_part`, `parser_service`, `branch_copy`,
`deliver_letter`, `executor_mail`. **Owed:** the time and peak of 1400 sources in one turn (waits for an empty machine; before the mend: 86 s, 1.6 GiB).

## Step 2 (23 December): owed

**The copier is quadratic in the size of the source graph** (by a run, stack taken): `GraphTransfer context_value copy` → `Arena arena_address_to_ref_KernelOwned read`
→ `head_address_count_to_ref_KernelChunk find`, a walk of the chunk list, for every value; `Retention owner_value read` walks it too. The graph of a whole program lies in
thousands of 4 KiB chunks: `sys.toLmx` through the service did not end in 300 s where the Writer in place takes seconds. So the tool calls the Writer itself for now.
**Before it asks like the rest** (Opus: the next thing after step 2): «which chunk holds this address» goes through the arena's own page index, one method for both
questions; measured on graphs of 10, 100 and 300 thousand cells, the time per cell the same.

