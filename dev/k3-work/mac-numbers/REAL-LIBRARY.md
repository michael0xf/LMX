# `real`: the library I propose (mac-numbers, 24 December, for opus)

**LibBF** (Fabrice Bellard, MIT, 2017–2025), already vendored: `third_party/lmx_c99_compact/vendor/libbf/`.

**Size.** `libbf.c` 242 KB with `libbf.h`, `cutils.c`, `cutils.h`: 9 483 lines, 272 KB in all. TinyCC makes `libbf.o` of 172 KB.
It uses only `stdlib`, `stdio`, `inttypes`, `math`, `string`, `assert`; its AVX2 code stands under `__AVX2__`, which TinyCC
does not define. Like `decimal`'s, it would be written into a product only where a method of the module is reached.

**Run on the Mac (not on Linux or Windows).** TinyCC builds it unchanged; `sqrt(2)` at 200 bits is right and its status is
«inexact»; `bfdec` gives `1 / 3` to 50 digits.

**Why it fits the book.** `:832` asks of a `real` context precision, rounding, status, traps, required exactness: every
operation of LibBF takes a precision and a rounding mode and returns status bits (invalid, divide by zero, overflow,
underflow, inexact, memory). It has `+ - * /`, `sqrt`, `rem`, comparisons, text both ways, `exp log pow sin cos tan atan
atan2 asin acos`, `pi` and `log 2`. The same library holds exact integers (infinite precision: a candidate for `bigint`) and
decimal numbers of any precision (`bfdec_t`: «more digits than 34»).

**Memory** (the sheet's open sentence). All of it goes through one callback given to `bf_context_init`. Proposed: the operands
are borrowed from the Arrays that hold them, the result is copied into a new Array of the arena, and what the library
allocated is freed before the method returns.

**Not proposed:** `mpdecimal` (decimal only, 397 KB of sources), `libtommath` and `imath` (integers only), decNumber
(decimal only), MPFR (needs GMP, LGPL, not vendored).

**The author's to decide, before any module:**
1. What `real` is: binary with a precision in bits (LibBF's `bf_t`), or decimal with a precision in digits (`bfdec_t`).
2. The precision and rounding of a `real` place where nothing is written, and where a context states others (`:832`).
