# `letters_library_numbers` on macOS, 229 (mac, 28 December)

The table: 3019 of 3020; this row exit 139 once. A product built by `clang -g -O0` fails about one run in five (`build.sh`; the program text and C are copied beside
the binary as `plain.lmx`, `plain.c`); under `libgmalloc` it passed. ASan hangs even on an empty program and TSan crashes in its own start on this macOS 26.

The stop (`crash-bt.txt`): `lmx_bigint_compare(a=0, a_count=0, b, 2)` (third_party/lmx_c99_compact/vendor/libbf/lmx_bigint.c:112), from the answer handler
`Got\big\put(b)` (`Exchange reply run` -> `ask value answered` -> `called` -> interpreter -> the thunk of the method). `*b` is all zero: parent 0, length 0, storage 0.
So the bigint of the reply is empty when the handler reads it (lost on the way, or freed: not decided), and `compare` reads `a[0]` of a count of 0.
