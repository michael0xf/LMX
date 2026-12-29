# edits.md: graph_transfer.lm2, the words of a refused graph copy

Kernel: `/private/tmp/claude-501/s/090774407979/scratchpad/t232g/lmx-dev/kernel-3/kernel/graph_transfer.lm2` (1339 lines, LF, sha1 c8ee3b1c, not edited).
Script: `/private/tmp/claude-501/s/431164140249/scratchpad/copy-words/apply.py KERNELFOLDER`. Five edits; the file grows to 1386 lines. A second run prints "already applied" and writes nothing (tested on a copy).

Only prints are added. The one value change is `(fields\error)@ := 4` before the only `return: 1` of repair; nothing reads that field except `env\pointers` (line 718, not reached after a repair refusal) and `merged` (line 1256, tests 5 only).

## Edit at line 661 (repair)

Old line:
```
                            return: 1
```
New lines:
```
                            (fields\error)@ := 4
                            return: 1
```
Why: The only `return: 1` of `env\context_source_destination\repair` (a pointer into the source arena that the copy does not hold, line 661) returned 1 with no code; code 4 names it.

Code path: Code 4 is written to the shared TransferFields field; `env\pointers` returns 1 at 693 or 711 (repair inside pointers) without returning the field, so the public entries read the field, not the return value.

## Edit at line 1289 (copy)

Old line:
```
                    result := (cast: (@KernelLmx) context_value\copy(context, (cast: (@byte) graph) 0))
```
New lines:
```
                    copy_fields :@TransferFields (cast: (@TransferFields) context\storage)
                    result := (cast: (@KernelLmx) context_value\copy(context, (cast: (@byte) graph) 0))
```
Why: The `copy` entry has no TransferFields handle; `merged` already has `held_fields` (line 1250) for the same purpose, so this declares the same kind of handle in the same `if:` (context != 0).

Code path: Declaration only; no code is read here.

## Edit at line 1292 (copy)

Old line:
```
                    ---
```
New lines:
```
                    ---
                    if: result = 0 && (copy_fields\error)@ = 1
                        Platform\text\warn("the graph copy is refused: no memory or a record could not be taken")
                    ---
                    if: result = 0 && (copy_fields\error)@ = 2
                        Platform\text\warn("the graph copy is refused: an Array of Structures, strings or TYPEs cannot be copied")
                    ---
                    if: result = 0 && (copy_fields\error)@ = 3
                        Platform\text\warn("the graph copy is refused: a body of a method or its native row cannot be carried")
                    ---
                    if: result = 0 && (copy_fields\error)@ = 4
                        Platform\text\warn("the graph copy is refused: a pointer of the copied graph leads into the source arena to nothing the copy holds")
                    ---
                    if: result = 0 && (copy_fields\error)@ = 5
                        Platform\text\warn("the graph copy is refused: a shared branch under `independent` and `immutable` is not sound")
                    ---
```
Why: After the copy and the `env\pointers` check, a result of 0 with a code prints one line; the code is read from the field, because `env\pointers` returns only 1 for its refusals at 679, 693 and 711.

Code path: `copy_fields\error` after `context_value\copy(context, graph, 0)` (line 1289) and `env\pointers` (line 1290). Code 1, 2, 3, 5 come from the writes of `context_value\copy` (1: lines 354-529 and 1 from `context_cell\named` 635; 2: line 500; 3: 408, 513, 516, 519, 559, 562, 566; 5: 425); code 4 from repair (661). A refusal that wrote no code anywhere leaves code 0 and prints nothing (caveats 3 and 4); the 606 `linked` refusal has code 1 from `context_cell\named` (635) and does print.

## Edit at line 1259 (merged)

Old line:
```
                    ---
```
New lines:
```
                    ---
                    if: result = 0 && (held_fields\error)@ = 1
                        Platform\text\warn("the graph copy is refused: no memory or a record could not be taken")
                    ---
                    if: result = 0 && (held_fields\error)@ = 2
                        Platform\text\warn("the graph copy is refused: an Array of Structures, strings or TYPEs cannot be copied")
                    ---
                    if: result = 0 && (held_fields\error)@ = 3
                        Platform\text\warn("the graph copy is refused: a body of a method or its native row cannot be carried")
                    ---
                    if: result = 0 && (held_fields\error)@ = 4
                        Platform\text\warn("the graph copy is refused: a pointer of the copied graph leads into the source arena to nothing the copy holds")
                    ---
                    if: result = 0 && (held_fields\error)@ = 5
                        Platform\text\warn("the graph copy is refused: a shared branch under `independent` and `immutable` is not sound")
                    ---
```
Why: After the existing code-5 word (1256-1259), a result of 0 with a code prints one line; `held_fields` is the TransferFields of the context.

Code path: `held_fields\error` after `context_merge\merged` (1252) and `env\pointers` (1253). `merged` writes code 1 at 768, 830, 837, 841, 846, 856 and code 3 at 780 and 866; the why refusals (757, 783, 795, 800, 804) write no code and print nothing.

## Edit at line 1332 (copy_free)

Old line:
```
                    ---
```
New lines:
```
                    ---
                    if: result = 0 && (of_thread\error)@ = 1
                        Platform\text\warn("the graph copy is refused: no memory or a record could not be taken")
                    ---
                    if: result = 0 && (of_thread\error)@ = 2
                        Platform\text\warn("the graph copy is refused: an Array of Structures, strings or TYPEs cannot be copied")
                    ---
                    if: result = 0 && (of_thread\error)@ = 3
                        Platform\text\warn("the graph copy is refused: a body of a method or its native row cannot be carried")
                    ---
                    if: result = 0 && (of_thread\error)@ = 4
                        Platform\text\warn("the graph copy is refused: a pointer of the copied graph leads into the source arena to nothing the copy holds")
                    ---
                    if: result = 0 && (of_thread\error)@ = 5
                        Platform\text\warn("the graph copy is refused: a shared branch under `independent` and `immutable` is not sound")
                    ---
```
Why: Same as `copy`; `of_thread` (line 1318) is the TransferFields of the same context, so it is read instead of a new declaration.

Code path: `of_thread\error` after `context_value\copy` (1320), the operators copy (1324-1327: result 0 there has no own write, so the code is what the operators copy wrote), and `env\pointers` (1330).

## Public entries and their codes

| entry | line of the print | field read | codes that print |
|---|---|---|---|
| `source_destination_graph_eternal_roots\copy` | 1292 block | `copy_fields\error` | 1, 2, 3, 4, 5 |
| `source_destination_graph_eternal_roots\copy_free` | 1332 block | `of_thread\error` | 1, 2, 3, 4, 5 |
| `source_destination_graph_list\merged` | 1259 block | `held_fields\error` | 1, 2, 3, 4, 5 |

## Caveats the owner should decide

1. Line 408 (`context_value\copy`, external Message or Thread) writes code 3, but the code-3 text (`a body of a method or its native row`) describes lines 513, 516, 519, 559, 562, 566, 780 and 866 only. Line 408 will print the wrong words. Not changed: the texts are the owner's.
2. Four outer writes of code 1 overwrite a nested code: line 480-483 (parent copy), 548-551 (`context_structure\filled`, child copy), 844-847 (merged `above`), 854-857 (merged child). A nested refusal with code 2, 3 or 5 under a Structure or a merge therefore prints code 1 ("no memory or a record"). This is why `merged`'s code 5 (1256) is practically unreachable from children. Suggested fix, not applied (it changes existing writes): set code 1 there only when the field is still 0. Not applied, because the owner asked for prints only.
3. Merge why refusals (`why` 1 at 804, 2 at 783, 3 at 757, 4 at 795 and 800) write no code, so nothing prints for them; the `why` value is still returned. Line 727 lists why 0 to 3 only; why 4 is undocumented there.
4. Refusals with no code and no context stay silent: copy and copy_free at 1274, 1277, 1287-1288, 1302, 1305, 1315-1316; merged at 1234-1238 and 1249. No context or no code exists there.
5. Code 4 also covers the `fields\external` and `fields\materialize` conditions of line 660; the code-4 text mentions neither.
6. Not verified natively: `mcp__lmx-dev__check_file` refused the scratch copy (no producer outside `src/` and `lmx-dev/`). Checked instead: the exact-line anchors, one diff review, and a second run on a copy.
