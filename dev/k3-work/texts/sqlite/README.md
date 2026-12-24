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
| Linux x86_64 | | | | | | |
| Windows x86_64 | | | | | | |

Proposed for the package: the second row. `THREADSAFE=2` lets several Threads use SQLite, each its own connection; a connection belongs to one Thread, as an arena does. To be confirmed by the other two machines.
