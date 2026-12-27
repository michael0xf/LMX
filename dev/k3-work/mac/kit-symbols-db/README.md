# The Mac kit with the database clients: what it asks of the system, 27 December 2026

`portability/mac-report.sh` over main 301a35fb6 (Astra-2's mends of the trilogy and libpq builds are in it), tool 226, nothing added from outside; `LMX_DB_CLIENTS` not set, so with the three clients. Exit 0.

Against `../kit-symbols/` (measured without the clients): only `terminal/lmx_commander` differs: **77 symbols more**, and `/usr/lib/libresolv.9.dylib`. The other five programs ask the same symbols; in `libraries.txt` only Commander now links CoreFoundation and SystemConfiguration (Astra-2's change).
Of the 329 symbols of Commander, **69 are not allowed by `portability/mac.json` at 301a35fb6** (the list is not changed by mac: it is Astra-2's file and she is working in it).
