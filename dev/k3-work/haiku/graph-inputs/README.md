# graph-inputs (haiku, 27 Dec 2026; opus's request: «kernel methods that take the graph»)

Every kernel method that takes the graph has the hidden input `lm0_graph`. Opus's count for 228 is 48 such methods; a share of 26 December made them 959, three rows of letters fell and Mix grew by 16 %. The check prints one line before any row runs and stops the step on a jump.

## What is in this folder

- `graph-inputs.patch` — the change to `tools/lmx_dev/generations_wsl.sh` as a unified diff against main (`a/` and `b/` paths, `patch -p1` or `git apply`). It adds 23 lines and removes none.
- `generations_wsl.sh` — the same script as main with the patch applied (the copy for comparison; the patch is the one to lay in).
- `count_graph_inputs.sh FILE` — prints the count of the definitions in a C file, the same count the step prints.

## The step

Placed after the verdict `GENERATIONS EQUAL` / `GENERATIONS DIFFER` and before the cases, so it runs whether or not cases are named, and before any row runs. It only runs when the generations are equal.

- `N` = definitions of `^static .*KernelLmx \* lm0_graph` that do not end with `;` (prototypes end with `;`), in generation 3's C: `$B/3/lmx.c`.
- `M` = the same count in the C of the tool that stands: `${FROM%/*}/lmx.c` where `FROM` is `LMX_GENERATIONS_FROM_BINARY` (its C lies beside the binary); else `$SEED/lmx.c`.
- The line `kernel methods that take the graph: N (the tool that stands: M)` is printed and written to `verdict.txt`.
- If `N > M + 10`: without `LMX_GRAPH_INPUTS=ok` the step prints `=== GRAPH INPUTS JUMP …`, writes `verdict=REFUSED: GRAPH INPUTS JUMP …` and exits 1, as the strict step does. With `LMX_GRAPH_INPUTS=ok` it prints `GRAPH INPUTS JUMP allowed by LMX_GRAPH_INPUTS=ok` and goes on.
- If the tool that stands has no `lmx.c` beside it, the count is printed with `no comparison`, and the step goes on.

## Tests done here (local, Git Bash)

- The patch applies to main's `generations_wsl.sh` and reproduces the copy byte for byte (`patch --dry-run`, then a real apply and `cmp`).
- A synthetic C with two definitions, two prototypes (one with `lm0_graph`, one without), a definition whose parameter is not `lm0_graph`, and a prototype with `lm0_graph` and a second parameter: the count is 2 (the two definitions).
- The step's block run in a harness on synthetic trees (exit code and verdict):
  - N=48, M=48 → pass;
  - N=959, M=48 → `GRAPH INPUTS JUMP`, exit 1, `verdict=REFUSED`;
  - N=959, M=48, `LMX_GRAPH_INPUTS=ok` → pass with the `allowed` line;
  - N=58, M=48 (exactly +10) → pass; N=59, M=48 (+11) → stop;
  - no `lmx.c` beside the tool that stands → pass with `no comparison`.

## Not yet done

- The count on `/tmp/k3-coder-fast-j228c/generations/b/3/lmx.c` (the 228 C, Opus expects 48) and on the C of the standing tool (`/home/mtk/k3-tool/lmx.c`) runs in WSL through the room queue, after the two-returns runs. The result goes to the letter.
- `tools/` is not touched here: Opus lays the patch in.
