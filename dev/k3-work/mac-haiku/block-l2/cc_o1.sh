#!/bin/sh
# The C compiler of the products of the generations on Mac: clang at -O1 (the translated C is the same; translation runs about 2.6 times faster).
# The flags of the kernel's own target row come after it, as generations_mac.py passes them.
exec clang -O1 "$@"
