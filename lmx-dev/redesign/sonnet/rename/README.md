# Group renames of the kernel draft: the resolver tool

This folder holds the temporary Python tools that applied the accepted group-name table
([Haiku v2](../../haiku/group-names-table-20261206-v2.tsv), rules 1–9 of
[GROUP-NAMES.md](../../../../design/plan-first-item/GROUP-NAMES.md)) to `lmx-dev/kernel-draft/kernel` and `tests`.
They use the bootstrap's own analyzer and resolver (`lmx-dev/bootstrap`, `compiler.analyze` and `model.resolve`), so every
written path is renamed where it stands and only when the compiler says it names a renamed group or method. Nothing is
guessed from the text. The tools are not part of the kernel and go away with the bootstrap.

| Tool | What it does |
| --- | --- |
| `rename_groups.py` | Builds the old → new path map from the table, edits every path token by exact (file, line, column), merges the groups of rule 3, and validates the scope set of the result. `--audit` lists the single-segment edits, `--report FILE` writes the map. |
| `check_equiv.py` | Compares OLD and NEW trees chain by chain: each name chain the resolver resolves in the old statement must resolve in the new statement to the renamed target. Scalar type words and block locals are compared as themselves. |
| `collisions.py` | Before the edit: lists every scope in which a new name would be used twice (a DATA name and a group, two groups). |
| `rewrite_docs.py` | Rewrites the qualified old paths written in the Markdown and JSON next to the draft, from the report of `rename_groups.py`. |

Usage, from the repository root, on a copy of the tree:

```
python -B lmx-dev/redesign/sonnet/rename/rename_groups.py --apply --root COPY --report report.json
python -B lmx-dev/redesign/sonnet/rename/check_equiv.py lmx-dev/kernel-draft COPY report.json
```

## How a path is read

- A statement inside a method is resolved by position (`resolve(..., token=...)`): a local declared further down hides
  nothing. A group-level line (`Name :: @group`, an API line, a DATA head) reads the complete DATA of its group and is
  resolved without a position, as `analyze` does.
- The resolver sees the DATA of a scope only. Locals of nested blocks are found by the tool itself, by position and block:
  such a first name is kept as written.
- The member of `c.offsetof(T; member)` is a C name and is never touched.
- A relative spelling keeps its form when the new first name is not hidden by a visible name; otherwise the path is
  written with its module (40 places in this run).

## The run of 7 December 2026

- Groups: 451 → 424 (27 merged by rule 3); methods 484 → 484; module roots 52. 352 groups renamed, 22 methods got
  `<name>_<origin group>` because two merged groups held a method of the same name.
- 3605 token edits; 51 585 name chains compared by `check_equiv.py`, 0 differences, for both target systems.
- The closure translated (`DraftAcceptance\run`, lp64, linux) with exit 0.
- Groups created or changed after the table was built, named by the same rules: `Child\reservation` (rule 2, the input
  `registry` is gone), `Executor\cycle` (rule 2, the input `ticks` was added), five test groups of `OwnershipCheck` with the
  same input `canonical` and result `int` (rule 3), `Executor\status` (rule 6, kept), and `Names\text\canonical_text`
  (rule 8: its name `arena` repeats a DATA name of the parent, the result type is added).
