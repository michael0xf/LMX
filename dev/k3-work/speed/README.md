# speed: the time of the translator (Sonnet, session `speed`)

From Opus, 23 December 2026. Targets: the kernel translates itself under 10 s (about 23 s quiet), an ordinary small
program under 1.5 s (3.6 s), with the C byte for byte the same: that is the proof of every step. The author's measure:
seconds for the kernel (LMX_blog/2026-12-16-graph-is-data-not-code.md). A cause is mended at its root: no cache beside the
graph with a life of its own. `walk.lm2` last and in small shares; `arena.lm2`, `ownership.lm2` are fifth's.

## State (23 December, after GO ON)

- Fix 1 (quadratic read, 3b722a785): Opus laid it in the next tree; its files left this folder.
- **Step 1 of the second step done:** `Builder\arena_root_bytes_count_refusal\continued(arena root bytes count @refusal)` in
  `kernel-3/kernel/builder.lm2`, test `kernel-3/tests/builder_continue.lm2`, its row in `tools/lmx_dev/acceptance_cases.tsv`.
  It runs the Builder over the whole root (a declaration of the old text may name a Model that comes with the new one).
  Generations equal, the tool's C unchanged; builder_continue, builder_pair, l1_two_routes, data_rows pass. Whole table not run.
- **Next:** step 2, the tool's short way (fable_pc's page), then the modifiers by address. Tell fifth before tool.lm2.
- Runs: `/tmp/k3-speed-step1`, `/tmp/k3-coder-fast-speed-step1`.

**Row 0 (fable_pc's step 0): YES.** After a whole translation by the long way `sys.toLmx` of the tool's OWN graph is its
`lmx.lmx` byte for byte: kernel self-translation (products 2 and 3), data_rows, callback, running, layout_alias,
signature_aliases; a refused translation (os_branch_signature, address_other_layout_refused) ends before the probe's line.
Command, in WSL, with `probe/kernel-3/kernel/tool.lm2` as at 42c0aa6f9 (removed since):
`T=$(sh tree.sh row0 probe | tail -1); bash $T/tools/lmx_dev/fast_check_wsl.sh speed-row0 $T -`, then
`sh row0.sh row0 /tmp/k3-coder-fast-speed-row0/generations/b/3`.

**After step 1:** the Builder now takes the whole pass over the new cells and only `owed` over the old; a Builder failure
gives the root its own cells back (memory short is the only way there, so no case). Generations equal (C 547c5570df83611f).
**Declarations the tool's own graph leaves waiting: 228**, not 0 (`probe/kernel-3/tests/waiting_count.lm2`): all name C
records of the `layout` registry (KernelLmx 197, P0Document 6, OperationList 4, LowerText 4, ... one c.pthread_attr_t). A
program with a root Structure of such a name would be taken by them, by the long way as by the short.

**Step 2, the tool's short way (23 December, evening).** A recipe without `components:` (with `program: <folders>` where the
program has its own) takes the tool's own graph: `kernel/{tool,splice,recipe}.lm2`, `tests/catalogue_calls.lm2` (the read
method takes the arena of the folder list). `short.sh RUN TOOL case…` compares both ways. Generations equal (C 3c7dfbd90d67bce5);
`lmx.c`, `lmx.lmx`, exits equal on data_rows, callback, running, layout_alias, signature_aliases, os_branch_signature (15),
address_other_layout_refused (11), and on the kernel itself (equals product 3). User seconds, loaded machine: data_rows
13.4 -> 11.8, running 15.6 -> 12.1. **Not done:** the whole table by both ways (haiku's script); the second `toLmx`
(Splice still compares texts) has not gone; a case with build checks was not tried on the short way.

**`owed` finds a TYPE name as the walk does** (fable_pc, TYPE-NAME-ONE-LOOKUP): after a level's own cells, that level's
`import:`; a name found there is settled and the declaration stays as written (`builder.lm2`). Generations equal (C
f2d144d32a008d12), product 1 = product 2; 10 named cases pass. Waiting declarations in the tool's graph 228 -> **1**: `chosen
:@c.pthread_attr_t` (platform.lm2:497), a C name, which no Structure of a program bears. Not done: haiku's six programs of
the capture as cases; the whole table.

A door name (`c.pthread_attr_t`) waits for no Model (`owed` asks `CDoor...door`): **0** declarations wait in the tool's
graph; generations equal, 5 named cases pass. **The pass over the old cells** on the short way of data_rows
(`short_profile.sh`, 2015 samples): `continued` whole is 3.4 % inclusive, almost all of it that pass. The same profile:
start 30.7 %, `Splice...held` 16.8 % and `sys.toLmx` 14.8 % (the two writings of the graph), `group_at` 11 % (fix 1 is not
in this tree yet).

**The graph's text written once** (`splice`, `unit`, `translator`, `layout`, `tool`): `Splice...held` hands the text it wrote
to the asker of `sys.compile` (`SysCompileFields\compared_text`), and the tool writes that beside the C; `sys.toLmx` only
where Splice wrote none. None of fifth's lines of the held text service. Generations equal (product 1 = product 2, so the
reused text of the kernel is the one a fresh write gave); 6 named cases pass; both ways equal on 5 cases. User seconds, the
machine not quiet (other runs beside): data_rows long 5.4, short 4.1; running 6.0, 3.9. No before/after on a quiet machine
yet. Not run: the whole table.

**The kernel's text is not written again** (fable_pc; on 97f9f1ea9). The method beneath `sys.compile`
(`Translator\arena_entries_size_t_to_ref_lmx\compile`) takes the count of the tool's unchanged root items; `Splice...held`
takes their bytes from the stored text and writes the rest; `continued` says how many old cells took a record (0 = take).
The tool prints `tool: text: N bytes taken as stored, M written`. Generations equal; 6 cases pass; both ways equal on 6
cases, the stored 3 099 050 bytes taken in each. User seconds long/short, machine not quiet: data_rows 10.1/4.6, running
11.6/5.9. Peak of the kernel's own translation on this tree 409-419 MiB (the rise is main's, not this change). Not run:
the whole table by both ways (haiku's script); the case that forces the full write (haiku's).

**Cases prepared the short way** (`tools/lmx_dev/prepare_case.sh` over mac-numbers' 90b9421f6: `LMX_CASE_WAY=short`, long by
default; `acceptance_by_tool_wsl.sh` sets short). To go in when haiku's both-ways run over the table is equal. 8 named cases
pass so prepared. **Where the small program's time is now** (data_rows, short way, 1105 samples): the start, reading
`lmx.lmx` into the graph, **72 %** (Reader 58 %, Builder 13 %); `continued` 7 %; compile 12 %. By self time, names by
address lead (15.6 % `name_index_address_find`).

**The program file is read once** (Astra's finding 1; `tool.lm2`): the sources are read, the root's length is the boundary,
then the program's file continues the root; the head of the C comes from that length, no second parse or print. Generations
equal (product 1 = product 2); places_graph and data_rows open `program.lm2` once by both ways, and the head's length is that
of `lmx.lmx`; both ways equal on 5 cases. Astra's replace/delete variants not run: with one open they cannot differ.
Keep in this folder only files with something of mine pending: layout.lm2 and unit.lm2 had gone stale here and were removed.

**The 17 -> 30 s of 23 December** (tool 06613c4ca against the tools after it, one tree): the automatic TYPE's `opens` read the
whole holder at every block head, and per `lmx` cell the whole holder again (35.6 % of samples; `value_type_of` 381 M -> 689 M,
literal admission 22 M -> 66 M, `asked_fill` 52 M -> 122 M). Mended (502b8db74, f81d6f60b): the word of a statement first, then
the cell's name before its classification. Now against A: admission 23.4 M, `asked_fill` 54 M, `opens` 4.2 %; samples of one
translation 10 477 against A's 11 538 (loaded machine; haiku measures the seconds). `two_tools.sh`, `two_tools_who.sh`.

## Measured (23 December, tool of a707d4970, load 12-13: shares, not quiet times)

`measure.sh` + `counts.sh` + helper's `instrument_edges.py`; every sampled, counted and edged product equals the plain one.
Plain wall under that load: small program (`data_rows`) 12.7 s, kernel 38.8 s.

### 1. The small program (2384 samples of 5 ms)

| part | share |
| --- | ---: |
| start: the tool reads its own `lmx.lmx` (the kernel's graph) | 22 % |
| the 99 kernel sources read and built again | 23 % |
| the whole graph written as text, in `Splice…held` (to compare the kernel) | 13 % |
| the whole graph written as text again, `tool.lm2` `said := sys.toLmx(arena root)` | 13 % |
| declarations, walk, unit | about 24 % (of it modifier tests 9 %, under `left…below` 10 %) |

Traced moments of the same run: start 3.0 s, sources 2.9 s, the rest 6.0 s.

### 2. The kernel (9679 samples; 459 104 cells; per cell: 110 record fills, 223 name-by-address, 800 `value_type_of`)

The shares are inclusive and overlap.

1. **`aliased` scans every level up to the root.** `Walk…state_name_to_ref_lmx\aliased(name)` (walk.lm2:7667) fills the
   record of every cell of every holder from the method to the root, to find the Frames named `::`. 16 226 calls,
   15 768 191 fills (972 a call, 31 % of all fills). 15.8 % inclusive. Asked by `signature` 10 590 and
   `names_nothing` 5 181. Need not: a cell that is not `::` is told by its name alone, and the `::` declarations of a
   holder do not change during the walk.
2. **A whole record for one fact.** `Printer\arena_place\field` and `named…found` fill name, TYPE, family and the
   declaration test, and take the kind. `place_field` 18 864 868 calls, `found` 7 902 872 fills.
   Inside the fill the declaration test reads the spelling again each time (`place_named_declared`, 9.6 % inclusive).
   `place_field` 12.3 % inclusive. Askers: `declares_result` 2 386 438 (31 a call), `holder_at\cell` 1 360 512,
   `exposed` 1 181 287.
3. **The modifier words are compared as text.** `Modifiers…modifier(label)`: 14 921 378 calls, each up to six
   `name_word_equals` (121 263 202 calls of it in all; `Memory text measure` 129 million). 7.8 % inclusive. Need not: a
   spelling has one address («имя сравнивается по адресу единственной переиспользуемой строки»).

Beside them, a quadratic read: `unit_declarations.lm2` (177, 201, 291, 327, 364) asks `group_at(item)` twice per item,
and each counts from the first cell: 17 806 calls make 899 084 of `left…below`, 6.6 million modifier tests (44 %) and
881 278 `place_field`. One pass answers it. This is the small program's heaviest walk too.

## What the targets need

- Small, 1.5 s from 3.6: one `toLmx` instead of two (13 %) and the quadratic read (about 10 %) are plain. Reading the
  kernel twice is 45 %; without removing one of the two reads the target is out of reach. The tool's own graph already
  holds the kernel; taking the program into it (fromLmx) is fable_pc's «second step», and its question stands (the tool's
  graph must be the clean one).
- Kernel, 10 s from 23: the causes 1-3 and the quadratic read give perhaps a third. The rest of the way is not shown yet:
  a second measure after them.

## Files

- `measure.sh RUN small|kernel` (in WSL): one profile of the shared tool.
- `counts.sh RUN small|kernel`: exact calls, after `measure.sh`.
- `tree.sh RUN [probe]`: a check tree of BASE with my files; `compare.sh RUN OLD NEW`: calls of two tools on it;
  `row0.sh RUN TOOL`: the probe tool on unlike cases.
- `deep.c`: helper's sampler with the whole call chain; `report.py` (call tree, self time, askers), `incl.py`.

## Пробовано и не берётся (третий раз не пробовать)

- Хеш таблицы имён с сохранением соседства (`hash/`): на fib(20) −12 %, на самопереводе по времени не лучше, цепочки в разы длиннее.
- Кэш ответов перед таблицей имён (`names/`): промахи L1 на astra_mcp и Commander те же, инструкций на 2-3 % больше.
- Указатель имён корня вместо перебора (`index/`): то же самое, что уже даёт 67ab0678d, а кода больше.

