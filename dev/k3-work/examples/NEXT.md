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
  CODE; other groups stay the tree. Only `S\int\a` is the path; `S\a` is refused naming the group. Pages: `GROUP-ARRAY.md` (the record),
  `GROUP-READERS.md`, `GROUP-LITERALS.md`; tests `kernel-3/tests/group_*.lm2`.
- The order (opus, fable_pc agrees): (1) ONE method walks a group's members, the readers call it, a share per file, the kernel's C and
  lmx.lmx byte for byte; (2) that method learns the Array record, hand-built cases, among them `(@(S\int\a))[1]`; (3) the Builder.
- Done of (1): `Builder arena_member_to_ref_ref value` (name, value slot), Walk `state_member_to_ref_lmx declared` asks it.
- Next: judge `../mac-finder/GROUP-MEMBER-READERS.md` (much of it is not about group members), then the other readers. The interpreter's
  reader is mac-sonnet's; it calls the same method. Measure at (3): the peak (about 271 MiB) and the size of lmx.lmx.
- Proof of a refactor: the new tool translates main's `lmx-dev/kernel-3` into the same `lmx.c` and `lmx.lmx` as main's own tool
  (`tool_from_seed_mac.sh`), `cmp` of both.

## Open with others

- `speed` has a faster `opens` in its folder; I sent it one more line (statement words first) to carry.
- `mac-haiku`: the rerun of the whole table on a tool of current main, the kernel commit at its head; I check and share it.
- Block 122 (r122) is red only on an old build; `sonnet`/opus: refused:11 on main.

## call_result: how it is made

- The automatic TYPE input: an `lmx` place of the DATA whose name another input uses as TYPE (`state_auto_to_ref_lmx of_group`); it is
  no formal and takes no position. `state auto_name/auto_type` bind it while a variant is written or a call is typed; `classify` and
  `c_word` substitute it. The work list holds pairs (method, T) (`reach_bound`); unit.lm2 writes a group once for each T as
  `lmw_<TYPE>_<name>` (mac-opus accepted the name and corrected its page).
- Refused by name, 15: a second automatic input, T read as a value, the address of such a method, `T := type(x)` in a call
  (mac-opus would take this first), T from a string literal, `[]T`, T a Structure or decimal.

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
