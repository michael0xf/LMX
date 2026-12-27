# The Mac kit: what it asks of the system, 27 December 2026

`portability/mac-report.sh` over main 51632d0c2 (with 9f185402b), tool 225: `README.txt`, `libraries.txt` (`otool -L`) and `nm -u -j` of the six programs.

The report does not build on the Mac as main stands, so it was made with two changes on the outside (nothing in the tree):
1. `LMX_DB_CLIENTS=0`. With the clients, `configure` of libpq fails: it is given `CFLAGS=-O2 -std=c99 -pedantic-errors ...`, and Apple clang turns the `int main()` of its test programs into an error (`-Wstrict-prototypes`): «C compiler cannot create executables» (`build/db-clients-Darwin-arm64/postgresql/upstream-build/config.log`; the flags are asked for by `extensions/postgresql/cmake/build_libpq.py:152`).
2. `HOSTCC` = clang with `-framework CoreFoundation -framework SystemConfiguration`. Without them the link of `client/lmx` stops: the vendored libcurl (`https.a`, `Curl_macos_init`) wants `CFRelease` and `SCDynamicStoreCopyProxies`. The two frameworks are in `/System`; the wrapper gave them to all six programs, so `libraries.txt` shows them in each.

The earlier `portability/check.sh` result of 9ba5caec5 was for the kit before the loader.
