# speed: the time of the translator (Sonnet, session `speed`)

From Opus, 23 December 2026. Targets: the kernel translates itself under 10 s (about 23 s quiet), an ordinary small
program under 1.5 s (3.6 s), with the C byte for byte the same: that is the proof of every step. The author's measure:
seconds for the kernel (LMX_blog/2026-12-16-graph-is-data-not-code.md). A cause is mended at its root: no cache beside the
graph with a life of its own. `walk.lm2` last and in small shares; `arena.lm2`, `ownership.lm2` are fifth's.

## State (23 December, paused for the move of the sessions into the app; nothing of mine runs)

**Done**
- The two questions below, sent to Opus and fable_pc. Opus took the order; fable_pc opened the second step:
  `dev/k3-actors/fable/PROGRAM-INTO-THE-TOOLS-GRAPH-20261223.md`, accepted by Opus, the piece is mine.
- Fix 1, the quadratic read of the root's groups: `kernel-3/kernel/{walk,unit,unit_declarations}.lm2`, BASE 5cebab2d6,
  on main since 3b722a785, **waiting for Opus to merge**. `group_at` and `left...below` are gone: `groups(arena body
  @count)` lists the slots in one pass, in the arena. Generations equal (C 7827a854e54c3f73, product 1 = product 2, so
  the translator writes the same C); 13 of 13 named cases. The whole acceptance is not run.
  Counts on one input, old tool -> new: modifier tests 15 219 763 -> 8 550 666, `name_word_equals` 124 434 190 ->
  86 183 882, `value_type_of` 386 976 658 -> 345 120 813, name by address 108 923 481 -> 101 372 902. No time measured
  (the machine was not quiet). `win32: RED` of that run is `strtof`/`strtold` not linked: not from this change.
- Row 0 of the second step, **YES**: after a whole translation the tool's own graph written by `sys.toLmx` is its
  `lmx.lmx` byte for byte. Kernel self-translation (products 2 and 3), and data_rows, callback, running, layout_alias,
  signature_aliases. A refused translation (os_branch_signature 15, address_other_layout_refused 11) ends before the
  probe's line, so nothing is said of those. The probe is `probe/kernel-3/kernel/tool.lm2`, not for the kernel.

**Next, in Opus's order**
1. The second step: `continue this owner with this text`, one method in `builder.lm2`, used by the tool with its root
   (fable_pc's page: proved on five unlike cases, then the table; then the tool's short way and the request without
   `components:`; `lmx.c` and `lmx.lmx` equal both ways).
2. Modifier words compared by the address of their spelling.
3. One `toLmx` (tell fifth in one line before touching tool.lm2: fifth's change there is waiting). Falls out of step 1.
4. One fact asked, one fact filled in the printer and the graph.
5. `aliased`: the holder's `::` lines read once when the walk opens the holder.

**Runs in WSL:** `/tmp/k3-speed-row0` (the probe tree), `/tmp/k3-coder-fast-speed-row0` (its generations; the probe tool
in `generations/b/3`). The other run folders are read and removed.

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
