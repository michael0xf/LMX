# examples: handoff (24 December 2026)

Everything needed to go on is here.

## Who I am and who gives work

- The author started this session: «Ты examples. Прочитай dev/k3-work/README-OTHER-MACHINE.md и dev/k3-work/examples/START.md и начинай.
  Пиши opus через SendMessage, без файлов для переписки.» Answer the author in Russian.
- `opus` (lead, Windows and WSL; its sessions now run in the Claude app, the names are the same) gives the forms. `mac-opus`
  (= `texts`, this Mac) coordinates the Mac agents. Also on the Mac: `mac`, `mac-haiku` (simple code, tests, repeated programs),
  `mac-finder` (searches). Splitting a task and handing the simpler parts down is obligatory (AGENTS.md point 4, the author's word);
  the next letter to `opus` after such a split says in one line what went to whom.

## Done and on main (folder `dev/k3-work/examples/`)

| what | share |
|---|---|
| the table of the examples, programs, `run_examples.sh`; `call_result` slices, `context:`, C-TYPE results | up to `c38de840a` |
| dense group steps 1 and 2: the one member method `Builder arena_member_to_ref_ref value(arena block at name held)`, the predicate `dense_group` | `7c8f9d162` |
| a signature `S :: (...)` of the file as a TYPE; a written literal as the actual of an Array input, finished elements only | `9fa9d83b6`, `ee3ed63ac`, `9b150e679` |
| `type(x)` of an Array as a value, the block form too | `9b150e679`, `dc4aeffaf` |
| `nil` and a group returned by a call answer 15, not 11 | `eb4f71c55` |
| `choose(T)` with `T :lmx type(y)` asked nowhere else, chosen at translation (e107) | `037234a66` |

## The queue (opus; 24 December)

1. The value of `type(x)` of a place with no record (the cell of a primitive's description), then `sys.descriptor(type(obj))`,
   `sys.descriptor(int)` (the fold is coder's file: tell coder), `sys.descriptor(savedType)`, `sys.descriptor(obj)`, then e104 whole.
   Design: `dev/k3-actors/fable/OPERATOR-BY-TYPE-20261223.md`, the end.
2. `linear`, variant (a): inside `linear(...)` the reader gives the operators of that level one priority, left to right; a nested
   group goes back to the ordinary ones; the Writer prints it back without brackets that were not written. Cases: 20 beside 14, a
   unary minus, a nested group, toLmx. Places: `layout.lm2` (OperationList), `reader.lm2` (the `(` level), `operations.lm2` (infix),
   `writer.lm2` (`arena_node_use_row_stopped_to_int`), `walk.lm2`, the interpreter. speed is in none of them.
3. The dense group, when opus returns to it: the gates ask `dense_group`; the Writer prints the record back; the Builder makes it.
- Not mine any more: `iterate` (sonnet, fable_pc's design), the roots of a program (coder), C reserved names (helper).
- Not mended: `arrayPtr :@[]int` with no value (g044) still answers 11 from the L1 writer; three tries missed its path.

## How to work on this Mac

- One checkout, `/Users/mtk0xf/nyahska_planet/git/LMX`, branch `main`; no copies. Authored files in `dev/k3-work/examples/`; run outputs
  in `build/examples/`, removed as soon as the result is read; helper scripts in the session scratchpad, not in `build/`.
- Runs through `python3 dev/k3-work/texts/window/window.py run --jobs N --minutes M "examples: <what>" -- sh <script>`; no `--mib`.
  Whole acceptances go one after another.
- A tool of main: `sh dev/k3-work/examples/tool_from_seed_mac.sh build/examples/tool` (two steps; the tool is `tool/b/lmx`), then
  `LMX_TOOL=$PWD/build/examples/tool/b sh dev/k3-work/examples/generations_mac.sh build/examples/genN`; `~/.local/opt/lmx-mac-tool` is too old.
- The proof that main is unchanged: translate `lmx-dev/kernel-3` by `genN/3/lmx` and `cmp` its `lmx.c` and `lmx.lmx` with `tool/b`'s.
- Lay a share over a new main by a three-way merge from the main the copy was taken from; check that `diff` removes only your own lines. One program: `LMX_TOOL=$PWD/build/examples/genN/2
  LMX_PROGRAMS=<folder> sh dev/k3-work/examples/run_examples.sh <work> <name>` (needs `ln -s ../sources build/examples/genN/2/sources`;
  the unit's name is the file's name in capitals). C is built with `-Wimplicit-function-declaration -Werror`.
- The acceptance: `sh dev/k3-work/mac/mac_acceptance.sh build/examples/genN build/examples/accN --jobs 1 <names>`; take names from the
  lines of `tools/lmx_dev/acceptance_cases.tsv` that are not comments (a comment line in the list ran the whole table once).
- A share: `sh tools/k3_share.sh examples "..."`, the message ending with `Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>`.
- In L2: methods of one group share DATA and the result TYPE; `f(a (cast: …))` without commas reads as a call of `a`.
- A crash of the tool: `lldb --batch -o run -k "bt 25"` on the built binary.
