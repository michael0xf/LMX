# examples: handoff (28 December 2026, evening: two mends of the frozen 231, asked by opus and mac-opus)

- `array-mend-231/` is one part over `opus/base231`: (1) a name of `@[]T` is no Array under a sign in the interpreter, so `=`/`!=` compare addresses
  (interpreter_array_forms case 10); (2) a comparison into an Array that is not bool is a rule's refusal (code 11). `ROWS.tsv`: each row replaces the row of
  the same name, the others are new; programs in `programs/`.
- Proof: generations 2 and 3 equal, 48 prototypes; 303 rows of the table (Array, pointer, interpreter_array, nil and null rows with the part's): 300 PASS;
  the other three were two probes of mine, not the part: one declared its Arrays by a list without a written size (mended: 115 on both roads by the two-road
  check, not by the table's runner again), one used `u@` of a pointer to an Array, which the translator does not write yet (removed).
- Not written by the translator, unchanged by this part: elementwise signs over `a :[]int [1 2 3]` (no written size); `u@` of `u :@[]T` as an Array operand.

## For 232, assigned by opus on 28 December (book places asked, then code; mac-numbers: slice 4 is not started, it is mine)

- `a .(d)[*] b`. LMX_semantics 6.2.4 (ru :724): `A .(0)[*] B` takes elements first and wants a base contract for them, so on matrices of numbers it is a REFUSAL BY
  RULE (s0710/01b waits the words of a two-sided `[*]` that takes no scalars), not "not written" (broadcast_matrix, today's words). Computed: `.(1)[*]`, 6.4.2
  (ru :835-843): `a .(1)[*] b` of `[2][2]` = `[17 53]`, the dot products of the pairs of rows. Code: `state_mapped_product_text_to_int` (walk) and `multiplied`
  (interpreter): an outer loop over d axes and vector by vector, refused today. It lies over mac-numbers' `sliceops` in `state_array_sign_left_right_to_int`.
- `u@` of `u :@[]int` as an operand: `ptr@` is dereference (ru :2287), an Array reached through a pointer takes part by its element TYPE (OPERATOR_DEPTH, ru
  :109): a form not written. Code, not verified: the suffix check of walk.lm2 does not exclude a pointer TYPE (:23537 in 231); the interpreter's
  `state_array_operand_to_int` takes `pointed(slot)` too.

## Debts for 232 (mac-opus, 28 December): two forms my probes were refused at. Do not write them before 231 is out

A probe is changed to go green only with such a note beside it: `array-mend-231` probe `arrays_stay` got written sizes (debt 1), probe `deref` was removed (debt 2).

1. A sign over whole Arrays declared by a list without a size. The translator refuses (15, "An operator applied to a whole Array is not written yet. b");
   the interpreter computes (7); with `:[3]int` both roads work. The length is known from the list, so FIRST read what the book and the author's draft say of
   operators over Arrays: a refusal by rule, or a form not written.

       Probe:
           return: int
           run:
               throws: copy(@`*`\throws)
               a :[]int [1 2 3]
               b :[]int [1 5 3]
               s :[3]int (a + b)
               return: s[1]

2. `u@` of `u :@[]int` as an operand of a sign. Refused on both roads: the translator by 15 "A suffix operator (the dereference p@ or an increment) applied to a
   whole Array is not written yet. u", the interpreter in a letter by other words, "no route from the TYPE of the value" (exit 126). The probe declared `a` by a
   list, so ask it again with `:[3]int`, apart from debt 1.

       Probe:
           return: int
           run:
               throws: copy(@`*`\throws)
               a :[]int [1 2 3]
               u :@[]int @a
               s :[3]int (u@ + a)
               return: s[0] + s[1] * 10

# examples: handoff (28 December 2026: stopped by the author's order, the graph is brought to the specification first; 231 is frozen)

- Delivered and proven: `eb5b200ec` (inner-declaration-231, type-path, actual-assign-interp), `33f1c0acf` (array-operators: signs over whole Arrays of machine
  TYPEs and `[*]`, both roads; 36 rows 36/0, neighbours 47/0, rows of 230/231 84/0, 60 rows of the table).
- SAVED, NOT PROVEN: `array-operators/apply.py` — a comparison into an Array that is not bool is a rule's refusal (code 11, fable_pc, LMX_semantics :2001);
  only array_group_compared was asked (both roads), the 36 rows were not run after it. `ACCEPTANCE-CHANGED-ARRAYS.tsv`: the two rows that turn.
  Proven the same evening over 231, as part of `array-mend-231`.
- Open: the translator refuses Arrays declared `[]T` by a list (array_group_operation, array_group_scalar; the interpreter answers 56 and 192); an Array as an
  actual and by `return:`, array inputs, sizes known at run; the scalar `a [*] b` of two vectors; `[**]` only through the draft (FxMatrixPower); the bridge
  `FxKernel\operandDepthContext` (mine, after mac-numbers; kernel_contracts.lmx, PD01); s1140/01b (ADAPTER_IMPLEMENTATION.md :8 :20, mac-finder's
  DRAFTS-FOR-232-20261228.tsv). FxThrows is coder's.
- Speed: `[*]` 100x100 is 1.2 times faster than the same loops written in LMX (0.79 s and 0.94 s for 300 products, TinyCC, a loaded machine).
- The proof scripts of the day: `proof-20261228/` (gen1b.sh, cases228.sh, both_roads_slow.py, rows_lib.tsv, s241.sh the whole proof, tccw); they name the
  scratchpad of that session: change S= and $S.

# examples: handoff (25 December 2026, before the history rewrite)

## Where things stand

- On main in `dev/k3-work/examples/`: `book-rows/` (the book's programs as acceptance rows; in the table since 213), `import-const` and `nil-omitted` (taken into 215),
  `nine/` (interpreter parts: `block-auto-type`, `group-pointer` in 216; `lexical-deep` and the case `interpreter_forms` offered), `from-lmx-after-refusal` (in 215),
  `dot-value`, `interp-*` (laid earlier), `PROGRAMS-BY-KERNEL.md`, `ITEM-29-MODEL-WITH-MORE-FIELDS.md`, `OPERATOR-FORMS.md` (fable_pc on operator forms and explicit nil).
- Open: (i)name — opus asked half a page to mac-opus and opus before code (item 28); attached unary operator forms and explicit nil are plan items;
  interpreter: type_array_element/formal (`[]int:` named by a word of a C TYPE), array_links_copy; e115 by the interpreter (bare imported name).
- How to check an interpreter part: a tool that built itself from the patched sources (two steps), then the SHORT way; the short way takes the interpreter of the TOOL.
- Cost of a translator part: by calls (`calls_mac.sh`, a tool of the second step with and without it), never by the clock; the counter moves 0.2 to 0.6 % by itself.
- The history of main is rewritten on 25 December (stop of pushes at 16:00 until opus says go on): no push of an old copy after it.

## Older handoff (24 December)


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

## Done after that (24 December, night)

| what | share |
|---|---|
| T written by its TYPE in a body; computed extents `out :[n]int` | `eab869947`, `642ceeb70`, `a186fa731` |
| a lone index over an Array of any axes is linear; three and more coordinates `m[i][j][k]` | `38bba1cf8`, `05758bc2c` |
| the square forms: an anonymous Array value writes nothing; a group under a pointer-to-Array head (`@[]@: a := @x, b := @y`) | `49b210fdd` |
| a graph path follows the written head, `Model\(1)int\x` (case `path_written_head`; `walk.lm2`, `layout.lm2`) | `f4f89939b` |
| the books' programs follow today's book (mac-haiku); `e101` was my program's error: `[][]int` keeps no row width | `009f8be38` |

## The queue (opus; 24 December, night)

1. **coder's list of places filled at the head of a method** — then, on it: `copy`/`merge` as frame slots (approved page
   `COPY-MERGE-FRAME.md`, cases there; the held builder patch is gone for good: a result of `copy`/`merge`/`import` is only the frame's —
   LMX_blog/2026-12-24-graph-is-as-written-results-in-the-frame.md), and the two places of one name as two inputs (`Model\read(5,8)`,
   `read((0)x := 5, (1)x := 8)`, ambiguous `read(x := 5)`: e079, p_e079_position, r079).
2. `g047`: `arr :[]Model [@Model @Model]` — the book's sentences disagree (reference or copy per element); with mac-opus and fable_pc.
   `[Model Model]` copies and works; `[@Model @Model]` answers 15, left so.
3. The column of the 115 programs over kernel 201 (mac-haiku), with the programs the book's patch changed; commit it.
4. Not written: two computed axes `[n][m]int`; a `T` body read through a pointer to a method; the dense group's next step (opus).

Note (mac): on M1 the generations built from the seed may be equal first at the 4th (`4 = 5`); `generations_mac.sh` compares 2 and 3.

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
