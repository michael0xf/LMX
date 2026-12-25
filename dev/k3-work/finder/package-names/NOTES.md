# Package names: the capital names and the book's dot (opus's request; finder; read only)

Base: main commit 59632aa69 (2026-12-24), read with `git grep` / `git show` at that commit, so the working tree was not used.
Excluded: `dev/`, `lmx-dev/old/`, `LMX_blog/`. Names searched (case-sensitive, capital first letter): Sqlite, Sodium, BigInt, Decimal, Power, Door. The TYPE word `decimal`, `bigint`, and the C names (`sqlite3_…`, `SQLITE_…`) are not matched.

## Table 1 — table1-dotted-paths.tsv
Dotted paths that start with `Platform.`, `Memory.` or `Door.` in lmx-dev/kernel-3/programs, docs, html, tools and lmx-dev/libraries: 6 distinct paths, 21 occurrences.
- `Platform.text_code\line` 9 occurrences in 7 files (first: programs/book_e085.lm2:21)
- `Memory.flag_value\store` 5 in 5 (programs/dot_os_member.lm2:7)
- `Platform.text\line` 3 in 2 (programs/layout_import.lm2:9)
- `Door.answered` 2 in 2 (docs/runtime_server/TEXT_API.md:114; tools/lmx_dev/door.py:15)
- `Door.send` 1 (tools/lmx_dev/door.py:3); `Door.tell` 1 (tools/lmx_dev/acceptance_cases.tsv:567)
All of them already use the dot for the first step.

## Table 2 — table2-package-writes.tsv (and table2b-names-in-paths.tsv)
Files that write one of the six names as a package (name followed by `\` or by `.` and a letter), at the base commit: 54 files.
- LMX source 38 · Markdown 5 · tool (py, sh, mjs, json, tsv) 6 · other 5 (4 .txt, 1 .c).
- Writes: 317 with `\` after the name, 444 with `.` after the name.
- Folders and file names: 1 with a capital name (third_party/lmx_c99_compact/cmake/Sodium.cmake). 368 with a lower-case stem at the start of a name (mostly test files such as tests/decimal_*.lm2, tests/door_*.lm2, the folders libraries/sqlite and libraries/numbers, the file sqlite3.lm2 and sodium.lm2). The lower-case group is listed separately because the request concerns capital names.
- Note: `src/` holds copies of kernel-3 files (src/kernel/…, src/tests/…), so the same writes are counted there too. `seed/linux/lmx.lmx` is counted once.

## Table 3 — table3-first-steps-without-include.tsv
A file that writes a name with `\` as its first step, where the name is not defined in the file (`X:` at the start of a line) and the file has no `include:` or `import:` of it. Programs and libraries only (kernel files are listed for completeness). 17 rows in 16 files:
- 12 with no include and no definition (the book's rule: `Door.answered()`): kernel/exchange.lm2 (9), kernel/interpreter_post.lm2 (2), kernel/stub.lm2 (4), tests/collect_waits.lm2 (1), tests/decimal_fold_quantum.lm2 (1), tests/decimal_text.lm2 (3), tests/door_input.lm2 (3), tests/door_text.lm2 (1), tests/door_turns.lm2 (2), libraries/numbers/tests/decimal_ops.lm2 (28), libraries/numbers/tests/operator_branches.lm2 (2), libraries/numbers/tests/power_check.lm2 (26).
- 4 that define the name themselves: kernel/door.lm2 (Door, 37), libraries/numbers/bigint.lm2 (BigInt, 30), libraries/numbers/power.lm2 (Power, 12), libraries/sqlite/sqlite.lm2 (Sqlite, 2).
- 1 that has an include or import: libraries/sodium/tests/sodium_vectors.lm2 (Sodium, 1).
- Caveat: the kernel files (kernel/exchange, interpreter_post, stub) use `Door\` for the kernel's own module defined in kernel/door.lm2; they are not imported packages. The book's rule concerns the packages of programs and libraries. The lines of the test files use the module `Door\` and the book's dot is not written there. This is a mechanical reading; whether the kernel's module names fall under the rule is the author's decision.
- The `Sqlite.` and `Door.` uses in programs/backup_busy.lm2, programs/sqlite_*.lm2 and docs/com.mtk.map/… are already the dot form for the first step (the `\` comes after the first member).
