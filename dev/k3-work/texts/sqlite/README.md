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

    tcc -I third_party/lmx_c99_compact/vendor/sqlite3 -c -o w.o dev/k3-work/texts/sqlite/lmx_sqlite3.c
    tcc -I third_party/lmx_c99_compact/vendor/sqlite3 -o try dev/k3-work/texts/sqlite/try.c w.o -lm
    ./try t.db

On the Mac it gives threadsafe=2 and both rows, 0. On Windows it is not tried yet.

Proposed for the package: the second row. `THREADSAFE=2` lets several Threads use SQLite, each its own connection; a connection belongs to one Thread, as an arena does.
