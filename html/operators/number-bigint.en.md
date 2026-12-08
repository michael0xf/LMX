# Arbitrary-precision integers

Arbitrary-precision integers — the imath and LibTomMath libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\bigint`.

Arbitrary-precision integers and rationals have their own storage. Initialize inputs and destinations, perform conversion or arithmetic, then clear each created object. Text-buffer size depends on the selected radix.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibTomMath | [Help](../../docs/core_catalog/bindings/base_libtommath.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L1647) | Arbitrary-precision signed integers with explicit initialization and cleanup. |
| imath | [Help](../../docs/core_catalog/bindings/numeric_extra_imath.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L13) | Arbitrary-precision integer and rational arithmetic with explicit native initialization and clearing. |

## Contents

- [Conversion and formatting](#purpose-conversion)
- [Comparison and number classification](#purpose-comparison)
- [Arithmetic](#purpose-arithmetic)
- [Bit operations and shifts](#purpose-bits)
- [Rounding and precision](#purpose-rounding)
- [Powers, roots and special functions](#purpose-transcendental)
- [Divisibility, primes and combinatorics](#purpose-number-theory)
- [Random numbers and distributions](#purpose-random)
- [Contexts, memory and diagnostics](#purpose-context)

<a id="purpose-conversion"></a>
## Conversion and formatting


<a id="family-rational"></a>
### Rational numbers

| Arguments | Meaning and use |
| --- | --- |
| `r`, `Q` | Rational number with an integer numerator and a nonzero denominator. |
| `numer`, `denom`, `num`, `den`, `ipart`, `fpart`, `z` | Numerator/denominator or decimal parts; getters copy the selected part into `z`, while `_ref` returns the internal number’s address. |
| `str`, `end`, `radix`, `limit` | Text, parse-end position, numeral radix and output-buffer capacity. |
| `prec`, `round` | Fractional decimal places and rounding mode for decimal representation. |

- [`number\bigint\MP_DENOM_P`](../../docs/core_catalog/bindings/number.lm2#L1146)

  Return a pointer to the denominator.

  **Call shape [`MP_DENOM_P`](../../docs/core_catalog/bindings/number.lm2#L1146):**

  ```lm2
  number\bigint\imath\MP_DENOM_P(input_Q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [imrat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-47)

  Source: [imrat.h:46](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L46) · [imrat.h:47](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6c029f92d5d97c0f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: MP_DENOM_P](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L47)

- [`number\bigint\MP_NUMER_P`](../../docs/core_catalog/bindings/number.lm2#L1152)

  Return a pointer to the numerator.

  **Call shape [`MP_NUMER_P`](../../docs/core_catalog/bindings/number.lm2#L1152):**

  ```lm2
  number\bigint\imath\MP_NUMER_P(input_Q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [imrat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-44)

  Source: [imrat.h:43](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L43) · [imrat.h:44](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_2066ad8a01c5a038).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: MP_NUMER_P](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L44)

- [`number\bigint\mp_rat_decimal_len`](../../docs/core_catalog/bindings/number.lm2#L585)

  Reports the length in bytes of the buffer needed to convert `r` using the `mp_rat_to_decimal()` function with the specified `radix` and `prec`. The buffer size estimate may slightly exceed the actual required capacity.

  **Call shape [`mp_rat_decimal_len`](../../docs/core_catalog/bindings/number.lm2#L585):**

  ```lm2
  number\bigint\imath\mp_rat_decimal_len(input_r input_radix input_prec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-642)

  Source: [imrat.h:240](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L240) · [imrat.h:243](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_936f8596980e70a6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_decimal_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L243)

- [`number\bigint\mp_rat_decompose`](../../docs/core_catalog/bindings/number.lm2#L475)

  Sets `ipart` to the integer part of `r` and `fpart` to the difference of `r - ipart`. If `r < 0` then the signs of `ipart` and `fpart` will also be negative, unless they are zero.

  **Call shape [`mp_rat_decompose`](../../docs/core_catalog/bindings/number.lm2#L475):**

  ```lm2
  number\bigint\imath\mp_rat_decompose(input_r input_ipart input_fpart)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-359)

  Source: [imrat.h:168](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L168) · [imrat.h:175](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_895d13f9d2c85fec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_decompose](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L175)

- [`number\bigint\mp_rat_denom`](../../docs/core_catalog/bindings/number.lm2#L398)

  Sets `z` to a copy of the denominator of `r`.

  **Call shape [`mp_rat_denom`](../../docs/core_catalog/bindings/number.lm2#L398):**

  ```lm2
  number\bigint\imath\mp_rat_denom(input_r input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-173)

  Source: [imrat.h:111](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L111) · [imrat.h:112](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b8554b551bafdefc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_denom](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L112)

- [`number\bigint\mp_rat_denom_ref`](../../docs/core_catalog/bindings/number.lm2#L1277)

  Returns a pointer to the denominator of `r`.

  **Call shape [`mp_rat_denom_ref`](../../docs/core_catalog/bindings/number.lm2#L1277):**

  ```lm2
  number\bigint\imath\mp_rat_denom_ref(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-177)

  Source: [imrat.h:114](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L114) · [imrat.h:115](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_da4c46ca09d72adc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_denom_ref](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L115)

- [`number\bigint\mp_rat_numer`](../../docs/core_catalog/bindings/number.lm2#L405)

  Sets `z` to a copy of the numerator of `r`.

  **Call shape [`mp_rat_numer`](../../docs/core_catalog/bindings/number.lm2#L405):**

  ```lm2
  number\bigint\imath\mp_rat_numer(input_r input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-167)

  Source: [imrat.h:105](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L105) · [imrat.h:106](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_e08e388871cc6a1d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_numer](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L106)

- [`number\bigint\mp_rat_numer_ref`](../../docs/core_catalog/bindings/number.lm2#L1283)

  Returns a pointer to the numerator of `r`.

  **Call shape [`mp_rat_numer_ref`](../../docs/core_catalog/bindings/number.lm2#L1283):**

  ```lm2
  number\bigint\imath\mp_rat_numer_ref(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-171)

  Source: [imrat.h:108](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L108) · [imrat.h:109](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_34578fcb3935d52c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_numer_ref](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L109)

- [`number\bigint\mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/number.lm2#L533)

  Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag. It returns `MP_UNDEF` if the effective denominator is zero. If `end` is not NULL then `*end` is set to point to the first unconsumed character in the string, after parsing.

  **Call shape [`mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/number.lm2#L533):**

  ```lm2
  number\bigint\imath\mp_rat_read_cdecimal(input_r input_radix input_str input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-721)

  Source: [imrat.h:277](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L277) · [imrat.h:282](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6324c619a1c48b7e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_read_cdecimal](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L282)

- [`number\bigint\mp_rat_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L544)

  Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag. It returns `MP_UNDEF` if the encoded denominator has value zero. If `end` is not NULL then `*end` is set to point to the first unconsumed character in the string, after parsing.

  **Call shape [`mp_rat_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L544):**

  ```lm2
  number\bigint\imath\mp_rat_read_cstring(input_r input_radix input_str input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-659)

  Source: [imrat.h:250](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L250) · [imrat.h:255](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f1a0b5ecc56967b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_read_cstring](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L255)

- [`number\bigint\mp_rat_read_decimal`](../../docs/core_catalog/bindings/number.lm2#L505)

  Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag. It returns `MP_UNDEF` if the effective denominator is zero.

  **Call shape [`mp_rat_read_decimal`](../../docs/core_catalog/bindings/number.lm2#L505):**

  ```lm2
  number\bigint\imath\mp_rat_read_decimal(input_r input_radix input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-717)

  Source: [imrat.h:272](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L272) · [imrat.h:275](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L275)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b693b785233c4072).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_read_decimal](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L275)

- [`number\bigint\mp_rat_read_string`](../../docs/core_catalog/bindings/number.lm2#L514)

  Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag. It returns `MP_UNDEF` if the encoded denominator has value zero.

  **Call shape [`mp_rat_read_string`](../../docs/core_catalog/bindings/number.lm2#L514):**

  ```lm2
  number\bigint\imath\mp_rat_read_string(input_r input_radix input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-655)

  Source: [imrat.h:245](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L245) · [imrat.h:248](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_5e217f5e6e1ed70a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_read_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L248)

- [`number\bigint\mp_rat_read_ustring`](../../docs/core_catalog/bindings/number.lm2#L554)

  Sets `r` to the value represented by a zero-terminated string `str` having one of the following formats, each with an optional leading sign flag:

  **Call shape [`mp_rat_read_ustring`](../../docs/core_catalog/bindings/number.lm2#L554):**

  ```lm2
  number\bigint\imath\mp_rat_read_ustring(input_r input_radix input_str input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-702)

  Source: [imrat.c:697](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.c#L697) · [imrat.h:258](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c21089cb931a2c21).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_read_ustring](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L269)

- [`number\bigint\mp_rat_set`](../../docs/core_catalog/bindings/number.lm2#L421)

  Sets the value of `r` to the ratio of signed `numer` to signed `denom`. It returns `MP_UNDEF` if `denom` is zero.

  **Call shape [`mp_rat_set`](../../docs/core_catalog/bindings/number.lm2#L421):**

  ```lm2
  number\bigint\imath\mp_rat_set(input_r input_numer input_denom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-102)

  Source: [imrat.h:82](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L82) · [imrat.h:88](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_1c8f971181dceefa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_set](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L88)

- [`number\bigint\mp_rat_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L688)

  Sets the value of `r` to the ratio of unsigned `numer` to unsigned `denom`. It returns `MP_UNDEF` if `denom` is zero.

  **Call shape [`mp_rat_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L688):**

  ```lm2
  number\bigint\imath\mp_rat_set_uvalue(input_r input_numer input_denom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-139)

  Source: [imrat.h:94](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L94) · [imrat.h:96](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_3b166587f8914a12).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_set_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L96)

- [`number\bigint\mp_rat_set_value`](../../docs/core_catalog/bindings/number.lm2#L658)

  Sets the value of `r` to the ratio of signed `numer` to signed `denom`. It returns `MP_UNDEF` if `denom` is zero.

  **Call shape [`mp_rat_set_value`](../../docs/core_catalog/bindings/number.lm2#L658):**

  ```lm2
  number\bigint\imath\mp_rat_set_value(input_r input_numer input_denom)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-124)

  Source: [imrat.h:90](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L90) · [imrat.h:92](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_bb4bf10c19d0be68).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_set_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L92)

- [`number\bigint\mp_rat_string_len`](../../docs/core_catalog/bindings/number.lm2#L489)

  Reports the minimum number of characters required to represent `r` as a zero-terminated string in the given `radix`. Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Call shape [`mp_rat_string_len`](../../docs/core_catalog/bindings/number.lm2#L489):**

  ```lm2
  number\bigint\imath\mp_rat_string_len(input_r input_radix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-626)

  Source: [imrat.h:235](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L235) · [imrat.h:238](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_399cc43d1c10239e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_string_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L238)

- [`number\bigint\mp_rat_to_decimal`](../../docs/core_catalog/bindings/number.lm2#L608)

  Converts the value of `r` to a string in decimal-point notation with the specified radix, writing no more than `limit` bytes of data to the given output buffer. It generates `prec` digits of precision, and requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Call shape [`mp_rat_to_decimal`](../../docs/core_catalog/bindings/number.lm2#L608):**

  ```lm2
  number\bigint\imath\mp_rat_to_decimal(input_r input_radix input_prec input_round input_str input_limit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-514)

  Source: [imrat.h:205](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L205) · [imrat.h:232](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L232)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d9b61b5273142beb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_to_decimal](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L232)

- [`number\bigint\mp_rat_to_ints`](../../docs/core_catalog/bindings/number.lm2#L704)

  Reports whether the numerator and denominator of `r` can be represented as small signed integers, and if so stores the corresponding values to `num` and `den`. It returns `MP_RANGE` if either cannot be so represented.

  **Call shape [`mp_rat_to_ints`](../../docs/core_catalog/bindings/number.lm2#L704):**

  ```lm2
  number\bigint\imath\mp_rat_to_ints(input_r input_num input_den)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-477)

  Source: [imrat.h:194](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L194) · [imrat.h:197](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_70ad8bb14b39f78a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_to_ints](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L197)

- [`number\bigint\mp_rat_to_string`](../../docs/core_catalog/bindings/number.lm2#L627)

  Converts `r` to a zero-terminated string of the format `"n/d"` with `n` and `d` in the specified radix and writing no more than `limit` bytes to the given output buffer `str`. The output of the numerator includes a sign flag if `r` is negative. Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Call shape [`mp_rat_to_string`](../../docs/core_catalog/bindings/number.lm2#L627):**

  ```lm2
  number\bigint\imath\mp_rat_to_string(input_r input_radix input_str input_limit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-488)

  Source: [imrat.h:199](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L199) · [imrat.h:203](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b1d2133d4906fdef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_to_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L203)

<a id="family-integers"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `z`, `rop`, `op` | Multiprecision number: reading populates it, writing or extracting a small integer reads it. |
| `str`, `buf`, `size`, `maxlen`, `limit`, `written` | Text/binary buffer, capacity and actual size written. |
| `radix`, `order`, `endian`, `nails`, `count` | Text radix, or word/byte order, skipped high bits per word and binary word count. |
| `stream` | Stream for reading/writing the textual representation. |

- [`number\bigint\mp_error_string`](../../docs/core_catalog/bindings/number.lm2#L1363)

  Returns a pointer to a brief, human-readable, zero-terminated string describing `res`. The returned string is statically allocated and must not be freed by the caller.

  **Call shape [`mp_error_string`](../../docs/core_catalog/bindings/number.lm2#L1363):**

  ```lm2
  number\bigint\imath\mp_error_string(input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1630)

  Source: [imath.h:414](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L414) · [imath.h:417](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_61613ec43d1f13c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_error_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L417)

- [`number\bigint\error_to_string`](../../docs/core_catalog/bindings/number.lm2#L2830)

  error code to char* string

  **Call shape [`mp_error_to_string`](../../docs/core_catalog/bindings/number.lm2#L2830):**

  ```lm2
  number\bigint\libtommath\error_to_string(input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_error_to_string.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_error_to_string.c&lang=en#line-7)

  Source: [bn_mp_error_to_string.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_error_to_string.c#L6) · [tommath.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_55f02c9fae6fb6c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\export`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0fc6532b84edda47)

  export binary data

  **Call form `mp_export`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-367)

  Source: [tommath.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L373) · [tommath.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0fc6532b84edda47).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\fread`](../../docs/core_catalog/bindings/number.lm2#L2541)

  read a bigint from a file stream in ASCII

  **Call shape [`mp_fread`](../../docs/core_catalog/bindings/number.lm2#L2541):**

  ```lm2
  number\bigint\libtommath\fread(input_a input_radix input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_fread.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fread.c&lang=en#line-8)

  Source: [bn_mp_fread.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_fread.c#L7) · [tommath.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L759)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_608cf2ee02bed00d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\from_sbin`](../../docs/core_catalog/bindings/number.lm2#L2369)

  read signed bin, big endian, first byte is 0==positive or 1==negative

  **Call shape [`mp_from_sbin`](../../docs/core_catalog/bindings/number.lm2#L2369):**

  ```lm2
  number\bigint\libtommath\from_sbin(input_a input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_from_sbin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_sbin.c&lang=en#line-7)

  Source: [bn_mp_from_sbin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_from_sbin.c#L6) · [tommath.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L749)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_426a4324c0e76b23).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\from_ubin`](../../docs/core_catalog/bindings/number.lm2#L2377)

  reads a unsigned char array, assumes the msb is stored first [big endian]

  **Call shape [`mp_from_ubin`](../../docs/core_catalog/bindings/number.lm2#L2377):**

  ```lm2
  number\bigint\libtommath\from_ubin(input_a input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_from_ubin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_ubin.c&lang=en#line-7)

  Source: [bn_mp_from_ubin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_from_ubin.c#L6) · [tommath.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L745)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_09b55f04473abaa4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\fwrite`](../../docs/core_catalog/bindings/number.lm2#L1706)

  **Call shape [`mp_fwrite`](../../docs/core_catalog/bindings/number.lm2#L1706):**

  ```lm2
  number\bigint\libtommath\fwrite(input_a input_radix input_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_fwrite.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fwrite.c&lang=en#line-7)

  Source: [tommath.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L760)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_925a00adad70bbc7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_bit`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_32cab9aadde67e17)

  Checks the bit at position b and returns MP_YES if the bit is 1, MP_NO if it is 0 and MP_VAL in case of error

  **Call form `mp_get_bit`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-7)

  Source: [tommath.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L444) · [tommath.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_32cab9aadde67e17).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_double`](../../docs/core_catalog/bindings/number.lm2#L2901)

  get and set doubles

  **Call shape [`mp_get_double`](../../docs/core_catalog/bindings/number.lm2#L2901):**

  ```lm2
  number\bigint\libtommath\get_double(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_get_double.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_double.c&lang=en#line-6)

  Source: [tommath.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L300) · [tommath.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_7bb8b38fbbb2da64).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_i32`](../../docs/core_catalog/bindings/number.lm2#L2927)

  get integer, set integer and init with integer (int32_t)

  **Call shape [`mp_get_i32`](../../docs/core_catalog/bindings/number.lm2#L2927):**

  ```lm2
  number\bigint\libtommath\get_i32(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_get_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i32.c&lang=en#line-6) · [macro body: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302)

  Source: [tommath.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L304) · [tommath.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e7123a0906c409f3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_i64`](../../docs/core_catalog/bindings/number.lm2#L2937)

  get integer, set integer and init with integer (int64_t)

  **Call shape [`mp_get_i64`](../../docs/core_catalog/bindings/number.lm2#L2937):**

  ```lm2
  number\bigint\libtommath\get_i64(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_get_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i64.c&lang=en#line-6) · [macro body: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302)

  Source: [tommath.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L314) · [tommath.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c9350ec5cc24ef65).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_08da9e5ced56110e)

  get integer, set integer and init with integer (deprecated)

  **Call form `mp_get_int`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-179)

  Source: [tommath.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L354) · [tommath.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_08da9e5ced56110e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_l`](../../docs/core_catalog/bindings/number.lm2#L2947)

  get integer, set integer (long)

  **Call shape [`mp_get_l`](../../docs/core_catalog/bindings/number.lm2#L2947):**

  ```lm2
  number\bigint\libtommath\get_l(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_get_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_l.c&lang=en#line-6) · [macro body: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302)

  Source: [tommath.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L330) · [tommath.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L331)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_067256a088606b31).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_98c2e1e97bce49da)

  get integer, set integer (long long)

  **Call form `mp_get_ll`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Macro-generated implementation:** [bn_deprecated.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-197) · [macro body: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302)

  Source: [tommath.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L340) · [tommath.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L341)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_98c2e1e97bce49da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e22a4119a07b9d1e)

  **Call form `mp_get_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-185)

  Source: [tommath.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e22a4119a07b9d1e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_long_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d8e24dc8034caa63)

  **Call form `mp_get_long_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-191)

  Source: [tommath.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d8e24dc8034caa63).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_u32`](../../docs/core_catalog/bindings/number.lm2#L3006)

  get magnitude

  **Call shape [`mp_get_mag_u32`](../../docs/core_catalog/bindings/number.lm2#L3006):**

  ```lm2
  number\bigint\libtommath\get_mag_u32(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_get_mag_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u32.c&lang=en#line-6) · [macro body: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289)

  Source: [tommath.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L324) · [tommath.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2981800eef7812b1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_u64`](../../docs/core_catalog/bindings/number.lm2#L3015)

  **Call shape [`mp_get_mag_u64`](../../docs/core_catalog/bindings/number.lm2#L3015):**

  ```lm2
  number\bigint\libtommath\get_mag_u64(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_get_mag_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u64.c&lang=en#line-6) · [macro body: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289)

  Source: [tommath.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L326)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_7f39d6886f66be56).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_ul`](../../docs/core_catalog/bindings/number.lm2#L3024)

  **Call shape [`mp_get_mag_ul`](../../docs/core_catalog/bindings/number.lm2#L3024):**

  ```lm2
  number\bigint\libtommath\get_mag_ul(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_get_mag_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_ul.c&lang=en#line-6) · [macro body: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289)

  Source: [tommath.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1c72f443e540b268).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_80db944468b6045c)

  **Call form `mp_get_mag_ull`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Macro-generated implementation:** [bn_deprecated.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-200) · [macro body: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289)

  Source: [tommath.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_80db944468b6045c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\import`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c6f34384de7490a4)

  import binary data

  **Call form `mp_import`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-360)

  Source: [tommath.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L377) · [tommath.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c6f34384de7490a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_binary_len`](../../docs/core_catalog/bindings/number.lm2#L1075)

  Returns the number of bytes to represent `z` in 2's complement binary.

  **Call shape [`mp_int_binary_len`](../../docs/core_catalog/bindings/number.lm2#L1075):**

  ```lm2
  number\bigint\imath\mp_int_binary_len(input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1584)

  Source: [imath.h:391](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L391) · [imath.h:392](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_4d775b35e5bd191f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_binary_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L392)

- [`number\bigint\mp_int_read_binary`](../../docs/core_catalog/bindings/number.lm2#L349)

  Reads a 2's complement binary value from `buf` into `z`, where `len` is the length of the buffer. The contents of `buf` may be overwritten during processing, although they will be restored when the function returns.

  **Call shape [`mp_int_read_binary`](../../docs/core_catalog/bindings/number.lm2#L349):**

  ```lm2
  number\bigint\imath\mp_int_read_binary(input_z input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1555)

  Source: [imath.h:386](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L386) · [imath.h:389](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d847595ac8c9ac00).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_read_binary](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L389)

- [`number\bigint\mp_int_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L74)

  Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`. For values of `radix > 10`, the letters `A`..`Z` or `a`..`z` are accepted. Letters are interpreted without respect to case.

  **Call shape [`mp_int_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L74):**

  ```lm2
  number\bigint\imath\mp_int_read_cstring(input_z input_radix input_str input_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1471)

  Source: [imath.h:350](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L350) · [imath.h:366](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d6d75c8af1de6e1a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_read_cstring](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L366)

- [`number\bigint\mp_int_read_string`](../../docs/core_catalog/bindings/number.lm2#L55)

  Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`. For values of `radix > 10`, the letters `A`..`Z` or `a`..`z` are accepted. Letters are interpreted without respect to case.

  **Call shape [`mp_int_read_string`](../../docs/core_catalog/bindings/number.lm2#L55):**

  ```lm2
  number\bigint\imath\mp_int_read_string(input_z input_radix input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1467)

  Source: [imath.c:1466](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1466) · [imath.h:335](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L335)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_84623b25606c0555).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_read_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L348)

- [`number\bigint\mp_int_read_unsigned`](../../docs/core_catalog/bindings/number.lm2#L358)

  Reads an unsigned binary value from `buf` into `z`, where `len` is the length of the buffer. The contents of `buf` are not modified during processing.

  **Call shape [`mp_int_read_unsigned`](../../docs/core_catalog/bindings/number.lm2#L358):**

  ```lm2
  number\bigint\imath\mp_int_read_unsigned(input_z input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1606)

  Source: [imath.h:405](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L405) · [imath.h:408](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_0ed53a411b8f7a17).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_read_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L408)

- [`number\bigint\mp_int_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L305)

  Sets `z` to the value of the specified unsigned `value`.

  **Call shape [`mp_int_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L305):**

  ```lm2
  number\bigint\imath\mp_int_set_uvalue(input_z input_uvalue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-411)

  Source: [imath.h:139](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L139) · [imath.h:140](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f9108b91d68b06c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_set_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L140)

- [`number\bigint\mp_int_set_value`](../../docs/core_catalog/bindings/number.lm2#L124)

  Sets `z` to the value of the specified signed `value`.

  **Call shape [`mp_int_set_value`](../../docs/core_catalog/bindings/number.lm2#L124):**

  ```lm2
  number\bigint\imath\mp_int_set_value(input_z input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-403)

  Source: [imath.h:136](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L136) · [imath.h:137](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L137)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_2717fa8493ff6241).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_set_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L137)

- [`number\bigint\mp_int_string_len`](../../docs/core_catalog/bindings/number.lm2#L38)

  Reports the minimum number of characters required to represent `z` as a zero-terminated string in the given `radix`. Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Call shape [`mp_int_string_len`](../../docs/core_catalog/bindings/number.lm2#L38):**

  ```lm2
  number\bigint\imath\mp_int_string_len(input_z input_radix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1454)

  Source: [imath.h:330](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L330) · [imath.h:333](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b80bee1c7d2efbfd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_string_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L333)

- [`number\bigint\mp_int_to_binary`](../../docs/core_catalog/bindings/number.lm2#L374)

  Converts `z` to 2's complement binary, writing at most `limit` bytes into the given `buf`. Returns `MP_TRUNC` if the buffer limit was too small to contain the whole value. If this occurs, the contents of buf will be effectively garbage, as the function uses the buffer as scratch space.

  **Call shape [`mp_int_to_binary`](../../docs/core_catalog/bindings/number.lm2#L374):**

  ```lm2
  number\bigint\imath\mp_int_to_binary(input_z input_buf input_limit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1542)

  Source: [imath.h:371](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L371) · [imath.h:384](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_286a280fb38ca646).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_to_binary](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L384)

- [`number\bigint\mp_int_to_int`](../../docs/core_catalog/bindings/number.lm2#L319)

  Returns `MP_OK` if `z` is representable as `mp_small`, else `MP_RANGE`. If `out` is not NULL, `*out` is set to the value of `z` when `MP_OK`.

  **Call shape [`mp_int_to_int`](../../docs/core_catalog/bindings/number.lm2#L319):**

  ```lm2
  number\bigint\imath\mp_int_to_int(input_z input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1357)

  Source: [imath.h:314](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L314) · [imath.h:316](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_473f2adc8e8f2f24).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_to_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L316)

- [`number\bigint\mp_int_to_string`](../../docs/core_catalog/bindings/number.lm2#L92)

  Converts `z` to a zero-terminated string of characters in the specified `radix`, writing at most `limit` characters to `str` including the terminating NUL value. A leading `-` is used to indicate a negative value.

  **Call shape [`mp_int_to_string`](../../docs/core_catalog/bindings/number.lm2#L92):**

  ```lm2
  number\bigint\imath\mp_int_to_string(input_z input_radix input_str input_limit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1405)

  Source: [imath.h:322](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L322) · [imath.h:328](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_68fcae8ec425509c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_to_string](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L328)

- [`number\bigint\mp_int_to_uint`](../../docs/core_catalog/bindings/number.lm2#L333)

  Returns `MP_OK` if `z` is representable as `mp_usmall`, or `MP_RANGE`. If `out` is not NULL, `*out` is set to the value of `z` when `MP_OK`.

  **Call shape [`mp_int_to_uint`](../../docs/core_catalog/bindings/number.lm2#L333):**

  ```lm2
  number\bigint\imath\mp_int_to_uint(input_z input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1381)

  Source: [imath.h:318](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L318) · [imath.h:320](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_369b5a6d6e82f4f4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_to_uint](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L320)

- [`number\bigint\mp_int_to_unsigned`](../../docs/core_catalog/bindings/number.lm2#L385)

  Converts the magnitude of `z` to unsigned binary, writing at most `limit` bytes into the given `buf`. The sign of `z` is ignored, but `z` is not modified. Returns `MP_TRUNC` if the buffer limit was too small to contain the whole value. If this occurs, the contents of `buf` will be effectively garbage, as the function uses the buffer as scratch space during conversion.

  **Call shape [`mp_int_to_unsigned`](../../docs/core_catalog/bindings/number.lm2#L385):**

  ```lm2
  number\bigint\imath\mp_int_to_unsigned(input_z input_buf input_limit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1598)

  Source: [imath.h:394](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L394) · [imath.h:403](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_46528c690621ca17).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_to_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L403)

- [`number\bigint\mp_int_unsigned_len`](../../docs/core_catalog/bindings/number.lm2#L1087)

  Returns the number of bytes required to represent `z` as an unsigned binary value in base 256.

  **Call shape [`mp_int_unsigned_len`](../../docs/core_catalog/bindings/number.lm2#L1087):**

  ```lm2
  number\bigint\imath\mp_int_unsigned_len(input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1624)

  Source: [imath.h:410](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L410) · [imath.h:412](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L412)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c824387efddb610e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_unsigned_len](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L412)

- [`number\bigint\pack`](../../docs/core_catalog/bindings/number.lm2#L1692)

  based on gmp's mpz_export. see http://gmplib.org/manual/Integer-Import-and-Export.html

  **Call shape [`mp_pack`](../../docs/core_catalog/bindings/number.lm2#L1692):**

  ```lm2
  number\bigint\libtommath\pack(input_rop input_maxcount input_written input_order input_size input_endian input_nails input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_pack.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack.c&lang=en#line-9)

  Source: [bn_mp_pack.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_pack.c#L6) · [tommath.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c27f9d4f1a89b30f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\pack_count`](../../docs/core_catalog/bindings/number.lm2#L2339)

  pack binary data

  **Call shape [`mp_pack_count`](../../docs/core_catalog/bindings/number.lm2#L2339):**

  ```lm2
  number\bigint\libtommath\pack_count(input_a input_nails input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_pack_count.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack_count.c&lang=en#line-6)

  Source: [tommath.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L386) · [tommath.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_83901ec919793590).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\read_radix`](../../docs/core_catalog/bindings/number.lm2#L2354)

  read a string [ASCII] in a given radix

  **Call shape [`mp_read_radix`](../../docs/core_catalog/bindings/number.lm2#L2354):**

  ```lm2
  number\bigint\libtommath\read_radix(input_a input_str input_radix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_read_radix.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_read_radix.c&lang=en#line-9)

  Source: [bn_mp_read_radix.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_read_radix.c#L8) · [tommath.h:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L752)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1d401281a99d3c40).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\read_signed_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9c9a7811d664895)

  **Call form `mp_read_signed_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-322)

  Source: [tommath.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L740)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9c9a7811d664895).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\read_unsigned_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9efc5ed0670483a)

  **Call form `mp_read_unsigned_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-293)

  Source: [tommath.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L735)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9efc5ed0670483a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set`](../../docs/core_catalog/bindings/number.lm2#L2587)

  set to single unsigned digit, up to MP_DIGIT_MAX

  **Call shape [`mp_set`](../../docs/core_catalog/bindings/number.lm2#L2587):**

  ```lm2
  number\bigint\libtommath\set(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_set.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set.c&lang=en#line-7)

  Source: [bn_mp_set.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_set.c#L6) · [tommath.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_23260085fb192654).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_double`](../../docs/core_catalog/bindings/number.lm2#L2389)

  **Call shape [`mp_set_double`](../../docs/core_catalog/bindings/number.lm2#L2389):**

  ```lm2
  number\bigint\libtommath\set_double(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_set_double.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_double.c&lang=en#line-7)

  Source: [tommath.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d97b97682247eeac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_i32`](../../docs/core_catalog/bindings/number.lm2#L2473)

  **Call shape [`mp_set_i32`](../../docs/core_catalog/bindings/number.lm2#L2473):**

  ```lm2
  number\bigint\libtommath\set_i32(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_set_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i32.c&lang=en#line-6) · [macro body: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271)

  Source: [tommath.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_ba41119b5e7d809f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_i64`](../../docs/core_catalog/bindings/number.lm2#L2495)

  **Call shape [`mp_set_i64`](../../docs/core_catalog/bindings/number.lm2#L2495):**

  ```lm2
  number\bigint\libtommath\set_i64(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_set_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i64.c&lang=en#line-6) · [macro body: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271)

  Source: [tommath.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_72d23b83bfefec63).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5144b5e315e767c4)

  **Call form `mp_set_int`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-158)

  Source: [tommath.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5144b5e315e767c4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_l`](../../docs/core_catalog/bindings/number.lm2#L2563)

  **Call shape [`mp_set_l`](../../docs/core_catalog/bindings/number.lm2#L2563):**

  ```lm2
  number\bigint\libtommath\set_l(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_set_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_l.c&lang=en#line-6) · [macro body: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271)

  Source: [tommath.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4c4b5eaab6bdf421).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fca3e4b3bec760a3)

  **Call form `mp_set_ll`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Macro-generated implementation:** [bn_deprecated.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-206) · [macro body: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271)

  Source: [tommath.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fca3e4b3bec760a3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fe203695bb62caa7)

  **Call form `mp_set_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-165)

  Source: [tommath.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L359)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fe203695bb62caa7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_long_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cfef607d4d87abd1)

  **Call form `mp_set_long_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-172)

  Source: [tommath.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L360)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cfef607d4d87abd1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_u32`](../../docs/core_catalog/bindings/number.lm2#L2733)

  get integer, set integer and init with integer, behaves like two complement for negative numbers (uint32_t)

  **Call shape [`mp_set_u32`](../../docs/core_catalog/bindings/number.lm2#L2733):**

  ```lm2
  number\bigint\libtommath\set_u32(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_set_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u32.c&lang=en#line-6) · [macro body: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257)

  Source: [tommath.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L309) · [tommath.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_29c46e11ec87e5ad).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_u64`](../../docs/core_catalog/bindings/number.lm2#L2756)

  get integer, set integer and init with integer, behaves like two complement for negative numbers (uint64_t)

  **Call shape [`mp_set_u64`](../../docs/core_catalog/bindings/number.lm2#L2756):**

  ```lm2
  number\bigint\libtommath\set_u64(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_set_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u64.c&lang=en#line-6) · [macro body: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257)

  Source: [tommath.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L319) · [tommath.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1cb43a1015d00d1c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_ul`](../../docs/core_catalog/bindings/number.lm2#L2779)

  get integer, set integer (unsigned long)

  **Call shape [`mp_set_ul`](../../docs/core_catalog/bindings/number.lm2#L2779):**

  ```lm2
  number\bigint\libtommath\set_ul(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_set_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_ul.c&lang=en#line-6) · [macro body: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257)

  Source: [tommath.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L335) · [tommath.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a775c3d9381ff682).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_65d0c1ad7749ee64)

  get integer, set integer (unsigned long long)

  **Call form `mp_set_ull`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Macro-generated implementation:** [bn_deprecated.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-212) · [macro body: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257)

  Source: [tommath.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L345) · [tommath.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_65d0c1ad7749ee64).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_radix`](../../docs/core_catalog/bindings/number.lm2#L1911)

  stores a bignum as a ASCII string in a given radix (2..64)

  **Call shape [`mp_to_radix`](../../docs/core_catalog/bindings/number.lm2#L1911):**

  ```lm2
  number\bigint\libtommath\to_radix(input_a input_str input_maxlen input_written input_radix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_to_radix.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_radix.c&lang=en#line-11)

  Source: [bn_mp_to_radix.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_radix.c#L6) · [tommath.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L755)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5692dd8af0803e2d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_sbin`](../../docs/core_catalog/bindings/number.lm2#L2315)

  store in signed [big endian] format

  **Call shape [`mp_to_sbin`](../../docs/core_catalog/bindings/number.lm2#L2315):**

  ```lm2
  number\bigint\libtommath\to_sbin(input_a input_buf input_maxlen input_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_to_sbin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_sbin.c&lang=en#line-7)

  Source: [bn_mp_to_sbin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_sbin.c#L6) · [tommath.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L750)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2cdda95ed214c5bb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_signed_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_73221b50acdfd89c)

  **Call form `mp_to_signed_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-328)

  Source: [tommath.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L741)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_73221b50acdfd89c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_signed_bin_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_129283116da75af2)

  **Call form `mp_to_signed_bin_n`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-334)

  Source: [tommath.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L742)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_129283116da75af2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_ubin`](../../docs/core_catalog/bindings/number.lm2#L2324)

  store in unsigned [big endian] format

  **Call shape [`mp_to_ubin`](../../docs/core_catalog/bindings/number.lm2#L2324):**

  ```lm2
  number\bigint\libtommath\to_ubin(input_a input_buf input_maxlen input_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_to_ubin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_ubin.c&lang=en#line-7)

  Source: [bn_mp_to_ubin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_ubin.c#L6) · [tommath.h:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L746)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1bfed8adc91a5f78).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_unsigned_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_dadc010eca5339ea)

  **Call form `mp_to_unsigned_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-299)

  Source: [tommath.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L736)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_dadc010eca5339ea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_unsigned_bin_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0ffb1d8448bd98fb)

  **Call form `mp_to_unsigned_bin_n`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-305)

  Source: [tommath.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L737)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0ffb1d8448bd98fb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\toradix`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c63dea798718a2c4)

  **Call form `mp_toradix`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-354)

  Source: [tommath.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L753)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c63dea798718a2c4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\toradix_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cae0ffc1e379c7a2)

  **Call form `mp_toradix_n`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-345)

  Source: [tommath.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cae0ffc1e379c7a2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\unpack`](../../docs/core_catalog/bindings/number.lm2#L2710)

  unpack binary data

  **Call shape [`mp_unpack`](../../docs/core_catalog/bindings/number.lm2#L2710):**

  ```lm2
  number\bigint\libtommath\unpack(input_rop input_count input_order input_size input_endian input_nails input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_unpack.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_unpack.c&lang=en#line-9)

  Source: [bn_mp_unpack.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_unpack.c#L6) · [tommath.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_ea42969b9745009f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="purpose-comparison"></a>
## Comparison and number classification

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `z`, `Z`, `r` | Integer/rational values being compared; one input for a predicate. |
| `uv`, `v`, `n`, `d` | Small integer or numerator/denominator for comparison with a rational. |
| `ret` | Predicate-result destination in forms with an explicit output. |

- [`number\bigint\MP_SIGN`](../../docs/core_catalog/bindings/number.lm2#L767)

  **Call shape [`MP_SIGN`](../../docs/core_catalog/bindings/number.lm2#L767):**

  ```lm2
  number\bigint\imath\MP_SIGN(input_Z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [imath.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-69)

  Source: [imath.h:69](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L69) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_0241d12befccdc4d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: MP_SIGN](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L69)

- [`number\bigint\clamp`](../../docs/core_catalog/bindings/number.lm2#L3081)

  trim unused digits

  **Call shape [`mp_clamp`](../../docs/core_catalog/bindings/number.lm2#L3081):**

  ```lm2
  number\bigint\libtommath\clamp(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_clamp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clamp.c&lang=en#line-13)

  Source: [bn_mp_clamp.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_clamp.c#L6) · [tommath.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_f8d948a89afb2526).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cmp`](../../docs/core_catalog/bindings/number.lm2#L3036)

  compare a to b

  **Call shape [`mp_cmp`](../../docs/core_catalog/bindings/number.lm2#L3036):**

  ```lm2
  number\bigint\libtommath\cmp(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_cmp.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp.c&lang=en#line-7)

  Source: [bn_mp_cmp.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp.c#L6) · [tommath.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_704cd97626f0a092).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cmp_d`](../../docs/core_catalog/bindings/number.lm2#L1829)

  compare against a single digit

  **Call shape [`mp_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L1829):**

  ```lm2
  number\bigint\libtommath\cmp_d(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_cmp_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_d.c&lang=en#line-7)

  Source: [bn_mp_cmp_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp_d.c#L6) · [tommath.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_534f0222676992be).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cmp_mag`](../../docs/core_catalog/bindings/number.lm2#L3043)

  compare |a| to |b|

  **Call shape [`mp_cmp_mag`](../../docs/core_catalog/bindings/number.lm2#L3043):**

  ```lm2
  number\bigint\libtommath\cmp_mag(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_cmp_mag.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_mag.c&lang=en#line-7)

  Source: [bn_mp_cmp_mag.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp_mag.c#L6) · [tommath.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9c6423daf619404a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_compare`](../../docs/core_catalog/bindings/number.lm2#L821)

  Returns the comparator of `a` and `b`.

  **Call shape [`mp_int_compare`](../../docs/core_catalog/bindings/number.lm2#L821):**

  ```lm2
  number\bigint\imath\mp_int_compare(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-939)

  Source: [imath.h:232](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L232) · [imath.h:233](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_28ef9e3874b200d0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_compare](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L233)

- [`number\bigint\mp_int_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L829)

  Returns the comparator of the magnitudes of `a` and `b`, disregarding their signs. Neither `a` nor `b` is modified by the comparison.

  **Call shape [`mp_int_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L829):**

  ```lm2
  number\bigint\imath\mp_int_compare_unsigned(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-960)

  Source: [imath.h:235](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L235) · [imath.h:237](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L237)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_58741ae668a8c73a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_compare_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L237)

- [`number\bigint\mp_int_compare_uvalue`](../../docs/core_catalog/bindings/number.lm2#L286)

  Returns the comparator of `z` and the unsigned value `uv`.

  **Call shape [`mp_int_compare_uvalue`](../../docs/core_catalog/bindings/number.lm2#L286):**

  ```lm2
  number\bigint\imath\mp_int_compare_uvalue(input_z input_uv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-991)

  Source: [imath.h:245](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L245) · [imath.h:246](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_ed591dcb02fc1dd1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_compare_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L246)

- [`number\bigint\mp_int_compare_value`](../../docs/core_catalog/bindings/number.lm2#L136)

  Returns the comparator of `z` and the signed value `v`.

  **Call shape [`mp_int_compare_value`](../../docs/core_catalog/bindings/number.lm2#L136):**

  ```lm2
  number\bigint\imath\mp_int_compare_value(input_z input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-978)

  Source: [imath.h:242](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L242) · [imath.h:243](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_49f432690079a7f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_compare_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L243)

- [`number\bigint\mp_int_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1049)

  Returns the comparator of `z` and zero.

  **Call shape [`mp_int_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1049):**

  ```lm2
  number\bigint\imath\mp_int_compare_zero(input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-966)

  Source: [imath.h:239](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L239) · [imath.h:240](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c005a5e48cc4df6e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_compare_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L240)

- [`number\bigint\mp_int_is_even`](../../docs/core_catalog/bindings/number.lm2#L1097)

  Reports whether `z` is even, having remainder 0 when divided by 2.

  **Call shape [`mp_int_is_even`](../../docs/core_catalog/bindings/number.lm2#L1097):**

  ```lm2
  number\bigint\imath\mp_int_is_even(input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [imath.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-111)

  Source: [imath.h:110](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L110) · [imath.h:111](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c2a6fddac5e7cdd7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_is_even](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L111)

- [`number\bigint\mp_int_is_odd`](../../docs/core_catalog/bindings/number.lm2#L1103)

  Reports whether `z` is odd, having remainder 1 when divided by 2.

  **Call shape [`mp_int_is_odd`](../../docs/core_catalog/bindings/number.lm2#L1103):**

  ```lm2
  number\bigint\imath\mp_int_is_odd(input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [imath.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-108)

  Source: [imath.h:107](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L107) · [imath.h:108](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_dfac7ebaa3ab30bf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_is_odd](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L108)

- [`number\bigint\mp_int_is_pow2`](../../docs/core_catalog/bindings/number.lm2#L1055)

  Returns `k >= 0` such that `z` is `2^k`, if such a `k` exists. If no such `k` exists, the function returns -1.

  **Call shape [`mp_int_is_pow2`](../../docs/core_catalog/bindings/number.lm2#L1055):**

  ```lm2
  number\bigint\imath\mp_int_is_pow2(input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1300)

  Source: [imath.h:251](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L251) · [imath.h:253](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c6478bccac6c5fc4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_is_pow2](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L253)

- [`number\bigint\is_square`](../../docs/core_catalog/bindings/number.lm2#L2183)

  is number a square?

  **Call shape [`mp_is_square`](../../docs/core_catalog/bindings/number.lm2#L2183):**

  ```lm2
  number\bigint\libtommath\is_square(input_arg input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_is_square.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_is_square.c&lang=en#line-29)

  Source: [bn_mp_is_square.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_is_square.c#L28) · [tommath.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L578)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3cb3a209ffa2e9ec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\iseven`](../../docs/core_catalog/bindings/number.lm2#L2963)

  ---> Basic Manipulations <---

  **Call shape [`mp_iseven`](../../docs/core_catalog/bindings/number.lm2#L2963):**

  ```lm2
  number\bigint\libtommath\iseven(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_iseven.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_iseven.c&lang=en#line-6)

  Source: [tommath.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L291) · [tommath.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_61830b6d38b9039d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\isodd`](../../docs/core_catalog/bindings/number.lm2#L2968)

  **Call shape [`mp_isodd`](../../docs/core_catalog/bindings/number.lm2#L2968):**

  ```lm2
  number\bigint\libtommath\isodd(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_isodd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_isodd.c&lang=en#line-6)

  Source: [tommath.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d7e4ae3a77aee60e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_rat_compare`](../../docs/core_catalog/bindings/number.lm2#L1164)

  Returns the comparator of `a` and `b`.

  **Call shape [`mp_rat_compare`](../../docs/core_catalog/bindings/number.lm2#L1164):**

  ```lm2
  number\bigint\imath\mp_rat_compare(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-400)

  Source: [imrat.h:177](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L177) · [imrat.h:178](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6f1c6f444a15142b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_compare](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L178)

- [`number\bigint\mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L1172)

  Returns the comparator of the magnitudes of `a` and `b`, disregarding their signs. Neither `a` nor `b` is modified by the comparison.

  **Call shape [`mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L1172):**

  ```lm2
  number\bigint\imath\mp_rat_compare_unsigned(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-422)

  Source: [imrat.h:180](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L180) · [imrat.h:182](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_24fed9fa4d24941e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_compare_unsigned](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L182)

- [`number\bigint\mp_rat_compare_value`](../../docs/core_catalog/bindings/number.lm2#L672)

  Returns the comparator of `r` and the signed ratio `n / d`. It returns `MP_UNDEF` if `d` is zero.

  **Call shape [`mp_rat_compare_value`](../../docs/core_catalog/bindings/number.lm2#L672):**

  ```lm2
  number\bigint\imath\mp_rat_compare_value(input_r input_n input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-454)

  Source: [imrat.h:187](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L187) · [imrat.h:189](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_a1086fd046ebdd7c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_compare_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L189)

- [`number\bigint\mp_rat_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1267)

  Returns the comparator of `r` and zero.

  **Call shape [`mp_rat_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1267):**

  ```lm2
  number\bigint\imath\mp_rat_compare_zero(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-452)

  Source: [imrat.h:184](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L184) · [imrat.h:185](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_2cd1b46b20b44186).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_compare_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L185)

- [`number\bigint\mp_rat_is_integer`](../../docs/core_catalog/bindings/number.lm2#L1319)

  Reports whether `r` is an integer, having canonical denominator 1.

  **Call shape [`mp_rat_is_integer`](../../docs/core_catalog/bindings/number.lm2#L1319):**

  ```lm2
  number\bigint\imath\mp_rat_is_integer(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-473)

  Source: [imrat.h:191](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L191) · [imrat.h:192](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_18774102c75c9d7c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_is_integer](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L192)

- [`number\bigint\mp_rat_sign`](../../docs/core_catalog/bindings/number.lm2#L1309)

  Reports the sign of `r`.

  **Call shape [`mp_rat_sign`](../../docs/core_catalog/bindings/number.lm2#L1309):**

  ```lm2
  number\bigint\imath\mp_rat_sign(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-179)

  Source: [imrat.h:117](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L117) · [imrat.h:118](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_a4bd8d6caacebd86).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_sign](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L118)

- [`number\bigint\signed_bin_size`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4947d9db285bfb16)

  **Call form `mp_signed_bin_size`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-316)

  Source: [tommath.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L739)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4947d9db285bfb16).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\signed_rsh`](../../docs/core_catalog/bindings/number.lm2#L1799)

  shift right by a certain bit count with sign extension

  **Call shape [`mp_signed_rsh`](../../docs/core_catalog/bindings/number.lm2#L1799):**

  ```lm2
  number\bigint\libtommath\signed_rsh(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_signed_rsh.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_signed_rsh.c&lang=en#line-7)

  Source: [bn_mp_signed_rsh.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_signed_rsh.c#L6) · [tommath.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_ef0347ba0b973f26).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="example-capi_c005a5e48cc4df6e"></a>
### Call template: `number\bigint\mp_int_compare_zero`

Compare an initialized arbitrary-precision integer containing 42 with zero.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        number\bigint\imath\mp_int: z
        return: int
        run:
            return: number\bigint\mp_int_compare_zero(z)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `z` | An initialized mp_int whose numeric value is +42, for example from successful mp_int_init_value. |

Conditions of this example:

- The fixture owns the initialized mpz_t and clears it after the borrowed comparison; an mp_int is not a raw machine integer.

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_imath.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_imath.help.lm2#L60)

Test execution status: `NOT_RUN`.

<a id="purpose-arithmetic"></a>
## Arithmetic

Integer operations produce an integer or a quotient–remainder pair. Rational operations work with numerator and denominator and require a rational destination type.


<a id="family-integers-2"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `z` | Multiprecision inputs; `set`, `read` and `zero` modify the specified number. |
| `c`, `q`, `r` | Usual destination `c`; division separately writes quotient `q` and remainder `r`. |
| `value`, `p2` | Small integer value or power of two for mixed arithmetic. |

- [`number\bigint\abs`](../../docs/core_catalog/bindings/number.lm2#L2232)

  b = |a|

  **Call shape [`mp_abs`](../../docs/core_catalog/bindings/number.lm2#L2232):**

  ```lm2
  number\bigint\libtommath\abs(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_abs.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_abs.c&lang=en#line-10)

  Source: [bn_mp_abs.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_abs.c#L6) · [tommath.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_f48f701633b0e71e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\add`](../../docs/core_catalog/bindings/number.lm2#L2015)

  c = a + b

  **Call shape [`mp_add`](../../docs/core_catalog/bindings/number.lm2#L2015):**

  ```lm2
  number\bigint\libtommath\add(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_add.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add.c&lang=en#line-7)

  Source: [bn_mp_add.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_add.c#L6) · [tommath.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_03a2cbfe161da319).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\add_d`](../../docs/core_catalog/bindings/number.lm2#L1859)

  c = a + b

  **Call shape [`mp_add_d`](../../docs/core_catalog/bindings/number.lm2#L1859):**

  ```lm2
  number\bigint\libtommath\add_d(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_add_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add_d.c&lang=en#line-7)

  Source: [bn_mp_add_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_add_d.c#L6) · [tommath.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_6c2c62ecfa3479fe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\addmod`](../../docs/core_catalog/bindings/number.lm2#L1944)

  d = a + b (mod c)

  **Call shape [`mp_addmod`](../../docs/core_catalog/bindings/number.lm2#L1944):**

  ```lm2
  number\bigint\libtommath\addmod(input_a input_b input_c input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_addmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_addmod.c&lang=en#line-7)

  Source: [bn_mp_addmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_addmod.c#L6) · [tommath.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9255715cc5162f3a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\decr`](../../docs/core_catalog/bindings/number.lm2#L3054)

  Decrement "a" by one like "a--". Changes input!

  **Call shape [`mp_decr`](../../docs/core_catalog/bindings/number.lm2#L3054):**

  ```lm2
  number\bigint\libtommath\decr(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_decr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_decr.c&lang=en#line-7)

  Source: [bn_mp_decr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_decr.c#L6) · [tommath.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4f3c05bc6a799252).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div`](../../docs/core_catalog/bindings/number.lm2#L2126)

  a/b => cb + d == a

  **Call shape [`mp_div`](../../docs/core_catalog/bindings/number.lm2#L2126):**

  ```lm2
  number\bigint\libtommath\div(input_a input_b input_c input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [bn_mp_div.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=en#line-9) · [bn_mp_div.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=en#line-86)

  Source: [tommath.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L495) · [tommath.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c19155abc8c40dd9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_2`](../../docs/core_catalog/bindings/number.lm2#L2253)

  b = a/2

  **Call shape [`mp_div_2`](../../docs/core_catalog/bindings/number.lm2#L2253):**

  ```lm2
  number\bigint\libtommath\div_2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_div_2.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2.c&lang=en#line-7)

  Source: [bn_mp_div_2.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_2.c#L6) · [tommath.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_64a128886b35665d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_2d`](../../docs/core_catalog/bindings/number.lm2#L1816)

  c = a / 2**b, implemented as c = a >> b

  **Call shape [`mp_div_2d`](../../docs/core_catalog/bindings/number.lm2#L1816):**

  ```lm2
  number\bigint\libtommath\div_2d(input_a input_b input_c input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_div_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2d.c&lang=en#line-7)

  Source: [bn_mp_div_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_2d.c#L6) · [tommath.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d587a1e8459aa0f1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_3`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3f7d19478fbf95a1)

  a/3 => 3c + d == a

  **Call form `mp_div_3`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-78)

  Source: [tommath.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L405) · [tommath.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3f7d19478fbf95a1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_d`](../../docs/core_catalog/bindings/number.lm2#L1892)

  a/b => cb + d == a

  **Call shape [`mp_div_d`](../../docs/core_catalog/bindings/number.lm2#L1892):**

  ```lm2
  number\bigint\libtommath\div_d(input_a input_b input_c input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_div_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_d.c&lang=en#line-7)

  Source: [bn_mp_div_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_d.c#L6) · [tommath.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_23b30b0685478908).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\incr`](../../docs/core_catalog/bindings/number.lm2#L3060)

  Increment "a" by one like "a++". Changes input!

  **Call shape [`mp_incr`](../../docs/core_catalog/bindings/number.lm2#L3060):**

  ```lm2
  number\bigint\libtommath\incr(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_incr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_incr.c&lang=en#line-7)

  Source: [bn_mp_incr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_incr.c#L6) · [tommath.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1f7658d910c8c9ee).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_abs`](../../docs/core_catalog/bindings/number.lm2#L948)

  Sets `c` to the absolute value of `a`.

  **Call shape [`mp_int_abs`](../../docs/core_catalog/bindings/number.lm2#L948):**

  ```lm2
  number\bigint\imath\mp_int_abs(input_a input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-476)

  Source: [imath.h:159](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L159) · [imath.h:160](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_31a805f6f25f2a2e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_abs](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L160)

- [`number\bigint\mp_int_add`](../../docs/core_catalog/bindings/number.lm2#L843)

  Sets `c` to the sum of `a` and `b`.

  **Call shape [`mp_int_add`](../../docs/core_catalog/bindings/number.lm2#L843):**

  ```lm2
  number\bigint\imath\mp_int_add(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-497)

  Source: [imath.h:165](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L165) · [imath.h:166](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_8c73713c543b2e41).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_add](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L166)

- [`number\bigint\mp_int_add_value`](../../docs/core_catalog/bindings/number.lm2#L165)

  Sets `c` to the sum of `a` and `value`.

  **Call shape [`mp_int_add_value`](../../docs/core_catalog/bindings/number.lm2#L165):**

  ```lm2
  number\bigint\imath\mp_int_add_value(input_a input_value input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-554)

  Source: [imath.h:168](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L168) · [imath.h:169](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6c32e66a4cd2e18c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_add_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L169)

- [`number\bigint\mp_int_div`](../../docs/core_catalog/bindings/number.lm2#L936)

  Sets `q` and `r` to the quotient and remainder of `a / b`, so that the equation `a == b*q + r` is satisfied and `0 <= |r| < |b|`. Division by powers of 2 is detected and handled efficiently.

  **Call shape [`mp_int_div`](../../docs/core_catalog/bindings/number.lm2#L936):**

  ```lm2
  number\bigint\imath\mp_int_div(input_a input_b input_q input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-734)

  Source: [imath.h:189](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L189) · [imath.h:195](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_31417285b56fcab7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_div](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L195)

- [`number\bigint\mp_int_div_pow2`](../../docs/core_catalog/bindings/number.lm2#L223)

  Sets `q` and `r` to the quotient and remainder of `a / 2^p2`. This is a special case for division by powers of two that is more efficient than using ordinary division. Note that `mp_int_div()` will automatically handle this case, this function is for cases where you have only the exponent.

  **Call shape [`mp_int_div_pow2`](../../docs/core_catalog/bindings/number.lm2#L223):**

  ```lm2
  number\bigint\imath\mp_int_div_pow2(input_a input_p2 input_q input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-850)

  Source: [imath.h:202](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L202) · [imath.h:206](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_3f3907bcb31b2ee0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_div_pow2](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L206)

- [`number\bigint\mp_int_div_value`](../../docs/core_catalog/bindings/number.lm2#L258)

  Sets `q` and `*r` to the quotient and remainder of `a / value`. Division by powers of 2 is detected and handled efficiently. The remainder is pinned to `0 <= *r < b`. Either of `q` or `r` may be NULL.

  **Call shape [`mp_int_div_value`](../../docs/core_catalog/bindings/number.lm2#L258):**

  ```lm2
  number\bigint\imath\mp_int_div_value(input_a input_value input_q input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-836)

  Source: [imath.h:197](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L197) · [imath.h:200](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_226aaceb3fbbdfe0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_div_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L200)

- [`number\bigint\mp_int_mod`](../../docs/core_catalog/bindings/number.lm2#L1013)

  Sets `c` to the remainder of `a / m`. It returns `MP_UNDEF` if `m == 0`, or `MP_RANGE` if `m < 0` . Otherwise the remainder is pinned to `0 <= c < m`.

  **Call shape [`mp_int_mod`](../../docs/core_catalog/bindings/number.lm2#L1013):**

  ```lm2
  number\bigint\imath\mp_int_mod(input_a input_m input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-819)

  Source: [imath.h:208](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L208) · [imath.h:211](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f872e5d5283e216b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_mod](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L211)

- [`number\bigint\mp_int_mod_value`](../../docs/core_catalog/bindings/number.lm2#L273)

  Sets `*r` to the remainder of `a / value`. The remainder is pinned to `0 <= r < value`.

  **Call shape [`mp_int_mod_value`](../../docs/core_catalog/bindings/number.lm2#L273):**

  ```lm2
  number\bigint\imath\mp_int_mod_value(input_a input_value input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [imath.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-228)

  Source: [imath.h:225](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L225) · [imath.h:228](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_17ed5bf29462926b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_mod_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L228)

- [`number\bigint\mp_int_mul`](../../docs/core_catalog/bindings/number.lm2#L875)

  Sets `c` to the product of `a` and `b`.

  **Call shape [`mp_int_mul`](../../docs/core_catalog/bindings/number.lm2#L875):**

  ```lm2
  number\bigint\imath\mp_int_mul(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-625)

  Source: [imath.h:177](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L177) · [imath.h:178](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d66396d4601772dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_mul](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L178)

- [`number\bigint\mp_int_mul_pow2`](../../docs/core_catalog/bindings/number.lm2#L151)

  Sets `c` to the product of `a` and `2^p2`. Requires `p2 >= 0`.

  **Call shape [`mp_int_mul_pow2`](../../docs/core_catalog/bindings/number.lm2#L151):**

  ```lm2
  number\bigint\imath\mp_int_mul_pow2(input_a input_p2 input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-684)

  Source: [imath.h:183](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L183) · [imath.h:184](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_e60f0ab22992d195).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_mul_pow2](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L184)

- [`number\bigint\mp_int_mul_value`](../../docs/core_catalog/bindings/number.lm2#L173)

  Sets `c` to the product of `a` and `value`.

  **Call shape [`mp_int_mul_value`](../../docs/core_catalog/bindings/number.lm2#L173):**

  ```lm2
  number\bigint\imath\mp_int_mul_value(input_a input_value input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-675)

  Source: [imath.h:180](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L180) · [imath.h:181](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_8d09e862e98daecd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_mul_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L181)

- [`number\bigint\mp_int_multiply_threshold`](../../docs/core_catalog/bindings/number.lm2#L1412)

  Sets the number of digits below which multiplication will use the standard quadratic "schoolbook" multiplication algorithm rather than Karatsuba-Ofman. Requires `ndigits >= sizeof(mp_word)`.

  **Call shape [`mp_int_multiply_threshold`](../../docs/core_catalog/bindings/number.lm2#L1412):**

  ```lm2
  number\bigint\imath\mp_int_multiply_threshold(input_ndigits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-166)

  Source: [imath.h:96](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L96) · [imath.h:99](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b52ac918d1653fb7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_multiply_threshold](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L99)

- [`number\bigint\mp_int_neg`](../../docs/core_catalog/bindings/number.lm2#L963)

  Sets `c` to the additive inverse (negation) of `a`.

  **Call shape [`mp_int_neg`](../../docs/core_catalog/bindings/number.lm2#L963):**

  ```lm2
  number\bigint\imath\mp_int_neg(input_a input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-486)

  Source: [imath.h:162](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L162) · [imath.h:163](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_ba2bc2199161c812).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_neg](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L163)

- [`number\bigint\mp_int_sqr`](../../docs/core_catalog/bindings/number.lm2#L970)

  Sets `c` to the square of `a`.

  **Call shape [`mp_int_sqr`](../../docs/core_catalog/bindings/number.lm2#L970):**

  ```lm2
  number\bigint\imath\mp_int_sqr(input_a input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-697)

  Source: [imath.h:186](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L186) · [imath.h:187](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b82de3fe9268837b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_sqr](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L187)

- [`number\bigint\mp_int_sub`](../../docs/core_catalog/bindings/number.lm2#L883)

  Sets `c` to the difference of `a` less `b`.

  **Call shape [`mp_int_sub`](../../docs/core_catalog/bindings/number.lm2#L883):**

  ```lm2
  number\bigint\imath\mp_int_sub(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-563)

  Source: [imath.h:171](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L171) · [imath.h:172](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_e6f519e77770ae96).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_sub](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L172)

- [`number\bigint\mp_int_sub_value`](../../docs/core_catalog/bindings/number.lm2#L181)

  Sets `c` to the difference of `a` less `value`.

  **Call shape [`mp_int_sub_value`](../../docs/core_catalog/bindings/number.lm2#L181):**

  ```lm2
  number\bigint\imath\mp_int_sub_value(input_a input_value input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-616)

  Source: [imath.h:174](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L174) · [imath.h:175](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d3be7e16a782a2e5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_sub_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L175)

- [`number\bigint\mp_int_zero`](../../docs/core_catalog/bindings/number.lm2#L1125)

  Sets `z` to zero. The allocated storage of `z` is not changed.

  **Call shape [`mp_int_zero`](../../docs/core_catalog/bindings/number.lm2#L1125):**

  ```lm2
  number\bigint\imath\mp_int_zero(input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-468)

  Source: [imath.h:156](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L156) · [imath.h:157](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b795f89fa70a50ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L157)

- [`number\bigint\mod`](../../docs/core_catalog/bindings/number.lm2#L2055)

  c = a mod b, 0 <= c < b

  **Call shape [`mp_mod`](../../docs/core_catalog/bindings/number.lm2#L2055):**

  ```lm2
  number\bigint\libtommath\mod(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_mod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod.c&lang=en#line-7)

  Source: [bn_mp_mod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mod.c#L6) · [tommath.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3eefdf9ddf1279f9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mod_2d`](../../docs/core_catalog/bindings/number.lm2#L1775)

  c = a mod 2**b

  **Call shape [`mp_mod_2d`](../../docs/core_catalog/bindings/number.lm2#L1775):**

  ```lm2
  number\bigint\libtommath\mod_2d(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_mod_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_2d.c&lang=en#line-7)

  Source: [bn_mp_mod_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mod_2d.c#L6) · [tommath.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L414)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9134862c7215b2b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mod_d`](../../docs/core_catalog/bindings/number.lm2#L1844)

  c = a mod b, 0 <= c < b

  **Call shape [`mp_mod_d`](../../docs/core_catalog/bindings/number.lm2#L1844):**

  ```lm2
  number\bigint\libtommath\mod_d(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_mod_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_d.c&lang=en#line-6)

  Source: [tommath.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L524) · [tommath.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_244c199681f044b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul`](../../docs/core_catalog/bindings/number.lm2#L2063)

  c = a * b

  **Call shape [`mp_mul`](../../docs/core_catalog/bindings/number.lm2#L2063):**

  ```lm2
  number\bigint\libtommath\mul(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_mul.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul.c&lang=en#line-7)

  Source: [bn_mp_mul.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul.c#L6) · [tommath.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L489)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_36b2e2a232e5145c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul_2`](../../docs/core_catalog/bindings/number.lm2#L2260)

  b = a*2

  **Call shape [`mp_mul_2`](../../docs/core_catalog/bindings/number.lm2#L2260):**

  ```lm2
  number\bigint\libtommath\mul_2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_mul_2.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2.c&lang=en#line-7)

  Source: [bn_mp_mul_2.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_2.c#L6) · [tommath.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_486af8a475fa80f7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul_2d`](../../docs/core_catalog/bindings/number.lm2#L1783)

  c = a * 2**b, implemented as c = a << b

  **Call shape [`mp_mul_2d`](../../docs/core_catalog/bindings/number.lm2#L1783):**

  ```lm2
  number\bigint\libtommath\mul_2d(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_mul_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2d.c&lang=en#line-7)

  Source: [bn_mp_mul_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_2d.c#L6) · [tommath.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_20dda597d58ddc90).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul_d`](../../docs/core_catalog/bindings/number.lm2#L1867)

  c = a * b

  **Call shape [`mp_mul_d`](../../docs/core_catalog/bindings/number.lm2#L1867):**

  ```lm2
  number\bigint\libtommath\mul_d(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_mul_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_d.c&lang=en#line-7)

  Source: [bn_mp_mul_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_d.c#L6) · [tommath.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e80714d0610555ea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mulmod`](../../docs/core_catalog/bindings/number.lm2#L1953)

  d = a * b (mod c)

  **Call shape [`mp_mulmod`](../../docs/core_catalog/bindings/number.lm2#L1953):**

  ```lm2
  number\bigint\libtommath\mulmod(input_a input_b input_c input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_mulmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mulmod.c&lang=en#line-7)

  Source: [bn_mp_mulmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mulmod.c#L6) · [tommath.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L535)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b3cc9f9592b75f54).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\neg`](../../docs/core_catalog/bindings/number.lm2#L2267)

  b = -a

  **Call shape [`mp_neg`](../../docs/core_catalog/bindings/number.lm2#L2267):**

  ```lm2
  number\bigint\libtommath\neg(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_neg.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_neg.c&lang=en#line-7)

  Source: [bn_mp_neg.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_neg.c#L6) · [tommath.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_500cb103e5b222ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqr`](../../docs/core_catalog/bindings/number.lm2#L2274)

  b = a*a

  **Call shape [`mp_sqr`](../../docs/core_catalog/bindings/number.lm2#L2274):**

  ```lm2
  number\bigint\libtommath\sqr(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_sqr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqr.c&lang=en#line-7)

  Source: [bn_mp_sqr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqr.c#L6) · [tommath.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_29d19bbe125cfcf4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sub`](../../docs/core_catalog/bindings/number.lm2#L2087)

  c = a - b

  **Call shape [`mp_sub`](../../docs/core_catalog/bindings/number.lm2#L2087):**

  ```lm2
  number\bigint\libtommath\sub(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_sub.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub.c&lang=en#line-7)

  Source: [bn_mp_sub.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sub.c#L6) · [tommath.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L486)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_bd98e352b1f932dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sub_d`](../../docs/core_catalog/bindings/number.lm2#L1875)

  c = a - b

  **Call shape [`mp_sub_d`](../../docs/core_catalog/bindings/number.lm2#L1875):**

  ```lm2
  number\bigint\libtommath\sub_d(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_sub_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub_d.c&lang=en#line-7)

  Source: [bn_mp_sub_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sub_d.c#L6) · [tommath.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_7d7b4366cdb86145).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\submod`](../../docs/core_catalog/bindings/number.lm2#L1962)

  d = a - b (mod c)

  **Call shape [`mp_submod`](../../docs/core_catalog/bindings/number.lm2#L1962):**

  ```lm2
  number\bigint\libtommath\submod(input_a input_b input_c input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_submod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_submod.c&lang=en#line-7)

  Source: [bn_mp_submod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_submod.c#L6) · [tommath.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L532)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4840fb75a07decef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_div_2d`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_29a3ec7f5530c3d9)

  right shift with sign extension

  **Call form `mp_tc_div_2d`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-146)

  Source: [tommath.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L465) · [tommath.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_29a3ec7f5530c3d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\zero`](../../docs/core_catalog/bindings/number.lm2#L3093)

  set to zero

  **Call shape [`mp_zero`](../../docs/core_catalog/bindings/number.lm2#L3093):**

  ```lm2
  number\bigint\libtommath\zero(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_zero.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_zero.c&lang=en#line-7)

  Source: [bn_mp_zero.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_zero.c#L6) · [tommath.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L297)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_16fed40bb227fa14).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="family-rational-2"></a>
### Rational numbers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Input rational numbers; in `_int` forms, the second operand is an integer. |
| `c`, `r` | Arithmetic destination; `reduce` reduces `r` in place. |

- [`number\bigint\mp_rat_abs`](../../docs/core_catalog/bindings/number.lm2#L1222)

  Sets `c` to the absolute value of `a`.

  **Call shape [`mp_rat_abs`](../../docs/core_catalog/bindings/number.lm2#L1222):**

  ```lm2
  number\bigint\imath\mp_rat_abs(input_a input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-197)

  Source: [imrat.h:128](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L128) · [imrat.h:129](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f07f86521bc86108).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_abs](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L129)

- [`number\bigint\mp_rat_add`](../../docs/core_catalog/bindings/number.lm2#L1186)

  Sets `c` to the sum of `a` and `b`.

  **Call shape [`mp_rat_add`](../../docs/core_catalog/bindings/number.lm2#L1186):**

  ```lm2
  number\bigint\imath\mp_rat_add(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-239)

  Source: [imrat.h:138](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L138) · [imrat.h:139](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c4eb05351ba24690).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_add](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L139)

- [`number\bigint\mp_rat_add_int`](../../docs/core_catalog/bindings/number.lm2#L436)

  Sets `c` to the sum of `a` and integer `b`.

  **Call shape [`mp_rat_add_int`](../../docs/core_catalog/bindings/number.lm2#L436):**

  ```lm2
  number\bigint\imath\mp_rat_add_int(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-291)

  Source: [imrat.h:151](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L151) · [imrat.h:152](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b23fb5c0f7f1da01).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_add_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L152)

- [`number\bigint\mp_rat_div`](../../docs/core_catalog/bindings/number.lm2#L1194)

  Sets `c` to the ratio `a / b` if that ratio is defined. It returns `MP_UNDEF` if `b` is zero.

  **Call shape [`mp_rat_div`](../../docs/core_catalog/bindings/number.lm2#L1194):**

  ```lm2
  number\bigint\imath\mp_rat_div(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-263)

  Source: [imrat.h:147](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L147) · [imrat.h:149](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_2b90c0fcb939a8b5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_div](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L149)

- [`number\bigint\mp_rat_div_int`](../../docs/core_catalog/bindings/number.lm2#L444)

  Sets `c` to the ratio `a / b` if that ratio is defined. It returns `MP_UNDEF` if `b` is zero.

  **Call shape [`mp_rat_div_int`](../../docs/core_catalog/bindings/number.lm2#L444):**

  ```lm2
  number\bigint\imath\mp_rat_div_int(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-324)

  Source: [imrat.h:160](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L160) · [imrat.h:162](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_7756f6525637e8ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_div_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L162)

- [`number\bigint\mp_rat_mul`](../../docs/core_catalog/bindings/number.lm2#L1202)

  Sets `c` to the product of `a` and `b`.

  **Call shape [`mp_rat_mul`](../../docs/core_catalog/bindings/number.lm2#L1202):**

  ```lm2
  number\bigint\imath\mp_rat_mul(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-247)

  Source: [imrat.h:144](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L144) · [imrat.h:145](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_a803704972e074a1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_mul](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L145)

- [`number\bigint\mp_rat_mul_int`](../../docs/core_catalog/bindings/number.lm2#L452)

  Sets `c` to the product of `a` and integer `b`.

  **Call shape [`mp_rat_mul_int`](../../docs/core_catalog/bindings/number.lm2#L452):**

  ```lm2
  number\bigint\imath\mp_rat_mul_int(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-311)

  Source: [imrat.h:157](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L157) · [imrat.h:158](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_9105874e25186fd0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_mul_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L158)

- [`number\bigint\mp_rat_neg`](../../docs/core_catalog/bindings/number.lm2#L1237)

  Sets `c` to the absolute value of `a`.

  **Call shape [`mp_rat_neg`](../../docs/core_catalog/bindings/number.lm2#L1237):**

  ```lm2
  number\bigint\imath\mp_rat_neg(input_a input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-208)

  Source: [imrat.h:131](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L131) · [imrat.h:132](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_00a85e93572b2406).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_neg](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L132)

- [`number\bigint\mp_rat_recip`](../../docs/core_catalog/bindings/number.lm2#L1244)

  Sets `c` to the reciprocal of `a` if the reciprocal is defined. It returns `MP_UNDEF` if `a` is zero.

  **Call shape [`mp_rat_recip`](../../docs/core_catalog/bindings/number.lm2#L1244):**

  ```lm2
  number\bigint\imath\mp_rat_recip(input_a input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-219)

  Source: [imrat.h:134](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L134) · [imrat.h:136](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_093edffecb5608ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_recip](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L136)

- [`number\bigint\mp_rat_sub`](../../docs/core_catalog/bindings/number.lm2#L1210)

  Sets `c` to the difference of `a` less `b`.

  **Call shape [`mp_rat_sub`](../../docs/core_catalog/bindings/number.lm2#L1210):**

  ```lm2
  number\bigint\imath\mp_rat_sub(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-243)

  Source: [imrat.h:141](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L141) · [imrat.h:142](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_9c2acb0d119e956d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_sub](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L142)

- [`number\bigint\mp_rat_sub_int`](../../docs/core_catalog/bindings/number.lm2#L460)

  Sets `c` to the difference of `a` less integer `b`.

  **Call shape [`mp_rat_sub_int`](../../docs/core_catalog/bindings/number.lm2#L460):**

  ```lm2
  number\bigint\imath\mp_rat_sub_int(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-301)

  Source: [imrat.h:154](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L154) · [imrat.h:155](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_46f5bce4b1b8dd63).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_sub_int](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L155)

- [`number\bigint\mp_rat_zero`](../../docs/core_catalog/bindings/number.lm2#L1341)

  Sets `r` to zero. The allocated storage of `r` is not changed.

  **Call shape [`mp_rat_zero`](../../docs/core_catalog/bindings/number.lm2#L1341):**

  ```lm2
  number\bigint\imath\mp_rat_zero(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-192)

  Source: [imrat.h:125](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L125) · [imrat.h:126](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6b770423b24a6e73).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_zero](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L126)

<a id="purpose-bits"></a>
## Bit operations and shifts

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Integer bitwise operands; in shift forms, `b` gives the bit count. |
| `c`, `z` | Destination; operations without a separate destination modify the supplied number. |

- [`number\bigint\and`](../../docs/core_catalog/bindings/number.lm2#L2023)

  two complement and

  **Call shape [`mp_and`](../../docs/core_catalog/bindings/number.lm2#L2023):**

  ```lm2
  number\bigint\libtommath\and(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_and.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_and.c&lang=en#line-7)

  Source: [bn_mp_and.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_and.c#L6) · [tommath.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a961e3c61cc8ca81).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cnt_lsb`](../../docs/core_catalog/bindings/number.lm2#L2911)

  Counts the number of lsbs which are zero before the first zero bit

  **Call shape [`mp_cnt_lsb`](../../docs/core_catalog/bindings/number.lm2#L2911):**

  ```lm2
  number\bigint\libtommath\cnt_lsb(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_cnt_lsb.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cnt_lsb.c&lang=en#line-11)

  Source: [bn_mp_cnt_lsb.c:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cnt_lsb.c#L10) · [tommath.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9670897f3a7aa1e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\complement`](../../docs/core_catalog/bindings/number.lm2#L2239)

  b = ~a (bitwise not, two complement)

  **Call shape [`mp_complement`](../../docs/core_catalog/bindings/number.lm2#L2239):**

  ```lm2
  number\bigint\libtommath\complement(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_complement.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_complement.c&lang=en#line-7)

  Source: [bn_mp_complement.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_complement.c#L6) · [tommath.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_43aee53d3bdb5673).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\count_bits`](../../docs/core_catalog/bindings/number.lm2#L2917)

  ---> radix conversion <---

  **Call shape [`mp_count_bits`](../../docs/core_catalog/bindings/number.lm2#L2917):**

  ```lm2
  number\bigint\libtommath\count_bits(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_count_bits.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_count_bits.c&lang=en#line-7)

  Source: [bn_mp_count_bits.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_count_bits.c#L6) · [tommath.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L730)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4bbad46bb4a08c8e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_count_bits`](../../docs/core_catalog/bindings/number.lm2#L1081)

  Returns the number of significant bits in `z`.

  **Call shape [`mp_int_count_bits`](../../docs/core_catalog/bindings/number.lm2#L1081):**

  ```lm2
  number\bigint\imath\mp_int_count_bits(input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1524)

  Source: [imath.h:368](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L368) · [imath.h:369](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_4035b2b0b90684c3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_count_bits](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L369)

- [`number\bigint\lshd`](../../docs/core_catalog/bindings/number.lm2#L2433)

  left shift by "b" digits

  **Call shape [`mp_lshd`](../../docs/core_catalog/bindings/number.lm2#L2433):**

  ```lm2
  number\bigint\libtommath\lshd(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_lshd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lshd.c&lang=en#line-7)

  Source: [bn_mp_lshd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_lshd.c#L6) · [tommath.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b09432b6bd8cbebd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\or`](../../docs/core_catalog/bindings/number.lm2#L2071)

  two complement or

  **Call shape [`mp_or`](../../docs/core_catalog/bindings/number.lm2#L2071):**

  ```lm2
  number\bigint\libtommath\or(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_or.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_or.c&lang=en#line-7)

  Source: [bn_mp_or.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_or.c#L6) · [tommath.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3681e4c001570eff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\rshd`](../../docs/core_catalog/bindings/number.lm2#L2451)

  right shift by "b" digits

  **Call shape [`mp_rshd`](../../docs/core_catalog/bindings/number.lm2#L2451):**

  ```lm2
  number\bigint\libtommath\rshd(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_rshd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rshd.c&lang=en#line-7)

  Source: [bn_mp_rshd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_rshd.c#L6) · [tommath.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_ec89ea52dda71902).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_and`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2b330026a0a322c8)

  c = a AND b (two complement)

  **Call form `mp_tc_and`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-128)

  Source: [tommath.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L458) · [tommath.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2b330026a0a322c8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_or`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9b41d7077a18fb99)

  c = a OR b (two complement)

  **Call form `mp_tc_or`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-134)

  Source: [tommath.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L454) · [tommath.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9b41d7077a18fb99).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_xor`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_daec448a93946ab0)

  c = a XOR b (two complement)

  **Call form `mp_tc_xor`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-140)

  Source: [tommath.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L450) · [tommath.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L451)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_daec448a93946ab0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\xor`](../../docs/core_catalog/bindings/number.lm2#L2095)

  two complement xor

  **Call shape [`mp_xor`](../../docs/core_catalog/bindings/number.lm2#L2095):**

  ```lm2
  number\bigint\libtommath\xor(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_xor.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_xor.c&lang=en#line-7)

  Source: [bn_mp_xor.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_xor.c#L6) · [tommath.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2a44efa7e77c9700).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="purpose-rounding"></a>
## Rounding and precision

**Arguments:** `ndigits` — Machine-digit count specifying the default storage capacity for newly created imath numbers.

- [`number\bigint\mp_int_default_precision`](../../docs/core_catalog/bindings/number.lm2#L1405)

  Sets the default number of digits allocated to an `mp_int` constructed by `mp_int_init_size()` with `prec == 0`. Allocations are rounded up to multiples of this value. `MP_DEFAULT_PREC` is the default value. Requires `ndigits > 0`.

  **Call shape [`mp_int_default_precision`](../../docs/core_catalog/bindings/number.lm2#L1405):**

  ```lm2
  number\bigint\imath\mp_int_default_precision(input_ndigits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-158)

  Source: [imath.h:90](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L90) · [imath.h:94](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c4a5d88c5d657b33).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_default_precision](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L94)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `base` | Base and exponent, or the root degree. |
| `c`, `ret` | Result destination. |
| `fast` | Selects the accelerated algorithm in the form accepting this parameter. |

- [`number\bigint\op_2expt`](../../docs/core_catalog/bindings/number.lm2#L2440)

  computes a = 2**b

  **Call shape [`mp_2expt`](../../docs/core_catalog/bindings/number.lm2#L2440):**

  ```lm2
  number\bigint\libtommath\op_2expt(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_2expt.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_2expt.c&lang=en#line-11)

  Source: [bn_mp_2expt.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_2expt.c#L6) · [tommath.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_7bf0305c58d102b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_d`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e51991dbf753d87d)

  **Call form `mp_expt_d`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-244)

  Source: [tommath.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L560)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e51991dbf753d87d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_d_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_faa180432200c00b)

  **Call form `mp_expt_d_ex`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-234)

  Source: [tommath.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L561) · [bn_deprecated.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_deprecated.c#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_faa180432200c00b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_n`](../../docs/core_catalog/bindings/number.lm2#L1767)

  c = a**b

  **Call shape [`mp_expt_n`](../../docs/core_catalog/bindings/number.lm2#L1767):**

  ```lm2
  number\bigint\libtommath\expt_n(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_expt_n.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_expt_n.c&lang=en#line-7)

  Source: [bn_mp_expt_n.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_expt_n.c#L6) · [tommath.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L557)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a780d15b3d001aeb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e96d4cc438076720)

  **Call form `mp_expt_u32`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-253)

  Source: [tommath.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L559)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e96d4cc438076720).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_expt`](../../docs/core_catalog/bindings/number.lm2#L195)

  Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE` if `b < 0`.

  **Call shape [`mp_int_expt`](../../docs/core_catalog/bindings/number.lm2#L195):**

  ```lm2
  number\bigint\imath\mp_int_expt(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-865)

  Source: [imath.h:213](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L213) · [imath.h:215](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L215)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f662a9524940e68c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_expt](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L215)

- [`number\bigint\mp_int_expt_full`](../../docs/core_catalog/bindings/number.lm2#L851)

  Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE`) if `b < 0`.

  **Call shape [`mp_int_expt_full`](../../docs/core_catalog/bindings/number.lm2#L851):**

  ```lm2
  number\bigint\imath\mp_int_expt_full(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-913)

  Source: [imath.h:221](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L221) · [imath.h:223](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c1beb035c3b8a404).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_expt_full](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L223)

- [`number\bigint\mp_int_expt_value`](../../docs/core_catalog/bindings/number.lm2#L737)

  Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE` if `b < 0`.

  **Call shape [`mp_int_expt_value`](../../docs/core_catalog/bindings/number.lm2#L737):**

  ```lm2
  number\bigint\imath\mp_int_expt_value(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-889)

  Source: [imath.h:217](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L217) · [imath.h:219](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_3797a1aa9e1d36b9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_expt_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L219)

- [`number\bigint\mp_int_root`](../../docs/core_catalog/bindings/number.lm2#L204)

  Sets `c` to the greatest integer not less than the `b`th root of `a`, using Newton's root-finding algorithm. It returns `MP_UNDEF` if `a < 0` and `b` is even.

  **Call shape [`mp_int_root`](../../docs/core_catalog/bindings/number.lm2#L204):**

  ```lm2
  number\bigint\imath\mp_int_root(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1310)

  Source: [imath.c:1306](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1306) · [imath.h:304](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d4756115fe9df6f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_root](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L307)

- [`number\bigint\mp_int_sqrt`](../../docs/core_catalog/bindings/number.lm2#L978)

  Sets `c` to the greatest integer not less than the square root of `a`. This is a special case of `mp_int_root()`.

  **Call shape [`mp_int_sqrt`](../../docs/core_catalog/bindings/number.lm2#L978):**

  ```lm2
  number\bigint\imath\mp_int_sqrt(input_a input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [imath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-312)

  Source: [imath.h:309](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L309) · [imath.h:312](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_329d8178587c8d73).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_sqrt](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L312)

- [`number\bigint\log_n`](../../docs/core_catalog/bindings/number.lm2#L1721)

  Integer logarithm to integer base

  **Call shape [`mp_log_n`](../../docs/core_catalog/bindings/number.lm2#L1721):**

  ```lm2
  number\bigint\libtommath\log_n(input_a input_base input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_log_n.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_log_n.c&lang=en#line-6)

  Source: [tommath.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L553) · [tommath.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d5b4081c9fd2e24d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\log_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_77d4ecf2485fd4db)

  **Call form `mp_log_u32`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-221)

  Source: [tommath.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L555)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_77d4ecf2485fd4db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\n_root`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d91ded948cc87e45)

  **Call form `mp_n_root`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-272)

  Source: [tommath.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d91ded948cc87e45).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\n_root_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c0e5e0c8808e062d)

  **Call form `mp_n_root_ex`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-262)

  Source: [tommath.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L570) · [bn_deprecated.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_deprecated.c#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c0e5e0c8808e062d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_rat_expt`](../../docs/core_catalog/bindings/number.lm2#L642)

  Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE` if `b < 0`.

  **Call shape [`mp_rat_expt`](../../docs/core_catalog/bindings/number.lm2#L642):**

  ```lm2
  number\bigint\imath\mp_rat_expt(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-340)

  Source: [imrat.h:164](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L164) · [imrat.h:166](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6f728d6bf0d2ed23).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_expt](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L166)

- [`number\bigint\root_n`](../../docs/core_catalog/bindings/number.lm2#L1791)

  finds one of the b'th root of a, such that |c|**b <= |a|

  **Call shape [`mp_root_n`](../../docs/core_catalog/bindings/number.lm2#L1791):**

  ```lm2
  number\bigint\libtommath\root_n(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_root_n.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_root_n.c&lang=en#line-15)

  Source: [bn_mp_root_n.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_root_n.c#L6) · [tommath.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_30716cd3a5c41069).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\root_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0b572148d32896ad)

  **Call form `mp_root_u32`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-281)

  Source: [tommath.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L568)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0b572148d32896ad).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqrt`](../../docs/core_catalog/bindings/number.lm2#L2298)

  special sqrt algo

  **Call shape [`mp_sqrt`](../../docs/core_catalog/bindings/number.lm2#L2298):**

  ```lm2
  number\bigint\libtommath\sqrt(input_arg input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_sqrt.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrt.c&lang=en#line-7)

  Source: [bn_mp_sqrt.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrt.c#L6) · [tommath.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L572)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3961f3d228006c26).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="purpose-number-theory"></a>
## Divisibility, primes and combinatorics

This section covers GCD, inverses and modular arithmetic, primality testing and parameters for probabilistic tests. The modulus and round count are explicit where required by the method.


<a id="family-integers-3"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `n`, `m` | Integer operands; `n`/`m` in modular operations specify the modulus. |
| `c`, `d`, `result`, `x` | Destinations for the computed number, auxiliary coefficients or primality result, as specified by the function. |
| `t`, `size`, `flags` | Primality-test rounds, requested bit width and properties of a generated prime. |
| `mu`, `rho` | Precomputed Barrett/Montgomery reduction coefficients. |

- [`number\bigint\dr_is_modulus`](../../docs/core_catalog/bindings/number.lm2#L2957)

  returns 1 if a is a valid DR modulus

  **Call shape [`mp_dr_is_modulus`](../../docs/core_catalog/bindings/number.lm2#L2957):**

  ```lm2
  number\bigint\libtommath\dr_is_modulus(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_dr_is_modulus.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_is_modulus.c&lang=en#line-7)

  Source: [bn_mp_dr_is_modulus.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_is_modulus.c#L6) · [tommath.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L608)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1fcb3bc6774ec982).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\dr_reduce`](../../docs/core_catalog/bindings/number.lm2#L2658)

  reduces a modulo n using the Diminished Radix method

  **Call shape [`mp_dr_reduce`](../../docs/core_catalog/bindings/number.lm2#L2658):**

  ```lm2
  number\bigint\libtommath\dr_reduce(input_x input_n input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_dr_reduce.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_reduce.c&lang=en#line-20)

  Source: [bn_mp_dr_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_reduce.c#L6) · [tommath.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9978f7ce57f85710).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\dr_setup`](../../docs/core_catalog/bindings/number.lm2#L2207)

  sets the value of "d" required for mp_dr_reduce

  **Call shape [`mp_dr_setup`](../../docs/core_catalog/bindings/number.lm2#L2207):**

  ```lm2
  number\bigint\libtommath\dr_setup(input_a input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_dr_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_setup.c&lang=en#line-7)

  Source: [bn_mp_dr_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_setup.c#L6) · [tommath.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L611)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9ad190ad064b1d0c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\exptmod`](../../docs/core_catalog/bindings/number.lm2#L1928)

  Y = G**X (mod P)

  **Call shape [`mp_exptmod`](../../docs/core_catalog/bindings/number.lm2#L1928):**

  ```lm2
  number\bigint\libtommath\exptmod(input_G input_X input_P input_Y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_exptmod.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exptmod.c&lang=en#line-11)

  Source: [bn_mp_exptmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exptmod.c#L6) · [tommath.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L635)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5d958ebb15a49453).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\exteuclid`](../../docs/core_catalog/bindings/number.lm2#L2145)

  produces value such that U1*a + U2*b = U3

  **Call shape [`mp_exteuclid`](../../docs/core_catalog/bindings/number.lm2#L2145):**

  ```lm2
  number\bigint\libtommath\exteuclid(input_a input_b input_U1 input_U2 input_U3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_exteuclid.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exteuclid.c&lang=en#line-9)

  Source: [bn_mp_exteuclid.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exteuclid.c#L6) · [tommath.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L547)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cf3d22fd7e46915b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\gcd`](../../docs/core_catalog/bindings/number.lm2#L2031)

  c = (a, b)

  **Call shape [`mp_gcd`](../../docs/core_catalog/bindings/number.lm2#L2031):**

  ```lm2
  number\bigint\libtommath\gcd(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_gcd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_gcd.c&lang=en#line-7)

  Source: [bn_mp_gcd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_gcd.c#L6) · [tommath.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L544)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_957948db98088987).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_divisible_value`](../../docs/core_catalog/bindings/number.lm2#L105)

  Reports whether `a` is divisible by `v`.

  **Call shape [`mp_int_divisible_value`](../../docs/core_catalog/bindings/number.lm2#L105):**

  ```lm2
  number\bigint\imath\mp_int_divisible_value(input_a input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1291)

  Source: [imath.h:248](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L248) · [imath.h:249](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_931e35ff38e82c55).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_divisible_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L249)

- [`number\bigint\mp_int_egcd`](../../docs/core_catalog/bindings/number.lm2#L902)

  Sets `c` to the greatest common divisor of `a` and `b`, and sets `x` and `y` to values satisfying Bezout's identity `gcd(a, b) = ax + by`.

  **Call shape [`mp_int_egcd`](../../docs/core_catalog/bindings/number.lm2#L902):**

  ```lm2
  number\bigint\imath\mp_int_egcd(input_a input_b input_c input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1175)

  Source: [imath.c:1171](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1171) · [imath.h:291](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_0cd46d6c9fb571c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_egcd](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L296)

- [`number\bigint\mp_int_exptmod`](../../docs/core_catalog/bindings/number.lm2#L919)

  Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`. It returns `MP_RANGE` if `b < 0` or `MP_UNDEF` if `m == 0`.

  **Call shape [`mp_int_exptmod`](../../docs/core_catalog/bindings/number.lm2#L919):**

  ```lm2
  number\bigint\imath\mp_int_exptmod(input_a input_b input_m input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1001)

  Source: [imath.h:255](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L255) · [imath.h:257](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_e364ac30c62b8c42).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_exptmod](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L257)

- [`number\bigint\mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/number.lm2#L722)

  Sets `c` to the value of `value` raised to the `b` power, modulo `m`. It returns `MP_RANGE` if `b < 0` or `MP_UNDEF` if `m == 0`.

  **Call shape [`mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/number.lm2#L722):**

  ```lm2
  number\bigint\imath\mp_int_exptmod_bvalue(input_value input_b input_m input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1039)

  Source: [imath.h:263](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L263) · [imath.h:265](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b2ba632e27016e7a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_exptmod_bvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L265)

- [`number\bigint\mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/number.lm2#L240)

  Sets `c` to the value of `a` raised to the `value` power, modulo `m`. It returns `MP_RANGE` if `value < 0` or `MP_UNDEF` if `m == 0`.

  **Call shape [`mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/number.lm2#L240):**

  ```lm2
  number\bigint\imath\mp_int_exptmod_evalue(input_a input_value input_m input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1030)

  Source: [imath.h:259](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L259) · [imath.h:261](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_1310bc4b8815a33e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_exptmod_evalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L261)

- [`number\bigint\mp_int_exptmod_known`](../../docs/core_catalog/bindings/number.lm2#L809)

  Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`, given a precomputed reduction constant `mu` defined for Barrett's modular reduction algorithm.

  **Call shape [`mp_int_exptmod_known`](../../docs/core_catalog/bindings/number.lm2#L809):**

  ```lm2
  number\bigint\imath\mp_int_exptmod_known(input_a input_b input_m input_mu input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1048)

  Source: [imath.h:267](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L267) · [imath.h:272](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_fea09f096e2b1d49).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_exptmod_known](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L272)

- [`number\bigint\mp_int_gcd`](../../docs/core_catalog/bindings/number.lm2#L859)

  Sets `c` to the greatest common divisor of `a` and `b`.

  **Call shape [`mp_int_gcd`](../../docs/core_catalog/bindings/number.lm2#L859):**

  ```lm2
  number\bigint\imath\mp_int_gcd(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1114)

  Source: [imath.c:1113](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.c#L1113) · [imath.h:285](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f23ac49ce2bca728).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_gcd](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L289)

- [`number\bigint\mp_int_invmod`](../../docs/core_catalog/bindings/number.lm2#L1004)

  Sets `c` to the multiplicative inverse of `a` modulo `m`, if it exists. The least non-negative representative of the congruence class is computed.

  **Call shape [`mp_int_invmod`](../../docs/core_catalog/bindings/number.lm2#L1004):**

  ```lm2
  number\bigint\imath\mp_int_invmod(input_a input_m input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1082)

  Source: [imath.h:278](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L278) · [imath.h:283](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_bfef9b59978f030f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular multiplicative inverse](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_invmod](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L283)

- [`number\bigint\mp_int_lcm`](../../docs/core_catalog/bindings/number.lm2#L867)

  Sets `c` to the least common multiple of `a` and `b`.

  **Call shape [`mp_int_lcm`](../../docs/core_catalog/bindings/number.lm2#L867):**

  ```lm2
  number\bigint\imath\mp_int_lcm(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1272)

  Source: [imath.h:298](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L298) · [imath.h:302](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_24fc9dc031de6058).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_lcm](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L302)

- [`number\bigint\mp_int_redux_const`](../../docs/core_catalog/bindings/number.lm2#L1026)

  Sets `c` to the reduction constant for Barrett reduction by modulus `m`. Requires that `c` and `m` point to distinct locations.

  **Call shape [`mp_int_redux_const`](../../docs/core_catalog/bindings/number.lm2#L1026):**

  ```lm2
  number\bigint\imath\mp_int_redux_const(input_m input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1076)

  Source: [imath.h:274](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L274) · [imath.h:276](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_9bfc475f99818b9b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_redux_const](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L276)

- [`number\bigint\invmod`](../../docs/core_catalog/bindings/number.lm2#L2039)

  c = 1/a (mod b)

  **Call shape [`mp_invmod`](../../docs/core_catalog/bindings/number.lm2#L2039):**

  ```lm2
  number\bigint\libtommath\invmod(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_invmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_invmod.c&lang=en#line-7)

  Source: [bn_mp_invmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_invmod.c#L6) · [tommath.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2c63e5d25bbf9a8d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular multiplicative inverse](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\jacobi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_07e0ef36e514c2ef)

  computes the jacobi c = (a | n) (or Legendre if b is prime)

  **Call form `mp_jacobi`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-16)

  Source: [tommath.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L581) · [tommath.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L582)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_07e0ef36e514c2ef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\kronecker`](../../docs/core_catalog/bindings/number.lm2#L1977)

  computes the Kronecker symbol c = (a | p) (like jacobi() but with {a,p} in Z

  **Call shape [`mp_kronecker`](../../docs/core_catalog/bindings/number.lm2#L1977):**

  ```lm2
  number\bigint\libtommath\kronecker(input_a input_p input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_kronecker.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_kronecker.c&lang=en#line-20)

  Source: [bn_mp_kronecker.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_kronecker.c#L7) · [tommath.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L584)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fad1032de6d70a03).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\lcm`](../../docs/core_catalog/bindings/number.lm2#L2047)

  c = [a, b] or (a*b)/(a, b)

  **Call shape [`mp_lcm`](../../docs/core_catalog/bindings/number.lm2#L2047):**

  ```lm2
  number\bigint\libtommath\lcm(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_lcm.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lcm.c&lang=en#line-7)

  Source: [bn_mp_lcm.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_lcm.c#L6) · [tommath.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L550)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fb359c2124716241).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\montgomery_calc_normalization`](../../docs/core_catalog/bindings/number.lm2#L2608)

  computes a = B**n mod b without division or multiplication useful for normalizing numbers in a Montgomery system.

  **Call shape [`mp_montgomery_calc_normalization`](../../docs/core_catalog/bindings/number.lm2#L2608):**

  ```lm2
  number\bigint\libtommath\montgomery_calc_normalization(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_montgomery_calc_normalization.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_calc_normalization.c&lang=en#line-12)

  Source: [bn_mp_montgomery_calc_normalization.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_calc_normalization.c#L6) · [tommath.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L600)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_266cc35cff4714bc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\montgomery_reduce`](../../docs/core_catalog/bindings/number.lm2#L2644)

  computes x/R == x (mod N) via Montgomery Reduction

  **Call shape [`mp_montgomery_reduce`](../../docs/core_catalog/bindings/number.lm2#L2644):**

  ```lm2
  number\bigint\libtommath\montgomery_reduce(input_x input_n input_rho)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_montgomery_reduce.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_reduce.c&lang=en#line-7)

  Source: [bn_mp_montgomery_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_reduce.c#L6) · [tommath.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b5f6805170af69c2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\montgomery_setup`](../../docs/core_catalog/bindings/number.lm2#L2219)

  setups the montgomery reduction

  **Call shape [`mp_montgomery_setup`](../../docs/core_catalog/bindings/number.lm2#L2219):**

  ```lm2
  number\bigint\libtommath\montgomery_setup(input_n input_rho)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_montgomery_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_setup.c&lang=en#line-7)

  Source: [bn_mp_montgomery_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_setup.c#L6) · [tommath.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L597)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_049ed31fad62616e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_fermat`](../../docs/core_catalog/bindings/number.lm2#L1992)

  performs one Fermat test of "a" using base "b". Sets result to 0 if composite or 1 if probable prime

  **Call shape [`mp_prime_fermat`](../../docs/core_catalog/bindings/number.lm2#L1992):**

  ```lm2
  number\bigint\libtommath\prime_fermat(input_a input_b input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_prime_fermat.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_fermat.c&lang=en#line-14)

  Source: [bn_mp_prime_fermat.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_fermat.c#L6) · [tommath.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L654)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c0a71bb2daac7a72).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_frobenius_underwood`](../../docs/core_catalog/bindings/number.lm2#L2159)

  performs one Frobenius test of "a" as described by Paul Underwood. Sets result to 0 if composite or 1 if probable prime

  **Call shape [`mp_prime_frobenius_underwood`](../../docs/core_catalog/bindings/number.lm2#L2159):**

  ```lm2
  number\bigint\libtommath\prime_frobenius_underwood(input_N input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_prime_frobenius_underwood.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_frobenius_underwood.c&lang=en#line-26)

  Source: [bn_mp_prime_frobenius_underwood.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_frobenius_underwood.c#L13) · [tommath.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L674)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_78856e9a69c32405).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_is_divisible`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3643562065c28013)

  result=1 if a is divisible by one of the first PRIME_SIZE primes

  **Call form `mp_prime_is_divisible`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-215)

  Source: [tommath.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L651) · [tommath.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3643562065c28013).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_is_prime`](../../docs/core_catalog/bindings/number.lm2#L1752)

  performs t random rounds of Miller-Rabin on "a" additional to bases 2 and 3. Also performs an initial sieve of trial division. Determines if "a" is prime with probability of error no more than (1/4)**t. Both a strong Lucas-Selfridge to complete the BPSW test and a separate Frobenius test are available at compile time. With t<0 a deterministic test is run for primes up to 318665857834031151167461. With t<13 (abs(t)-13) additional tests with sequential small primes are run starting at 43. Is Fips 186.4 compliant if called with t as computed by mp_prime_rabin_miller_trials();

  **Call shape [`mp_prime_is_prime`](../../docs/core_catalog/bindings/number.lm2#L1752):**

  ```lm2
  number\bigint\libtommath\prime_is_prime(input_a input_t input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_prime_is_prime.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_is_prime.c&lang=en#line-17)

  Source: [tommath.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L679) · [tommath.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L693)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_641289b3554a64c4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_miller_rabin`](../../docs/core_catalog/bindings/number.lm2#L2000)

  performs one Miller-Rabin test of "a" using base "b". Sets result to 0 if composite or 1 if probable prime

  **Call shape [`mp_prime_miller_rabin`](../../docs/core_catalog/bindings/number.lm2#L2000):**

  ```lm2
  number\bigint\libtommath\prime_miller_rabin(input_a input_b input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_prime_miller_rabin.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_miller_rabin.c&lang=en#line-13)

  Source: [bn_mp_prime_miller_rabin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_miller_rabin.c#L6) · [tommath.h:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L659)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_016e56216d0bc901).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_next_prime`](../../docs/core_catalog/bindings/number.lm2#L2510)

  finds the next prime after the number "a" using "t" trials of Miller-Rabin.

  **Call shape [`mp_prime_next_prime`](../../docs/core_catalog/bindings/number.lm2#L2510):**

  ```lm2
  number\bigint\libtommath\prime_next_prime(input_a input_t input_bbs_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_prime_next_prime.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_next_prime.c&lang=en#line-11)

  Source: [bn_mp_prime_next_prime.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_next_prime.c#L6) · [tommath.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L695)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1b4d6b38da939111).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_rabin_miller_trials`](../../docs/core_catalog/bindings/number.lm2#L1667)

  This gives [for a given bit size] the number of trials required such that Miller-Rabin gives a prob of failure lower than 2^-96

  **LMX example:**

  ```lm2
  number\bigint\libtommath\prime_rabin_miller_trials(2048)
  ```

  Source-grounded example from the component help. Expected result: 6. Execution: NOT_RUN.

  **Call shape [`mp_prime_rabin_miller_trials`](../../docs/core_catalog/bindings/number.lm2#L1667):**

  ```lm2
  number\bigint\libtommath\prime_rabin_miller_trials(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_prime_rabin_miller_trials.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rabin_miller_trials.c&lang=en#line-32)

  Source: [bn_mp_prime_rabin_miller_trials.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_rabin_miller_trials.c#L31) · [tommath.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L664)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b86a2b9115a978ef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_rand`](../../docs/core_catalog/bindings/number.lm2#L2526)

  **Call shape [`mp_prime_rand`](../../docs/core_catalog/bindings/number.lm2#L2526):**

  ```lm2
  number\bigint\libtommath\prime_rand(input_a input_t input_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_prime_rand.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rand.c&lang=en#line-139)

  Source: [tommath.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L728)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0946b56af6bba175).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_random_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0363f1f66d54e477)

  makes a truly random prime of a given size (bits),

  **Call form `mp_prime_random_ex`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-28)

  Source: [tommath.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L713) · [tommath.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L726)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0363f1f66d54e477).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_strong_lucas_selfridge`](../../docs/core_catalog/bindings/number.lm2#L2171)

  performs one strong Lucas-Selfridge test of "a". Sets result to 0 if composite or 1 if probable prime

  **Call shape [`mp_prime_strong_lucas_selfridge`](../../docs/core_catalog/bindings/number.lm2#L2171):**

  ```lm2
  number\bigint\libtommath\prime_strong_lucas_selfridge(input_a input_result)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_prime_strong_lucas_selfridge.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_strong_lucas_selfridge.c&lang=en#line-57)

  Source: [tommath.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L669) · [tommath.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L672)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_97f5ed29ae1080d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce`](../../docs/core_catalog/bindings/number.lm2#L2687)

  Barrett Reduction, computes a (mod b) with a precomputed value c

  **Call shape [`mp_reduce`](../../docs/core_catalog/bindings/number.lm2#L2687):**

  ```lm2
  number\bigint\libtommath\reduce(input_x input_m input_mu)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_reduce.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce.c&lang=en#line-10)

  Source: [bn_mp_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce.c#L6) · [tommath.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L590)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5e685ac402914bfd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k`](../../docs/core_catalog/bindings/number.lm2#L2630)

  reduces a modulo b where b is of the form 2**p - k [0 <= a]

  **Call shape [`mp_reduce_2k`](../../docs/core_catalog/bindings/number.lm2#L2630):**

  ```lm2
  number\bigint\libtommath\reduce_2k(input_a input_n input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_reduce_2k.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k.c&lang=en#line-7)

  Source: [bn_mp_reduce_2k.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k.c#L6) · [tommath.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L623)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d8f07865e7540aba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2673)

  reduces a modulo b where b is of the form 2**p - k [0 <= a]

  **Call shape [`mp_reduce_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2673):**

  ```lm2
  number\bigint\libtommath\reduce_2k_l(input_a input_n input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_reduce_2k_l.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_l.c&lang=en#line-10)

  Source: [bn_mp_reduce_2k_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_l.c#L6) · [tommath.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L632)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a7c481b0834a2316).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k_setup`](../../docs/core_catalog/bindings/number.lm2#L2196)

  determines k value for 2k reduction

  **Call shape [`mp_reduce_2k_setup`](../../docs/core_catalog/bindings/number.lm2#L2196):**

  ```lm2
  number\bigint\libtommath\reduce_2k_setup(input_a input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_reduce_2k_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup.c&lang=en#line-7)

  Source: [bn_mp_reduce_2k_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_setup.c#L6) · [tommath.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L620)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_6feb6fffda545ecc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k_setup_l`](../../docs/core_catalog/bindings/number.lm2#L2286)

  determines k value for 2k reduction

  **Call shape [`mp_reduce_2k_setup_l`](../../docs/core_catalog/bindings/number.lm2#L2286):**

  ```lm2
  number\bigint\libtommath\reduce_2k_setup_l(input_a input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_reduce_2k_setup_l.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup_l.c&lang=en#line-7)

  Source: [bn_mp_reduce_2k_setup_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_setup_l.c#L6) · [tommath.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2870094ed61a8b14).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_is_2k`](../../docs/core_catalog/bindings/number.lm2#L2974)

  returns true if a can be reduced with mp_reduce_2k

  **Call shape [`mp_reduce_is_2k`](../../docs/core_catalog/bindings/number.lm2#L2974):**

  ```lm2
  number\bigint\libtommath\reduce_is_2k(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_reduce_is_2k.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k.c&lang=en#line-7)

  Source: [bn_mp_reduce_is_2k.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_is_2k.c#L6) · [tommath.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_f6114f046903487d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_is_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2980)

  returns true if a can be reduced with mp_reduce_2k_l

  **Call shape [`mp_reduce_is_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2980):**

  ```lm2
  number\bigint\libtommath\reduce_is_2k_l(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_reduce_is_2k_l.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k_l.c&lang=en#line-7)

  Source: [bn_mp_reduce_is_2k_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_is_2k_l.c#L6) · [tommath.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L626)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_ddf698368aa81c27).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_setup`](../../docs/core_catalog/bindings/number.lm2#L2615)

  used to setup the Barrett reduction for a given modulus b

  **Call shape [`mp_reduce_setup`](../../docs/core_catalog/bindings/number.lm2#L2615):**

  ```lm2
  number\bigint\libtommath\reduce_setup(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_reduce_setup.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_setup.c&lang=en#line-9)

  Source: [bn_mp_reduce_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_setup.c#L6) · [tommath.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L587)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cb1c0ff43043e897).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqrmod`](../../docs/core_catalog/bindings/number.lm2#L2079)

  c = a * a (mod b)

  **Call shape [`mp_sqrmod`](../../docs/core_catalog/bindings/number.lm2#L2079):**

  ```lm2
  number\bigint\libtommath\sqrmod(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_sqrmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrmod.c&lang=en#line-7)

  Source: [bn_mp_sqrmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrmod.c#L6) · [tommath.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L538)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0f563d79693cd2c7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqrtmod_prime`](../../docs/core_catalog/bindings/number.lm2#L2109)

  special sqrt (mod prime)

  **Call shape [`mp_sqrtmod_prime`](../../docs/core_catalog/bindings/number.lm2#L2109):**

  ```lm2
  number\bigint\libtommath\sqrtmod_prime(input_n input_prime input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_sqrtmod_prime.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrtmod_prime.c&lang=en#line-12)

  Source: [bn_mp_sqrtmod_prime.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrtmod_prime.c#L6) · [tommath.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_20dde80af74fdca1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="example-capi_b86a2b9115a978ef"></a>
#### Example: `number\bigint\prime_rabin_miller_trials`

Look up the recommended Miller-Rabin trial count for a 2048-bit input.

```lm2
Examples:
    usage:
        int: size 2048
        return: int
        run:
            return: number\bigint\prime_rabin_miller_trials(size)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_base_libtommath\Examples\usage\run()
```

The check expects the native result: `6`.

[LMX example](../../docs/core_catalog/bindings/base_libtommath.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/base_libtommath.help.lm2#L58)

Test execution status: `NOT_RUN`.

<a id="family-rational-3"></a>
### Rational numbers

**Arguments:** `r` — Rational number reduced in place to canonical form.

- [`number\bigint\mp_rat_reduce`](../../docs/core_catalog/bindings/number.lm2#L1299)

  Reduces `r` in-place to lowest terms and canonical form.

  **Call shape [`mp_rat_reduce`](../../docs/core_catalog/bindings/number.lm2#L1299):**

  ```lm2
  number\bigint\imath\mp_rat_reduce(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-74)

  Source: [imrat.h:65](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L65) · [imrat.h:69](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6729cd18774009a5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_reduce](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L69)

<a id="purpose-random"></a>
## Random numbers and distributions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `digits` | Random-integer destination and result size in machine digits. |
| `r`, `source` | Random-data source object/function selected by the particular form. |

- [`number\bigint\rand`](../../docs/core_catalog/bindings/number.lm2#L2402)

  makes a pseudo-random mp_int of a given size

  **Call shape [`mp_rand`](../../docs/core_catalog/bindings/number.lm2#L2402):**

  ```lm2
  number\bigint\libtommath\rand(input_a input_digits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_rand.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=en#line-13)

  Source: [tommath.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L425) · [tommath.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L426)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3214e93c519f4119).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\rand_digit`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5b82b6295ee2ce15)

  makes a pseudo-random small int of a given size

  **Call form `mp_rand_digit`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-34)

  Source: [tommath.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L427) · [tommath.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5b82b6295ee2ce15).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\rand_source`](../../docs/core_catalog/bindings/number.lm2#L2880)

  use custom random data source instead of source provided the platform

  **Call shape [`mp_rand_source`](../../docs/core_catalog/bindings/number.lm2#L2880):**

  ```lm2
  number\bigint\libtommath\rand_source(input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_rand.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=en#line-8)

  Source: [tommath.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L429) · [tommath.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_12ca1caf1f2a83a0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics


<a id="family-integers-4"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `z`, `Z`, `mp` | Number object to initialize, modify or release. |
| `old`, `b`, `c` | Copy source or the other number in a swap; swapping modifies both objects. |
| `size`, `prec` | Reserved capacity in machine digits, not decimal places. |
| `value`, `uvalue` | Initial signed or unsigned small integer. |

- [`number\bigint\MP_ALLOC`](../../docs/core_catalog/bindings/number.lm2#L776)

  **Call shape [`MP_ALLOC`](../../docs/core_catalog/bindings/number.lm2#L776):**

  ```lm2
  number\bigint\imath\MP_ALLOC(input_Z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [imath.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-67)

  Source: [imath.h:67](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L67) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_ceb94e7caef29233).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: MP_ALLOC](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L67)

- [`number\bigint\MP_DIGITS`](../../docs/core_catalog/bindings/number.lm2#L790)

  **Call shape [`MP_DIGITS`](../../docs/core_catalog/bindings/number.lm2#L790):**

  ```lm2
  number\bigint\imath\MP_DIGITS(input_Z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [imath.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-66)

  Source: [imath.h:66](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L66) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_cf43fab1583f7689).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: MP_DIGITS](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L66)

- [`number\bigint\MP_USED`](../../docs/core_catalog/bindings/number.lm2#L781)

  **Call shape [`MP_USED`](../../docs/core_catalog/bindings/number.lm2#L781):**

  ```lm2
  number\bigint\imath\MP_USED(input_Z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [imath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-68)

  Source: [imath.h:68](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L68) · [imath.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/imath/imath.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_8259ec6d432ff155).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: MP_USED](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L68)

- [`number\bigint\clear`](../../docs/core_catalog/bindings/number.lm2#L3087)

  free a bignum

  **Call shape [`mp_clear`](../../docs/core_catalog/bindings/number.lm2#L3087):**

  ```lm2
  number\bigint\libtommath\clear(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_clear.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear.c&lang=en#line-7)

  Source: [bn_mp_clear.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_clear.c#L6) · [tommath.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b2d0947fc601d6d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\clear_multi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b740e224d8a03aea)

  clear a null terminated series of arguments

  **Call form `mp_clear_multi`:** variadic arguments require a finite typed specialization

  **C implementation:** [bn_mp_clear_multi.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear_multi.c&lang=en#line-8)

  Source: [tommath.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L276) · [tommath.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b740e224d8a03aea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\copy`](../../docs/core_catalog/bindings/number.lm2#L2246)

  copy, b = a

  **Call shape [`mp_copy`](../../docs/core_catalog/bindings/number.lm2#L2246):**

  ```lm2
  number\bigint\libtommath\copy(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_copy.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_copy.c&lang=en#line-7)

  Source: [bn_mp_copy.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_copy.c#L6) · [tommath.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_f505c364daa01929).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\exch`](../../docs/core_catalog/bindings/number.lm2#L3104)

  exchange two ints

  **Call shape [`mp_exch`](../../docs/core_catalog/bindings/number.lm2#L3104):**

  ```lm2
  number\bigint\libtommath\exch(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_exch.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exch.c&lang=en#line-9)

  Source: [bn_mp_exch.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exch.c#L6) · [tommath.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_91fa7c0c1f9a25a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\grow`](../../docs/core_catalog/bindings/number.lm2#L2414)

  grow an int to a given size

  **Call shape [`mp_grow`](../../docs/core_catalog/bindings/number.lm2#L2414):**

  ```lm2
  number\bigint\libtommath\grow(input_a input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_grow.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_grow.c&lang=en#line-7)

  Source: [bn_mp_grow.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_grow.c#L6) · [tommath.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_07adb676375e08b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init`](../../docs/core_catalog/bindings/number.lm2#L3066)

  init a bignum

  **Call shape [`mp_init`](../../docs/core_catalog/bindings/number.lm2#L3066):**

  ```lm2
  number\bigint\libtommath\init(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_init.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init.c&lang=en#line-7)

  Source: [bn_mp_init.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init.c#L6) · [tommath.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cb2a6d9bbfc3fddf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_copy`](../../docs/core_catalog/bindings/number.lm2#L2600)

  inits and copies, a = b

  **Call shape [`mp_init_copy`](../../docs/core_catalog/bindings/number.lm2#L2600):**

  ```lm2
  number\bigint\libtommath\init_copy(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_init_copy.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_copy.c&lang=en#line-7)

  Source: [bn_mp_init_copy.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_copy.c#L6) · [tommath.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_53d36f2f4c60e9fb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_i32`](../../docs/core_catalog/bindings/number.lm2#L2463)

  **Call shape [`mp_init_i32`](../../docs/core_catalog/bindings/number.lm2#L2463):**

  ```lm2
  number\bigint\libtommath\init_i32(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_init_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i32.c&lang=en#line-6) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

  Source: [tommath.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L307)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_8a5a7cf8d76bf5f0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_i64`](../../docs/core_catalog/bindings/number.lm2#L2485)

  **Call shape [`mp_init_i64`](../../docs/core_catalog/bindings/number.lm2#L2485):**

  ```lm2
  number\bigint\libtommath\init_i64(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_init_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i64.c&lang=en#line-6) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

  Source: [tommath.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_91a9cbdd4e4e1854).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_l`](../../docs/core_catalog/bindings/number.lm2#L2553)

  **Call shape [`mp_init_l`](../../docs/core_catalog/bindings/number.lm2#L2553):**

  ```lm2
  number\bigint\libtommath\init_l(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_init_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_l.c&lang=en#line-6) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

  Source: [tommath.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_dc50ad3b4609725e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_599af3be7720a827)

  **Call form `mp_init_ll`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Macro-generated implementation:** [bn_deprecated.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-203) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

  Source: [tommath.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_599af3be7720a827).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_multi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d55bf0188cd67d83)

  init a null terminated series of arguments

  **Call form `mp_init_multi`:** variadic arguments require a finite typed specialization

  **C implementation:** [bn_mp_init_multi.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_multi.c&lang=en#line-8)

  Source: [tommath.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L273) · [tommath.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d55bf0188cd67d83).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_set`](../../docs/core_catalog/bindings/number.lm2#L2576)

  initialize and set a digit

  **Call shape [`mp_init_set`](../../docs/core_catalog/bindings/number.lm2#L2576):**

  ```lm2
  number\bigint\libtommath\init_set(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_init_set.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_set.c&lang=en#line-7)

  Source: [bn_mp_init_set.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_set.c#L6) · [tommath.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3db1938bde4a60f0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_set_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_31a7332a96b2a366)

  **Call form `mp_init_set_int`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-152)

  Source: [tommath.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_31a7332a96b2a366).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_size`](../../docs/core_catalog/bindings/number.lm2#L2421)

  init to a given number of digits

  **Call shape [`mp_init_size`](../../docs/core_catalog/bindings/number.lm2#L2421):**

  ```lm2
  number\bigint\libtommath\init_size(input_a input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_init_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_size.c&lang=en#line-7)

  Source: [bn_mp_init_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_size.c#L6) · [tommath.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e5ca473c67c58de4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_u32`](../../docs/core_catalog/bindings/number.lm2#L2722)

  **Call shape [`mp_init_u32`](../../docs/core_catalog/bindings/number.lm2#L2722):**

  ```lm2
  number\bigint\libtommath\init_u32(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_init_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u32.c&lang=en#line-6) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

  Source: [tommath.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_f47b19ba33c66943).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_u64`](../../docs/core_catalog/bindings/number.lm2#L2745)

  **Call shape [`mp_init_u64`](../../docs/core_catalog/bindings/number.lm2#L2745):**

  ```lm2
  number\bigint\libtommath\init_u64(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_init_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u64.c&lang=en#line-6) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

  Source: [tommath.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L322)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_63dfcf291fca99f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_ul`](../../docs/core_catalog/bindings/number.lm2#L2768)

  **Call shape [`mp_init_ul`](../../docs/core_catalog/bindings/number.lm2#L2768):**

  ```lm2
  number\bigint\libtommath\init_ul(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [bn_mp_init_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_ul.c&lang=en#line-6) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

  Source: [tommath.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_dfffac776edb1703).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c355d766de326d31)

  **Call form `mp_init_ull`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Macro-generated implementation:** [bn_deprecated.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-209) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

  Source: [tommath.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c355d766de326d31).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_alloc`](../../docs/core_catalog/bindings/number.lm2#L1443)

  Allocates a fresh zero-valued `mpz_t` on the heap, returning NULL in case of error. The only possible error is out-of-memory.

  **Call shape [`mp_int_alloc`](../../docs/core_catalog/bindings/number.lm2#L1443):**

  ```lm2
  number\bigint\imath\mp_int_alloc()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [imath.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-338)

  Source: [imath.h:117](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L117) · [imath.h:119](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_5d2ffadd6783e2b3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_alloc](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L119)

- [`number\bigint\mp_int_clear`](../../docs/core_catalog/bindings/number.lm2#L1112)

  Releases the storage used by `z`.

  **Call shape [`mp_int_clear`](../../docs/core_catalog/bindings/number.lm2#L1112):**

  ```lm2
  number\bigint\imath\mp_int_clear(input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-419)

  Source: [imath.h:142](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L142) · [imath.h:143](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f6555e5f00705415).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_clear](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L143)

- [`number\bigint\mp_int_copy`](../../docs/core_catalog/bindings/number.lm2#L956)

  Replaces the value of `c` with a copy of the value of `a`. No new memory is allocated unless `a` has more significant digits than `c` has allocated.

  **Call shape [`mp_int_copy`](../../docs/core_catalog/bindings/number.lm2#L956):**

  ```lm2
  number\bigint\imath\mp_int_copy(input_a input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-436)

  Source: [imath.h:149](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L149) · [imath.h:151](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d243b2a5a275e3e0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L151)

- [`number\bigint\mp_int_free`](../../docs/core_catalog/bindings/number.lm2#L1119)

  Releases the storage used by `z` and also `z` itself. This should only be used for `z` allocated by `mp_int_alloc()`.

  **Call shape [`mp_int_free`](../../docs/core_catalog/bindings/number.lm2#L1119):**

  ```lm2
  number\bigint\imath\mp_int_free(input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-429)

  Source: [imath.h:145](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L145) · [imath.h:147](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_1c6d156e5ad62687).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_free](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L147)

- [`number\bigint\mp_int_init`](../../docs/core_catalog/bindings/number.lm2#L1065)

  Initializes `z` with 1-digit precision and sets it to zero. This function cannot fail unless `z == NULL`.

  **Call shape [`mp_int_init`](../../docs/core_catalog/bindings/number.lm2#L1065):**

  ```lm2
  number\bigint\imath\mp_int_init(input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-326)

  Source: [imath.h:113](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L113) · [imath.h:115](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_9cd02ab70e1ad721).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_init](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L115)

- [`number\bigint\mp_int_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1039)

  Initializes `z` to be a copy of an already-initialized value in `old`. The new copy does not share storage with the original.

  **Call shape [`mp_int_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1039):**

  ```lm2
  number\bigint\imath\mp_int_init_copy(input_z input_old)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-368)

  Source: [imath.h:126](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L126) · [imath.h:128](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_70ec603aec211b81).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_init_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L128)

- [`number\bigint\mp_int_init_size`](../../docs/core_catalog/bindings/number.lm2#L25)

  Initializes `z` with at least `prec` digits of storage, and sets it to zero. If `prec` is zero, the default precision is used. In either case the size is rounded up to the nearest multiple of the word size.

  **Call shape [`mp_int_init_size`](../../docs/core_catalog/bindings/number.lm2#L25):**

  ```lm2
  number\bigint\imath\mp_int_init_size(input_z input_prec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-346)

  Source: [imath.h:121](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L121) · [imath.h:124](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_59bd4bcdd34f3bda).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_init_size](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L124)

- [`number\bigint\mp_int_init_uvalue`](../../docs/core_catalog/bindings/number.lm2#L298)

  Initializes `z` to the specified unsigned `value` at default precision.

  **Call shape [`mp_int_init_uvalue`](../../docs/core_catalog/bindings/number.lm2#L298):**

  ```lm2
  number\bigint\imath\mp_int_init_uvalue(input_z input_uvalue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-395)

  Source: [imath.h:133](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L133) · [imath.h:134](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_5508fc498619a890).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_init_uvalue](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L134)

- [`number\bigint\mp_int_init_value`](../../docs/core_catalog/bindings/number.lm2#L117)

  Initializes `z` to the specified signed `value` at default precision.

  **Call shape [`mp_int_init_value`](../../docs/core_catalog/bindings/number.lm2#L117):**

  ```lm2
  number\bigint\imath\mp_int_init_value(input_z input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-387)

  Source: [imath.h:130](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L130) · [imath.h:131](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b56e9ea04452b660).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_init_value](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L131)

- [`number\bigint\mp_int_swap`](../../docs/core_catalog/bindings/number.lm2#L989)

  Swaps the values and storage between `a` and `c`.

  **Call shape [`mp_int_swap`](../../docs/core_catalog/bindings/number.lm2#L989):**

  ```lm2
  number\bigint\imath\mp_int_swap(input_a input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imath.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-456)

  Source: [imath.h:153](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L153) · [imath.h:154](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_eb88df08dc4c6244).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_int_swap](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imath.h#L154)

- [`number\bigint\radix_size`](../../docs/core_catalog/bindings/number.lm2#L1735)

  returns size of ASCII representation

  **Call shape [`mp_radix_size`](../../docs/core_catalog/bindings/number.lm2#L1735):**

  ```lm2
  number\bigint\libtommath\radix_size(input_a input_radix input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_radix_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_radix_size.c&lang=en#line-7)

  Source: [bn_mp_radix_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_radix_size.c#L6) · [tommath.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L756)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_ec510dbc03221436).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sbin_size`](../../docs/core_catalog/bindings/number.lm2#L2990)

  get the size for an signed equivalent

  **Call shape [`mp_sbin_size`](../../docs/core_catalog/bindings/number.lm2#L2990):**

  ```lm2
  number\bigint\libtommath\sbin_size(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_sbin_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sbin_size.c&lang=en#line-7)

  Source: [bn_mp_sbin_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sbin_size.c#L6) · [tommath.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L748)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_64f7b3ffed7be063).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\shrink`](../../docs/core_catalog/bindings/number.lm2#L3072)

  shrink ram required for a bignum

  **Call shape [`mp_shrink`](../../docs/core_catalog/bindings/number.lm2#L3072):**

  ```lm2
  number\bigint\libtommath\shrink(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_shrink.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_shrink.c&lang=en#line-7)

  Source: [bn_mp_shrink.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_shrink.c#L6) · [tommath.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_f818a2efc282cd70).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\ubin_size`](../../docs/core_catalog/bindings/number.lm2#L2996)

  get the size for an unsigned equivalent

  **Call shape [`mp_ubin_size`](../../docs/core_catalog/bindings/number.lm2#L2996):**

  ```lm2
  number\bigint\libtommath\ubin_size(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bn_mp_ubin_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_ubin_size.c&lang=en#line-7)

  Source: [bn_mp_ubin_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_ubin_size.c#L6) · [tommath.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L744)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_626bb659695a1e30).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\unsigned_bin_size`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_191d70292c07264e)

  **Call form `mp_unsigned_bin_size`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-287)

  Source: [tommath.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L734)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_191d70292c07264e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="family-rational-4"></a>
### Rational numbers

| Arguments | Meaning and use |
| --- | --- |
| `r`, `a`, `c`, `old` | Rational number for memory management, copy source or two objects being swapped. |
| `n_prec`, `d_prec` | Reserved machine-digit counts for numerator and denominator. |

- [`number\bigint\mp_rat_alloc`](../../docs/core_catalog/bindings/number.lm2#L1453)

  Allocates a fresh zero-valued `mpq_t` on the heap, returning NULL in case of error. The only possible error is out-of-memory.

  **Call shape [`mp_rat_alloc`](../../docs/core_catalog/bindings/number.lm2#L1453):**

  ```lm2
  number\bigint\imath\mp_rat_alloc()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [imrat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-61)

  Source: [imrat.h:61](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L61) · [imrat.h:63](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6f86228b28f84d07).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_alloc](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L63)

- [`number\bigint\mp_rat_clear`](../../docs/core_catalog/bindings/number.lm2#L1328)

  Releases the storage used by `r`.

  **Call shape [`mp_rat_clear`](../../docs/core_catalog/bindings/number.lm2#L1328):**

  ```lm2
  number\bigint\imath\mp_rat_clear(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-154)

  Source: [imrat.h:98](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L98) · [imrat.h:99](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_30bff19178cfebf1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_clear](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L99)

- [`number\bigint\mp_rat_copy`](../../docs/core_catalog/bindings/number.lm2#L1230)

  Sets `c` to a copy of the value of `a`. No new memory is allocated unless a term of `a` has more significant digits than the corresponding term of `c` has allocated.

  **Call shape [`mp_rat_copy`](../../docs/core_catalog/bindings/number.lm2#L1230):**

  ```lm2
  number\bigint\imath\mp_rat_copy(input_a input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-181)

  Source: [imrat.h:120](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L120) · [imrat.h:123](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_7a4fc3b0b31d2e1c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L123)

- [`number\bigint\mp_rat_free`](../../docs/core_catalog/bindings/number.lm2#L1335)

  Releases the storage used by `r` and also `r` itself. This should only be used for `r` allocated by `mp_rat_alloc()`.

  **Call shape [`mp_rat_free`](../../docs/core_catalog/bindings/number.lm2#L1335):**

  ```lm2
  number\bigint\imath\mp_rat_free(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-159)

  Source: [imrat.h:101](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L101) · [imrat.h:103](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_3b6f7a46509d55ae).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_free](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L103)

- [`number\bigint\mp_rat_init`](../../docs/core_catalog/bindings/number.lm2#L1293)

  Initializes `r` with 1-digit precision and sets it to zero. This function cannot fail unless `r` is NULL.

  **Call shape [`mp_rat_init`](../../docs/core_catalog/bindings/number.lm2#L1293):**

  ```lm2
  number\bigint\imath\mp_rat_init(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-49)

  Source: [imrat.h:57](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L57) · [imrat.h:59](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_207f48dc405c5b5b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_init](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L59)

- [`number\bigint\mp_rat_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1257)

  Initializes `r` to be a copy of an already-initialized value in `old`. The new copy does not share storage with the original.

  **Call shape [`mp_rat_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1257):**

  ```lm2
  number\bigint\imath\mp_rat_init_copy(input_r input_old)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-90)

  Source: [imrat.h:78](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L78) · [imrat.h:80](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b8a62edcae53a666).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_init_copy](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L80)

- [`number\bigint\mp_rat_init_size`](../../docs/core_catalog/bindings/number.lm2#L570)

  Initializes `r` with at least `n_prec` digits of storage for the numerator and `d_prec` digits of storage for the denominator, and value zero.

  **Call shape [`mp_rat_init_size`](../../docs/core_catalog/bindings/number.lm2#L570):**

  ```lm2
  number\bigint\imath\mp_rat_init_size(input_r input_n_prec input_d_prec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [imrat.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-76)

  Source: [imrat.h:71](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L71) · [imrat.h:76](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_99022c396b0b89b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: imath: mp_rat_init_size](https://github.com/creachadair/imath/blob/b7271d04621449a07355b9b7272335fd5030b0ae/imrat.h#L76)

[All operator groups](../operators.en.md)
