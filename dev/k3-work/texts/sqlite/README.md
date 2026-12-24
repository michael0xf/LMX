# The package `sqlite` (24 December 2026, by opus's order)

A program names it in its recipe, `packages: sqlite`, and reaches it by the dot: `Sqlite.path_to_ref\opened("shop.db")`.

**To lay:**

- `libraries/sqlite/sqlite.lm2` into `lmx-dev/libraries/sqlite/`;
- `vendor/lmx_sqlite3.c` into `third_party/lmx_c99_compact/vendor/sqlite3/`, beside the unchanged sqlite3.c, as lmx_decquad.c stands beside decNumber;
- the programs into `lmx-dev/kernel-3/programs/`, the rows from ACCEPTANCE-ROWS.tsv (`owner.lm2` has none yet, see below);
- the acceptance and the tools: `-I$LMX_LIBRARIES/sqlite3` beside `-I$LMX_LIBRARIES/decnumber`, and `-lm` on Linux. The module takes its C by `include: "<lmx_sqlite3.c>"`, only where a method of it is reached, as `Decimal` does; so no `sources:` is needed.

**The methods** (a group for each signature; since the second cut they bear SQLite's own names without `sqlite3_`, as the catalogue's `base:sqlite3` has them): `path_to_ref open`; `db_to_int close, changes, get_autocommit, errcode`; `db_to_ref_char errmsg`; `db_text_to_int exec`; `db_text_to_ref prepare`; `statement_to_int step, reset, finalize, column_count`; `statement_place_int|longlong|double|text_to_int bind`; `statement_column_to_int column, empty`; `statement_column_to_longlong|double|ref_char column`; `from_to_to_int backup`; the codes `Sqlite.code\ok()`, `row()`, `done()`. They give SQLite's codes: this is the lower layer (fable_pc, the end of dev/k3-actors/fable/AGENT-API-20261223.md). The upper one, a Structure `Database` with an iterator and declared failures, is examples' task. A text comes back as a copy in the arena of the current Thread. A connection belongs to the Thread that opened it.

**It leans on** the zero behind a text (../interpreted, join188): the copy is given as `@char`.

**Tried on the Mac** over my sources of ../pointers: `purchases.lm2` 0. With fifth's native letters (c56df07eb) and one mend of theirs: `two_threads.lm2` 0, five times of five, 60 letters, the sum right. By the door an agent opens the database itself and counts its rows. Generations and the table were not run: no file of the kernel changes. Linux and Windows have run the C alone, not a program of LMX.

**`owner.lm2`** is the shape wanted most: the Thread `Store` opens the connection and keeps it in its own Structure. It does not run yet: a copied method that reads its own Structure is interpreted, and there no name of the kernel or of a package is found. It waits for fifth's next step and is a case for it.

**Not there**: a `decimal` or a blob as a value; the rows of a question by `for:`.

---

# SQLite by TinyCC (24 December 2026)

The source: `third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c`, 3.54.1, as it is, nothing changed. `try.c DATABASE`: makes a database, writes two rows, closes it, opens it again and reads them. It removes the file DATABASE first.

    tcc FLAGS -I third_party/lmx_c99_compact/vendor/sqlite3 -c -o sqlite3.o third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.c
    tcc FLAGS -I third_party/lmx_c99_compact/vendor/sqlite3 -o try dev/k3-work/texts/sqlite/try.c sqlite3.o -lpthread
    ./try t.db

**One switch is needed**, `-DSQLITE_DISABLE_INTRINSIC`: without it SQLite takes `__uint128_t`, for TinyCC says it is GCC, and TinyCC has none (sqlite3.c:37317).

| machine | switches | compiled in | memory | object | program | result |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| macOS arm64, tcc 0.9.28rc f3a7f68d | the one | 0.13 s | 14 MiB | 2 185 881 | 1 708 112 | both rows, 0 |
| the same | and `-DSQLITE_THREADSAFE=2 -DSQLITE_OMIT_LOAD_EXTENSION -DSQLITE_DQS=0` | 0.17 s | 14 MiB | 2 168 937 | 1 690 640 | both rows, 0 |
| the same | the one and `-DSQLITE_THREADSAFE=0 -DSQLITE_OMIT_LOAD_EXTENSION -DSQLITE_OMIT_WAL -DSQLITE_MAX_MMAP_SIZE=0` | 0.16 s | 14 MiB | 2 074 073 | 1 635 040 | both rows, 0 |
| Linux x86_64 (WSL), tcc 0.9.27 | the one | 1.28 s | 18.4 MiB | 2 006 828 | 1 412 080 | both rows, 0; `-lm` is needed, `-lpthread` and `-ldl` are not |
| the same | the second row's | 1.00 s | 18.3 MiB | 1 991 092 | 1 405 744 | both rows, 0 |
| Windows x86_64, tcc 0.9.27 | any | | | | | not built: SRWLOCK, GetFileSizeEx, GetTickCount64, `__faststorefence` are missing there |

The two last machines are haiku's: dev/k3-work/haiku/sqlite/RESULT.md, a012e250d.

**`lmx_sqlite3.c`** is what the package would compile: the unchanged sqlite3.c with every switch inside, and for Windows by TinyCC the missing names. The build then needs no switch:

    tcc -I third_party/lmx_c99_compact/vendor/sqlite3 -c -o w.o dev/k3-work/texts/sqlite/vendor/lmx_sqlite3.c
    tcc -I third_party/lmx_c99_compact/vendor/sqlite3 -o try dev/k3-work/texts/sqlite/try.c w.o -lm
    ./try t.db

On the Mac it gives threadsafe=2 and both rows, 0. Linux and Windows by haiku, f8c042674: built with no switch and run, threadsafe=2, both rows, 0 (Linux 1.69 s to compile, needs `-lm`; Windows 2.16 s, a program of 1 398 272 bytes, 0.10 s, 4.6 MiB).

Proposed for the package: the second row. `THREADSAFE=2` lets several Threads use SQLite, each its own connection; a connection belongs to one Thread, as an arena does.
