# Item 7, the generations, as a runnable plan (fable_pc, 19 December 2026)

Ordered by Opus. Paper only; I ran nothing. Commands are written where they can be written today; a line marked
**not yet** names what does not exist. **D** marks a derivation of mine; **for the lead** marks a point to decide.

The sentences: `docs/spec/CORE.md:219-223` (the three generations), `:234-235` ("no former runtime or Python
bootstrap is linked into generation 1 or used to build generations 2 and 3"), `:249-251` (gate 2: "Generations 2
and 3 are equal byte for byte on WSL Ubuntu, in two different build directories"), `:261-266` (gate 6), `:237-240`
(the seed). Where the builds run: `AGENT_RULES.md#full-builds-on-wsl`; the compiler: `AGENT_RULES.md#tinycc-only`.

## 1. From a clean tree to the verdict

**The inputs** (all tracked; nothing else is read):

| Name below | What | Today |
| --- | --- | --- |
| `$S` | the folder that holds the component folders | `lmx-dev/kernel-3` (one component, `kernel`); `src/kernel` after acceptance |
| `$T` | the tool's source, the file whose root is R0 | **not yet**; the draft is `dev/k3-actors/fable/tool-r0-draft.lm2`; planned `src/tool/tool.lm2` |
| `$R` | the recipe | **not yet** as a tracked file; the example is `dev/k3-actors/fable/recipe-kernel-3-example.lm2` |
| `$TCC`, `$TCCLIB`, `$ATOMIC` | the pinned TinyCC 0.9.27, its library folder, the pinned libatomic | the values and their SHA-256 are in `tools/lmx_dev/native_syntax.py:55-59` |
| the bootstrap | `lmx-dev/bootstrap/bootstrap.py` | exists |

**The steps.** Generation 2 is made in one build directory and generation 3 in another, with different absolute
paths, so that a path that leaks into the output shows as a difference.

```sh
cd /opt/apps/LMX && git pull --ff-only && git status --porcelain        # the tree is clean; the commit is recorded
A=build/gen/a; B=build/gen/b; mkdir -p $A/1 $A/2 $B/3
CC="$TCC -B$TCCLIB -DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"       # the flags of the kernel natives, native_syntax.py:62

# generation 1: the C by the Python bootstrap, built by tcc
python3 -B lmx-dev/bootstrap/bootstrap.py $S/kernel $E --entry 'ToolEntry\run' \
        --data-model lp64 --target-os linux -o $A/1/lmx.c                # $E: see "the entry of generation 1" below
$CC -o $A/1/lmx $A/1/lmx.c $ATOMIC -pthread

# generation 2: generation 1 translates the same sources
$A/1/lmx …                                                               # launch values: $R, $S, $T, $A/2  -> $A/2/lmx.c
$CC -o $A/2/lmx $A/2/lmx.c $ATOMIC -pthread

# generation 3: generation 2 translates them again, in the other directory
(cd $B && ../../../$A/2/lmx $R $S $T 3)                                  # -> $B/3/lmx.c; paths as the tool takes them
$CC -o $B/3/lmx $B/3/lmx.c $ATOMIC -pthread

# the verdict
cmp $A/2/lmx.c $B/3/lmx.c && echo "GENERATIONS EQUAL"                    # gate 2
sha256sum $A/2/lmx $B/3/lmx                                              # toolchain evidence, not a gate (the lead, 18 December)
```

**What is compared with what:** the C text of generation 2 with the C text of generation 3, byte for byte. The
binaries are compared as well, as evidence that the toolchain is the same. Generation 1 is compared with nothing:
it is "a throwaway kernel that can translate `src/`" (`CORE.md:221`).

**The entry of generation 1, for the lead.** The bootstrap translates an entry that is a METHOD (`--entry`, "selected
body, e.g. Check\run"), and the `main` it prints takes no arguments (`lmx-dev/bootstrap/compiler.py:1492`,
`int main(void)`). So generation 1 cannot receive its launch values as the stub of the new route gives them, and
it cannot be entered at root code. Two things follow:

1. Generation 1 needs a small entry of its own, here called `ToolEntry\run` in a file `$E`: it opens the Message,
   makes the bare Thread, builds the payload `{mainArgs, environment}` from four values it reads with
   `Platform\name\environment`, and calls `Tool\arena_launch\run(arena launch)`. It is the bootstrap's side of the
   start, as `tests/flat_driver.lm2` is today, and it is no input of generations 2 and 3 ("it is never an input of
   generations 2 and 3", `CORE.md:227`). So in the commands above generation 1 is started with four environment
   variables, and generations 2 and 3 with four arguments.
2. **The tool's root code is a form the bootstrap does not know.** "Until the first build is accepted, `src/` uses
   only the forms that the bootstrap translator knows … one top-level package Structure per `.lm2` file"
   (`docs/spec/L2_L3_CODING_INSTRUCTION.md`, 0.9). The four lines of root code at the end of the tool's file are not
   such a form, and the bootstrap is given `src/` whole. Either the root code stands in a file that the bootstrap
   is not given (it then translates the group `Tool` only, entered by `ToolEntry\run`), or the bootstrap learns to
   pass over root code. The acceptance still asks for R0 in generations 2 and 3 ("the graph pointer in a local of
   R0", `CORE.md:252-254`), which the new route writes.

## 2. Gate 1, the form gate

"The gate is run before every commit into `src/`; from the stage that has the parser it is run by the kernel
itself on the P0 result. Until then the parse of a file is checked by `check:syntax` of the `lmx-dev` service."
(`L2_L3_CODING_INSTRUCTION.md:258-260`)

**What checks it today:** a program written in L2, `lmx-dev/gate/` (`records.lm2`, `lexer.lm2`, `rules.lm2`,
`gate.lm2`, 1 109 lines, with `BANNED.txt` and `samples/`), built and run by
`lmx-dev/bootstrap/tests/test_gate.py`. Its expected lines are derived from the rows of 0.8.

**Its state, as read:**

- It is built with `gcc` and the sanitizers (`test_gate.py:21`, `:56`). That is forbidden since 17 December
  (`AGENT_RULES.md#tinycc-only`), so it has not been a valid run since then.
- It runs over `src` and `lmx-dev/kernel-draft` (`test_gate.py:16`, `:101`), not over `lmx-dev/kernel-3`.
- It reads the sources with a lexer of its own (`lmx-dev/gate/lexer.lm2`), not the kernel's parser, though the
  sentence above asks for the kernel's parser from the stage that has one. We have that stage.
- **Does it know the forms of kernel-3?** Not verified. Its own sources are written in them (`source :@GateSource`,
  `declared :int …`), and it was last touched on 14 December, the day the forms were settled. Its row 2 ("a pointer
  with a type word before its value", "a type constructor after its base") was written against the earlier
  spellings; whether it accepts every declaration of kernel-3 without a false refusal only a run shows.

**The step, not yet:** the gate built by TinyCC and run over `$S` and `$T`; the expected result is no line. A
false refusal is decided from the row of 0.8, not from the gate.

## 3. Gates 4 and 6, in generations 1 and 2

"Check call semantics in generations 1 and 2. Matching generations alone cannot identify a binding error."
(`CORE.md:261-262`). Two equal generations prove a fixed point of the translator; they would be equal with the
same wrong binding in both.

**D, what "in generation N" means.** A generation is a kernel. Its call semantics are those that its PRODUCER
gave its code. So the test programs are translated by the same producer:

| The semantics of | Its producer | So the tests are translated by | State |
| --- | --- | --- | --- |
| generation 1 | the Python bootstrap | the Python bootstrap | this is how the natives of `tests/` are built today |
| generation 2 | generation 1, that is, the kernel's own translator | generation 1 | **not yet** |

**How a test is given to the tool.** The tool translates ONE program: the components of the recipe, then the file
named as the program, joined into one tree. So a test is the PROGRAM PATH, with the same recipe for every test:
no recipe per test.

```sh
$A/1/lmx $R $S lmx-dev/kernel-3/tests/places.lm2 $A/t/places     # -> places' C by generation 1 (argument form after G1's own entry)
$CC -o $A/t/places/run $A/t/places/lmx.c $ATOMIC -pthread && $A/t/places/run; echo $?
```

For that the test file needs one thing it does not have: root code that calls its `run`, whose value is the exit
value ("The root's last evaluated expression supplies the file's exit value", `html/LMX_semantics.en.md:3408`).
`tests/places.lm2` ends with its group; one line `PlacesCheck\run()` at the end makes it a program. Under the
bootstrap the same file is entered by `--entry 'PlacesCheck\run'`, which is point 2 of section 1 again: the root
line must not reach the bootstrap.

**The tests, and the expected results** (the table is
[EXPECTED-E4-E6-20261218.md](EXPECTED-E4-E6-20261218.md); the values are derived from the documents):

| Gate | Program | Expected |
| --- | --- | --- |
| 6 | `tests/places.lm2` (with Helper's cases of 0f6ecaeef and 359ad12fd: the sibling that assigns its formal, single evaluation with `count\tick()`, the two Array declarations) | exit 0 and the line `DATA places: PASS` |
| 6 | `tests/places_context.lm2` (the `context:` family) | exit 0 and `DATA places context: PASS`. **Generation 2 only:** "the bootstrap of the first build translates no `context:` input" (the file's own head, CORE 0.6), so under the bootstrap it is refused, and that refusal is the expected result there. |
| 4 | `tests/physical.lm2` (layout, `uninit`, interleaving, growth), `tests/arrays.lm2` (TypeRefs, the reserve), `tests/names_index.lm2` (the rows of the name table) | exit 0 each |

A free check on top (D): the same test translated by generation 1 and by generation 2 gives the same C text,
since both run the same translator.

## 4. What can differ between generations 2 and 3 with no fault of the kernel

| Source of a difference | Where it would enter | The rule that removes it |
| --- | --- | --- |
| The path of a source | The first line of the unit, `/* generated by l1trans from <source> */` (`l1_emit_header.lm2:232-235`); the draft passes the program's path as `source`. | The tool writes the name as it stands in the launch values, and both runs are given the same relative names; or the line carries no path. **For the lead**: one of the two. |
| The build directory | Any absolute path printed. | The two generations are made in two directories on purpose (gate 2); the rule above covers the one place I found. |
| The order of the files of a folder | The order of the Structures under the root, and so of the functions. | By name, compared as bytes (the lead, 18 December). |
| The time | — | No writer of the unit reads a clock or a date (searched `l1_emit_header`, `l1_emit_fn`, `l1_unit`); nothing to remove. |
| Addresses | A name or an order taken from a pointer: the walk of a table keyed by address, a text that prints an address. | The C name of a method is its path and a hash of the path (`l1_cname.lm2:1-3`), no address. The writers go through the graph in its written order. **Not verified** for every table; the comparison itself is the test, and running generation 3 twice shows a run-to-run difference apart from a generation difference. |
| The environment | A value read by `Platform\name\environment` (the target `LMX_TARGET` in today's shadow). | The target comes from the launch values or the recipe, not from the environment. **For the lead.** |
| The producer of the tool | Generation 2's C is written by a binary the bootstrap made, generation 3's by one the kernel made. | None is wanted: this IS what the gate tests. A difference here is a fault, of the bootstrap or of the kernel, and gate 6 says which. |

## 5. The seed, and the check on a clean clone (gate 8)

"The seed is the C snapshot of generation 2. Before anything is removed, the seed is restored on a clean clone
that has neither `build/` nor the bootstrap translator nor a product of the former line, and the self-build of
`src/` is repeated from it. Only after that the bootstrap translator and the former trees are removed, and a clean
clone starts from `seed/`." (`CORE.md:237-240`)

**The present `seed/` is of the former line** (`seed/README.md`): the C of the a4e stage with 83 headers, a
runtime of another generation, a base stage, a `linux/` copy, `PRODUCTS.tsv`, and scripts that need `gcc`
(`tools/build_from_seed.sh`, `tools/seed_refresh.sh`, `tools/seed_tool.py`). Every part of it is "a product of the
former line" in the sense of the sentence.

**The seed after the first self-build (D, the smallest that the sentence asks for):**

| File | What |
| --- | --- |
| `seed/lmx.c` | the C of generation 2, one unit |
| `seed/MANIFEST.tsv` | its SHA-256 and size; the commit of the sources; the SHA-256 of the pinned TinyCC and libatomic |
| `seed/README.md` | the three commands below |

**The check on a clean clone:**

```sh
git clone <the repository> /tmp/clean && cd /tmp/clean        # no build/, and lmx-dev/bootstrap not used
sha256sum -c seed/MANIFEST …                                  # the seed is the recorded one
$CC -o build/seed/lmx seed/lmx.c $ATOMIC -pthread             # the kernel from the seed alone
build/seed/lmx <recipe> src/kernel src/tool/tool.lm2 build/seed/out
cmp seed/lmx.c build/seed/out/lmx.c && echo "SEED REPRODUCES ITSELF"
```

Then, in one commit with the seed, the sources go to `src/` (`AGENT_RULES.md#full-builds-on-wsl`: "the sources that
produced it are updated in `src/` and committed together with the seed"), and only after the check the bootstrap
and the former trees are removed.

## 6. For the lead, in one list

1. The entry of generation 1 (`ToolEntry\run`, the bootstrap's side of the start) and where it lives.
2. The tool's root code against the forms of the first build (0.9): a separate file, or the bootstrap passes over
   root code. The same decides how a test file carries its one root line.
3. The form gate: built by TinyCC, run over kernel-3, read with the kernel's parser; today it is none of the three.
4. The path in the first line of the unit, and the target taken from the environment: one rule each.
5. The new shape of `seed/` and the retirement of the present seed's scripts.

## 7. Decided by the lead (Opus, 19 December)

1. `ToolEntry\run` stands on the bootstrap's side and is no input of generations 2 and 3.
2. The root code stands in a file of its own, the PROGRAM FILE of four lines; `Tool` is an ordinary group in a
   kernel file. The bootstrap is given the kernel and never the program file; generations 2 and 3 get it as the
   program path. A test has the same shape: its file stays as it is, and a program file of one root line stands
   beside it. The drafts: [tool-draft.lm2](tool-draft.lm2), [tool-program-draft.lm2](tool-program-draft.lm2).
3. The form gate is made anew on the kernel's parser, built with the pinned TinyCC, over kernel-3:
   [the task](FORM-GATE-TASK-20261219.md).
4. The reading of section 3, that a generation's tests are translated by its producer, is accepted as a derivation.
5. The seed is three files; the present seed goes with the former line.
6. The first line of the unit carries the file name only, no folder.
7. The target is the tool's own, a constant in an `os:` branch; a target other than its own comes later as a field
   of the recipe.
