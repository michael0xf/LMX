# coder: the folder of the new order (the author, 20 December 2026)

Only the files I change, under their paths, and `BASE` with the commit of `main` they start from (AGENT_RULES.md#agent-folders).
A run takes its small copy of it: `sh tools/k3_work.sh run coder /tmp/k3-work-coder --wsl` — the commit of `BASE` (lmx-dev/kernel-3,
lmx-dev/bootstrap, tools/lmx_dev) with these files over it, about 10 MB, in the VM; two agents in one tree:
`sh tools/k3_work.sh run sonnet+coder /tmp/k3-work-both --wsl`. Then, in the VM:
`sh /tmp/k3-work-*/tools/lmx_dev/generations_wsl.sh /tmp/k3-work-*`.

## What is here, and in which state (20 December 2026, 11:45)

`BASE` = f408b24b2 (main).

| the file | what it changes | state |
| --- | --- | --- |
| `kernel-3/kernel/l1_graph.lm2` | ONE method reads a text for the translator: the Reader, then the Builder (`L1Graph\arena_bytes_count_refusal\read`); a refused document is left to the caller | generations equal on a tree with it (eac81b92…1127) |
| `kernel-3/kernel/tool.lm2` | the text of the program beside the C (`lmx.lmx`); the recipe and the sources read by the one method (until now the Reader alone: the tree of the walk was no other route's tree); the compile with the text; the check (LMX_TOOL_CHECK_TEXT): bytes, the hash of the root before and after the translation, the root read again, cell for cell | the tool said THE SAME, 311,596 cells |
| `kernel-3/kernel/translator.lm2` | the compile takes the text of the program | with the above |
| `kernel-3/kernel/unit.lm2` | the seam: two passes of the work list, `main` after the first (`start`, or `start_graph` with the bytes and the hash of the text where the unit names a graph place); a unit with a graph place and no text is refused; U4, U2 | with the above |
| `kernel-3/kernel/stub.lm2` | `start`, `start_graph`, `begin`: the text beside the program found, compared, read, made the graph of the Thread | with the above; not yet seen with a program that names a graph place |
| `kernel-3/tests/alike_probe.lm2`, `kernel-3/tests/tree_probe.lm2` | two probes: two texts root by root; the tree with and without the Builder | run by generation 2, 20 December |
| `tools/k3_work.sh` | the small checkout of a run | tried on Windows and in the VM (9.8 MB) |
| `tools/lmx_dev/generations_wsl.sh` | the texts of the program compared; the check of the roots; the commit of a small checkout from its `.k3-work`; the bound of a run by `LMX_GENERATIONS_BOUND` (1800) | — |
| `tools/lmx_dev/natives_by_tool_wsl.sh` | the driver of proof 5, moved here from dev/k3-actors/coder/first-native | — |
| `tools/lmx_dev/USAGE.md` | the generation section: the texts, the switches | check-docs-edit: 8 pass |
| `dev/k3-actors/coder/README.md`, `dev/k3-actors/coder/probes/body_check.py` | the record of the task to 11:30; a probe of the text | — |

The record of the task: `dev/k3-actors/coder/README.md`. The chain as committed in a worktree (coder-unit, on f408b24b2):
91f0173a1, 2495c8393, 2de88f019, a41ff5273, ddadb0226, cf54af6d6 — the same files as here.

## What these files NEED from other folders (20 December 2026, 11:52)

- **Sonnet's `graph_places` of WalkState** (`kernel-3/kernel/layout.lm2`, his commit c37504a5c; he counts the places of the graph
  the walk writes). The seam reads it after the first pass to choose the start of `main`. On BASE alone the bootstrap says it:
  «C layout 'WalkState' has no field 'graph_places'» (the first run of the small checkout of this folder, 11:43: exit 1 after
  287 s). So these files are translated only together with his layout: one tree `sonnet+coder`, and the merge takes his
  `layout.lm2` first or in the same commit.
- **Haiku changes `kernel-3/kernel/l1_graph.lm2` too** (his X1, in his folder): the same file as my one method. A three-way merge
  from BASE: my change is the two groups `arena_bytes_count` and `arena_bytes_count_refusal` near the head of the file.

The generations were equal with these kernel files on a tree that held Sonnet's 93df5f008 (the C eac81b92…1127; the tool: THE
SAME, cell for cell, 311,596 cells). With his 38957df1d no verdict yet: the bound of 900 s took the tool's run on a loaded VM.
