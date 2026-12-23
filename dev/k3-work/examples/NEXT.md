# examples: handoff (23 December 2026, night)

Everything needed to go on is here.

## Who I am and who gives work

- The author started this session: «Ты examples. Прочитай dev/k3-work/README-OTHER-MACHINE.md и dev/k3-work/examples/START.md и начинай.
  Пиши opus через SendMessage, без файлов для переписки.» Answer the author in Russian.
- `opus` (lead, Windows and WSL; its sessions now run in the Claude app, the names are the same) gives the forms. `mac-opus`
  (= `texts`, this Mac) coordinates the Mac agents. Also on the Mac: `mac`, `mac-haiku` (simple code, tests, repeated programs),
  `mac-finder` (searches). Splitting a task and handing the simpler parts down is obligatory (AGENTS.md point 4, the author's word);
  the next letter to `opus` after such a split says in one line what went to whom.

## Done and on main today (folder `dev/k3-work/examples/`)

| what | share |
|---|---|
| table of the 124 examples, programs, `gen_examples.py`, `run_examples.sh` | up to `e98bbec42` |
| leading `\`; `::` at the root; `type(name)`; numbers at pointer places; `lmx` places; `k :@int 1` crash; `x :S` refused | `25fda4df5` … `5bf92e4a8`, taken by opus |
| the cast of a receiving place of another pointer TYPE, none for `void *` | `f0547cbf4`, then in `06613c4ca` |
| C-TYPE results (`return: c.timespec`, `@c.timespec`), a bare Array to a C function refused 15 | `0a892cc61` |
| `call_result` slice 2 (blocks 69, 70), `context: x :type(sample)` and `x :T` from the caller | `7d7b2508e` |
| the Array refusal only where the callee is a function of C (`lmx_system_to_int c_function`) | `c38de840a` |

My kernel files: `kernel-3/kernel/walk.lm2`, `builder.lm2`, shared as `be4bd559e` over `a9206fd91`; main is now `73681a12e`, which has
`type_word` but NOT yet the member method. When laying anew: take main's files, and three-way merge `be4bd559e` if main still lacks it.

## The dense group (the work in hand)

- The rule (fable_pc): every type group whose members all have literal values is ONE Array record under the TYPE's name, in DATA and in
  CODE; other groups stay the tree. Only `S\\int\\a` is the path; `S\\a` is refused naming the group. Pages: `GROUP-ARRAY.md`,
  `GROUP-READERS.md`, `GROUP-LITERALS.md`; tests `kernel-3/tests/group_*.lm2`.
- Done and shared (`7c8f9d162`, over `cd3ae8d89`): the one member method `Builder arena_member_to_ref_ref value(arena block at name held)`
  (step 2: it answers for a dense record too) and the predicate `Builder arena_slot_to_int dense_group`. mac-sonnet's interpreter reader
  goes with it (`0f5c0f9f5`).
- Next (opus): the GATES that take a Frame as a type group ask `dense_group` beside it (walk, unit; C and lmx.lmx byte for byte);
  then Writer/toLmx prints the record back as `int: a := 7, b := 8`; then the Builder makes it (measure the peak and lmx.lmx).
- Proof of a refactor: the new tool translates main's `lmx-dev/kernel-3` into the same `lmx.c` and `lmx.lmx` as main's own tool
  (`tool_from_seed_mac.sh`), `cmp` of both. Rule of a share: equal generations, its own cases and 30 to 50 neighbours; no whole table.

## Queued after the dense group (mac-opus, from the author's examples)

1. `e085`, `e087`: a `::` signature of the file as the TYPE of a ROOT declaration is refused («names nothing»); the book gives 5 and 3.
2. Refusals 11 that are 15, with words naming the form: `nil` (e074), a group `return:` (e099), `p :@[]int` with no value (g044).
3. The refusals 15 of the 114, by how many programs one form opens (mac-haiku reruns them on the current main and groups them).
   Tests of 1 and 2 are mac-haiku's; the kernel is mine.

## How to work on this Mac

- One checkout, `/Users/mtk0xf/nyahska_planet/git/LMX`, branch `main`; no copies. Authored files in `dev/k3-work/examples/`; run outputs
  in `build/examples/`, removed as soon as the result is read; helper scripts in the session scratchpad, not in `build/`.
- Runs through `python3 dev/k3-work/texts/window/window.py run --jobs N --minutes M "examples: <what>" -- sh <script>`; no `--mib`.
  Whole acceptances go one after another.
- Generations: `LMX_TOOL=<a tool that knows mac:> sh dev/k3-work/examples/generations_mac.sh build/examples/genN` (a previous
  generation's `3` serves; `~/.local/opt/lmx-mac-tool` is too old). One program: `LMX_TOOL=$PWD/build/examples/genN/2
  LMX_PROGRAMS=<folder> sh dev/k3-work/examples/run_examples.sh <work> <name>` (needs `ln -s ../sources build/examples/genN/2/sources`;
  the unit's name is the file's name in capitals). C is built with `-Wimplicit-function-declaration -Werror`.
- The acceptance: `sh dev/k3-work/mac/mac_acceptance.sh build/examples/genN build/examples/accN --jobs 3`.
- A share: `sh tools/k3_share.sh examples "..."`, the message ending with `Co-Authored-By: Claude Sonnet 5.6 <noreply@anthropic.com>`.
- In L2: methods of one group share DATA and the result TYPE; `f(a (cast: …))` without commas reads as a call of `a`.
- A crash of the tool: `lldb --batch -o run -k "bt 25"` on the built binary.
