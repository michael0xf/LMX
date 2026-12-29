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
