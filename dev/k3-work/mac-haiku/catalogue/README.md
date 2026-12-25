# Catalogue references and parity (item 20, section 5 of dev/k3-work/mac/CATALOGUE.md; mac-haiku, 25 December 2026)

What is here: the program of the check, the two reference builds (one command each), and the parity check of two catalogue
databases through `compare()` of `tools/lmx_dev/catalogue.py`. The generated data goes to `build/mac-haiku/catalogue/`.
The module `CatalogueStore` (the new writer) is not part of this folder; its output is what `parity.sh` will compare.

## The tool

The tool is the published kernel's tool of commit `10c3b39fc` (cat204), built from that commit's seed by its own
`tool_from_seed_mac.sh` in a scratch export:

    sh dev/k3-work/mac-haiku/tools/build_commit_tool.sh 10c3b39fc cat204      # ~25 minutes; its one heavy step runs in the job window
    # result: build/mac-haiku/tool-cat204/b/{lmx, lmx.lmx, lmx.build, sources/kernel, sources/tests}; ID.txt has the sha256

## The program (`program/`)

- `catalogue_demo.lm2`: the entry `CATALOGUE_DEMO\run` calls `CATALOGUE_DEMO\total`; `total` calls `Shapes\area`.
  Three methods, two calls between them. The program is reached `import: @Shapes`.
- `shapes.lm2`: the one module, a root Structure of its own file (`Shapes:` with `area`). Reached by the import, which
  `prepare_case.sh` follows (`case_closure.py` takes the file with the program).
- The form is that of `dev/k3-work/examples/programs/e115.lm2` and `e116.lm2`: `include: "<stddef.h>"`, `import: @layout`,
  an entry `NAME:` with `run:`, and calls `Group\method()`.
- The program returns 0 when the area is 6 and the total 7 (checked: the TinyCC build of its C exits 0, with `lmx.lmx` beside
  the binary, as the product needs it).
- `include: "shapes.lm2"` is not used. Verified with the commit's tool: a file include is refused, exit 15, "an include of a
  file is not written yet" (`unit.lm2`; acceptance case `include_file`). The module is reached by `import:` instead.
- The recipe the tool reads (written by `program_reference.py`, the case's sources in `<OUT>/sources/recipe.lm2`):

      recipe:
          program: test
          product: "lmx.c"
          catalogue: "lmx.rows"
          checks:

  `program.lm2` holds the one root line `CATALOGUE_DEMO\run()`; the case's files are in `test/`.
- Reference results: the program has 3 files, 57 nodes, 3 methods (`R 0 0 0 3 2`), 2 calls, 10 kernel calls, walk outcome 0.
  The server has 20 files, 137 methods and 440 calls in its `lmx.rows` (933830 bytes, as CATALOGUE.md section 4 says), and
  135 methods, 437 calls, 1128 bindings in its public `build.sqlite`.

## The commands (run from the root of the checkout)

Each reference is ONE command. Through the job window, one heavy job at a time:

    python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 15 --mib 300 "mac-haiku: catalogue reference program" -- \
        sh dev/k3-work/mac-haiku/catalogue/reference.sh program build/mac-haiku/tool-cat204/b build/mac-haiku/catalogue/reference/program
    python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 15 --mib 300 "mac-haiku: catalogue reference server" -- \
        sh dev/k3-work/mac-haiku/catalogue/reference.sh server build/mac-haiku/tool-cat204/b build/mac-haiku/catalogue/reference/server

- `program`: `program_reference.py` runs `prepare_case.sh` (short way), adds `catalogue: "lmx.rows"` beside the recipe's
  `product:` line, runs the tool (it writes `product/lmx.rows` beside `product/lmx.c`), then `catalogue.build_application`
  and moves the database to `<OUT>/build.sqlite` (all tables, the producer is the tool's sha256).
- `server`: `docs/runtime_server/native/build.sh TOOL OUT` (unchanged). It writes `<OUT>/product/lmx.rows` and
  `<OUT>/build.sqlite` (the public projection of `commander_rows.py`: roots only, no `diag`, no `kernel_call` rows).
  `CC` is set to the TinyCC of this Mac when it is not set.

## Parity

    sh dev/k3-work/mac-haiku/catalogue/parity.sh REFERENCE.sqlite NEW.sqlite

Exit 0 when every table of `catalogue.COMPARED` is equal in order (green). Exit 1 when one differs: the first rows are printed
with the table and the key. Exit 2 when a file is missing or not a catalogue database.

    sh dev/k3-work/mac-haiku/catalogue/parity_test.sh [REFERENCE.sqlite]

checks the script itself: the reference against itself must be green, and the reference against a copy with one value of one
table changed (`substitute.py`: the path of the first method row) must be red with that row printed.
