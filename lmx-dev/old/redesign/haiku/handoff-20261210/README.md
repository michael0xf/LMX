# Handoff, Haiku, 10 Dec 2026

State at the pause. Everything committed is on main. Nothing in this folder is applied to the tree.

## Pushed today (main)

- `8292e675f` parser port: Mix-mark facts and the exact bytes of the empty-quote row (tests-port-plan-lm2.tsv rows 404, 438, 450).
- `c60149745` kernel draft: RunningWork join clears the child reference before its arena is released. Windows: `running` passes. Opus's WSL row (`cba70d9ba`): 50 of 53 for e3dc419d5, the use-after-free fixed in c60149745.

## Unapplied (this folder)

- `item2-partial-v2.patch`: floating literals, the approved design (Opus, way 1). Four files:
  - `kernel/literal.lm2`: group `arena_declared`, method `record`. An unsuffixed decimal or hex spelling is read with strtof, strtod or strtold at the declared TYPE's precision; suffixed spellings return 0 and keep their TYPE.
  - `kernel/builder.lm2` (record): before `literal_value`, calls `Literal\arena_declared\record(arena, type, written_name, negate)` when `written_name != 0` and the TYPE is floating; falls back to the tree on 0.
  - `tests/acceptance.lm2`: selected "literal" runs `LiteralCheck\check\run`.
  - `bootstrap/check_kernel_draft.py`: CASES `"literal": "LiteralCheck\\check\\run"`.
- `literal-test-copy.lm2`: the new kernel-level check, to be placed at `kernel-draft/tests/literal.lm2` (untracked). It parses a text through the kernel's parser, builds it, and finds the declarations by name.
- `facts-mix-root-and-empty-quote.md`: the facts behind the parser rows (not fixed).
- `carrier-plan.md`: the printed carrier on Sonnet's approved Ctx contract.

## State of item 2 at the pause

- Translation and compile passed in the earlier forms; no run of the last form has happened (the runs were blocked by memory).
- Failing points so far, in order:
  1. A check that used locals of the test module proved nothing: those locals are translated by the Python bridge, not by the kernel's builder. Fixed: the check drives the kernel.
  2. The built document's root looked empty (length 0) in runs that used message arenas and top-level declarations. The last form copies binding.lm2 (`Arena\chunk_size\create`, `Types\arena_to_int\start`, the probe by name) and puts the declarations inside group `Lit:`. Not yet run.

## Next steps, in order

1. Apply `item2-partial-v2.patch` with `git apply`. Copy `literal-test-copy.lm2` to `lmx-dev/kernel-draft/tests/literal.lm2`.
2. Run the literal case once, with free memory of 4 GB or more: `check_kernel_draft.py --case literal`. Read the program exit: 0 pass; 1 wide versus spelled; 2 float; 3 build refused; 8 a field of Lit missing; 60 Lit missing and document incomplete; 40 + n Lit missing with n root fields; 70 no newline byte after `Lit:`; 5 or 6 TYPE; 7 an expression is a record.
3. If 60 or 40 + n persists, do Opus's step: print `length(document\root)` before and after `Builder\arena_root\graph`, and `document\incomplete`.
4. If it passes: the gates `binding_draft` and `expression_draft`, one at a time. Then commit the four tracked files and `tests/literal.lm2` by exact path, and push.
5. The carrier, after item 2: see `carrier-plan.md`.

## Dropped

- The activation-packet migration to the Callback item and the end-of-turn release: dropped by Opus's decision (b). The patches stay in the scratch folder only (thread-activation-migration.patch, item1-release-*.patch); they are not needed.
