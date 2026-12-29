# T1: which places ask for the root (fifth, 29 December)

Lists by finder over `refs/opus/232r`: [ROOT-CLIMBS-232.tsv](../../finder/ROOT-CLIMBS-232.tsv) (279 lines), [ROOT-CELLS-232.tsv](../../finder/ROOT-CELLS-232.tsv) (99 lines). Judged by the text of the code; `apply_t1form.py` holds the changes.

**The fact that decides.** The program's root holds the tool's kernel cells first, at the same indices; their `parent` stays the tool's root, whose own `parent` is 0.

## Climbs: turned (12)

A climb must take the pair where its end is compared with a root, or where the cells of its end are scanned past the kernel's.

| Place | Method | Why |
| --- | --- | --- |
| walk | `system_method`, `kernel_method` | indices of the root's cells |
| walk | `gathered`, `elsewhere`, `looked_for` | names of the whole level |
| walk | `kernel_to_int\holds`; builder, the look for a kernel item by name | climbs while `parent != root`: from a kernel cell it went past the cell to the tool's root |
| walk | `met_text_to_int\spot` | the owner is compared with `state\group` and `state\code_root` |
| walk | `referred\read`, `root_places\opened`, `supplied_above` | scan the root's cells behind the kernel's, or the whole tree from the root |
| unit | `state_to_int_keys\keyed` | the same, from any reached Structure |

## Climbs: kept

- `X = 0 || X\parent = 0`, and `parent\parent = 0`: the tool's root is a root; the same answer.
- Walks up that stop below the root, or run their body on the root only for a program's climb (`up = state\code_root && kernel_cell(..) = 0 && ..`): a kernel climb ends where it ended.
- Climbs to the top-level Structure (`top\parent\parent != 0`) that then index cells before `kernel_end` / `system_end`: the same cells in both roots.
- `kernel_cell`, `of_the_kernel`, `module_level`: a question about the Structure itself.
- Questions about `state\code_root` alone.

## Enumerations of the root's cells (99): no change

The program's root already holds the whole level, the kernel's cells first, so an enumeration sees it; none writes into a record that stands in a root cell (the two that bind or rename work on records made by the same loop).

## What the lists do not show

A test of ownership, `child\parent = holder`, met on the root's cells answers "referred" for a kernel cell seen from the program's root. Judged by comparing programs translated both ways (the programs that name kernel modules, and every fourth of those that use `sys.`).

## Comparisons of `parent` with a node (fable_pc's two questions, 29 December)

Lists: finder's [PARENT-NODE-232F.tsv](../../finder/PARENT-NODE-232F.tsv) and opus's four places. Q1 asks about the level (changes with the pair); Q2 asks whether the child is one's own (stays: a kernel cell in the program's root is a reference).

**Q1, to turn** (member of a level: `x\parent = h` becomes `x\parent = h || (Walk\arena_cell_to_int\top_level(arena x) != 0 && Walk\arena_cell_to_ref_lmx\unit_root(arena x) = h)`):
walk `met_text\cell` (`called\parent != state\group`); writer `told` (`child\parent != root`); interpreter_post `row` (`first\parent != root`); interpreter `eached` (`leading\parent != holder`) and `step_list` (`leading\parent != code`). Done before: builder `seen_by_program`, `reached`; walk `kernel_to_int\holds`.

**Q1 by meaning, no change** (both sides come from one chain, the kernel cell cannot come there, or the first test `parent\parent = 0` answers already): builder `owing` (two), `reached` (`here\parent = top`); walk `method` (two), `imported`, `doubled_found`, `advance`, `scan`, `taken`, `typed`, the climb of `found` to `owner` (kernel cells are excluded there); interpreter `several`, `modeled`.

**Q2, stays:** catalogue; graph_tool (two); graph_transfer (two); interpreter_numbers; literal; operations (two, they write); stub; tool; unit; writer `run`; walk `holds_data`, `returns_value`, `reads_graph`, `of`, the three walks of owned blocks.

**Not graph parents:** exchange :212, settle :95 (the Thread's parent).

**For fable_pc, neither plainly:** walk `declared_below`, `declared_else`, `owned` (the old root let them see names declared inside the kernel's modules); walk `name_to_int\reads` `given` and `reaches` (automatic reads are given to one's own method); walk `passed` and `spot` (is it a member of the owner).
