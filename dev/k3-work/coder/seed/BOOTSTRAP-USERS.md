# What still names `lmx-dev/bootstrap` or Python on the road of building and checking the kernel

Coder, 21 December 2026, read on BASE 892e0d5de by search (`git grep`), for the one commit that removes the bootstrap. The line
numbers are of that commit. `lmx-dev/old/`, `tools/lmx_dev/previous-lmx-implementation/`, `lmx-dev/redesign/` and `lmx-dev/review/`
are not listed: archives and working files of finished steps.

## Building (runs the bootstrap)

| Where | What it does with it | After the removal |
| --- | --- | --- |
| `tools/lmx_dev/generations_wsl.sh:12,84-85,116` | generation 1 is translated by `bootstrap.py` | generation 1 is the seed's C compiled; `LMX_GENERATIONS_FROM_BINARY` does that already |
| `tools/lmx_dev/form_gate_wsl.sh:49` | the form gate is translated by `bootstrap.py` | translated by the tool from a program file of the gate |
| `tools/lmx_dev/syntax_build_wsl.sh` + `native_syntax.py:48-50,93,99,105,112,177,380` | the native syntax checker's C is written by the bootstrap; the pin records the bootstrap's hash as its producer | the tool writes the C; the pin records the tool's binary |
| `lmx-dev/kernel-3/bootstrap-check.json`, `module-ledger.json`; `lmx-dev/gate/bootstrap-check.json` | the closure and entry the bootstrap reads | gone, or the recipe's |

## Checking

| Where | What | After |
| --- | --- | --- |
| `lmx-dev/bootstrap/check_kernel_draft.py` | the acceptance driver, per case, the bootstrap as producer | `tools/lmx_dev/acceptance_by_tool_wsl.sh` and `natives_by_tool_wsl.sh` stand outside the bootstrap already |
| `tools/lmx_dev/acceptance_by_tool_wsl.sh:67-99` | a Python script of its own (`closure.py`, written into the out folder) finds the test files of a case | stays Python unless rewritten; it names no bootstrap |
| `tools/lmx_dev/natives_by_tool_wsl.sh:4,6`, `acceptance_cases.tsv:2` | name the driver in comments only | the comments |

## The service `tools/lmx_dev` (itself Python)

| File and lines | What |
| --- | --- |
| `new_sources.py:31-611` (many) | the phases syntax (fallback), static, translate: the bootstrap route and `python-bootstrap` as the producer's name |
| `bootstrap_worker.py:30-94` | the worker that runs `bootstrap.py` |
| `graph_worker.py:10,12,42,159`, `graph_tools.py:69,72,156,176` | `graph_diff` and the graph export: `from bootstrap import …` |
| `source_catalogue.py:51` | reads `bootstrap-check.json` |
| `server_state.py:94` | the stale check hashes `lmx-dev/bootstrap` |
| `server.py:106`, `__main__.py:58`, `tree_selection.py:26` | the `bootstrap` tool and command, the manifest path |
| `tests/test_*.py` (12 files) | build their fixtures on the bootstrap |

The phase static is the bootstrap's own check; the lead decided on 20 December that `sys.translate`'s errors serve it.

## Instructions and documents that order the bootstrap

`AGENTS.md:53` (the temporary bootstrap), `AGENT_RULES.md:57-58,104,109`, `READ.ME:18,588-589`, `steps/current.md:38,47,51`,
`tools/lmx_dev/README.md` (3 lines), `tools/lmx_dev/USAGE.md` (4 lines), `work_plan.md` (50 lines), `to_astra.md:143`,
`to_codex.md:293`, `to_sol.md:23,26`. Kernel sources: only `lmx-dev/kernel-3/cases/struct_occurrence.lm2` names the path.

## Python that is not the bootstrap, on the same road

The service itself; the probes under `dev/k3-actors/coder/first-native/` (`guard_run.sh`, `l1_rounds.sh`, `unit_reach.py`); the
acceptance's `closure.py`. The seed's road (`build_from_seed.sh`) has none.
