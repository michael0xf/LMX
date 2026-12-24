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
| `linear(...)`: left to right at its own level, printed back as written; a program's own `linear`/`type` is stronger | `4725783b2`, `f5ae75b51` |

## Done after that (24 December, evening)

| what | share |
|---|---|
| `type(x)` of a primitive place, with a value or without, is read from its declaration's record | `b8e87c2d2` |
| `T :lmx` / `value :T` takes T from the actual: a written 0.5 is decimal (:181), an Array, a text, a Structure's address; T is carried as a TYPE, its description, not as a word | `9ddda550b`, `60dffd320` (published in 0437c5044) |
| the doors of a declaration's TYPE head take a description (`classify`, `head_known`); nothing binds one yet | `a2ae1bc82` |
| `[2]lmx [Model Model]` and `xs :[]Model ys` wrote C that did not build | `b99003391` |
| a Structure's address given back as T | `50f2f4188` |

Later the same day: `8b384514b` (the group's automatic word asked once per group: `opens` walked the group for every word), `0070ad0d4` (T read in the
body, as `T` or `type(value)`, is an input the caller fills; case `type_of_value`).

## The queue (opus; 24 December)

1. The builder's written TYPE (`T :lmx int` bound to its description at graph build): the doors are ready; finder's page
   `dev/k3-work/finder/TYPE-CELL-READERS-BY-NAME.md` has 48 readers, 14 of them not judged. Then `sys.descriptor(...)` (the fold of `int` is coder's
   file: tell coder) and e104 whole.
2. A local Array of a computed extent, `out :[n]int` (opus; mac-numbers' pointer: walk.lm2 `headed`): 15 «name out» today. Book 12.1.2, 12.1.4;
   cases: written and read, `length`, returned, extent 0, one that changes between calls, `[n][m]int`, an extent from an input.
3. The dense group, when opus returns to it.
- T in the body still 15 by name: through a pointer to the method; a `@Model` address or a written decimal as the actual whose TYPE is read.
- Cases of the TYPE from the actual, shared with mac-sonnet (the interpreter): `generic-cases/`.
- Counting calls on the Mac: a copy of `dev/k3-work/helper/sampler/instrument_counts.py` that puts its table after the FIRST include, on a tool's `lmx.c`.
- Not mine any more: `iterate` (sonnet), the roots of a program (coder), C reserved names (helper), `half != 0.5` of a decimal (mac-numbers).
- Not mended: `arrayPtr :@[]int` with no value (g044) still answers 11 from the L1 writer.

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
- A share of named paths only (others work in the same checkout): a copy of `tools/k3_share.sh` that takes the paths after the message; or `sh tools/k3_share.sh examples "..."`, the message ending with `Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>`.
- In L2: methods of one group share DATA and the result TYPE; `f(a (cast: …))` without commas reads as a call of `a`.
- A crash of the tool: `lldb --batch -o run -k "bt 25"` on the built binary.
