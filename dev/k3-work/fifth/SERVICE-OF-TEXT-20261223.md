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
