# Arbitrary-precision integers

Arbitrary-precision integers — the imath and LibTomMath libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\bigint`.

Arbitrary-precision integers and rationals have their own storage. Initialize inputs and destinations, perform conversion or arithmetic, then clear each created object. Text-buffer size depends on the selected radix.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LibTomMath | [Help](../../docs/core_catalog/bindings/base_libtommath.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libtommath.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L1776) | Arbitrary-precision signed integers with explicit initialization and cleanup. |
| imath | [Help](../../docs/core_catalog/bindings/numeric_extra_imath.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L13) | Arbitrary-precision integer and rational arithmetic with explicit native initialization and clearing. |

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

- [`number\bigint\MP_DENOM_P`](../../docs/core_catalog/bindings/number.lm2#L1275)

  Return a pointer to the denominator.

  **Call shape [`MP_DENOM_P`](../../docs/core_catalog/bindings/number.lm2#L1275):**

  ```lm2
  number\bigint\imath\MP_DENOM_P(input_Q)
  ```

  **Implementation in header:** [imrat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-47) · [LMX adapter: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269)

  Source: [imrat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-46) · [LMX adapter: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269) · [imrat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-47) · [LMX adapter: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6c029f92d5d97c0f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:47 (imath: MP_DENOM_P)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-47) · [LMX adapter: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269)

- [`number\bigint\MP_NUMER_P`](../../docs/core_catalog/bindings/number.lm2#L1281)

  Return a pointer to the numerator.

  **Call shape [`MP_NUMER_P`](../../docs/core_catalog/bindings/number.lm2#L1281):**

  ```lm2
  number\bigint\imath\MP_NUMER_P(input_Q)
  ```

  **Implementation in header:** [imrat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-44) · [LMX adapter: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269)

  Source: [imrat.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-43) · [LMX adapter: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269) · [imrat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-44) · [LMX adapter: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_2066ad8a01c5a038).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:44 (imath: MP_NUMER_P)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-44) · [LMX adapter: number.lm2:1269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1269)

- [`number\bigint\mp_rat_decimal_len`](../../docs/core_catalog/bindings/number.lm2#L633)

  Reports the length in bytes of the buffer needed to convert `r` using the `mp_rat_to_decimal()` function with the specified `radix` and `prec`. The buffer size estimate may slightly exceed the actual required capacity.

  **Call shape [`mp_rat_decimal_len`](../../docs/core_catalog/bindings/number.lm2#L633):**

  ```lm2
  number\bigint\imath\mp_rat_decimal_len(input_r input_radix input_prec)
  ```

  **C implementation:** [imrat.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-642)

  Source: [imrat.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-240) · [LMX adapter: number.lm2:622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-622) · [imrat.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-243) · [LMX adapter: number.lm2:622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-622)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_936f8596980e70a6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:243 (imath: mp_rat_decimal_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-243) · [LMX adapter: number.lm2:622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-622)

- [`number\bigint\mp_rat_decompose`](../../docs/core_catalog/bindings/number.lm2#L523)

  Sets `ipart` to the integer part of `r` and `fpart` to the difference of `r - ipart`. If `r < 0` then the signs of `ipart` and `fpart` will also be negative, unless they are zero.

  **Call shape [`mp_rat_decompose`](../../docs/core_catalog/bindings/number.lm2#L523):**

  ```lm2
  number\bigint\imath\mp_rat_decompose(input_r input_ipart input_fpart)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  At least one of `ipart` and `fpart` must be non-NULL.
  If `ipart` is NULL the integer part is discarded.
  If `fpart` is NULL, the fractional part is discarded.

  </details>

  **C implementation:** [imrat.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-359)

  Source: [imrat.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-168) · [LMX adapter: number.lm2:511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-511) · [imrat.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-175) · [LMX adapter: number.lm2:511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-511)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_895d13f9d2c85fec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:175 (imath: mp_rat_decompose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-175) · [LMX adapter: number.lm2:511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-511)

- [`number\bigint\mp_rat_denom`](../../docs/core_catalog/bindings/number.lm2#L438)

  Sets `z` to a copy of the denominator of `r`.

  **Call shape [`mp_rat_denom`](../../docs/core_catalog/bindings/number.lm2#L438):**

  ```lm2
  number\bigint\imath\mp_rat_denom(input_r input_z)
  ```

  **C implementation:** [imrat.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-173)

  Source: [imrat.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-111) · [LMX adapter: number.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429) · [imrat.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-112) · [LMX adapter: number.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b8554b551bafdefc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:112 (imath: mp_rat_denom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-112) · [LMX adapter: number.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429)

- [`number\bigint\mp_rat_denom_ref`](../../docs/core_catalog/bindings/number.lm2#L1406)

  Returns a pointer to the denominator of `r`.

  **Call shape [`mp_rat_denom_ref`](../../docs/core_catalog/bindings/number.lm2#L1406):**

  ```lm2
  number\bigint\imath\mp_rat_denom_ref(input_r)
  ```

  **C implementation:** [imrat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-177)

  Source: [imrat.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-114) · [LMX adapter: number.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400) · [imrat.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-115) · [LMX adapter: number.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_da4c46ca09d72adc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:115 (imath: mp_rat_denom_ref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-115) · [LMX adapter: number.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400)

- [`number\bigint\mp_rat_numer`](../../docs/core_catalog/bindings/number.lm2#L446)

  Sets `z` to a copy of the numerator of `r`.

  **Call shape [`mp_rat_numer`](../../docs/core_catalog/bindings/number.lm2#L446):**

  ```lm2
  number\bigint\imath\mp_rat_numer(input_r input_z)
  ```

  **C implementation:** [imrat.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-167)

  Source: [imrat.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-105) · [LMX adapter: number.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429) · [imrat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-106) · [LMX adapter: number.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_e08e388871cc6a1d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:106 (imath: mp_rat_numer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-106) · [LMX adapter: number.lm2:429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-429)

- [`number\bigint\mp_rat_numer_ref`](../../docs/core_catalog/bindings/number.lm2#L1412)

  Returns a pointer to the numerator of `r`.

  **Call shape [`mp_rat_numer_ref`](../../docs/core_catalog/bindings/number.lm2#L1412):**

  ```lm2
  number\bigint\imath\mp_rat_numer_ref(input_r)
  ```

  <a id="worked-capi_34578fcb3935d52c"></a>
  **LMX example · `mp_rat_numer_ref`**

  Collect the inputs of `mp_rat_numer_ref` in one method description.

  ```lm2
  ReadMpRatNumerRef:
      number\bigint\imath\mp_rat: r
      return: number\bigint\imath\mp_int
      run:
          return: number\bigint\imath\mp_rat_numer_ref(r)
  ```

  Calling `run` yields a `mp_int` value that another method of the same input type can receive.

  **C implementation:** [imrat.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-171)

  Source: [imrat.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-108) · [LMX adapter: number.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400) · [imrat.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-109) · [LMX adapter: number.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_34578fcb3935d52c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:109 (imath: mp_rat_numer_ref)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-109) · [LMX adapter: number.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1400)

- [`number\bigint\mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/number.lm2#L581)

  Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag. It returns `MP_UNDEF` if the effective denominator is zero. If `end` is not NULL then `*end` is set to point to the first unconsumed character in the string, after parsing.

  **Call shape [`mp_rat_read_cdecimal`](../../docs/core_catalog/bindings/number.lm2#L581):**

  ```lm2
  number\bigint\imath\mp_rat_read_cdecimal(input_r input_radix input_str input_end)
  ```

  **C implementation:** [imrat.c:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-721)

  Source: [imrat.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-277) · [LMX adapter: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567) · [imrat.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-282) · [LMX adapter: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6324c619a1c48b7e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:282 (imath: mp_rat_read_cdecimal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-282) · [LMX adapter: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567)

- [`number\bigint\mp_rat_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L592)

  Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag. It returns `MP_UNDEF` if the encoded denominator has value zero. If `end` is not NULL then `*end` is set to point to the first unconsumed character in the string, after parsing.

  **Call shape [`mp_rat_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L592):**

  ```lm2
  number\bigint\imath\mp_rat_read_cstring(input_r input_radix input_str input_end)
  ```

  **C implementation:** [imrat.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-659)

  Source: [imrat.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-250) · [LMX adapter: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567) · [imrat.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-255) · [LMX adapter: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f1a0b5ecc56967b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:255 (imath: mp_rat_read_cstring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-255) · [LMX adapter: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567)

- [`number\bigint\mp_rat_read_decimal`](../../docs/core_catalog/bindings/number.lm2#L553)

  Sets `r` to the value represented by a zero-terminated string `str` in the format `"z.ffff"` including a sign flag. It returns `MP_UNDEF` if the effective denominator is zero.

  **Call shape [`mp_rat_read_decimal`](../../docs/core_catalog/bindings/number.lm2#L553):**

  ```lm2
  number\bigint\imath\mp_rat_read_decimal(input_r input_radix input_str)
  ```

  **C implementation:** [imrat.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-717)

  Source: [imrat.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-272) · [LMX adapter: number.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542) · [imrat.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-275) · [LMX adapter: number.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b693b785233c4072).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:275 (imath: mp_rat_read_decimal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-275) · [LMX adapter: number.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542)

- [`number\bigint\mp_rat_read_string`](../../docs/core_catalog/bindings/number.lm2#L562)

  Sets `r` to the value represented by a zero-terminated string `str` in the format `"n/d"` including a sign flag. It returns `MP_UNDEF` if the encoded denominator has value zero.

  **Call shape [`mp_rat_read_string`](../../docs/core_catalog/bindings/number.lm2#L562):**

  ```lm2
  number\bigint\imath\mp_rat_read_string(input_r input_radix input_str)
  ```

  **C implementation:** [imrat.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-655)

  Source: [imrat.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-245) · [LMX adapter: number.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542) · [imrat.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-248) · [LMX adapter: number.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_5e217f5e6e1ed70a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:248 (imath: mp_rat_read_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-248) · [LMX adapter: number.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-542)

- [`number\bigint\mp_rat_read_ustring`](../../docs/core_catalog/bindings/number.lm2#L602)

  Sets `r` to the value represented by a zero-terminated string `str` having one of the following formats, each with an optional leading sign flag:

  **Call shape [`mp_rat_read_ustring`](../../docs/core_catalog/bindings/number.lm2#L602):**

  ```lm2
  number\bigint\imath\mp_rat_read_ustring(input_r input_radix input_str input_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  n         : integer format, e.g. "123"
  n/d       : ratio format, e.g., "-12/5"
  z.ffff    : decimal format, e.g., "1.627"

  It returns `MP_UNDEF` if the effective denominator is zero. If `end` is not
  NULL then `*end` is set to point to the first unconsumed character in the
  string, after parsing.

  Read a string and figure out what format it's in.  The radix may be supplied
  as zero to use "default" behaviour.

  This function will accept either a/b notation or decimal notation.

  </details>

  **C implementation:** [imrat.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-702)

  Source: [imrat.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-697) · [imrat.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-258) · [LMX adapter: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c21089cb931a2c21).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:269 (imath: mp_rat_read_ustring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-269) · [LMX adapter: number.lm2:567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-567)

- [`number\bigint\mp_rat_set`](../../docs/core_catalog/bindings/number.lm2#L464)

  Sets the value of `r` to the ratio of signed `numer` to signed `denom`. It returns `MP_UNDEF` if `denom` is zero.

  **Call shape [`mp_rat_set`](../../docs/core_catalog/bindings/number.lm2#L464):**

  ```lm2
  number\bigint\imath\mp_rat_set(input_r input_numer input_denom)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  At least one of `numer` and `denom` must be non-NULL.
  If `numer` is NULL, the value of `r` is set to 1 / `denom`.
  If `denom` is NULL, the value of `r` is set to `numer` / 1.

  </details>

  **C implementation:** [imrat.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-102)

  Source: [imrat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-82) · [LMX adapter: number.lm2:451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-451) · [imrat.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-88) · [LMX adapter: number.lm2:451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-451)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_1c8f971181dceefa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:88 (imath: mp_rat_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-88) · [LMX adapter: number.lm2:451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-451)

- [`number\bigint\mp_rat_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L736)

  Sets the value of `r` to the ratio of unsigned `numer` to unsigned `denom`. It returns `MP_UNDEF` if `denom` is zero.

  **Call shape [`mp_rat_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L736):**

  ```lm2
  number\bigint\imath\mp_rat_set_uvalue(input_r input_numer input_denom)
  ```

  **C implementation:** [imrat.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-139)

  Source: [imrat.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-94) · [LMX adapter: number.lm2:725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-725) · [imrat.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-96) · [LMX adapter: number.lm2:725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-725)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_3b166587f8914a12).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:96 (imath: mp_rat_set_uvalue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-96) · [LMX adapter: number.lm2:725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-725)

- [`number\bigint\mp_rat_set_value`](../../docs/core_catalog/bindings/number.lm2#L706)

  Sets the value of `r` to the ratio of signed `numer` to signed `denom`. It returns `MP_UNDEF` if `denom` is zero.

  **Call shape [`mp_rat_set_value`](../../docs/core_catalog/bindings/number.lm2#L706):**

  ```lm2
  number\bigint\imath\mp_rat_set_value(input_r input_numer input_denom)
  ```

  **C implementation:** [imrat.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-124)

  Source: [imrat.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-90) · [LMX adapter: number.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-695) · [imrat.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-92) · [LMX adapter: number.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-695)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_bb4bf10c19d0be68).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:92 (imath: mp_rat_set_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-92) · [LMX adapter: number.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-695)

- [`number\bigint\mp_rat_string_len`](../../docs/core_catalog/bindings/number.lm2#L537)

  Reports the minimum number of characters required to represent `r` as a zero-terminated string in the given `radix`. Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Call shape [`mp_rat_string_len`](../../docs/core_catalog/bindings/number.lm2#L537):**

  ```lm2
  number\bigint\imath\mp_rat_string_len(input_r input_radix)
  ```

  **C implementation:** [imrat.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-626)

  Source: [imrat.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-235) · [LMX adapter: number.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-528) · [imrat.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-238) · [LMX adapter: number.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-528)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_399cc43d1c10239e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:238 (imath: mp_rat_string_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-238) · [LMX adapter: number.lm2:528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-528)

- [`number\bigint\mp_rat_to_decimal`](../../docs/core_catalog/bindings/number.lm2#L656)

  Converts the value of `r` to a string in decimal-point notation with the specified radix, writing no more than `limit` bytes of data to the given output buffer. It generates `prec` digits of precision, and requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Call shape [`mp_rat_to_decimal`](../../docs/core_catalog/bindings/number.lm2#L656):**

  ```lm2
  number\bigint\imath\mp_rat_to_decimal(input_r input_radix input_prec input_round input_str input_limit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Ratios usually must be rounded when they are being converted for output as
  a decimal value.  There are four rounding modes currently supported:

  MP_ROUND_DOWN
  Truncates the value toward zero.
  Example:  12.009 to 2dp becomes 12.00

  MP_ROUND_UP
  Rounds the value away from zero:
  Example:  12.001 to 2dp becomes 12.01, but
  12.000 to 2dp remains 12.00

  MP_ROUND_HALF_DOWN
  Rounds the value to nearest digit, half goes toward zero.
  Example:  12.005 to 2dp becomes 12.00, but
  12.006 to 2dp becomes 12.01

  MP_ROUND_HALF_UP
  Rounds the value to nearest digit, half rounds upward.
  Example:  12.005 to 2dp becomes 12.01, but
  12.004 to 2dp becomes 12.00

  </details>

  **C implementation:** [imrat.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-514)

  Source: [imrat.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-205) · [LMX adapter: number.lm2:638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-638) · [imrat.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-232) · [LMX adapter: number.lm2:638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-638)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d9b61b5273142beb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:232 (imath: mp_rat_to_decimal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-232) · [LMX adapter: number.lm2:638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-638)

- [`number\bigint\mp_rat_to_ints`](../../docs/core_catalog/bindings/number.lm2#L752)

  Reports whether the numerator and denominator of `r` can be represented as small signed integers, and if so stores the corresponding values to `num` and `den`. It returns `MP_RANGE` if either cannot be so represented.

  **Call shape [`mp_rat_to_ints`](../../docs/core_catalog/bindings/number.lm2#L752):**

  ```lm2
  number\bigint\imath\mp_rat_to_ints(input_r input_num input_den)
  ```

  **C implementation:** [imrat.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-477)

  Source: [imrat.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-194) · [LMX adapter: number.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-741) · [imrat.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-197) · [LMX adapter: number.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-741)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_70ad8bb14b39f78a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:197 (imath: mp_rat_to_ints)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-197) · [LMX adapter: number.lm2:741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-741)

- [`number\bigint\mp_rat_to_string`](../../docs/core_catalog/bindings/number.lm2#L675)

  Converts `r` to a zero-terminated string of the format `"n/d"` with `n` and `d` in the specified radix and writing no more than `limit` bytes to the given output buffer `str`. The output of the numerator includes a sign flag if `r` is negative. Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Call shape [`mp_rat_to_string`](../../docs/core_catalog/bindings/number.lm2#L675):**

  ```lm2
  number\bigint\imath\mp_rat_to_string(input_r input_radix input_str input_limit)
  ```

  **C implementation:** [imrat.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-488)

  Source: [imrat.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-199) · [LMX adapter: number.lm2:661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-661) · [imrat.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-203) · [LMX adapter: number.lm2:661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-661)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b1d2133d4906fdef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:203 (imath: mp_rat_to_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-203) · [LMX adapter: number.lm2:661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-661)

<a id="family-integers"></a>
### Integers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `z`, `rop`, `op` | Multiprecision number: reading populates it, writing or extracting a small integer reads it. |
| `str`, `buf`, `size`, `maxlen`, `limit`, `written` | Text/binary buffer, capacity and actual size written. |
| `radix`, `order`, `endian`, `nails`, `count` | Text radix, or word/byte order, skipped high bits per word and binary word count. |
| `stream` | Stream for reading/writing the textual representation. |

- [`number\bigint\mp_error_string`](../../docs/core_catalog/bindings/number.lm2#L1492)

  Returns a pointer to a brief, human-readable, zero-terminated string describing `res`. The returned string is statically allocated and must not be freed by the caller.

  **Call shape [`mp_error_string`](../../docs/core_catalog/bindings/number.lm2#L1492):**

  ```lm2
  number\bigint\imath\mp_error_string(input_res)
  ```

  **C implementation:** [imath.c:1630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1630)

  Source: [imath.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-414) · [LMX adapter: number.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1485) · [imath.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-417) · [LMX adapter: number.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1485)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_61613ec43d1f13c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:417 (imath: mp_error_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-417) · [LMX adapter: number.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1485)

- [`number\bigint\error_to_string`](../../docs/core_catalog/bindings/number.lm2#L2954)

  error code to char* string

  **Call shape [`mp_error_to_string`](../../docs/core_catalog/bindings/number.lm2#L2954):**

  ```lm2
  number\bigint\libtommath\error_to_string(input_code)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  return a char * string for a given code

  </details>

  **C implementation:** [bn_mp_error_to_string.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_error_to_string.c&lang=en#line-7)

  Source: [bn_mp_error_to_string.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_error_to_string.c&lang=en#line-6) · [tommath.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-263) · [LMX adapter: number.lm2:2948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2948)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_55f02c9fae6fb6c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\export`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0fc6532b84edda47)

  export binary data

  **Call form `mp_export`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-367)

  Source: [tommath.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-373) · [LMX description: base_libtommath.lmx:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-91) · [tommath.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-374) · [LMX description: base_libtommath.lmx:91](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0fc6532b84edda47).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\fread`](../../docs/core_catalog/bindings/number.lm2#L2665)

  read a bigint from a file stream in ASCII

  **Call shape [`mp_fread`](../../docs/core_catalog/bindings/number.lm2#L2665):**

  ```lm2
  number\bigint\libtommath\fread(input_a input_radix input_stream)
  ```

  **C implementation:** [bn_mp_fread.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fread.c&lang=en#line-8)

  Source: [bn_mp_fread.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fread.c&lang=en#line-7) · [tommath.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-759) · [LMX adapter: number.lm2:2655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2655)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_608cf2ee02bed00d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\from_sbin`](../../docs/core_catalog/bindings/number.lm2#L2492)

  read signed bin, big endian, first byte is 0==positive or 1==negative

  **Call shape [`mp_from_sbin`](../../docs/core_catalog/bindings/number.lm2#L2492):**

  ```lm2
  number\bigint\libtommath\from_sbin(input_a input_buf input_size)
  ```

  **C implementation:** [bn_mp_from_sbin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_sbin.c&lang=en#line-7)

  Source: [bn_mp_from_sbin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_sbin.c&lang=en#line-6) · [tommath.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-749) · [LMX adapter: number.lm2:2482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2482)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_426a4324c0e76b23).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\from_ubin`](../../docs/core_catalog/bindings/number.lm2#L2500)

  reads a unsigned char array, assumes the msb is stored first [big endian]

  **Call shape [`mp_from_ubin`](../../docs/core_catalog/bindings/number.lm2#L2500):**

  ```lm2
  number\bigint\libtommath\from_ubin(input_a input_buf input_size)
  ```

  **C implementation:** [bn_mp_from_ubin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_ubin.c&lang=en#line-7)

  Source: [bn_mp_from_ubin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_ubin.c&lang=en#line-6) · [tommath.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-745) · [LMX adapter: number.lm2:2482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2482)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_09b55f04473abaa4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\fwrite`](../../docs/core_catalog/bindings/number.lm2#L1825)

  **Call shape [`mp_fwrite`](../../docs/core_catalog/bindings/number.lm2#L1825):**

  ```lm2
  number\bigint\libtommath\fwrite(input_a input_radix input_stream)
  ```

  **C implementation:** [bn_mp_fwrite.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fwrite.c&lang=en#line-7)

  Source: [tommath.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-760) · [LMX adapter: number.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1816)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_925a00adad70bbc7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_bit`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_32cab9aadde67e17)

  Checks the bit at position b and returns MP_YES if the bit is 1, MP_NO if it is 0 and MP_VAL in case of error

  **Call form `mp_get_bit`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-7)

  Source: [tommath.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-444) · [LMX description: base_libtommath.lmx:103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-103) · [tommath.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-448) · [LMX description: base_libtommath.lmx:103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_32cab9aadde67e17).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_double`](../../docs/core_catalog/bindings/number.lm2#L3026)

  get and set doubles

  **Call shape [`mp_get_double`](../../docs/core_catalog/bindings/number.lm2#L3026):**

  ```lm2
  number\bigint\libtommath\get_double(input_a)
  ```

  **C implementation:** [bn_mp_get_double.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_double.c&lang=en#line-6)

  Source: [tommath.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-300) · [LMX adapter: number.lm2:3020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3020) · [tommath.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-301) · [LMX adapter: number.lm2:3020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3020)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_7bb8b38fbbb2da64).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_i32`](../../docs/core_catalog/bindings/number.lm2#L3052)

  get integer, set integer and init with integer (int32_t)

  **Call shape [`mp_get_i32`](../../docs/core_catalog/bindings/number.lm2#L3052):**

  ```lm2
  number\bigint\libtommath\get_i32(input_a)
  ```

  **Macro-generated implementation:** [bn_mp_get_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i32.c&lang=en#line-6) · [macro body: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302) · [LMX adapter: number.lm2:3046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3046)

  Source: [tommath.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-304) · [LMX adapter: number.lm2:3046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3046) · [tommath.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-305) · [LMX adapter: number.lm2:3046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3046)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e7123a0906c409f3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_i64`](../../docs/core_catalog/bindings/number.lm2#L3062)

  get integer, set integer and init with integer (int64_t)

  **Call shape [`mp_get_i64`](../../docs/core_catalog/bindings/number.lm2#L3062):**

  ```lm2
  number\bigint\libtommath\get_i64(input_a)
  ```

  **Macro-generated implementation:** [bn_mp_get_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i64.c&lang=en#line-6) · [macro body: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302) · [LMX adapter: number.lm2:3056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3056)

  Source: [tommath.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-314) · [LMX adapter: number.lm2:3056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3056) · [tommath.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-315) · [LMX adapter: number.lm2:3056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3056)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c9350ec5cc24ef65).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_08da9e5ced56110e)

  get integer, set integer and init with integer (deprecated)

  **Call form `mp_get_int`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-179)

  Source: [tommath.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-354) · [LMX description: base_libtommath.lmx:107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-107) · [tommath.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-355) · [LMX description: base_libtommath.lmx:107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_08da9e5ced56110e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_l`](../../docs/core_catalog/bindings/number.lm2#L3072)

  get integer, set integer (long)

  **Call shape [`mp_get_l`](../../docs/core_catalog/bindings/number.lm2#L3072):**

  ```lm2
  number\bigint\libtommath\get_l(input_a)
  ```

  **Macro-generated implementation:** [bn_mp_get_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_l.c&lang=en#line-6) · [macro body: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302) · [LMX adapter: number.lm2:3066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3066)

  Source: [tommath.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-330) · [LMX adapter: number.lm2:3066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3066) · [tommath.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-331) · [LMX adapter: number.lm2:3066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3066)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_067256a088606b31).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_98c2e1e97bce49da)

  get integer, set integer (long long)

  **Call form `mp_get_ll`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Macro-generated implementation:** [bn_deprecated.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-197) · [macro body: tommath_private.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302) · [LMX description: base_libtommath.lmx:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-109)

  Source: [tommath.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-340) · [LMX description: base_libtommath.lmx:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-109) · [tommath.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-341) · [LMX description: base_libtommath.lmx:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_98c2e1e97bce49da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e22a4119a07b9d1e)

  **Call form `mp_get_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-185)

  Source: [tommath.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-356) · [LMX description: base_libtommath.lmx:110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e22a4119a07b9d1e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_long_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d8e24dc8034caa63)

  **Call form `mp_get_long_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-191)

  Source: [tommath.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-357) · [LMX description: base_libtommath.lmx:111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-111)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d8e24dc8034caa63).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_u32`](../../docs/core_catalog/bindings/number.lm2#L3131)

  get magnitude

  **Call shape [`mp_get_mag_u32`](../../docs/core_catalog/bindings/number.lm2#L3131):**

  ```lm2
  number\bigint\libtommath\get_mag_u32(input_a)
  ```

  **Macro-generated implementation:** [bn_mp_get_mag_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u32.c&lang=en#line-6) · [macro body: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289) · [LMX adapter: number.lm2:3125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3125)

  Source: [tommath.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-324) · [LMX adapter: number.lm2:3125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3125) · [tommath.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-325) · [LMX adapter: number.lm2:3125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2981800eef7812b1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_u64`](../../docs/core_catalog/bindings/number.lm2#L3140)

  **Call shape [`mp_get_mag_u64`](../../docs/core_catalog/bindings/number.lm2#L3140):**

  ```lm2
  number\bigint\libtommath\get_mag_u64(input_a)
  ```

  **Macro-generated implementation:** [bn_mp_get_mag_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u64.c&lang=en#line-6) · [macro body: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289) · [LMX adapter: number.lm2:3135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3135)

  Source: [tommath.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-326) · [LMX adapter: number.lm2:3135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_7f39d6886f66be56).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_ul`](../../docs/core_catalog/bindings/number.lm2#L3149)

  **Call shape [`mp_get_mag_ul`](../../docs/core_catalog/bindings/number.lm2#L3149):**

  ```lm2
  number\bigint\libtommath\get_mag_ul(input_a)
  ```

  **Macro-generated implementation:** [bn_mp_get_mag_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_ul.c&lang=en#line-6) · [macro body: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289) · [LMX adapter: number.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3144)

  Source: [tommath.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-327) · [LMX adapter: number.lm2:3144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1c72f443e540b268).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\get_mag_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_80db944468b6045c)

  **Call form `mp_get_mag_ull`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Macro-generated implementation:** [bn_deprecated.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-200) · [macro body: tommath_private.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289) · [LMX description: base_libtommath.lmx:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-115)

  Source: [tommath.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-328) · [LMX description: base_libtommath.lmx:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_80db944468b6045c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\import`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c6f34384de7490a4)

  import binary data

  **Call form `mp_import`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-360)

  Source: [tommath.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-377) · [LMX description: base_libtommath.lmx:121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-121) · [tommath.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-378) · [LMX description: base_libtommath.lmx:121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c6f34384de7490a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_binary_len`](../../docs/core_catalog/bindings/number.lm2#L1197)

  Returns the number of bytes to represent `z` in 2's complement binary.

  **Call shape [`mp_int_binary_len`](../../docs/core_catalog/bindings/number.lm2#L1197):**

  ```lm2
  number\bigint\imath\mp_int_binary_len(input_z)
  ```

  <a id="worked-capi_4d775b35e5bd191f"></a>
  **LMX example · `mp_int_binary_len`**

  Collect the inputs of `mp_int_binary_len` in one method description.

  ```lm2
  ReadMpIntBinaryLen:
      number\bigint\imath\mp_int: z
      return: number\bigint\imath\mp_size
      run:
          return: number\bigint\imath\mp_int_binary_len(z)
  ```

  Calling `run` yields a `mp_size` value that another method of the same input type can receive.

  **C implementation:** [imath.c:1584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1584)

  Source: [imath.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-391) · [LMX adapter: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190) · [imath.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-392) · [LMX adapter: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_4d775b35e5bd191f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:392 (imath: mp_int_binary_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-392) · [LMX adapter: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190)

- [`number\bigint\mp_int_read_binary`](../../docs/core_catalog/bindings/number.lm2#L385)

  Reads a 2's complement binary value from `buf` into `z`, where `len` is the length of the buffer. The contents of `buf` may be overwritten during processing, although they will be restored when the function returns.

  **Call shape [`mp_int_read_binary`](../../docs/core_catalog/bindings/number.lm2#L385):**

  ```lm2
  number\bigint\imath\mp_int_read_binary(input_z input_buf input_len)
  ```

  **C implementation:** [imath.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1555)

  Source: [imath.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-386) · [LMX adapter: number.lm2:373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373) · [imath.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-389) · [LMX adapter: number.lm2:373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d847595ac8c9ac00).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:389 (imath: mp_int_read_binary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-389) · [LMX adapter: number.lm2:373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373)

- [`number\bigint\mp_int_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L78)

  Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`. For values of `radix > 10`, the letters `A`..`Z` or `a`..`z` are accepted. Letters are interpreted without respect to case.

  **Call shape [`mp_int_read_cstring`](../../docs/core_catalog/bindings/number.lm2#L78):**

  ```lm2
  number\bigint\imath\mp_int_read_cstring(input_z input_radix input_str input_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Leading whitespace is ignored, and a leading `+` or `-` is interpreted as a
  sign flag. Processing stops when a NUL or any other character out of range
  for a digit in the given radix is encountered.

  If the whole string was consumed, `MP_OK` is returned; otherwise
  `MP_TRUNC`. is returned. If `end` is not NULL, `*end` is set to point to
  the first unconsumed byte of the input string (the NUL byte if the whole
  string was consumed). This emulates the behavior of the standard C
  `strtol()` function.

  Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  </details>

  **C implementation:** [imath.c:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1471)

  Source: [imath.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-350) · [LMX adapter: number.lm2:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-63) · [imath.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-366) · [LMX adapter: number.lm2:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-63)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d6d75c8af1de6e1a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:366 (imath: mp_int_read_cstring)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-366) · [LMX adapter: number.lm2:63](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-63)

- [`number\bigint\mp_int_read_string`](../../docs/core_catalog/bindings/number.lm2#L58)

  Reads a string of ASCII digits in the specified `radix` from the zero terminated `str` provided into `z`. For values of `radix > 10`, the letters `A`..`Z` or `a`..`z` are accepted. Letters are interpreted without respect to case.

  **Call shape [`mp_int_read_string`](../../docs/core_catalog/bindings/number.lm2#L58):**

  ```lm2
  number\bigint\imath\mp_int_read_string(input_z input_radix input_str)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Leading whitespace is ignored, and a leading `+` or `-` is interpreted as a
  sign flag. Processing stops when a NUL or any other character out of range
  for a digit in the given radix is encountered.

  If the whole string was consumed, `MP_OK` is returned; otherwise
  `MP_TRUNC`. is returned.

  Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  Read zero-terminated string into z

  </details>

  **C implementation:** [imath.c:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1467)

  Source: [imath.c:1466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1466) · [imath.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-335) · [LMX adapter: number.lm2:45](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_84623b25606c0555).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:348 (imath: mp_int_read_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-348) · [LMX adapter: number.lm2:45](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-45)

- [`number\bigint\mp_int_read_unsigned`](../../docs/core_catalog/bindings/number.lm2#L395)

  Reads an unsigned binary value from `buf` into `z`, where `len` is the length of the buffer. The contents of `buf` are not modified during processing.

  **Call shape [`mp_int_read_unsigned`](../../docs/core_catalog/bindings/number.lm2#L395):**

  ```lm2
  number\bigint\imath\mp_int_read_unsigned(input_z input_buf input_len)
  ```

  **C implementation:** [imath.c:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1606)

  Source: [imath.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-405) · [LMX adapter: number.lm2:373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373) · [imath.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-408) · [LMX adapter: number.lm2:373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_0ed53a411b8f7a17).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:408 (imath: mp_int_read_unsigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-408) · [LMX adapter: number.lm2:373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-373)

- [`number\bigint\mp_int_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L338)

  Sets `z` to the value of the specified unsigned `value`.

  **Call shape [`mp_int_set_uvalue`](../../docs/core_catalog/bindings/number.lm2#L338):**

  ```lm2
  number\bigint\imath\mp_int_set_uvalue(input_z input_uvalue)
  ```

  **C implementation:** [imath.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-411)

  Source: [imath.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-139) · [LMX adapter: number.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321) · [imath.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-140) · [LMX adapter: number.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f9108b91d68b06c1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:140 (imath: mp_int_set_uvalue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-140) · [LMX adapter: number.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321)

- [`number\bigint\mp_int_set_value`](../../docs/core_catalog/bindings/number.lm2#L132)

  Sets `z` to the value of the specified signed `value`.

  **Call shape [`mp_int_set_value`](../../docs/core_catalog/bindings/number.lm2#L132):**

  ```lm2
  number\bigint\imath\mp_int_set_value(input_z input_value)
  ```

  **C implementation:** [imath.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-403)

  Source: [imath.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-136) · [LMX adapter: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115) · [imath.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-137) · [LMX adapter: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_2717fa8493ff6241).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:137 (imath: mp_int_set_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-137) · [LMX adapter: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115)

- [`number\bigint\mp_int_string_len`](../../docs/core_catalog/bindings/number.lm2#L40)

  Reports the minimum number of characters required to represent `z` as a zero-terminated string in the given `radix`. Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  **Call shape [`mp_int_string_len`](../../docs/core_catalog/bindings/number.lm2#L40):**

  ```lm2
  number\bigint\imath\mp_int_string_len(input_z input_radix)
  ```

  **C implementation:** [imath.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1454)

  Source: [imath.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-330) · [LMX adapter: number.lm2:30](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-30) · [imath.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-333) · [LMX adapter: number.lm2:30](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-30)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b80bee1c7d2efbfd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:333 (imath: mp_int_string_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-333) · [LMX adapter: number.lm2:30](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-30)

- [`number\bigint\mp_int_to_binary`](../../docs/core_catalog/bindings/number.lm2#L412)

  Converts `z` to 2's complement binary, writing at most `limit` bytes into the given `buf`. Returns `MP_TRUNC` if the buffer limit was too small to contain the whole value. If this occurs, the contents of buf will be effectively garbage, as the function uses the buffer as scratch space.

  **Call shape [`mp_int_to_binary`](../../docs/core_catalog/bindings/number.lm2#L412):**

  ```lm2
  number\bigint\imath\mp_int_to_binary(input_z input_buf input_limit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The binary representation of `z` is in base-256 with digits ordered from
  most significant to least significant (network byte ordering).  The
  high-order bit of the first byte is set for negative values, clear for
  non-negative values.

  As a result, non-negative values will be padded with a leading zero byte if
  the high-order byte of the base-256 magnitude is set.  This extra byte is
  accounted for by the `mp_int_binary_len()` function.

  </details>

  **C implementation:** [imath.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1542)

  Source: [imath.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-371) · [LMX adapter: number.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399) · [imath.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-384) · [LMX adapter: number.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_286a280fb38ca646).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:384 (imath: mp_int_to_binary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-384) · [LMX adapter: number.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399)

- [`number\bigint\mp_int_to_int`](../../docs/core_catalog/bindings/number.lm2#L353)

  Returns `MP_OK` if `z` is representable as `mp_small`, else `MP_RANGE`. If `out` is not NULL, `*out` is set to the value of `z` when `MP_OK`.

  **Call shape [`mp_int_to_int`](../../docs/core_catalog/bindings/number.lm2#L353):**

  ```lm2
  number\bigint\imath\mp_int_to_int(input_z input_out)
  ```

  **C implementation:** [imath.c:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1357)

  Source: [imath.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-314) · [LMX adapter: number.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-343) · [imath.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-316) · [LMX adapter: number.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-343)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_473f2adc8e8f2f24).

  **Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:316 (imath: mp_int_to_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-316) · [LMX adapter: number.lm2:343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-343)

- [`number\bigint\mp_int_to_string`](../../docs/core_catalog/bindings/number.lm2#L97)

  Converts `z` to a zero-terminated string of characters in the specified `radix`, writing at most `limit` characters to `str` including the terminating NUL value. A leading `-` is used to indicate a negative value.

  **Call shape [`mp_int_to_string`](../../docs/core_catalog/bindings/number.lm2#L97):**

  ```lm2
  number\bigint\imath\mp_int_to_string(input_z input_radix input_str input_limit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns `MP_TRUNC` if `limit` was to small to write all of `z`.
  Requires `MP_MIN_RADIX <= radix <= MP_MAX_RADIX`.

  </details>

  **C implementation:** [imath.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1405)

  Source: [imath.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-322) · [LMX adapter: number.lm2:83](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-83) · [imath.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-328) · [LMX adapter: number.lm2:83](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-83)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_68fcae8ec425509c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:328 (imath: mp_int_to_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-328) · [LMX adapter: number.lm2:83](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-83)

- [`number\bigint\mp_int_to_uint`](../../docs/core_catalog/bindings/number.lm2#L368)

  Returns `MP_OK` if `z` is representable as `mp_usmall`, or `MP_RANGE`. If `out` is not NULL, `*out` is set to the value of `z` when `MP_OK`.

  **Call shape [`mp_int_to_uint`](../../docs/core_catalog/bindings/number.lm2#L368):**

  ```lm2
  number\bigint\imath\mp_int_to_uint(input_z input_out)
  ```

  **C implementation:** [imath.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1381)

  Source: [imath.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-318) · [LMX adapter: number.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-358) · [imath.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-320) · [LMX adapter: number.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-358)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_369b5a6d6e82f4f4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:320 (imath: mp_int_to_uint)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-320) · [LMX adapter: number.lm2:358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-358)

- [`number\bigint\mp_int_to_unsigned`](../../docs/core_catalog/bindings/number.lm2#L424)

  Converts the magnitude of `z` to unsigned binary, writing at most `limit` bytes into the given `buf`. The sign of `z` is ignored, but `z` is not modified. Returns `MP_TRUNC` if the buffer limit was too small to contain the whole value. If this occurs, the contents of `buf` will be effectively garbage, as the function uses the buffer as scratch space during conversion.

  **Call shape [`mp_int_to_unsigned`](../../docs/core_catalog/bindings/number.lm2#L424):**

  ```lm2
  number\bigint\imath\mp_int_to_unsigned(input_z input_buf input_limit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The binary representation of `z` is in base-256 with digits ordered from
  most significant to least significant (network byte ordering).

  </details>

  **C implementation:** [imath.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1598)

  Source: [imath.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-394) · [LMX adapter: number.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399) · [imath.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-403) · [LMX adapter: number.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_46528c690621ca17).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:403 (imath: mp_int_to_unsigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-403) · [LMX adapter: number.lm2:399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-399)

- [`number\bigint\mp_int_unsigned_len`](../../docs/core_catalog/bindings/number.lm2#L1211)

  Returns the number of bytes required to represent `z` as an unsigned binary value in base 256.

  **Call shape [`mp_int_unsigned_len`](../../docs/core_catalog/bindings/number.lm2#L1211):**

  ```lm2
  number\bigint\imath\mp_int_unsigned_len(input_z)
  ```

  **C implementation:** [imath.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1624)

  Source: [imath.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-410) · [LMX adapter: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190) · [imath.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-412) · [LMX adapter: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c824387efddb610e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:412 (imath: mp_int_unsigned_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-412) · [LMX adapter: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190)

- [`number\bigint\pack`](../../docs/core_catalog/bindings/number.lm2#L1811)

  based on gmp's mpz_export. see http://gmplib.org/manual/Integer-Import-and-Export.html

  **Call shape [`mp_pack`](../../docs/core_catalog/bindings/number.lm2#L1811):**

  ```lm2
  number\bigint\libtommath\pack(input_rop input_maxcount input_written input_order input_size input_endian input_nails input_op)
  ```

  **C implementation:** [bn_mp_pack.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack.c&lang=en#line-9)

  Source: [bn_mp_pack.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack.c&lang=en#line-6) · [tommath.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-388) · [LMX adapter: number.lm2:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1791)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c27f9d4f1a89b30f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\pack_count`](../../docs/core_catalog/bindings/number.lm2#L2462)

  pack binary data

  **Call shape [`mp_pack_count`](../../docs/core_catalog/bindings/number.lm2#L2462):**

  ```lm2
  number\bigint\libtommath\pack_count(input_a input_nails input_size)
  ```

  **C implementation:** [bn_mp_pack_count.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack_count.c&lang=en#line-6)

  Source: [tommath.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-386) · [LMX adapter: number.lm2:2452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2452) · [tommath.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-387) · [LMX adapter: number.lm2:2452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2452)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_83901ec919793590).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\read_radix`](../../docs/core_catalog/bindings/number.lm2#L2477)

  read a string [ASCII] in a given radix

  **Call shape [`mp_read_radix`](../../docs/core_catalog/bindings/number.lm2#L2477):**

  ```lm2
  number\bigint\libtommath\read_radix(input_a input_str input_radix)
  ```

  **C implementation:** [bn_mp_read_radix.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_read_radix.c&lang=en#line-9)

  Source: [bn_mp_read_radix.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_read_radix.c&lang=en#line-8) · [tommath.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-752) · [LMX adapter: number.lm2:2467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2467)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1d401281a99d3c40).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\read_signed_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9c9a7811d664895)

  **Call form `mp_read_signed_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-322)

  Source: [tommath.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-740) · [LMX description: base_libtommath.lmx:186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-186)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9c9a7811d664895).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\read_unsigned_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9efc5ed0670483a)

  **Call form `mp_read_unsigned_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-293)

  Source: [tommath.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-735) · [LMX description: base_libtommath.lmx:187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-187)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a9efc5ed0670483a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set`](../../docs/core_catalog/bindings/number.lm2#L2711)

  set to single unsigned digit, up to MP_DIGIT_MAX

  **Call shape [`mp_set`](../../docs/core_catalog/bindings/number.lm2#L2711):**

  ```lm2
  number\bigint\libtommath\set(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  set to a digit

  </details>

  **C implementation:** [bn_mp_set.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set.c&lang=en#line-7)

  Source: [bn_mp_set.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set.c&lang=en#line-6) · [tommath.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-350) · [LMX adapter: number.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2704)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_23260085fb192654).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_double`](../../docs/core_catalog/bindings/number.lm2#L2512)

  **Call shape [`mp_set_double`](../../docs/core_catalog/bindings/number.lm2#L2512):**

  ```lm2
  number\bigint\libtommath\set_double(input_a input_b)
  ```

  **C implementation:** [bn_mp_set_double.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_double.c&lang=en#line-7)

  Source: [tommath.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-302) · [LMX adapter: number.lm2:2505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2505)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d97b97682247eeac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_i32`](../../docs/core_catalog/bindings/number.lm2#L2597)

  **Call shape [`mp_set_i32`](../../docs/core_catalog/bindings/number.lm2#L2597):**

  ```lm2
  number\bigint\libtommath\set_i32(input_a input_b)
  ```

  **Macro-generated implementation:** [bn_mp_set_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i32.c&lang=en#line-6) · [macro body: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271) · [LMX adapter: number.lm2:2591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2591)

  Source: [tommath.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-306) · [LMX adapter: number.lm2:2591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2591)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_ba41119b5e7d809f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_i64`](../../docs/core_catalog/bindings/number.lm2#L2619)

  **Call shape [`mp_set_i64`](../../docs/core_catalog/bindings/number.lm2#L2619):**

  ```lm2
  number\bigint\libtommath\set_i64(input_a input_b)
  ```

  **Macro-generated implementation:** [bn_mp_set_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i64.c&lang=en#line-6) · [macro body: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271) · [LMX adapter: number.lm2:2613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2613)

  Source: [tommath.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-316) · [LMX adapter: number.lm2:2613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2613)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_72d23b83bfefec63).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5144b5e315e767c4)

  **Call form `mp_set_int`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-158)

  Source: [tommath.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-358) · [LMX description: base_libtommath.lmx:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-204)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5144b5e315e767c4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_l`](../../docs/core_catalog/bindings/number.lm2#L2687)

  **Call shape [`mp_set_l`](../../docs/core_catalog/bindings/number.lm2#L2687):**

  ```lm2
  number\bigint\libtommath\set_l(input_a input_b)
  ```

  **Macro-generated implementation:** [bn_mp_set_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_l.c&lang=en#line-6) · [macro body: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271) · [LMX adapter: number.lm2:2681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2681)

  Source: [tommath.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-332) · [LMX adapter: number.lm2:2681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2681)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4c4b5eaab6bdf421).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fca3e4b3bec760a3)

  **Call form `mp_set_ll`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Macro-generated implementation:** [bn_deprecated.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-206) · [macro body: tommath_private.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271) · [LMX description: base_libtommath.lmx:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-206)

  Source: [tommath.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-342) · [LMX description: base_libtommath.lmx:206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-206)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fca3e4b3bec760a3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fe203695bb62caa7)

  **Call form `mp_set_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-165)

  Source: [tommath.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-359) · [LMX description: base_libtommath.lmx:207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-207)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fe203695bb62caa7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_long_long`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cfef607d4d87abd1)

  **Call form `mp_set_long_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-172)

  Source: [tommath.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-360) · [LMX description: base_libtommath.lmx:208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-208)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cfef607d4d87abd1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_u32`](../../docs/core_catalog/bindings/number.lm2#L2857)

  get integer, set integer and init with integer, behaves like two complement for negative numbers (uint32_t)

  **Call shape [`mp_set_u32`](../../docs/core_catalog/bindings/number.lm2#L2857):**

  ```lm2
  number\bigint\libtommath\set_u32(input_a input_b)
  ```

  **Macro-generated implementation:** [bn_mp_set_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u32.c&lang=en#line-6) · [macro body: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257) · [LMX adapter: number.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2850)

  Source: [tommath.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-309) · [LMX adapter: number.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2850) · [tommath.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-311) · [LMX adapter: number.lm2:2850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2850)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_29c46e11ec87e5ad).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_u64`](../../docs/core_catalog/bindings/number.lm2#L2880)

  get integer, set integer and init with integer, behaves like two complement for negative numbers (uint64_t)

  **Call shape [`mp_set_u64`](../../docs/core_catalog/bindings/number.lm2#L2880):**

  ```lm2
  number\bigint\libtommath\set_u64(input_a input_b)
  ```

  **Macro-generated implementation:** [bn_mp_set_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u64.c&lang=en#line-6) · [macro body: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257) · [LMX adapter: number.lm2:2873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2873)

  Source: [tommath.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-319) · [LMX adapter: number.lm2:2873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2873) · [tommath.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-321) · [LMX adapter: number.lm2:2873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2873)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1cb43a1015d00d1c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_ul`](../../docs/core_catalog/bindings/number.lm2#L2903)

  get integer, set integer (unsigned long)

  **Call shape [`mp_set_ul`](../../docs/core_catalog/bindings/number.lm2#L2903):**

  ```lm2
  number\bigint\libtommath\set_ul(input_a input_b)
  ```

  **Macro-generated implementation:** [bn_mp_set_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_ul.c&lang=en#line-6) · [macro body: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257) · [LMX adapter: number.lm2:2896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2896)

  Source: [tommath.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-335) · [LMX adapter: number.lm2:2896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2896) · [tommath.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-337) · [LMX adapter: number.lm2:2896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2896)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a775c3d9381ff682).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\set_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_65d0c1ad7749ee64)

  get integer, set integer (unsigned long long)

  **Call form `mp_set_ull`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Macro-generated implementation:** [bn_deprecated.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-212) · [macro body: tommath_private.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257) · [LMX description: base_libtommath.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-212)

  Source: [tommath.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-345) · [LMX description: base_libtommath.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-212) · [tommath.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-347) · [LMX description: base_libtommath.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-212)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_65d0c1ad7749ee64).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_radix`](../../docs/core_catalog/bindings/number.lm2#L2031)

  stores a bignum as a ASCII string in a given radix (2..64)

  **Call shape [`mp_to_radix`](../../docs/core_catalog/bindings/number.lm2#L2031):**

  ```lm2
  number\bigint\libtommath\to_radix(input_a input_str input_maxlen input_written input_radix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Stores upto "size - 1" chars and always a NULL byte, puts the number of characters
  written, including the '\0', in "written".

  </details>

  **C implementation:** [bn_mp_to_radix.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_radix.c&lang=en#line-11)

  Source: [bn_mp_to_radix.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_radix.c&lang=en#line-6) · [tommath.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-755) · [LMX adapter: number.lm2:2017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2017)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5692dd8af0803e2d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_sbin`](../../docs/core_catalog/bindings/number.lm2#L2438)

  store in signed [big endian] format

  **Call shape [`mp_to_sbin`](../../docs/core_catalog/bindings/number.lm2#L2438):**

  ```lm2
  number\bigint\libtommath\to_sbin(input_a input_buf input_maxlen input_written)
  ```

  **C implementation:** [bn_mp_to_sbin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_sbin.c&lang=en#line-7)

  Source: [bn_mp_to_sbin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_sbin.c&lang=en#line-6) · [tommath.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-750) · [LMX adapter: number.lm2:2426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2426)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2cdda95ed214c5bb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_signed_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_73221b50acdfd89c)

  **Call form `mp_to_signed_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-328)

  Source: [tommath.h:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-741) · [LMX description: base_libtommath.lmx:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-233)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_73221b50acdfd89c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_signed_bin_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_129283116da75af2)

  **Call form `mp_to_signed_bin_n`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-334)

  Source: [tommath.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-742) · [LMX description: base_libtommath.lmx:234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_129283116da75af2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_ubin`](../../docs/core_catalog/bindings/number.lm2#L2447)

  store in unsigned [big endian] format

  **Call shape [`mp_to_ubin`](../../docs/core_catalog/bindings/number.lm2#L2447):**

  ```lm2
  number\bigint\libtommath\to_ubin(input_a input_buf input_maxlen input_written)
  ```

  **C implementation:** [bn_mp_to_ubin.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_ubin.c&lang=en#line-7)

  Source: [bn_mp_to_ubin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_ubin.c&lang=en#line-6) · [tommath.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-746) · [LMX adapter: number.lm2:2426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2426)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1bfed8adc91a5f78).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_unsigned_bin`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_dadc010eca5339ea)

  **Call form `mp_to_unsigned_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-299)

  Source: [tommath.h:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-736) · [LMX description: base_libtommath.lmx:236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-236)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_dadc010eca5339ea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\to_unsigned_bin_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0ffb1d8448bd98fb)

  **Call form `mp_to_unsigned_bin_n`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-305)

  Source: [tommath.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-737) · [LMX description: base_libtommath.lmx:237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-237)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0ffb1d8448bd98fb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\toradix`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c63dea798718a2c4)

  **Call form `mp_toradix`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-354)

  Source: [tommath.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-753) · [LMX description: base_libtommath.lmx:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-243)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c63dea798718a2c4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\toradix_n`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cae0ffc1e379c7a2)

  **Call form `mp_toradix_n`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-345)

  Source: [tommath.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-754) · [LMX description: base_libtommath.lmx:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-244)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cae0ffc1e379c7a2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\unpack`](../../docs/core_catalog/bindings/number.lm2#L2834)

  unpack binary data

  **Call shape [`mp_unpack`](../../docs/core_catalog/bindings/number.lm2#L2834):**

  ```lm2
  number\bigint\libtommath\unpack(input_rop input_count input_order input_size input_endian input_nails input_op)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  based on gmp's mpz_import.
  see http://gmplib.org/manual/Integer-Import-and-Export.html

  </details>

  **C implementation:** [bn_mp_unpack.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_unpack.c&lang=en#line-9)

  Source: [bn_mp_unpack.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_unpack.c&lang=en#line-6) · [tommath.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-382) · [LMX adapter: number.lm2:2816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2816)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_ea42969b9745009f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="purpose-comparison"></a>
## Comparison and number classification

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `z`, `Z`, `r` | Integer/rational values being compared; one input for a predicate. |
| `uv`, `v`, `n`, `d` | Small integer or numerator/denominator for comparison with a rational. |
| `ret` | Predicate-result destination in forms with an explicit output. |

- [`number\bigint\MP_SIGN`](../../docs/core_catalog/bindings/number.lm2#L820)

  **Call shape [`MP_SIGN`](../../docs/core_catalog/bindings/number.lm2#L820):**

  ```lm2
  number\bigint\imath\MP_SIGN(input_Z)
  ```

  **Implementation in header:** [imath.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-69) · [LMX adapter: number.lm2:814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-814)

  Source: [imath.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-69) · [LMX adapter: number.lm2:814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-814) · [imath.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-814)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_0241d12befccdc4d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:69 (imath: MP_SIGN)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-69) · [LMX adapter: number.lm2:814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-814)

- [`number\bigint\clamp`](../../docs/core_catalog/bindings/number.lm2#L3206)

  trim unused digits

  **Call shape [`mp_clamp`](../../docs/core_catalog/bindings/number.lm2#L3206):**

  ```lm2
  number\bigint\libtommath\clamp(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  trim unused digits

  This is used to ensure that leading zero digits are
  trimed and the leading "used" digit will be non-zero
  Typically very fast.  Also fixes the sign if there
  are no more leading digits

  </details>

  **C implementation:** [bn_mp_clamp.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clamp.c&lang=en#line-13)

  Source: [bn_mp_clamp.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clamp.c&lang=en#line-6) · [tommath.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-369) · [LMX adapter: number.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3201)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_f8d948a89afb2526).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cmp`](../../docs/core_catalog/bindings/number.lm2#L3161)

  compare a to b

  **Call shape [`mp_cmp`](../../docs/core_catalog/bindings/number.lm2#L3161):**

  ```lm2
  number\bigint\libtommath\cmp(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compare two ints (signed)

  </details>

  **C implementation:** [bn_mp_cmp.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp.c&lang=en#line-7)

  Source: [bn_mp_cmp.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp.c&lang=en#line-6) · [tommath.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-477) · [LMX adapter: number.lm2:3153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3153)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_704cd97626f0a092).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cmp_d`](../../docs/core_catalog/bindings/number.lm2#L1949)

  compare against a single digit

  **Call shape [`mp_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L1949):**

  ```lm2
  number\bigint\libtommath\cmp_d(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compare a digit

  </details>

  **C implementation:** [bn_mp_cmp_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_d.c&lang=en#line-7)

  Source: [bn_mp_cmp_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_d.c&lang=en#line-6) · [tommath.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-509) · [LMX adapter: number.lm2:1941](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1941)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_534f0222676992be).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cmp_mag`](../../docs/core_catalog/bindings/number.lm2#L3168)

  compare |a| to |b|

  **Call shape [`mp_cmp_mag`](../../docs/core_catalog/bindings/number.lm2#L3168):**

  ```lm2
  number\bigint\libtommath\cmp_mag(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compare maginitude of two ints (unsigned)

  </details>

  **C implementation:** [bn_mp_cmp_mag.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_mag.c&lang=en#line-7)

  Source: [bn_mp_cmp_mag.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_mag.c&lang=en#line-6) · [tommath.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-480) · [LMX adapter: number.lm2:3153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3153)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9c6423daf619404a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_compare`](../../docs/core_catalog/bindings/number.lm2#L884)

  Returns the comparator of `a` and `b`.

  **Call shape [`mp_int_compare`](../../docs/core_catalog/bindings/number.lm2#L884):**

  ```lm2
  number\bigint\imath\mp_int_compare(input_a input_b)
  ```

  **C implementation:** [imath.c:939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-939)

  Source: [imath.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-232) · [LMX adapter: number.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874) · [imath.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-233) · [LMX adapter: number.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_28ef9e3874b200d0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:233 (imath: mp_int_compare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-233) · [LMX adapter: number.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874)

- [`number\bigint\mp_int_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L894)

  Returns the comparator of the magnitudes of `a` and `b`, disregarding their signs. Neither `a` nor `b` is modified by the comparison.

  **Call shape [`mp_int_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L894):**

  ```lm2
  number\bigint\imath\mp_int_compare_unsigned(input_a input_b)
  ```

  **C implementation:** [imath.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-960)

  Source: [imath.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-235) · [LMX adapter: number.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874) · [imath.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-237) · [LMX adapter: number.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_58741ae668a8c73a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:237 (imath: mp_int_compare_unsigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-237) · [LMX adapter: number.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-874)

- [`number\bigint\mp_int_compare_uvalue`](../../docs/core_catalog/bindings/number.lm2#L317)

  Returns the comparator of `z` and the unsigned value `uv`.

  **Call shape [`mp_int_compare_uvalue`](../../docs/core_catalog/bindings/number.lm2#L317):**

  ```lm2
  number\bigint\imath\mp_int_compare_uvalue(input_z input_uv)
  ```

  **C implementation:** [imath.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-991)

  Source: [imath.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-245) · [LMX adapter: number.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-308) · [imath.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-246) · [LMX adapter: number.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-308)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_ed591dcb02fc1dd1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:246 (imath: mp_int_compare_uvalue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-246) · [LMX adapter: number.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-308)

- [`number\bigint\mp_int_compare_value`](../../docs/core_catalog/bindings/number.lm2#L145)

  Returns the comparator of `z` and the signed value `v`.

  **Call shape [`mp_int_compare_value`](../../docs/core_catalog/bindings/number.lm2#L145):**

  ```lm2
  number\bigint\imath\mp_int_compare_value(input_z input_v)
  ```

  **C implementation:** [imath.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-978)

  Source: [imath.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-242) · [LMX adapter: number.lm2:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-136) · [imath.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-243) · [LMX adapter: number.lm2:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-136)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_49f432690079a7f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:243 (imath: mp_int_compare_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-243) · [LMX adapter: number.lm2:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-136)

- [`number\bigint\mp_int_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1168)

  Returns the comparator of `z` and zero.

  **Call shape [`mp_int_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1168):**

  ```lm2
  number\bigint\imath\mp_int_compare_zero(input_z)
  ```

  **C implementation:** [imath.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-966)

  Source: [imath.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-239) · [LMX adapter: number.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161) · [imath.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-240) · [LMX adapter: number.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c005a5e48cc4df6e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:240 (imath: mp_int_compare_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-240) · [LMX adapter: number.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161)

- [`number\bigint\mp_int_is_even`](../../docs/core_catalog/bindings/number.lm2#L1222)

  Reports whether `z` is even, having remainder 0 when divided by 2.

  **Call shape [`mp_int_is_even`](../../docs/core_catalog/bindings/number.lm2#L1222):**

  ```lm2
  number\bigint\imath\mp_int_is_even(input_z)
  ```

  **Implementation in header:** [imath.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-111) · [LMX adapter: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215)

  Source: [imath.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-110) · [LMX adapter: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215) · [imath.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-111) · [LMX adapter: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c2a6fddac5e7cdd7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:111 (imath: mp_int_is_even)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-111) · [LMX adapter: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215)

- [`number\bigint\mp_int_is_odd`](../../docs/core_catalog/bindings/number.lm2#L1229)

  Reports whether `z` is odd, having remainder 1 when divided by 2.

  **Call shape [`mp_int_is_odd`](../../docs/core_catalog/bindings/number.lm2#L1229):**

  ```lm2
  number\bigint\imath\mp_int_is_odd(input_z)
  ```

  <a id="worked-capi_dfac7ebaa3ab30bf"></a>
  **LMX example · `mp_int_is_odd`**

  Record the answer from `mp_int_is_odd` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := number\bigint\imath\mp_int_is_odd(z)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [imath.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-108) · [LMX adapter: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215)

  Source: [imath.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-107) · [LMX adapter: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215) · [imath.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-108) · [LMX adapter: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_dfac7ebaa3ab30bf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:108 (imath: mp_int_is_odd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-108) · [LMX adapter: number.lm2:1215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1215)

- [`number\bigint\mp_int_is_pow2`](../../docs/core_catalog/bindings/number.lm2#L1175)

  Returns `k >= 0` such that `z` is `2^k`, if such a `k` exists. If no such `k` exists, the function returns -1.

  **Call shape [`mp_int_is_pow2`](../../docs/core_catalog/bindings/number.lm2#L1175):**

  ```lm2
  number\bigint\imath\mp_int_is_pow2(input_z)
  ```

  **C implementation:** [imath.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1300)

  Source: [imath.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-251) · [LMX adapter: number.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161) · [imath.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-253) · [LMX adapter: number.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c6478bccac6c5fc4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:253 (imath: mp_int_is_pow2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-253) · [LMX adapter: number.lm2:1161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1161)

- [`number\bigint\is_square`](../../docs/core_catalog/bindings/number.lm2#L2303)

  is number a square?

  **Call shape [`mp_is_square`](../../docs/core_catalog/bindings/number.lm2#L2303):**

  ```lm2
  number\bigint\libtommath\is_square(input_arg input_ret)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Store non-zero to ret if arg is square, and zero if not

  </details>

  **C implementation:** [bn_mp_is_square.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_is_square.c&lang=en#line-29)

  Source: [bn_mp_is_square.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_is_square.c&lang=en#line-28) · [tommath.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-578) · [LMX adapter: number.lm2:2295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2295)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3cb3a209ffa2e9ec).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\iseven`](../../docs/core_catalog/bindings/number.lm2#L3088)

  ---> Basic Manipulations <---

  **Call shape [`mp_iseven`](../../docs/core_catalog/bindings/number.lm2#L3088):**

  ```lm2
  number\bigint\libtommath\iseven(input_a)
  ```

  **C implementation:** [bn_mp_iseven.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_iseven.c&lang=en#line-6)

  Source: [tommath.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-291) · [LMX adapter: number.lm2:3076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3076) · [tommath.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-293) · [LMX adapter: number.lm2:3076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3076)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_61830b6d38b9039d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\isodd`](../../docs/core_catalog/bindings/number.lm2#L3093)

  **Call shape [`mp_isodd`](../../docs/core_catalog/bindings/number.lm2#L3093):**

  ```lm2
  number\bigint\libtommath\isodd(input_a)
  ```

  **C implementation:** [bn_mp_isodd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_isodd.c&lang=en#line-6)

  Source: [tommath.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-294) · [LMX adapter: number.lm2:3076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3076)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d7e4ae3a77aee60e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_rat_compare`](../../docs/core_catalog/bindings/number.lm2#L1293)

  Returns the comparator of `a` and `b`.

  **Call shape [`mp_rat_compare`](../../docs/core_catalog/bindings/number.lm2#L1293):**

  ```lm2
  number\bigint\imath\mp_rat_compare(input_a input_b)
  ```

  **C implementation:** [imrat.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-400)

  Source: [imrat.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-177) · [LMX adapter: number.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285) · [imrat.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-178) · [LMX adapter: number.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6f1c6f444a15142b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:178 (imath: mp_rat_compare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-178) · [LMX adapter: number.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285)

- [`number\bigint\mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L1301)

  Returns the comparator of the magnitudes of `a` and `b`, disregarding their signs. Neither `a` nor `b` is modified by the comparison.

  **Call shape [`mp_rat_compare_unsigned`](../../docs/core_catalog/bindings/number.lm2#L1301):**

  ```lm2
  number\bigint\imath\mp_rat_compare_unsigned(input_a input_b)
  ```

  **C implementation:** [imrat.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-422)

  Source: [imrat.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-180) · [LMX adapter: number.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285) · [imrat.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-182) · [LMX adapter: number.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_24fed9fa4d24941e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:182 (imath: mp_rat_compare_unsigned)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-182) · [LMX adapter: number.lm2:1285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1285)

- [`number\bigint\mp_rat_compare_value`](../../docs/core_catalog/bindings/number.lm2#L720)

  Returns the comparator of `r` and the signed ratio `n / d`. It returns `MP_UNDEF` if `d` is zero.

  **Call shape [`mp_rat_compare_value`](../../docs/core_catalog/bindings/number.lm2#L720):**

  ```lm2
  number\bigint\imath\mp_rat_compare_value(input_r input_n input_d)
  ```

  **C implementation:** [imrat.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-454)

  Source: [imrat.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-187) · [LMX adapter: number.lm2:710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-710) · [imrat.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-189) · [LMX adapter: number.lm2:710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-710)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_a1086fd046ebdd7c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:189 (imath: mp_rat_compare_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-189) · [LMX adapter: number.lm2:710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-710)

- [`number\bigint\mp_rat_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1396)

  Returns the comparator of `r` and zero.

  **Call shape [`mp_rat_compare_zero`](../../docs/core_catalog/bindings/number.lm2#L1396):**

  ```lm2
  number\bigint\imath\mp_rat_compare_zero(input_r)
  ```

  **C implementation:** [imrat.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-452)

  Source: [imrat.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-184) · [LMX adapter: number.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1390) · [imrat.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-185) · [LMX adapter: number.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1390)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_2cd1b46b20b44186).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:185 (imath: mp_rat_compare_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-185) · [LMX adapter: number.lm2:1390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1390)

- [`number\bigint\mp_rat_is_integer`](../../docs/core_catalog/bindings/number.lm2#L1448)

  Reports whether `r` is an integer, having canonical denominator 1.

  **Call shape [`mp_rat_is_integer`](../../docs/core_catalog/bindings/number.lm2#L1448):**

  ```lm2
  number\bigint\imath\mp_rat_is_integer(input_r)
  ```

  **C implementation:** [imrat.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-473)

  Source: [imrat.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-191) · [LMX adapter: number.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1442) · [imrat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-192) · [LMX adapter: number.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1442)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_18774102c75c9d7c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:192 (imath: mp_rat_is_integer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-192) · [LMX adapter: number.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1442)

- [`number\bigint\mp_rat_sign`](../../docs/core_catalog/bindings/number.lm2#L1438)

  Reports the sign of `r`.

  **Call shape [`mp_rat_sign`](../../docs/core_catalog/bindings/number.lm2#L1438):**

  ```lm2
  number\bigint\imath\mp_rat_sign(input_r)
  ```

  **C implementation:** [imrat.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-179)

  Source: [imrat.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-117) · [LMX adapter: number.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1432) · [imrat.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-118) · [LMX adapter: number.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1432)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_a4bd8d6caacebd86).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:118 (imath: mp_rat_sign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-118) · [LMX adapter: number.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1432)

- [`number\bigint\signed_bin_size`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4947d9db285bfb16)

  **Call form `mp_signed_bin_size`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-316)

  Source: [tommath.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-739) · [LMX description: base_libtommath.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-214)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4947d9db285bfb16).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\signed_rsh`](../../docs/core_catalog/bindings/number.lm2#L1919)

  shift right by a certain bit count with sign extension

  **Call shape [`mp_signed_rsh`](../../docs/core_catalog/bindings/number.lm2#L1919):**

  ```lm2
  number\bigint\libtommath\signed_rsh(input_a input_b input_c)
  ```

  **C implementation:** [bn_mp_signed_rsh.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_signed_rsh.c&lang=en#line-7)

  Source: [bn_mp_signed_rsh.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_signed_rsh.c&lang=en#line-6) · [tommath.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-467) · [LMX adapter: number.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_ef0347ba0b973f26).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="example-capi_c005a5e48cc4df6e"></a>
### LMX example · `mp_int_compare_zero`

Initialize an arbitrary-precision `mp_int` to 42 and compare it with zero.

```lm2
PositiveInteger:
    number\bigint\imath\mp_int: integerValue
    return: int
    run:
        int: sign := number\bigint\imath\mp_int_compare_zero(integerValue)
        return: sign > 0
```

Result 1 indicates a positive number. No conversion to a machine integer is needed.

[`mp_int_compare_zero`](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c005a5e48cc4df6e) · [Reference inputs](../../docs/core_catalog/bindings/numeric_extra_imath.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/numeric_extra_imath.help.lm2#L60)

**Practical examples**

- [Adding exact fractions](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#scenario-more_science_exact_fraction_sum)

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

- [`number\bigint\abs`](../../docs/core_catalog/bindings/number.lm2#L2355)

  b = |a|

  **Call shape [`mp_abs`](../../docs/core_catalog/bindings/number.lm2#L2355):**

  ```lm2
  number\bigint\libtommath\abs(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  b = |a|

  Simple function copies the input and fixes the sign to positive

  </details>

  **C implementation:** [bn_mp_abs.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_abs.c&lang=en#line-10)

  Source: [bn_mp_abs.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_abs.c&lang=en#line-6) · [tommath.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-474) · [LMX adapter: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_f48f701633b0e71e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\add`](../../docs/core_catalog/bindings/number.lm2#L2135)

  c = a + b

  **Call shape [`mp_add`](../../docs/core_catalog/bindings/number.lm2#L2135):**

  ```lm2
  number\bigint\libtommath\add(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  high level addition (handles signs)

  </details>

  **C implementation:** [bn_mp_add.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add.c&lang=en#line-7)

  Source: [bn_mp_add.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add.c&lang=en#line-6) · [tommath.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-483) · [LMX adapter: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_03a2cbfe161da319).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\add_d`](../../docs/core_catalog/bindings/number.lm2#L1979)

  c = a + b

  **Call shape [`mp_add_d`](../../docs/core_catalog/bindings/number.lm2#L1979):**

  ```lm2
  number\bigint\libtommath\add_d(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  single digit addition

  </details>

  **C implementation:** [bn_mp_add_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add_d.c&lang=en#line-7)

  Source: [bn_mp_add_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add_d.c&lang=en#line-6) · [tommath.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-512) · [LMX adapter: number.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1969)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_6c2c62ecfa3479fe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\addmod`](../../docs/core_catalog/bindings/number.lm2#L2064)

  d = a + b (mod c)

  **Call shape [`mp_addmod`](../../docs/core_catalog/bindings/number.lm2#L2064):**

  ```lm2
  number\bigint\libtommath\addmod(input_a input_b input_c input_d)
  ```

  **C implementation:** [bn_mp_addmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_addmod.c&lang=en#line-7)

  Source: [bn_mp_addmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_addmod.c&lang=en#line-6) · [tommath.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-529) · [LMX adapter: number.lm2:2052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2052)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9255715cc5162f3a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\decr`](../../docs/core_catalog/bindings/number.lm2#L3179)

  Decrement "a" by one like "a--". Changes input!

  **Call shape [`mp_decr`](../../docs/core_catalog/bindings/number.lm2#L3179):**

  ```lm2
  number\bigint\libtommath\decr(input_a)
  ```

  <a id="worked-capi_4f3c05bc6a799252"></a>
  **LMX example · `mp_decr`**

  Collect the inputs of `decr` in one method description.

  ```lm2
  ReadDecr:
      @number\bigint\libtommath\mp_int: a
      return: number\bigint\libtommath\mp_err
      run:
          return: number\bigint\libtommath\decr(a)
  ```

  Calling `run` yields a `mp_err` value that another method of the same input type can receive.

  **C implementation:** [bn_mp_decr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_decr.c&lang=en#line-7)

  Source: [bn_mp_decr.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_decr.c&lang=en#line-6) · [tommath.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-504) · [LMX adapter: number.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3173)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4f3c05bc6a799252).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div`](../../docs/core_catalog/bindings/number.lm2#L2246)

  a/b => cb + d == a

  **Call shape [`mp_div`](../../docs/core_catalog/bindings/number.lm2#L2246):**

  ```lm2
  number\bigint\libtommath\div(input_a input_b input_c input_d)
  ```

  **C implementation — source variants:** [bn_mp_div.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=en#line-9) · [bn_mp_div.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=en#line-86)

  Source: [tommath.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-495) · [LMX adapter: number.lm2:2234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2234) · [tommath.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-496) · [LMX adapter: number.lm2:2234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c19155abc8c40dd9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_2`](../../docs/core_catalog/bindings/number.lm2#L2376)

  b = a/2

  **Call shape [`mp_div_2`](../../docs/core_catalog/bindings/number.lm2#L2376):**

  ```lm2
  number\bigint\libtommath\div_2(input_a input_b)
  ```

  **C implementation:** [bn_mp_div_2.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2.c&lang=en#line-7)

  Source: [bn_mp_div_2.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2.c&lang=en#line-6) · [tommath.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-402) · [LMX adapter: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_64a128886b35665d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_2d`](../../docs/core_catalog/bindings/number.lm2#L1936)

  c = a / 2**b, implemented as c = a >> b

  **Call shape [`mp_div_2d`](../../docs/core_catalog/bindings/number.lm2#L1936):**

  ```lm2
  number\bigint\libtommath\div_2d(input_a input_b input_c input_d)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  shift right by a certain bit count (store quotient in c, optional remainder in d)

  </details>

  **C implementation:** [bn_mp_div_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2d.c&lang=en#line-7)

  Source: [bn_mp_div_2d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2d.c&lang=en#line-6) · [tommath.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-399) · [LMX adapter: number.lm2:1924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1924)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d587a1e8459aa0f1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_3`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3f7d19478fbf95a1)

  a/3 => 3c + d == a

  **Call form `mp_div_3`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-78)

  Source: [tommath.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-405) · [LMX description: base_libtommath.lmx:84](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-84) · [tommath.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-406) · [LMX description: base_libtommath.lmx:84](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3f7d19478fbf95a1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\div_d`](../../docs/core_catalog/bindings/number.lm2#L2012)

  a/b => cb + d == a

  **Call shape [`mp_div_d`](../../docs/core_catalog/bindings/number.lm2#L2012):**

  ```lm2
  number\bigint\libtommath\div_d(input_a input_b input_c input_d)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  single digit division (based on routine from MPI)

  </details>

  **C implementation:** [bn_mp_div_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_d.c&lang=en#line-7)

  Source: [bn_mp_div_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_d.c&lang=en#line-6) · [tommath.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-521) · [LMX adapter: number.lm2:2000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2000)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_23b30b0685478908).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\incr`](../../docs/core_catalog/bindings/number.lm2#L3185)

  Increment "a" by one like "a++". Changes input!

  **Call shape [`mp_incr`](../../docs/core_catalog/bindings/number.lm2#L3185):**

  ```lm2
  number\bigint\libtommath\incr(input_a)
  ```

  **C implementation:** [bn_mp_incr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_incr.c&lang=en#line-7)

  Source: [bn_mp_incr.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_incr.c&lang=en#line-6) · [tommath.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-501) · [LMX adapter: number.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3173)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1f7658d910c8c9ee).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_abs`](../../docs/core_catalog/bindings/number.lm2#L1046)

  Sets `c` to the absolute value of `a`.

  **Call shape [`mp_int_abs`](../../docs/core_catalog/bindings/number.lm2#L1046):**

  ```lm2
  number\bigint\imath\mp_int_abs(input_a input_c)
  ```

  **C implementation:** [imath.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-476)

  Source: [imath.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-159) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-160) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_31a805f6f25f2a2e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:160 (imath: mp_int_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-160) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

- [`number\bigint\mp_int_add`](../../docs/core_catalog/bindings/number.lm2#L911)

  Sets `c` to the sum of `a` and `b`.

  **Call shape [`mp_int_add`](../../docs/core_catalog/bindings/number.lm2#L911):**

  ```lm2
  number\bigint\imath\mp_int_add(input_a input_b input_c)
  ```

  **C implementation:** [imath.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-497)

  Source: [imath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-165) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-166) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_8c73713c543b2e41).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:166 (imath: mp_int_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-166) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

- [`number\bigint\mp_int_add_value`](../../docs/core_catalog/bindings/number.lm2#L178)

  Sets `c` to the sum of `a` and `value`.

  **Call shape [`mp_int_add_value`](../../docs/core_catalog/bindings/number.lm2#L178):**

  ```lm2
  number\bigint\imath\mp_int_add_value(input_a input_value input_c)
  ```

  **C implementation:** [imath.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-554)

  Source: [imath.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-168) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166) · [imath.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-169) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6c32e66a4cd2e18c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:169 (imath: mp_int_add_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-169) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166)

- [`number\bigint\mp_int_div`](../../docs/core_catalog/bindings/number.lm2#L1032)

  Sets `q` and `r` to the quotient and remainder of `a / b`, so that the equation `a == b*q + r` is satisfied and `0 <= |r| < |b|`. Division by powers of 2 is detected and handled efficiently.

  **Call shape [`mp_int_div`](../../docs/core_catalog/bindings/number.lm2#L1032):**

  ```lm2
  number\bigint\imath\mp_int_div(input_a input_b input_q input_r)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Either of `q` or `r` may be NULL, but not both, and `q` and `r` may not
  point to the same value.

  </details>

  **C implementation:** [imath.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-734)

  Source: [imath.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-189) · [LMX adapter: number.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1015) · [imath.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-195) · [LMX adapter: number.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1015)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_31417285b56fcab7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:195 (imath: mp_int_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-195) · [LMX adapter: number.lm2:1015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1015)

- [`number\bigint\mp_int_div_pow2`](../../docs/core_catalog/bindings/number.lm2#L247)

  Sets `q` and `r` to the quotient and remainder of `a / 2^p2`. This is a special case for division by powers of two that is more efficient than using ordinary division. Note that `mp_int_div()` will automatically handle this case, this function is for cases where you have only the exponent.

  **Call shape [`mp_int_div_pow2`](../../docs/core_catalog/bindings/number.lm2#L247):**

  ```lm2
  number\bigint\imath\mp_int_div_pow2(input_a input_p2 input_q input_r)
  ```

  **C implementation:** [imath.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-850)

  Source: [imath.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-202) · [LMX adapter: number.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-230) · [imath.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-206) · [LMX adapter: number.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-230)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_3f3907bcb31b2ee0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:206 (imath: mp_int_div_pow2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-206) · [LMX adapter: number.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-230)

- [`number\bigint\mp_int_div_value`](../../docs/core_catalog/bindings/number.lm2#L287)

  Sets `q` and `*r` to the quotient and remainder of `a / value`. Division by powers of 2 is detected and handled efficiently. The remainder is pinned to `0 <= *r < b`. Either of `q` or `r` may be NULL.

  **Call shape [`mp_int_div_value`](../../docs/core_catalog/bindings/number.lm2#L287):**

  ```lm2
  number\bigint\imath\mp_int_div_value(input_a input_value input_q input_r)
  ```

  **C implementation:** [imath.c:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-836)

  Source: [imath.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-197) · [LMX adapter: number.lm2:272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-272) · [imath.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-200) · [LMX adapter: number.lm2:272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-272)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_226aaceb3fbbdfe0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:200 (imath: mp_int_div_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-200) · [LMX adapter: number.lm2:272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-272)

- [`number\bigint\mp_int_mod`](../../docs/core_catalog/bindings/number.lm2#L1127)

  Sets `c` to the remainder of `a / m`. It returns `MP_UNDEF` if `m == 0`, or `MP_RANGE` if `m < 0` . Otherwise the remainder is pinned to `0 <= c < m`.

  **Call shape [`mp_int_mod`](../../docs/core_catalog/bindings/number.lm2#L1127):**

  ```lm2
  number\bigint\imath\mp_int_mod(input_a input_m input_c)
  ```

  **C implementation:** [imath.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-819)

  Source: [imath.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-208) · [LMX adapter: number.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101) · [imath.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-211) · [LMX adapter: number.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f872e5d5283e216b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:211 (imath: mp_int_mod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-211) · [LMX adapter: number.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101)

- [`number\bigint\mp_int_mod_value`](../../docs/core_catalog/bindings/number.lm2#L303)

  Sets `*r` to the remainder of `a / value`. The remainder is pinned to `0 <= r < value`.

  **Call shape [`mp_int_mod_value`](../../docs/core_catalog/bindings/number.lm2#L303):**

  ```lm2
  number\bigint\imath\mp_int_mod_value(input_a input_value input_r)
  ```

  **Implementation in header:** [imath.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-228) · [LMX adapter: number.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-292)

  Source: [imath.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-225) · [LMX adapter: number.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-292) · [imath.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-228) · [LMX adapter: number.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-292)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_17ed5bf29462926b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:228 (imath: mp_int_mod_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-228) · [LMX adapter: number.lm2:292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-292)

- [`number\bigint\mp_int_mul`](../../docs/core_catalog/bindings/number.lm2#L955)

  Sets `c` to the product of `a` and `b`.

  **Call shape [`mp_int_mul`](../../docs/core_catalog/bindings/number.lm2#L955):**

  ```lm2
  number\bigint\imath\mp_int_mul(input_a input_b input_c)
  ```

  **C implementation:** [imath.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-625)

  Source: [imath.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-177) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-178) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d66396d4601772dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:178 (imath: mp_int_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-178) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

- [`number\bigint\mp_int_mul_pow2`](../../docs/core_catalog/bindings/number.lm2#L162)

  Sets `c` to the product of `a` and `2^p2`. Requires `p2 >= 0`.

  **Call shape [`mp_int_mul_pow2`](../../docs/core_catalog/bindings/number.lm2#L162):**

  ```lm2
  number\bigint\imath\mp_int_mul_pow2(input_a input_p2 input_c)
  ```

  **C implementation:** [imath.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-684)

  Source: [imath.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-183) · [LMX adapter: number.lm2:150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-150) · [imath.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-184) · [LMX adapter: number.lm2:150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-150)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_e60f0ab22992d195).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:184 (imath: mp_int_mul_pow2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-184) · [LMX adapter: number.lm2:150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-150)

- [`number\bigint\mp_int_mul_value`](../../docs/core_catalog/bindings/number.lm2#L188)

  Sets `c` to the product of `a` and `value`.

  **Call shape [`mp_int_mul_value`](../../docs/core_catalog/bindings/number.lm2#L188):**

  ```lm2
  number\bigint\imath\mp_int_mul_value(input_a input_value input_c)
  ```

  **C implementation:** [imath.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-675)

  Source: [imath.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-180) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166) · [imath.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-181) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_8d09e862e98daecd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:181 (imath: mp_int_mul_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-181) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166)

- [`number\bigint\mp_int_multiply_threshold`](../../docs/core_catalog/bindings/number.lm2#L1541)

  Sets the number of digits below which multiplication will use the standard quadratic "schoolbook" multiplication algorithm rather than Karatsuba-Ofman. Requires `ndigits >= sizeof(mp_word)`.

  **Call shape [`mp_int_multiply_threshold`](../../docs/core_catalog/bindings/number.lm2#L1541):**

  ```lm2
  number\bigint\imath\mp_int_multiply_threshold(input_ndigits)
  ```

  **C implementation:** [imath.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-166)

  Source: [imath.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-96) · [LMX adapter: number.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1527) · [imath.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-99) · [LMX adapter: number.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1527)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b52ac918d1653fb7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:99 (imath: mp_int_multiply_threshold)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-99) · [LMX adapter: number.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1527)

- [`number\bigint\mp_int_neg`](../../docs/core_catalog/bindings/number.lm2#L1065)

  Sets `c` to the additive inverse (negation) of `a`.

  **Call shape [`mp_int_neg`](../../docs/core_catalog/bindings/number.lm2#L1065):**

  ```lm2
  number\bigint\imath\mp_int_neg(input_a input_c)
  ```

  **C implementation:** [imath.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-486)

  Source: [imath.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-162) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-163) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_ba2bc2199161c812).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:163 (imath: mp_int_neg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-163) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

- [`number\bigint\mp_int_sqr`](../../docs/core_catalog/bindings/number.lm2#L1074)

  Sets `c` to the square of `a`.

  **Call shape [`mp_int_sqr`](../../docs/core_catalog/bindings/number.lm2#L1074):**

  ```lm2
  number\bigint\imath\mp_int_sqr(input_a input_c)
  ```

  **C implementation:** [imath.c:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-697)

  Source: [imath.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-186) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-187) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b82de3fe9268837b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:187 (imath: mp_int_sqr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-187) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

- [`number\bigint\mp_int_sub`](../../docs/core_catalog/bindings/number.lm2#L966)

  Sets `c` to the difference of `a` less `b`.

  **Call shape [`mp_int_sub`](../../docs/core_catalog/bindings/number.lm2#L966):**

  ```lm2
  number\bigint\imath\mp_int_sub(input_a input_b input_c)
  ```

  **C implementation:** [imath.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-563)

  Source: [imath.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-171) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-172) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_e6f519e77770ae96).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:172 (imath: mp_int_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-172) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

- [`number\bigint\mp_int_sub_value`](../../docs/core_catalog/bindings/number.lm2#L198)

  Sets `c` to the difference of `a` less `value`.

  **Call shape [`mp_int_sub_value`](../../docs/core_catalog/bindings/number.lm2#L198):**

  ```lm2
  number\bigint\imath\mp_int_sub_value(input_a input_value input_c)
  ```

  **C implementation:** [imath.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-616)

  Source: [imath.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-174) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166) · [imath.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-175) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d3be7e16a782a2e5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:175 (imath: mp_int_sub_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-175) · [LMX adapter: number.lm2:166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-166)

- [`number\bigint\mp_int_zero`](../../docs/core_catalog/bindings/number.lm2#L1254)

  Sets `z` to zero. The allocated storage of `z` is not changed.

  **Call shape [`mp_int_zero`](../../docs/core_catalog/bindings/number.lm2#L1254):**

  ```lm2
  number\bigint\imath\mp_int_zero(input_z)
  ```

  **C implementation:** [imath.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-468)

  Source: [imath.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-156) · [LMX adapter: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233) · [imath.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-157) · [LMX adapter: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b795f89fa70a50ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:157 (imath: mp_int_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-157) · [LMX adapter: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233)

- [`number\bigint\mod`](../../docs/core_catalog/bindings/number.lm2#L2175)

  c = a mod b, 0 <= c < b

  **Call shape [`mp_mod`](../../docs/core_catalog/bindings/number.lm2#L2175):**

  ```lm2
  number\bigint\libtommath\mod(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  c = a mod b, 0 <= c < b if b > 0, b < c <= 0 if b < 0

  </details>

  **C implementation:** [bn_mp_mod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod.c&lang=en#line-7)

  Source: [bn_mp_mod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod.c&lang=en#line-6) · [tommath.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-498) · [LMX adapter: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3eefdf9ddf1279f9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mod_2d`](../../docs/core_catalog/bindings/number.lm2#L1895)

  c = a mod 2**b

  **Call shape [`mp_mod_2d`](../../docs/core_catalog/bindings/number.lm2#L1895):**

  ```lm2
  number\bigint\libtommath\mod_2d(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  calc a value mod 2**b

  </details>

  **C implementation:** [bn_mp_mod_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_2d.c&lang=en#line-7)

  Source: [bn_mp_mod_2d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_2d.c&lang=en#line-6) · [tommath.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-414) · [LMX adapter: number.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9134862c7215b2b2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mod_d`](../../docs/core_catalog/bindings/number.lm2#L1964)

  c = a mod b, 0 <= c < b

  **Call shape [`mp_mod_d`](../../docs/core_catalog/bindings/number.lm2#L1964):**

  ```lm2
  number\bigint\libtommath\mod_d(input_a input_b input_c)
  ```

  **C implementation:** [bn_mp_mod_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_d.c&lang=en#line-6)

  Source: [tommath.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-524) · [LMX adapter: number.lm2:1954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1954) · [tommath.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-525) · [LMX adapter: number.lm2:1954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1954)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_244c199681f044b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul`](../../docs/core_catalog/bindings/number.lm2#L2183)

  c = a * b

  **Call shape [`mp_mul`](../../docs/core_catalog/bindings/number.lm2#L2183):**

  ```lm2
  number\bigint\libtommath\mul(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  high level multiplication (handles sign)

  </details>

  **C implementation:** [bn_mp_mul.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul.c&lang=en#line-7)

  Source: [bn_mp_mul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul.c&lang=en#line-6) · [tommath.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-489) · [LMX adapter: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_36b2e2a232e5145c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul_2`](../../docs/core_catalog/bindings/number.lm2#L2383)

  b = a*2

  **Call shape [`mp_mul_2`](../../docs/core_catalog/bindings/number.lm2#L2383):**

  ```lm2
  number\bigint\libtommath\mul_2(input_a input_b)
  ```

  **C implementation:** [bn_mp_mul_2.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2.c&lang=en#line-7)

  Source: [bn_mp_mul_2.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2.c&lang=en#line-6) · [tommath.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-411) · [LMX adapter: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_486af8a475fa80f7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul_2d`](../../docs/core_catalog/bindings/number.lm2#L1903)

  c = a * 2**b, implemented as c = a << b

  **Call shape [`mp_mul_2d`](../../docs/core_catalog/bindings/number.lm2#L1903):**

  ```lm2
  number\bigint\libtommath\mul_2d(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  shift left by a certain bit count

  </details>

  **C implementation:** [bn_mp_mul_2d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2d.c&lang=en#line-7)

  Source: [bn_mp_mul_2d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2d.c&lang=en#line-6) · [tommath.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-408) · [LMX adapter: number.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_20dda597d58ddc90).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mul_d`](../../docs/core_catalog/bindings/number.lm2#L1987)

  c = a * b

  **Call shape [`mp_mul_d`](../../docs/core_catalog/bindings/number.lm2#L1987):**

  ```lm2
  number\bigint\libtommath\mul_d(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  multiply by a digit

  </details>

  **C implementation:** [bn_mp_mul_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_d.c&lang=en#line-7)

  Source: [bn_mp_mul_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_d.c&lang=en#line-6) · [tommath.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-518) · [LMX adapter: number.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1969)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e80714d0610555ea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mulmod`](../../docs/core_catalog/bindings/number.lm2#L2073)

  d = a * b (mod c)

  **Call shape [`mp_mulmod`](../../docs/core_catalog/bindings/number.lm2#L2073):**

  ```lm2
  number\bigint\libtommath\mulmod(input_a input_b input_c input_d)
  ```

  **C implementation:** [bn_mp_mulmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mulmod.c&lang=en#line-7)

  Source: [bn_mp_mulmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mulmod.c&lang=en#line-6) · [tommath.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-535) · [LMX adapter: number.lm2:2052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2052)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b3cc9f9592b75f54).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\neg`](../../docs/core_catalog/bindings/number.lm2#L2390)

  b = -a

  **Call shape [`mp_neg`](../../docs/core_catalog/bindings/number.lm2#L2390):**

  ```lm2
  number\bigint\libtommath\neg(input_a input_b)
  ```

  **C implementation:** [bn_mp_neg.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_neg.c&lang=en#line-7)

  Source: [bn_mp_neg.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_neg.c&lang=en#line-6) · [tommath.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-471) · [LMX adapter: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_500cb103e5b222ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqr`](../../docs/core_catalog/bindings/number.lm2#L2397)

  b = a*a

  **Call shape [`mp_sqr`](../../docs/core_catalog/bindings/number.lm2#L2397):**

  ```lm2
  number\bigint\libtommath\sqr(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  computes b = a*a

  </details>

  **C implementation:** [bn_mp_sqr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqr.c&lang=en#line-7)

  Source: [bn_mp_sqr.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqr.c&lang=en#line-6) · [tommath.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-492) · [LMX adapter: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_29d19bbe125cfcf4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sub`](../../docs/core_catalog/bindings/number.lm2#L2207)

  c = a - b

  **Call shape [`mp_sub`](../../docs/core_catalog/bindings/number.lm2#L2207):**

  ```lm2
  number\bigint\libtommath\sub(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  high level subtraction (handles signs)

  </details>

  **C implementation:** [bn_mp_sub.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub.c&lang=en#line-7)

  Source: [bn_mp_sub.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub.c&lang=en#line-6) · [tommath.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-486) · [LMX adapter: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_bd98e352b1f932dd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sub_d`](../../docs/core_catalog/bindings/number.lm2#L1995)

  c = a - b

  **Call shape [`mp_sub_d`](../../docs/core_catalog/bindings/number.lm2#L1995):**

  ```lm2
  number\bigint\libtommath\sub_d(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  single digit subtraction

  </details>

  **C implementation:** [bn_mp_sub_d.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub_d.c&lang=en#line-7)

  Source: [bn_mp_sub_d.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub_d.c&lang=en#line-6) · [tommath.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-515) · [LMX adapter: number.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1969)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_7d7b4366cdb86145).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\submod`](../../docs/core_catalog/bindings/number.lm2#L2082)

  d = a - b (mod c)

  **Call shape [`mp_submod`](../../docs/core_catalog/bindings/number.lm2#L2082):**

  ```lm2
  number\bigint\libtommath\submod(input_a input_b input_c input_d)
  ```

  **C implementation:** [bn_mp_submod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_submod.c&lang=en#line-7)

  Source: [bn_mp_submod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_submod.c&lang=en#line-6) · [tommath.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-532) · [LMX adapter: number.lm2:2052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2052)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4840fb75a07decef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_div_2d`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_29a3ec7f5530c3d9)

  right shift with sign extension

  **Call form `mp_tc_div_2d`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-146)

  Source: [tommath.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-465) · [LMX description: base_libtommath.lmx:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-224) · [tommath.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-466) · [LMX description: base_libtommath.lmx:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-224)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_29a3ec7f5530c3d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\zero`](../../docs/core_catalog/bindings/number.lm2#L3218)

  set to zero

  **Call shape [`mp_zero`](../../docs/core_catalog/bindings/number.lm2#L3218):**

  ```lm2
  number\bigint\libtommath\zero(input_a)
  ```

  **C implementation:** [bn_mp_zero.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_zero.c&lang=en#line-7)

  Source: [bn_mp_zero.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_zero.c&lang=en#line-6) · [tommath.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-297) · [LMX adapter: number.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3201)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_16fed40bb227fa14).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="family-rational-2"></a>
### Rational numbers

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Input rational numbers; in `_int` forms, the second operand is an integer. |
| `c`, `r` | Arithmetic destination; `reduce` reduces `r` in place. |

- [`number\bigint\mp_rat_abs`](../../docs/core_catalog/bindings/number.lm2#L1351)

  Sets `c` to the absolute value of `a`.

  **Call shape [`mp_rat_abs`](../../docs/core_catalog/bindings/number.lm2#L1351):**

  ```lm2
  number\bigint\imath\mp_rat_abs(input_a input_c)
  ```

  **C implementation:** [imrat.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-197)

  Source: [imrat.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-128) · [LMX adapter: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343) · [imrat.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-129) · [LMX adapter: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f07f86521bc86108).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:129 (imath: mp_rat_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-129) · [LMX adapter: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)

- [`number\bigint\mp_rat_add`](../../docs/core_catalog/bindings/number.lm2#L1315)

  Sets `c` to the sum of `a` and `b`.

  **Call shape [`mp_rat_add`](../../docs/core_catalog/bindings/number.lm2#L1315):**

  ```lm2
  number\bigint\imath\mp_rat_add(input_a input_b input_c)
  ```

  **C implementation:** [imrat.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-239)

  Source: [imrat.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-138) · [LMX adapter: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305) · [imrat.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-139) · [LMX adapter: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c4eb05351ba24690).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:139 (imath: mp_rat_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-139) · [LMX adapter: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)

  <a id="scenario-more_science_exact_fraction_sum"></a>
  **Adding exact fractions**

  Add the rational numbers 1/6 and 1/3. Imath stores their numerators and denominators as arbitrary-precision integers and reduces the fraction.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_imath.lm2"

  ExactFractionSum:
      return: int
      run:
          number\bigint\imath\mp_rat: a := number\bigint\mp_rat_alloc()
          number\bigint\imath\mp_rat: b := number\bigint\mp_rat_alloc()
          number\bigint\imath\mp_rat: sum := number\bigint\mp_rat_alloc()
          Standard\assert(a != 0 && b != 0 && sum != 0)
          [32]char: text
          Standard\assert(number\bigint\mp_rat_set_value(a 1 6) = ImathNative\okay())
          Standard\assert(number\bigint\mp_rat_set_value(b 1 3) = ImathNative\okay())
          Standard\assert(number\bigint\mp_rat_add(a b sum) = ImathNative\okay())
          Standard\assert(number\bigint\mp_rat_to_string(sum 10 @text[0] 32) = ImathNative\okay())
          Standard\assert(Standard\strcmp(@text[0] "1/2") = 0)
          number\bigint\mp_rat_free(sum)
          number\bigint\mp_rat_free(b)
          number\bigint\mp_rat_free(a)
          Standard\puts("1/6 + 1/3 = 1/2")
          return: 0
  ```

  The result’s string representation is 1/2. Release all three rational values after checking it.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exact_fraction_sum.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_exact_fraction_sum.lm3&lang=en&ref=main#line-1)

- [`number\bigint\mp_rat_add_int`](../../docs/core_catalog/bindings/number.lm2#L480)

  Sets `c` to the sum of `a` and integer `b`.

  **Call shape [`mp_rat_add_int`](../../docs/core_catalog/bindings/number.lm2#L480):**

  ```lm2
  number\bigint\imath\mp_rat_add_int(input_a input_b input_c)
  ```

  **C implementation:** [imrat.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-291)

  Source: [imrat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-151) · [LMX adapter: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imrat.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-152) · [LMX adapter: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b23fb5c0f7f1da01).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:152 (imath: mp_rat_add_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-152) · [LMX adapter: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)

- [`number\bigint\mp_rat_div`](../../docs/core_catalog/bindings/number.lm2#L1323)

  Sets `c` to the ratio `a / b` if that ratio is defined. It returns `MP_UNDEF` if `b` is zero.

  **Call shape [`mp_rat_div`](../../docs/core_catalog/bindings/number.lm2#L1323):**

  ```lm2
  number\bigint\imath\mp_rat_div(input_a input_b input_c)
  ```

  **C implementation:** [imrat.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-263)

  Source: [imrat.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-147) · [LMX adapter: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305) · [imrat.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-149) · [LMX adapter: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_2b90c0fcb939a8b5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:149 (imath: mp_rat_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-149) · [LMX adapter: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)

- [`number\bigint\mp_rat_div_int`](../../docs/core_catalog/bindings/number.lm2#L489)

  Sets `c` to the ratio `a / b` if that ratio is defined. It returns `MP_UNDEF` if `b` is zero.

  **Call shape [`mp_rat_div_int`](../../docs/core_catalog/bindings/number.lm2#L489):**

  ```lm2
  number\bigint\imath\mp_rat_div_int(input_a input_b input_c)
  ```

  **C implementation:** [imrat.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-324)

  Source: [imrat.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-160) · [LMX adapter: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imrat.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-162) · [LMX adapter: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_7756f6525637e8ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:162 (imath: mp_rat_div_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-162) · [LMX adapter: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)

- [`number\bigint\mp_rat_mul`](../../docs/core_catalog/bindings/number.lm2#L1331)

  Sets `c` to the product of `a` and `b`.

  **Call shape [`mp_rat_mul`](../../docs/core_catalog/bindings/number.lm2#L1331):**

  ```lm2
  number\bigint\imath\mp_rat_mul(input_a input_b input_c)
  ```

  **C implementation:** [imrat.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-247)

  Source: [imrat.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-144) · [LMX adapter: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305) · [imrat.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-145) · [LMX adapter: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_a803704972e074a1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:145 (imath: mp_rat_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-145) · [LMX adapter: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)

- [`number\bigint\mp_rat_mul_int`](../../docs/core_catalog/bindings/number.lm2#L498)

  Sets `c` to the product of `a` and integer `b`.

  **Call shape [`mp_rat_mul_int`](../../docs/core_catalog/bindings/number.lm2#L498):**

  ```lm2
  number\bigint\imath\mp_rat_mul_int(input_a input_b input_c)
  ```

  **C implementation:** [imrat.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-311)

  Source: [imrat.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-157) · [LMX adapter: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imrat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-158) · [LMX adapter: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_9105874e25186fd0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:158 (imath: mp_rat_mul_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-158) · [LMX adapter: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)

- [`number\bigint\mp_rat_neg`](../../docs/core_catalog/bindings/number.lm2#L1366)

  Sets `c` to the absolute value of `a`.

  **Call shape [`mp_rat_neg`](../../docs/core_catalog/bindings/number.lm2#L1366):**

  ```lm2
  number\bigint\imath\mp_rat_neg(input_a input_c)
  ```

  **C implementation:** [imrat.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-208)

  Source: [imrat.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-131) · [LMX adapter: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343) · [imrat.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-132) · [LMX adapter: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_00a85e93572b2406).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:132 (imath: mp_rat_neg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-132) · [LMX adapter: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)

- [`number\bigint\mp_rat_recip`](../../docs/core_catalog/bindings/number.lm2#L1373)

  Sets `c` to the reciprocal of `a` if the reciprocal is defined. It returns `MP_UNDEF` if `a` is zero.

  **Call shape [`mp_rat_recip`](../../docs/core_catalog/bindings/number.lm2#L1373):**

  ```lm2
  number\bigint\imath\mp_rat_recip(input_a input_c)
  ```

  **C implementation:** [imrat.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-219)

  Source: [imrat.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-134) · [LMX adapter: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343) · [imrat.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-136) · [LMX adapter: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_093edffecb5608ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:136 (imath: mp_rat_recip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-136) · [LMX adapter: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)

- [`number\bigint\mp_rat_sub`](../../docs/core_catalog/bindings/number.lm2#L1339)

  Sets `c` to the difference of `a` less `b`.

  **Call shape [`mp_rat_sub`](../../docs/core_catalog/bindings/number.lm2#L1339):**

  ```lm2
  number\bigint\imath\mp_rat_sub(input_a input_b input_c)
  ```

  **C implementation:** [imrat.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-243)

  Source: [imrat.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-141) · [LMX adapter: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305) · [imrat.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-142) · [LMX adapter: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_9c2acb0d119e956d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:142 (imath: mp_rat_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-142) · [LMX adapter: number.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1305)

- [`number\bigint\mp_rat_sub_int`](../../docs/core_catalog/bindings/number.lm2#L507)

  Sets `c` to the difference of `a` less integer `b`.

  **Call shape [`mp_rat_sub_int`](../../docs/core_catalog/bindings/number.lm2#L507):**

  ```lm2
  number\bigint\imath\mp_rat_sub_int(input_a input_b input_c)
  ```

  **C implementation:** [imrat.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-301)

  Source: [imrat.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-154) · [LMX adapter: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469) · [imrat.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-155) · [LMX adapter: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_46f5bce4b1b8dd63).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:155 (imath: mp_rat_sub_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-155) · [LMX adapter: number.lm2:469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-469)

- [`number\bigint\mp_rat_zero`](../../docs/core_catalog/bindings/number.lm2#L1470)

  Sets `r` to zero. The allocated storage of `r` is not changed.

  **Call shape [`mp_rat_zero`](../../docs/core_catalog/bindings/number.lm2#L1470):**

  ```lm2
  number\bigint\imath\mp_rat_zero(input_r)
  ```

  <a id="worked-capi_6b770423b24a6e73"></a>
  **LMX example · `mp_rat_zero`**

  Count calls to `mp_rat_zero` while processing the next item.

  ```lm2
  if: hasItem
      number\bigint\imath\mp_rat_zero(r)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [imrat.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-192)

  Source: [imrat.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-125) · [LMX adapter: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452) · [imrat.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-126) · [LMX adapter: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6b770423b24a6e73).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:126 (imath: mp_rat_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-126) · [LMX adapter: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452)

<a id="purpose-bits"></a>
## Bit operations and shifts

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Integer bitwise operands; in shift forms, `b` gives the bit count. |
| `c`, `z` | Destination; operations without a separate destination modify the supplied number. |

- [`number\bigint\and`](../../docs/core_catalog/bindings/number.lm2#L2143)

  two complement and

  **Call shape [`mp_and`](../../docs/core_catalog/bindings/number.lm2#L2143):**

  ```lm2
  number\bigint\libtommath\and(input_a input_b input_c)
  ```

  **C implementation:** [bn_mp_and.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_and.c&lang=en#line-7)

  Source: [bn_mp_and.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_and.c&lang=en#line-6) · [tommath.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-460) · [LMX adapter: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a961e3c61cc8ca81).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\cnt_lsb`](../../docs/core_catalog/bindings/number.lm2#L3036)

  Counts the number of lsbs which are zero before the first zero bit

  **Call shape [`mp_cnt_lsb`](../../docs/core_catalog/bindings/number.lm2#L3036):**

  ```lm2
  number\bigint\libtommath\cnt_lsb(input_a)
  ```

  **C implementation:** [bn_mp_cnt_lsb.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cnt_lsb.c&lang=en#line-11)

  Source: [bn_mp_cnt_lsb.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cnt_lsb.c&lang=en#line-10) · [tommath.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-420) · [LMX adapter: number.lm2:3030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3030)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9670897f3a7aa1e7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\complement`](../../docs/core_catalog/bindings/number.lm2#L2362)

  b = ~a (bitwise not, two complement)

  **Call shape [`mp_complement`](../../docs/core_catalog/bindings/number.lm2#L2362):**

  ```lm2
  number\bigint\libtommath\complement(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  b = ~a

  </details>

  **C implementation:** [bn_mp_complement.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_complement.c&lang=en#line-7)

  Source: [bn_mp_complement.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_complement.c&lang=en#line-6) · [tommath.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-462) · [LMX adapter: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_43aee53d3bdb5673).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\count_bits`](../../docs/core_catalog/bindings/number.lm2#L3042)

  ---> radix conversion <---

  **Call shape [`mp_count_bits`](../../docs/core_catalog/bindings/number.lm2#L3042):**

  ```lm2
  number\bigint\libtommath\count_bits(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  returns the number of bits in an int

  </details>

  **C implementation:** [bn_mp_count_bits.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_count_bits.c&lang=en#line-7)

  Source: [bn_mp_count_bits.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_count_bits.c&lang=en#line-6) · [tommath.h:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-730) · [LMX adapter: number.lm2:3030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3030)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_4bbad46bb4a08c8e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_count_bits`](../../docs/core_catalog/bindings/number.lm2#L1204)

  Returns the number of significant bits in `z`.

  **Call shape [`mp_int_count_bits`](../../docs/core_catalog/bindings/number.lm2#L1204):**

  ```lm2
  number\bigint\imath\mp_int_count_bits(input_z)
  ```

  <a id="worked-capi_4035b2b0b90684c3"></a>
  **LMX example · `mp_int_count_bits`**

  Collect the inputs of `mp_int_count_bits` in one method description.

  ```lm2
  ReadMpIntCountBits:
      number\bigint\imath\mp_int: z
      return: number\bigint\imath\mp_size
      run:
          return: number\bigint\imath\mp_int_count_bits(z)
  ```

  Calling `run` yields a `mp_size` value that another method of the same input type can receive.

  **C implementation:** [imath.c:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1524)

  Source: [imath.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-368) · [LMX adapter: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190) · [imath.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-369) · [LMX adapter: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_4035b2b0b90684c3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:369 (imath: mp_int_count_bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-369) · [LMX adapter: number.lm2:1190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1190)

- [`number\bigint\lshd`](../../docs/core_catalog/bindings/number.lm2#L2556)

  left shift by "b" digits

  **Call shape [`mp_lshd`](../../docs/core_catalog/bindings/number.lm2#L2556):**

  ```lm2
  number\bigint\libtommath\lshd(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  shift left a certain amount of digits

  </details>

  **C implementation:** [bn_mp_lshd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lshd.c&lang=en#line-7)

  Source: [bn_mp_lshd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lshd.c&lang=en#line-6) · [tommath.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-396) · [LMX adapter: number.lm2:2548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2548)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b09432b6bd8cbebd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\or`](../../docs/core_catalog/bindings/number.lm2#L2191)

  two complement or

  **Call shape [`mp_or`](../../docs/core_catalog/bindings/number.lm2#L2191):**

  ```lm2
  number\bigint\libtommath\or(input_a input_b input_c)
  ```

  **C implementation:** [bn_mp_or.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_or.c&lang=en#line-7)

  Source: [bn_mp_or.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_or.c&lang=en#line-6) · [tommath.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-456) · [LMX adapter: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3681e4c001570eff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\rshd`](../../docs/core_catalog/bindings/number.lm2#L2575)

  right shift by "b" digits

  **Call shape [`mp_rshd`](../../docs/core_catalog/bindings/number.lm2#L2575):**

  ```lm2
  number\bigint\libtommath\rshd(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  shift right a certain amount of digits

  </details>

  **C implementation:** [bn_mp_rshd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rshd.c&lang=en#line-7)

  Source: [bn_mp_rshd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rshd.c&lang=en#line-6) · [tommath.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-393) · [LMX adapter: number.lm2:2568](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2568)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_ec89ea52dda71902).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_and`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2b330026a0a322c8)

  c = a AND b (two complement)

  **Call form `mp_tc_and`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-128)

  Source: [tommath.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-458) · [LMX description: base_libtommath.lmx:223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-223) · [tommath.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-459) · [LMX description: base_libtommath.lmx:223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-223)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2b330026a0a322c8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_or`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9b41d7077a18fb99)

  c = a OR b (two complement)

  **Call form `mp_tc_or`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-134)

  Source: [tommath.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-454) · [LMX description: base_libtommath.lmx:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-225) · [tommath.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-455) · [LMX description: base_libtommath.lmx:225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9b41d7077a18fb99).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\tc_xor`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_daec448a93946ab0)

  c = a XOR b (two complement)

  **Call form `mp_tc_xor`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-140)

  Source: [tommath.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-450) · [LMX description: base_libtommath.lmx:226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-226) · [tommath.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-451) · [LMX description: base_libtommath.lmx:226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-226)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_daec448a93946ab0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\xor`](../../docs/core_catalog/bindings/number.lm2#L2215)

  two complement xor

  **Call shape [`mp_xor`](../../docs/core_catalog/bindings/number.lm2#L2215):**

  ```lm2
  number\bigint\libtommath\xor(input_a input_b input_c)
  ```

  **C implementation:** [bn_mp_xor.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_xor.c&lang=en#line-7)

  Source: [bn_mp_xor.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_xor.c&lang=en#line-6) · [tommath.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-452) · [LMX adapter: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2a44efa7e77c9700).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="purpose-rounding"></a>
## Rounding and precision

**Arguments:** `ndigits` — Machine-digit count specifying the default storage capacity for newly created imath numbers.

- [`number\bigint\mp_int_default_precision`](../../docs/core_catalog/bindings/number.lm2#L1534)

  Sets the default number of digits allocated to an `mp_int` constructed by `mp_int_init_size()` with `prec == 0`. Allocations are rounded up to multiples of this value. `MP_DEFAULT_PREC` is the default value. Requires `ndigits > 0`.

  **Call shape [`mp_int_default_precision`](../../docs/core_catalog/bindings/number.lm2#L1534):**

  ```lm2
  number\bigint\imath\mp_int_default_precision(input_ndigits)
  ```

  <a id="worked-capi_c4a5d88c5d657b33"></a>
  **LMX example · `mp_int_default_precision`**

  Count calls to `mp_int_default_precision` while processing the next item.

  ```lm2
  if: hasItem
      number\bigint\imath\mp_int_default_precision(ndigits)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [imath.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-158)

  Source: [imath.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-90) · [LMX adapter: number.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1527) · [imath.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-94) · [LMX adapter: number.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1527)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c4a5d88c5d657b33).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:94 (imath: mp_int_default_precision)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-94) · [LMX adapter: number.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1527)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `base` | Base and exponent, or the root degree. |
| `c`, `ret` | Result destination. |
| `fast` | Selects the accelerated algorithm in the form accepting this parameter. |

- [`number\bigint\op_2expt`](../../docs/core_catalog/bindings/number.lm2#L2564)

  computes a = 2**b

  **Call shape [`mp_2expt`](../../docs/core_catalog/bindings/number.lm2#L2564):**

  ```lm2
  number\bigint\libtommath\op_2expt(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  computes a = 2**b

  Simple algorithm which zeroes the int, grows it then just sets one bit
  as required.

  </details>

  **C implementation:** [bn_mp_2expt.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_2expt.c&lang=en#line-11)

  Source: [bn_mp_2expt.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_2expt.c&lang=en#line-6) · [tommath.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-417) · [LMX adapter: number.lm2:2548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2548)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_7bf0305c58d102b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

  <a id="scenario-more_science_hundred_bit_integer"></a>
  **An integer wider than 64 bits**

  Compute 2¹⁰⁰ using an arbitrary-precision integer. Convert it to decimal with room for its 31 digits and a terminating zero.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_libtommath.lm2"

  HundredBitInteger:
      return: int
      run:
          number\bigint\libtommath\mp_int: value
          [32]char: text
          Standard\assert(number\bigint\init(@value) = LibTomMathNative\okay())
          Standard\assert(number\bigint\op_2expt(@value 100) = LibTomMathNative\okay())
          Standard\assert(number\bigint\to_radix(@value @text[0] 32 0 10) = LibTomMathNative\okay())
          Standard\assert(Standard\strcmp(@text[0] "1267650600228229401496703205376") = 0)
          number\bigint\clear(@value)
          Standard\puts("2^100 = 1267650600228229401496703205376")
          return: 0
  ```

  The exact result is 1267650600228229401496703205376. Check the entire string and release the integer’s internal digits.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_hundred_bit_integer.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_hundred_bit_integer.lm3&lang=en&ref=main#line-1)

- [`number\bigint\expt_d`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e51991dbf753d87d)

  **Call form `mp_expt_d`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-244)

  Source: [tommath.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-560) · [LMX description: base_libtommath.lmx:92](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e51991dbf753d87d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_d_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_faa180432200c00b)

  **Call form `mp_expt_d_ex`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-234)

  Source: [tommath.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-561) · [LMX description: base_libtommath.lmx:93](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-93) · [bn_deprecated.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_faa180432200c00b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_n`](../../docs/core_catalog/bindings/number.lm2#L1887)

  c = a**b

  **Call shape [`mp_expt_n`](../../docs/core_catalog/bindings/number.lm2#L1887):**

  ```lm2
  number\bigint\libtommath\expt_n(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  calculate c = a**b  using a square-multiply algorithm

  </details>

  **C implementation:** [bn_mp_expt_n.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_expt_n.c&lang=en#line-7)

  Source: [bn_mp_expt_n.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_expt_n.c&lang=en#line-6) · [tommath.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-557) · [LMX adapter: number.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a780d15b3d001aeb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\expt_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e96d4cc438076720)

  **Call form `mp_expt_u32`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-253)

  Source: [tommath.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-559) · [LMX description: base_libtommath.lmx:95](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-95)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e96d4cc438076720).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_expt`](../../docs/core_catalog/bindings/number.lm2#L214)

  Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE` if `b < 0`.

  **Call shape [`mp_int_expt`](../../docs/core_catalog/bindings/number.lm2#L214):**

  ```lm2
  number\bigint\imath\mp_int_expt(input_a input_b input_c)
  ```

  **C implementation:** [imath.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-865)

  Source: [imath.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-213) · [LMX adapter: number.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-202) · [imath.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-215) · [LMX adapter: number.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-202)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f662a9524940e68c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:215 (imath: mp_int_expt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-215) · [LMX adapter: number.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-202)

- [`number\bigint\mp_int_expt_full`](../../docs/core_catalog/bindings/number.lm2#L922)

  Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE`) if `b < 0`.

  **Call shape [`mp_int_expt_full`](../../docs/core_catalog/bindings/number.lm2#L922):**

  ```lm2
  number\bigint\imath\mp_int_expt_full(input_a input_b input_c)
  ```

  **C implementation:** [imath.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-913)

  Source: [imath.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-221) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-223) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_c1beb035c3b8a404).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:223 (imath: mp_int_expt_full)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-223) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

- [`number\bigint\mp_int_expt_value`](../../docs/core_catalog/bindings/number.lm2#L789)

  Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE` if `b < 0`.

  **Call shape [`mp_int_expt_value`](../../docs/core_catalog/bindings/number.lm2#L789):**

  ```lm2
  number\bigint\imath\mp_int_expt_value(input_a input_b input_c)
  ```

  **C implementation:** [imath.c:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-889)

  Source: [imath.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-217) · [LMX adapter: number.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-778) · [imath.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-219) · [LMX adapter: number.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-778)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_3797a1aa9e1d36b9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:219 (imath: mp_int_expt_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-219) · [LMX adapter: number.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-778)

- [`number\bigint\mp_int_root`](../../docs/core_catalog/bindings/number.lm2#L225)

  Sets `c` to the greatest integer not less than the `b`th root of `a`, using Newton's root-finding algorithm. It returns `MP_UNDEF` if `a < 0` and `b` is even.

  **Call shape [`mp_int_root`](../../docs/core_catalog/bindings/number.lm2#L225):**

  ```lm2
  number\bigint\imath\mp_int_root(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Implementation of Newton's root finding method, based loosely on a patch
  contributed by Hal Finkel <half@halssoftware.com>
  modified by M. J. Fromberger.

  </details>

  **C implementation:** [imath.c:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1310)

  Source: [imath.c:1306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1306) · [imath.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-304) · [LMX adapter: number.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-202)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d4756115fe9df6f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:307 (imath: mp_int_root)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-307) · [LMX adapter: number.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-202)

- [`number\bigint\mp_int_sqrt`](../../docs/core_catalog/bindings/number.lm2#L1084)

  Sets `c` to the greatest integer not less than the square root of `a`. This is a special case of `mp_int_root()`.

  **Call shape [`mp_int_sqrt`](../../docs/core_catalog/bindings/number.lm2#L1084):**

  ```lm2
  number\bigint\imath\mp_int_sqrt(input_a input_c)
  ```

  <a id="worked-capi_329d8178587c8d73"></a>
  **LMX example · `mp_int_sqrt`**

  Collect the inputs of `mp_int_sqrt` in one method description.

  ```lm2
  ReadMpIntSqrt:
      number\bigint\imath\mp_int: a
      number\bigint\imath\mp_int: c
      return: number\bigint\imath\mp_result
      run:
          return: number\bigint\imath\mp_int_sqrt(a c)
  ```

  Calling `run` yields a `mp_result` value that another method of the same input type can receive.

  **Implementation in header:** [imath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-312) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

  Source: [imath.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-309) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-312) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_329d8178587c8d73).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:312 (imath: mp_int_sqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-312) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

- [`number\bigint\log_n`](../../docs/core_catalog/bindings/number.lm2#L1840)

  Integer logarithm to integer base

  **Call shape [`mp_log_n`](../../docs/core_catalog/bindings/number.lm2#L1840):**

  ```lm2
  number\bigint\libtommath\log_n(input_a input_base input_c)
  ```

  **C implementation:** [bn_mp_log_n.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_log_n.c&lang=en#line-6)

  Source: [tommath.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-553) · [LMX adapter: number.lm2:1830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1830) · [tommath.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-554) · [LMX adapter: number.lm2:1830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1830)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d5b4081c9fd2e24d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\log_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_77d4ecf2485fd4db)

  **Call form `mp_log_u32`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-221)

  Source: [tommath.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-555) · [LMX description: base_libtommath.lmx:147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_77d4ecf2485fd4db).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\n_root`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d91ded948cc87e45)

  **Call form `mp_n_root`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-272)

  Source: [tommath.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-569) · [LMX description: base_libtommath.lmx:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d91ded948cc87e45).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\n_root_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c0e5e0c8808e062d)

  **Call form `mp_n_root_ex`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-262)

  Source: [tommath.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-570) · [LMX description: base_libtommath.lmx:162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-162) · [bn_deprecated.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c0e5e0c8808e062d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_rat_expt`](../../docs/core_catalog/bindings/number.lm2#L690)

  Sets `c` to the value of `a` raised to the `b` power. It returns `MP_RANGE` if `b < 0`.

  **Call shape [`mp_rat_expt`](../../docs/core_catalog/bindings/number.lm2#L690):**

  ```lm2
  number\bigint\imath\mp_rat_expt(input_a input_b input_c)
  ```

  **C implementation:** [imrat.c:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-340)

  Source: [imrat.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-164) · [LMX adapter: number.lm2:680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-680) · [imrat.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-166) · [LMX adapter: number.lm2:680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-680)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6f728d6bf0d2ed23).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:166 (imath: mp_rat_expt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-166) · [LMX adapter: number.lm2:680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-680)

- [`number\bigint\root_n`](../../docs/core_catalog/bindings/number.lm2#L1911)

  finds one of the b'th root of a, such that |c|**b <= |a|

  **Call shape [`mp_root_n`](../../docs/core_catalog/bindings/number.lm2#L1911):**

  ```lm2
  number\bigint\libtommath\root_n(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  returns error if a < 0 and b is even

  find the n'th root of an integer

  Result found such that (c)**b <= a and (c+1)**b > a

  This algorithm uses Newton's approximation
  x[i+1] = x[i] - f(x[i])/f'(x[i])
  which will find the root in log(N) time where
  each step involves a fair bit.

  </details>

  **C implementation:** [bn_mp_root_n.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_root_n.c&lang=en#line-15)

  Source: [bn_mp_root_n.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_root_n.c&lang=en#line-6) · [tommath.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-563) · [LMX adapter: number.lm2:1876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_30716cd3a5c41069).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\root_u32`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0b572148d32896ad)

  **Call form `mp_root_u32`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-281)

  Source: [tommath.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-568) · [LMX description: base_libtommath.lmx:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-197)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0b572148d32896ad).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqrt`](../../docs/core_catalog/bindings/number.lm2#L2421)

  special sqrt algo

  **Call shape [`mp_sqrt`](../../docs/core_catalog/bindings/number.lm2#L2421):**

  ```lm2
  number\bigint\libtommath\sqrt(input_arg input_ret)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this function is less generic than mp_n_root, simpler and faster

  </details>

  **C implementation:** [bn_mp_sqrt.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrt.c&lang=en#line-7)

  Source: [bn_mp_sqrt.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrt.c&lang=en#line-6) · [tommath.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-572) · [LMX adapter: number.lm2:2413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2413)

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

- [`number\bigint\dr_is_modulus`](../../docs/core_catalog/bindings/number.lm2#L3082)

  returns 1 if a is a valid DR modulus

  **Call shape [`mp_dr_is_modulus`](../../docs/core_catalog/bindings/number.lm2#L3082):**

  ```lm2
  number\bigint\libtommath\dr_is_modulus(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  determines if a number is a valid DR modulus

  </details>

  **C implementation:** [bn_mp_dr_is_modulus.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_is_modulus.c&lang=en#line-7)

  Source: [bn_mp_dr_is_modulus.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_is_modulus.c&lang=en#line-6) · [tommath.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-608) · [LMX adapter: number.lm2:3076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3076)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1fcb3bc6774ec982).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\dr_reduce`](../../docs/core_catalog/bindings/number.lm2#L2782)

  reduces a modulo n using the Diminished Radix method

  **Call shape [`mp_dr_reduce`](../../docs/core_catalog/bindings/number.lm2#L2782):**

  ```lm2
  number\bigint\libtommath\dr_reduce(input_x input_n input_k)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reduce "x" in place modulo "n" using the Diminished Radix algorithm.

  Based on algorithm from the paper

  "Generating Efficient Primes for Discrete Log Cryptosystems"
  Chae Hoon Lim, Pil Joong Lee,
  POSTECH Information Research Laboratories

  The modulus must be of a special format [see manual]

  Has been modified to use algorithm 7.10 from the LTM book instead

  Input x must be in the range 0 <= x <= (n-1)**2

  </details>

  **C implementation:** [bn_mp_dr_reduce.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_reduce.c&lang=en#line-20)

  Source: [bn_mp_dr_reduce.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_reduce.c&lang=en#line-6) · [tommath.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-614) · [LMX adapter: number.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2772)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9978f7ce57f85710).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\dr_setup`](../../docs/core_catalog/bindings/number.lm2#L2329)

  sets the value of "d" required for mp_dr_reduce

  **Call shape [`mp_dr_setup`](../../docs/core_catalog/bindings/number.lm2#L2329):**

  ```lm2
  number\bigint\libtommath\dr_setup(input_a input_d)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  determines the setup value

  </details>

  **C implementation:** [bn_mp_dr_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_setup.c&lang=en#line-7)

  Source: [bn_mp_dr_setup.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_setup.c&lang=en#line-6) · [tommath.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-611) · [LMX adapter: number.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2321)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_9ad190ad064b1d0c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\exptmod`](../../docs/core_catalog/bindings/number.lm2#L2048)

  Y = G**X (mod P)

  **Call shape [`mp_exptmod`](../../docs/core_catalog/bindings/number.lm2#L2048):**

  ```lm2
  number\bigint\libtommath\exptmod(input_G input_X input_P input_Y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this is a shell function that calls either the normal or Montgomery
  exptmod functions.  Originally the call to the montgomery code was
  embedded in the normal function but that wasted alot of stack space
  for nothing (since 99% of the time the Montgomery code would be called)

  </details>

  **C implementation:** [bn_mp_exptmod.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exptmod.c&lang=en#line-11)

  Source: [bn_mp_exptmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exptmod.c&lang=en#line-6) · [tommath.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-635) · [LMX adapter: number.lm2:2036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2036)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5d958ebb15a49453).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\exteuclid`](../../docs/core_catalog/bindings/number.lm2#L2265)

  produces value such that U1*a + U2*b = U3

  **Call shape [`mp_exteuclid`](../../docs/core_catalog/bindings/number.lm2#L2265):**

  ```lm2
  number\bigint\libtommath\exteuclid(input_a input_b input_U1 input_U2 input_U3)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Extended euclidean algorithm of (a, b) produces
  a*u1 + b*u2 = u3

  </details>

  **C implementation:** [bn_mp_exteuclid.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exteuclid.c&lang=en#line-9)

  Source: [bn_mp_exteuclid.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exteuclid.c&lang=en#line-6) · [tommath.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-547) · [LMX adapter: number.lm2:2251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2251)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cf3d22fd7e46915b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\gcd`](../../docs/core_catalog/bindings/number.lm2#L2151)

  c = (a, b)

  **Call shape [`mp_gcd`](../../docs/core_catalog/bindings/number.lm2#L2151):**

  ```lm2
  number\bigint\libtommath\gcd(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Greatest Common Divisor using the binary method

  </details>

  **C implementation:** [bn_mp_gcd.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_gcd.c&lang=en#line-7)

  Source: [bn_mp_gcd.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_gcd.c&lang=en#line-6) · [tommath.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-544) · [LMX adapter: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_957948db98088987).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_divisible_value`](../../docs/core_catalog/bindings/number.lm2#L111)

  Reports whether `a` is divisible by `v`.

  **Call shape [`mp_int_divisible_value`](../../docs/core_catalog/bindings/number.lm2#L111):**

  ```lm2
  number\bigint\imath\mp_int_divisible_value(input_a input_v)
  ```

  <a id="worked-capi_931e35ff38e82c55"></a>
  **LMX example · `mp_int_divisible_value`**

  Record the answer from `mp_int_divisible_value` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := number\bigint\imath\mp_int_divisible_value(a v)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [imath.c:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1291)

  Source: [imath.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-248) · [LMX adapter: number.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-102) · [imath.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-249) · [LMX adapter: number.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_931e35ff38e82c55).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:249 (imath: mp_int_divisible_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-249) · [LMX adapter: number.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-102)

- [`number\bigint\mp_int_egcd`](../../docs/core_catalog/bindings/number.lm2#L990)

  Sets `c` to the greatest common divisor of `a` and `b`, and sets `x` and `y` to values satisfying Bezout's identity `gcd(a, b) = ax + by`.

  **Call shape [`mp_int_egcd`](../../docs/core_catalog/bindings/number.lm2#L990):**

  ```lm2
  number\bigint\imath\mp_int_egcd(input_a input_b input_c input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It returns `MP_UNDEF` if the GCD is undefined, such as for example if `a`
  and `b` are both zero.

  This is the binary GCD algorithm again, but this time we keep track of the
  elementary matrix operations as we go, so we can get values x and y
  satisfying c = ax + by.

  </details>

  **C implementation:** [imath.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1175)

  Source: [imath.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1171) · [imath.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-291) · [LMX adapter: number.lm2:970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-970)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_0cd46d6c9fb571c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:296 (imath: mp_int_egcd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-296) · [LMX adapter: number.lm2:970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-970)

- [`number\bigint\mp_int_exptmod`](../../docs/core_catalog/bindings/number.lm2#L1011)

  Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`. It returns `MP_RANGE` if `b < 0` or `MP_UNDEF` if `m == 0`.

  **Call shape [`mp_int_exptmod`](../../docs/core_catalog/bindings/number.lm2#L1011):**

  ```lm2
  number\bigint\imath\mp_int_exptmod(input_a input_b input_m input_c)
  ```

  **C implementation:** [imath.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1001)

  Source: [imath.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-255) · [LMX adapter: number.lm2:994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-994) · [imath.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-257) · [LMX adapter: number.lm2:994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-994)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_e364ac30c62b8c42).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:257 (imath: mp_int_exptmod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-257) · [LMX adapter: number.lm2:994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-994)

- [`number\bigint\mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/number.lm2#L773)

  Sets `c` to the value of `value` raised to the `b` power, modulo `m`. It returns `MP_RANGE` if `b < 0` or `MP_UNDEF` if `m == 0`.

  **Call shape [`mp_int_exptmod_bvalue`](../../docs/core_catalog/bindings/number.lm2#L773):**

  ```lm2
  number\bigint\imath\mp_int_exptmod_bvalue(input_value input_b input_m input_c)
  ```

  **C implementation:** [imath.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1039)

  Source: [imath.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-263) · [LMX adapter: number.lm2:757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-757) · [imath.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-265) · [LMX adapter: number.lm2:757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-757)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b2ba632e27016e7a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:265 (imath: mp_int_exptmod_bvalue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-265) · [LMX adapter: number.lm2:757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-757)

- [`number\bigint\mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/number.lm2#L267)

  Sets `c` to the value of `a` raised to the `value` power, modulo `m`. It returns `MP_RANGE` if `value < 0` or `MP_UNDEF` if `m == 0`.

  **Call shape [`mp_int_exptmod_evalue`](../../docs/core_catalog/bindings/number.lm2#L267):**

  ```lm2
  number\bigint\imath\mp_int_exptmod_evalue(input_a input_value input_m input_c)
  ```

  **C implementation:** [imath.c:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1030)

  Source: [imath.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-259) · [LMX adapter: number.lm2:251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-251) · [imath.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-261) · [LMX adapter: number.lm2:251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-251)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_1310bc4b8815a33e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:261 (imath: mp_int_exptmod_evalue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-261) · [LMX adapter: number.lm2:251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-251)

- [`number\bigint\mp_int_exptmod_known`](../../docs/core_catalog/bindings/number.lm2#L870)

  Sets `c` to the value of `a` raised to the `b` power, reduced modulo `m`, given a precomputed reduction constant `mu` defined for Barrett's modular reduction algorithm.

  **Call shape [`mp_int_exptmod_known`](../../docs/core_catalog/bindings/number.lm2#L870):**

  ```lm2
  number\bigint\imath\mp_int_exptmod_known(input_a input_b input_m input_mu input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It returns `MP_RANGE` if `b < 0` or `MP_UNDEF` if `m == 0`.

  </details>

  **C implementation:** [imath.c:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1048)

  Source: [imath.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-267) · [LMX adapter: number.lm2:850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-850) · [imath.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-272) · [LMX adapter: number.lm2:850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-850)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_fea09f096e2b1d49).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:272 (imath: mp_int_exptmod_known)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-272) · [LMX adapter: number.lm2:850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-850)

- [`number\bigint\mp_int_gcd`](../../docs/core_catalog/bindings/number.lm2#L933)

  Sets `c` to the greatest common divisor of `a` and `b`.

  **Call shape [`mp_int_gcd`](../../docs/core_catalog/bindings/number.lm2#L933):**

  ```lm2
  number\bigint\imath\mp_int_gcd(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It returns `MP_UNDEF` if the GCD is undefined, such as for example if `a`
  and `b` are both zero.

  Binary GCD algorithm due to Josef Stein, 1961

  </details>

  **C implementation:** [imath.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1114)

  Source: [imath.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1113) · [imath.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-285) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f23ac49ce2bca728).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:289 (imath: mp_int_gcd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-289) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

- [`number\bigint\mp_int_invmod`](../../docs/core_catalog/bindings/number.lm2#L1115)

  Sets `c` to the multiplicative inverse of `a` modulo `m`, if it exists. The least non-negative representative of the congruence class is computed.

  **Call shape [`mp_int_invmod`](../../docs/core_catalog/bindings/number.lm2#L1115):**

  ```lm2
  number\bigint\imath\mp_int_invmod(input_a input_m input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It returns `MP_UNDEF` if the inverse does not exist, or `MP_RANGE` if `a ==
  0` or `m <= 0`.

  </details>

  **C implementation:** [imath.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1082)

  Source: [imath.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-278) · [LMX adapter: number.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101) · [imath.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-283) · [LMX adapter: number.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_bfef9b59978f030f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular multiplicative inverse](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:283 (imath: mp_int_invmod)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-283) · [LMX adapter: number.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1101)

- [`number\bigint\mp_int_lcm`](../../docs/core_catalog/bindings/number.lm2#L944)

  Sets `c` to the least common multiple of `a` and `b`.

  **Call shape [`mp_int_lcm`](../../docs/core_catalog/bindings/number.lm2#L944):**

  ```lm2
  number\bigint\imath\mp_int_lcm(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It returns `MP_UNDEF` if the LCM is undefined, such as for example if `a`
  and `b` are both zero.

  </details>

  **C implementation:** [imath.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1272)

  Source: [imath.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-298) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898) · [imath.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-302) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_24fc9dc031de6058).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:302 (imath: mp_int_lcm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-302) · [LMX adapter: number.lm2:898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-898)

- [`number\bigint\mp_int_redux_const`](../../docs/core_catalog/bindings/number.lm2#L1142)

  Sets `c` to the reduction constant for Barrett reduction by modulus `m`. Requires that `c` and `m` point to distinct locations.

  **Call shape [`mp_int_redux_const`](../../docs/core_catalog/bindings/number.lm2#L1142):**

  ```lm2
  number\bigint\imath\mp_int_redux_const(input_m input_c)
  ```

  **C implementation:** [imath.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-1076)

  Source: [imath.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-274) · [LMX adapter: number.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1131) · [imath.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-276) · [LMX adapter: number.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1131)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_9bfc475f99818b9b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:276 (imath: mp_int_redux_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-276) · [LMX adapter: number.lm2:1131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1131)

- [`number\bigint\invmod`](../../docs/core_catalog/bindings/number.lm2#L2159)

  c = 1/a (mod b)

  **Call shape [`mp_invmod`](../../docs/core_catalog/bindings/number.lm2#L2159):**

  ```lm2
  number\bigint\libtommath\invmod(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  hac 14.61, pp608

  </details>

  **C implementation:** [bn_mp_invmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_invmod.c&lang=en#line-7)

  Source: [bn_mp_invmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_invmod.c&lang=en#line-6) · [tommath.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-541) · [LMX adapter: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2c63e5d25bbf9a8d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular multiplicative inverse](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\jacobi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_07e0ef36e514c2ef)

  computes the jacobi c = (a | n) (or Legendre if b is prime)

  **Call form `mp_jacobi`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-16)

  Source: [tommath.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-581) · [LMX description: base_libtommath.lmx:143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-143) · [tommath.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-582) · [LMX description: base_libtommath.lmx:143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_07e0ef36e514c2ef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\kronecker`](../../docs/core_catalog/bindings/number.lm2#L2097)

  computes the Kronecker symbol c = (a | p) (like jacobi() but with {a,p} in Z

  **Call shape [`mp_kronecker`](../../docs/core_catalog/bindings/number.lm2#L2097):**

  ```lm2
  number\bigint\libtommath\kronecker(input_a input_p input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Kronecker symbol (a|p)
  Straightforward implementation of algorithm 1.4.10 in
  Henri Cohen: "A Course in Computational Algebraic Number Theory"

  {cohen2013course,
  title={A course in computational algebraic number theory},
  author={Cohen, Henri},
  volume={138},
  year={2013},
  publisher={Springer Science \& Business Media}
  }

  </details>

  **C implementation:** [bn_mp_kronecker.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_kronecker.c&lang=en#line-20)

  Source: [bn_mp_kronecker.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_kronecker.c&lang=en#line-7) · [tommath.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-584) · [LMX adapter: number.lm2:2087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2087)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fad1032de6d70a03).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\lcm`](../../docs/core_catalog/bindings/number.lm2#L2167)

  c = [a, b] or (a*b)/(a, b)

  **Call shape [`mp_lcm`](../../docs/core_catalog/bindings/number.lm2#L2167):**

  ```lm2
  number\bigint\libtommath\lcm(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  computes least common multiple as |a*b|/(a, b)

  </details>

  **C implementation:** [bn_mp_lcm.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lcm.c&lang=en#line-7)

  Source: [bn_mp_lcm.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lcm.c&lang=en#line-6) · [tommath.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-550) · [LMX adapter: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_fb359c2124716241).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\montgomery_calc_normalization`](../../docs/core_catalog/bindings/number.lm2#L2732)

  computes a = B**n mod b without division or multiplication useful for normalizing numbers in a Montgomery system.

  **Call shape [`mp_montgomery_calc_normalization`](../../docs/core_catalog/bindings/number.lm2#L2732):**

  ```lm2
  number\bigint\libtommath\montgomery_calc_normalization(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  shifts with subtractions when the result is greater than b.

  The method is slightly modified to shift B unconditionally upto just under
  the leading bit of b.  This saves alot of multiple precision shifting.

  </details>

  **C implementation:** [bn_mp_montgomery_calc_normalization.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_calc_normalization.c&lang=en#line-12)

  Source: [bn_mp_montgomery_calc_normalization.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_calc_normalization.c&lang=en#line-6) · [tommath.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-600) · [LMX adapter: number.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2716)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_266cc35cff4714bc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\montgomery_reduce`](../../docs/core_catalog/bindings/number.lm2#L2768)

  computes x/R == x (mod N) via Montgomery Reduction

  **Call shape [`mp_montgomery_reduce`](../../docs/core_catalog/bindings/number.lm2#L2768):**

  ```lm2
  number\bigint\libtommath\montgomery_reduce(input_x input_n input_rho)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  computes xR**-1 == x (mod N) via Montgomery Reduction

  </details>

  **C implementation:** [bn_mp_montgomery_reduce.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_reduce.c&lang=en#line-7)

  Source: [bn_mp_montgomery_reduce.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_reduce.c&lang=en#line-6) · [tommath.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-605) · [LMX adapter: number.lm2:2758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2758)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b5f6805170af69c2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\montgomery_setup`](../../docs/core_catalog/bindings/number.lm2#L2342)

  setups the montgomery reduction

  **Call shape [`mp_montgomery_setup`](../../docs/core_catalog/bindings/number.lm2#L2342):**

  ```lm2
  number\bigint\libtommath\montgomery_setup(input_n input_rho)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  setups the montgomery reduction stuff

  </details>

  **C implementation:** [bn_mp_montgomery_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_setup.c&lang=en#line-7)

  Source: [bn_mp_montgomery_setup.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_setup.c&lang=en#line-6) · [tommath.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-597) · [LMX adapter: number.lm2:2333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2333)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_049ed31fad62616e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_fermat`](../../docs/core_catalog/bindings/number.lm2#L2112)

  performs one Fermat test of "a" using base "b". Sets result to 0 if composite or 1 if probable prime

  **Call shape [`mp_prime_fermat`](../../docs/core_catalog/bindings/number.lm2#L2112):**

  ```lm2
  number\bigint\libtommath\prime_fermat(input_a input_b input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  performs one Fermat test.

  If "a" were prime then b**a == b (mod a) since the order of
  the multiplicative sub-group would be phi(a) = a-1.  That means
  it would be the same as b**(a mod (a-1)) == b**1 == b (mod a).

  Sets result to 1 if the congruence holds, or zero otherwise.

  </details>

  **C implementation:** [bn_mp_prime_fermat.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_fermat.c&lang=en#line-14)

  Source: [bn_mp_prime_fermat.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_fermat.c&lang=en#line-6) · [tommath.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-654) · [LMX adapter: number.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c0a71bb2daac7a72).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_frobenius_underwood`](../../docs/core_catalog/bindings/number.lm2#L2279)

  performs one Frobenius test of "a" as described by Paul Underwood. Sets result to 0 if composite or 1 if probable prime

  **Call shape [`mp_prime_frobenius_underwood`](../../docs/core_catalog/bindings/number.lm2#L2279):**

  ```lm2
  number\bigint\libtommath\prime_frobenius_underwood(input_N input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  floor of positive solution of
  (2^16)-1 = (a+4)*(2*a+5)
  TODO: Both values are smaller than N^(1/4), would have to use a bigint
  for a instead but any a biger than about 120 are already so rare that
  it is possible to ignore them and still get enough pseudoprimes.
  But it is still a restriction of the set of available pseudoprimes
  which makes this implementation less secure if used stand-alone.

  </details>

  **C implementation:** [bn_mp_prime_frobenius_underwood.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_frobenius_underwood.c&lang=en#line-26)

  Source: [bn_mp_prime_frobenius_underwood.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_frobenius_underwood.c&lang=en#line-13) · [tommath.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-674) · [LMX adapter: number.lm2:2270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2270)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_78856e9a69c32405).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_is_divisible`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3643562065c28013)

  result=1 if a is divisible by one of the first PRIME_SIZE primes

  **Call form `mp_prime_is_divisible`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-215)

  Source: [tommath.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-651) · [LMX description: base_libtommath.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-169) · [tommath.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-652) · [LMX description: base_libtommath.lmx:169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3643562065c28013).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_is_prime`](../../docs/core_catalog/bindings/number.lm2#L1871)

  performs t random rounds of Miller-Rabin on "a" additional to bases 2 and 3. Also performs an initial sieve of trial division. Determines if "a" is prime with probability of error no more than (1/4)**t. Both a strong Lucas-Selfridge to complete the BPSW test and a separate Frobenius test are available at compile time. With t<0 a deterministic test is run for primes up to 318665857834031151167461. With t<13 (abs(t)-13) additional tests with sequential small primes are run starting at 43. Is Fips 186.4 compliant if called with t as computed by mp_prime_rabin_miller_trials();

  **Call shape [`mp_prime_is_prime`](../../docs/core_catalog/bindings/number.lm2#L1871):**

  ```lm2
  number\bigint\libtommath\prime_is_prime(input_a input_t input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Sets result to 1 if probably prime, 0 otherwise

  </details>

  **C implementation:** [bn_mp_prime_is_prime.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_is_prime.c&lang=en#line-17)

  Source: [tommath.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-679) · [LMX adapter: number.lm2:1859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1859) · [tommath.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-693) · [LMX adapter: number.lm2:1859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1859)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_641289b3554a64c4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_miller_rabin`](../../docs/core_catalog/bindings/number.lm2#L2120)

  performs one Miller-Rabin test of "a" using base "b". Sets result to 0 if composite or 1 if probable prime

  **Call shape [`mp_prime_miller_rabin`](../../docs/core_catalog/bindings/number.lm2#L2120):**

  ```lm2
  number\bigint\libtommath\prime_miller_rabin(input_a input_b input_result)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Miller-Rabin test of "a" to the base of "b" as described in
  HAC pp. 139 Algorithm 4.24

  Sets result to 0 if definitely composite or 1 if probably prime.
  Randomly the chance of error is no more than 1/4 and often
  very much lower.

  </details>

  **C implementation:** [bn_mp_prime_miller_rabin.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_miller_rabin.c&lang=en#line-13)

  Source: [bn_mp_prime_miller_rabin.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_miller_rabin.c&lang=en#line-6) · [tommath.h:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-659) · [LMX adapter: number.lm2:2102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_016e56216d0bc901).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_next_prime`](../../docs/core_catalog/bindings/number.lm2#L2634)

  finds the next prime after the number "a" using "t" trials of Miller-Rabin.

  **Call shape [`mp_prime_next_prime`](../../docs/core_catalog/bindings/number.lm2#L2634):**

  ```lm2
  number\bigint\libtommath\prime_next_prime(input_a input_t input_bbs_style)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  bbs_style = 1 means the prime must be congruent to 3 mod 4

  </details>

  **C implementation:** [bn_mp_prime_next_prime.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_next_prime.c&lang=en#line-11)

  Source: [bn_mp_prime_next_prime.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_next_prime.c&lang=en#line-6) · [tommath.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-695) · [LMX adapter: number.lm2:2624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2624)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_1b4d6b38da939111).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_rabin_miller_trials`](../../docs/core_catalog/bindings/number.lm2#L1786)

  This gives [for a given bit size] the number of trials required such that Miller-Rabin gives a prob of failure lower than 2^-96

  **LMX example:**

  ```lm2
  number\bigint\libtommath\prime_rabin_miller_trials(2048)
  ```

  Expected result — `6`.

  **Call shape [`mp_prime_rabin_miller_trials`](../../docs/core_catalog/bindings/number.lm2#L1786):**

  ```lm2
  number\bigint\libtommath\prime_rabin_miller_trials(input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  returns # of RM trials required for a given bit size

  </details>

  **C implementation:** [bn_mp_prime_rabin_miller_trials.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rabin_miller_trials.c&lang=en#line-32)

  Source: [bn_mp_prime_rabin_miller_trials.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rabin_miller_trials.c&lang=en#line-31) · [tommath.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-664) · [LMX adapter: number.lm2:1779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1779)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b86a2b9115a978ef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_rand`](../../docs/core_catalog/bindings/number.lm2#L2650)

  **Call shape [`mp_prime_rand`](../../docs/core_catalog/bindings/number.lm2#L2650):**

  ```lm2
  number\bigint\libtommath\prime_rand(input_a input_t input_size input_flags)
  ```

  **C implementation:** [bn_mp_prime_rand.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rand.c&lang=en#line-139)

  Source: [tommath.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-728) · [LMX adapter: number.lm2:2639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2639)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0946b56af6bba175).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_random_ex`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0363f1f66d54e477)

  makes a truly random prime of a given size (bits),

  **Call form `mp_prime_random_ex`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  <details>
  <summary>Details from the library documentation</summary>

  Flags are as follows:

  MP_PRIME_BBS      - make prime congruent to 3 mod 4
  MP_PRIME_SAFE     - make sure (p-1)/2 is prime as well (implies MP_PRIME_BBS)
  MP_PRIME_2MSB_ON  - make the 2nd highest bit one

  You have to supply a callback which fills in a buffer with random bytes.  "dat" is a parameter you can
  have passed to the callback (e.g. a state or something).  This function doesn't use "dat" itself
  so it can be NULL

  </details>

  **C implementation:** [bn_deprecated.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-28)

  Source: [tommath.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-713) · [LMX description: base_libtommath.lmx:176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-176) · [tommath.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-726) · [LMX description: base_libtommath.lmx:176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-176)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0363f1f66d54e477).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\prime_strong_lucas_selfridge`](../../docs/core_catalog/bindings/number.lm2#L2291)

  performs one strong Lucas-Selfridge test of "a". Sets result to 0 if composite or 1 if probable prime

  **Call shape [`mp_prime_strong_lucas_selfridge`](../../docs/core_catalog/bindings/number.lm2#L2291):**

  ```lm2
  number\bigint\libtommath\prime_strong_lucas_selfridge(input_a input_result)
  ```

  **C implementation:** [bn_mp_prime_strong_lucas_selfridge.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_strong_lucas_selfridge.c&lang=en#line-57)

  Source: [tommath.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-669) · [LMX adapter: number.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2283) · [tommath.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-672) · [LMX adapter: number.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2283)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_97f5ed29ae1080d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce`](../../docs/core_catalog/bindings/number.lm2#L2811)

  Barrett Reduction, computes a (mod b) with a precomputed value c

  **Call shape [`mp_reduce`](../../docs/core_catalog/bindings/number.lm2#L2811):**

  ```lm2
  number\bigint\libtommath\reduce(input_x input_m input_mu)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Assumes that 0 < x <= m*m, note if 0 > x > -(m*m) then you can merely
  compute the reduction as -1 * mp_reduce(mp_abs(x)) [pseudo code].

  reduces x mod m, assumes 0 < x < m**2, mu is
  precomputed via mp_reduce_setup.
  From HAC pp.604 Algorithm 14.42

  </details>

  **C implementation:** [bn_mp_reduce.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce.c&lang=en#line-10)

  Source: [bn_mp_reduce.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce.c&lang=en#line-6) · [tommath.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-590) · [LMX adapter: number.lm2:2801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2801)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5e685ac402914bfd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k`](../../docs/core_catalog/bindings/number.lm2#L2754)

  reduces a modulo b where b is of the form 2**p - k [0 <= a]

  **Call shape [`mp_reduce_2k`](../../docs/core_catalog/bindings/number.lm2#L2754):**

  ```lm2
  number\bigint\libtommath\reduce_2k(input_a input_n input_d)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reduces a modulo n where n is of the form 2**p - d

  </details>

  **C implementation:** [bn_mp_reduce_2k.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k.c&lang=en#line-7)

  Source: [bn_mp_reduce_2k.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k.c&lang=en#line-6) · [tommath.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-623) · [LMX adapter: number.lm2:2744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2744)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d8f07865e7540aba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2797)

  reduces a modulo b where b is of the form 2**p - k [0 <= a]

  **Call shape [`mp_reduce_2k_l`](../../docs/core_catalog/bindings/number.lm2#L2797):**

  ```lm2
  number\bigint\libtommath\reduce_2k_l(input_a input_n input_d)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  reduces a modulo n where n is of the form 2**p - d
  This differs from reduce_2k since "d" can be larger
  than a single digit.

  </details>

  **C implementation:** [bn_mp_reduce_2k_l.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_l.c&lang=en#line-10)

  Source: [bn_mp_reduce_2k_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_l.c&lang=en#line-6) · [tommath.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-632) · [LMX adapter: number.lm2:2787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2787)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_a7c481b0834a2316).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k_setup`](../../docs/core_catalog/bindings/number.lm2#L2317)

  determines k value for 2k reduction

  **Call shape [`mp_reduce_2k_setup`](../../docs/core_catalog/bindings/number.lm2#L2317):**

  ```lm2
  number\bigint\libtommath\reduce_2k_setup(input_a input_d)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  determines the setup value

  </details>

  **C implementation:** [bn_mp_reduce_2k_setup.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup.c&lang=en#line-7)

  Source: [bn_mp_reduce_2k_setup.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup.c&lang=en#line-6) · [tommath.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-620) · [LMX adapter: number.lm2:2308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2308)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_6feb6fffda545ecc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_2k_setup_l`](../../docs/core_catalog/bindings/number.lm2#L2409)

  determines k value for 2k reduction

  **Call shape [`mp_reduce_2k_setup_l`](../../docs/core_catalog/bindings/number.lm2#L2409):**

  ```lm2
  number\bigint\libtommath\reduce_2k_setup_l(input_a input_d)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  determines the setup value

  </details>

  **C implementation:** [bn_mp_reduce_2k_setup_l.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup_l.c&lang=en#line-7)

  Source: [bn_mp_reduce_2k_setup_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup_l.c&lang=en#line-6) · [tommath.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-629) · [LMX adapter: number.lm2:2401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2401)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_2870094ed61a8b14).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_is_2k`](../../docs/core_catalog/bindings/number.lm2#L3099)

  returns true if a can be reduced with mp_reduce_2k

  **Call shape [`mp_reduce_is_2k`](../../docs/core_catalog/bindings/number.lm2#L3099):**

  ```lm2
  number\bigint\libtommath\reduce_is_2k(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  determines if mp_reduce_2k can be used

  </details>

  **C implementation:** [bn_mp_reduce_is_2k.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k.c&lang=en#line-7)

  Source: [bn_mp_reduce_is_2k.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k.c&lang=en#line-6) · [tommath.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-617) · [LMX adapter: number.lm2:3076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3076)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_f6114f046903487d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_is_2k_l`](../../docs/core_catalog/bindings/number.lm2#L3105)

  returns true if a can be reduced with mp_reduce_2k_l

  **Call shape [`mp_reduce_is_2k_l`](../../docs/core_catalog/bindings/number.lm2#L3105):**

  ```lm2
  number\bigint\libtommath\reduce_is_2k_l(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  determines if reduce_2k_l can be used

  </details>

  **C implementation:** [bn_mp_reduce_is_2k_l.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k_l.c&lang=en#line-7)

  Source: [bn_mp_reduce_is_2k_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k_l.c&lang=en#line-6) · [tommath.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-626) · [LMX adapter: number.lm2:3076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3076)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_ddf698368aa81c27).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\reduce_setup`](../../docs/core_catalog/bindings/number.lm2#L2739)

  used to setup the Barrett reduction for a given modulus b

  **Call shape [`mp_reduce_setup`](../../docs/core_catalog/bindings/number.lm2#L2739):**

  ```lm2
  number\bigint\libtommath\reduce_setup(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre-calculate the value required for Barrett reduction
  For a given modulus "b" it calulates the value required in "a"

  </details>

  **C implementation:** [bn_mp_reduce_setup.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_setup.c&lang=en#line-9)

  Source: [bn_mp_reduce_setup.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_setup.c&lang=en#line-6) · [tommath.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-587) · [LMX adapter: number.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2716)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cb1c0ff43043e897).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqrmod`](../../docs/core_catalog/bindings/number.lm2#L2199)

  c = a * a (mod b)

  **Call shape [`mp_sqrmod`](../../docs/core_catalog/bindings/number.lm2#L2199):**

  ```lm2
  number\bigint\libtommath\sqrmod(input_a input_b input_c)
  ```

  **C implementation:** [bn_mp_sqrmod.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrmod.c&lang=en#line-7)

  Source: [bn_mp_sqrmod.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrmod.c&lang=en#line-6) · [tommath.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-538) · [LMX adapter: number.lm2:2125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_0f563d79693cd2c7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sqrtmod_prime`](../../docs/core_catalog/bindings/number.lm2#L2229)

  special sqrt (mod prime)

  **Call shape [`mp_sqrtmod_prime`](../../docs/core_catalog/bindings/number.lm2#L2229):**

  ```lm2
  number\bigint\libtommath\sqrtmod_prime(input_n input_prime input_ret)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Tonelli-Shanks algorithm
  https://en.wikipedia.org/wiki/Tonelli%E2%80%93Shanks_algorithm
  https://gmplib.org/list-archives/gmp-discuss/2013-April/005300.html

  </details>

  **C implementation:** [bn_mp_sqrtmod_prime.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrtmod_prime.c&lang=en#line-12)

  Source: [bn_mp_sqrtmod_prime.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrtmod_prime.c&lang=en#line-6) · [tommath.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-575) · [LMX adapter: number.lm2:2219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2219)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_20dde80af74fdca1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="example-capi_b86a2b9115a978ef"></a>
#### LMX example · `mp_prime_rabin_miller_trials`

Plan a primality test for a 2048-bit number. Ask LibTomMath how many Miller–Rabin rounds it recommends at that size.

```lm2
PrimalityRounds:
    return: int
    run:
        int: bitCount := 2048
        return: number\bigint\libtommath\prime_rabin_miller_trials(bitCount)
```

The result, 6, is a round count. A separate operation performs the primality test.

[`mp_prime_rabin_miller_trials`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b86a2b9115a978ef) · [Reference inputs](../../docs/core_catalog/bindings/base_libtommath.help.lm2#L46) · [Call check](../../docs/core_catalog/bindings/base_libtommath.help.lm2#L58)

**Practical examples**

- [An integer wider than 64 bits](../../docs/core_catalog/bindings/help/base_libtommath.md#scenario-more_science_hundred_bit_integer)

<a id="family-rational-3"></a>
### Rational numbers

**Arguments:** `r` — Rational number reduced in place to canonical form.

- [`number\bigint\mp_rat_reduce`](../../docs/core_catalog/bindings/number.lm2#L1428)

  Reduces `r` in-place to lowest terms and canonical form.

  **Call shape [`mp_rat_reduce`](../../docs/core_catalog/bindings/number.lm2#L1428):**

  ```lm2
  number\bigint\imath\mp_rat_reduce(input_r)
  ```

  <a id="worked-capi_6729cd18774009a5"></a>
  **LMX example · `mp_rat_reduce`**

  Collect the inputs of `mp_rat_reduce` in one method description.

  ```lm2
  ReadMpRatReduce:
      number\bigint\imath\mp_rat: r
      return: number\bigint\imath\mp_result
      run:
          return: number\bigint\imath\mp_rat_reduce(r)
  ```

  Calling `run` yields a `mp_result` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Zero is represented as 0/1, one as 1/1, and signs are adjusted so that the
  sign of the value is carried by the numerator.

  </details>

  **C implementation:** [imrat.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-74)

  Source: [imrat.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-65) · [LMX adapter: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416) · [imrat.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-69) · [LMX adapter: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6729cd18774009a5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:69 (imath: mp_rat_reduce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-69) · [LMX adapter: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416)

<a id="purpose-random"></a>
## Random numbers and distributions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `digits` | Random-integer destination and result size in machine digits. |
| `r`, `source` | Random-data source object/function selected by the particular form. |

- [`number\bigint\rand`](../../docs/core_catalog/bindings/number.lm2#L2525)

  makes a pseudo-random mp_int of a given size

  **Call shape [`mp_rand`](../../docs/core_catalog/bindings/number.lm2#L2525):**

  ```lm2
  number\bigint\libtommath\rand(input_a input_digits)
  ```

  **C implementation:** [bn_mp_rand.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=en#line-13)

  Source: [tommath.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-425) · [LMX adapter: number.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2517) · [tommath.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-426) · [LMX adapter: number.lm2:2517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2517)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3214e93c519f4119).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\rand_digit`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5b82b6295ee2ce15)

  makes a pseudo-random small int of a given size

  **Call form `mp_rand_digit`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-34)

  Source: [tommath.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-427) · [LMX description: base_libtommath.lmx:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-180) · [tommath.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-428) · [LMX description: base_libtommath.lmx:180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-180)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_5b82b6295ee2ce15).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\rand_source`](../../docs/core_catalog/bindings/number.lm2#L3005)

  use custom random data source instead of source provided the platform

  **Call shape [`mp_rand_source`](../../docs/core_catalog/bindings/number.lm2#L3005):**

  ```lm2
  number\bigint\libtommath\rand_source(input_source)
  ```

  <a id="worked-capi_12ca1caf1f2a83a0"></a>
  **LMX example · `mp_rand_source`**

  Count calls to `rand_source` while processing the next item.

  ```lm2
  if: hasItem
      number\bigint\libtommath\rand_source(source)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [bn_mp_rand.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=en#line-8)

  Source: [tommath.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-429) · [LMX adapter: number.lm2:2999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2999) · [tommath.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-430) · [LMX adapter: number.lm2:2999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2999)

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

- [`number\bigint\MP_ALLOC`](../../docs/core_catalog/bindings/number.lm2#L830)

  **Call shape [`MP_ALLOC`](../../docs/core_catalog/bindings/number.lm2#L830):**

  ```lm2
  number\bigint\imath\MP_ALLOC(input_Z)
  ```

  **Implementation in header:** [imath.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-67) · [LMX adapter: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824)

  Source: [imath.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-67) · [LMX adapter: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824) · [imath.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_ceb94e7caef29233).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:67 (imath: MP_ALLOC)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-67) · [LMX adapter: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824)

- [`number\bigint\MP_DIGITS`](../../docs/core_catalog/bindings/number.lm2#L846)

  **Call shape [`MP_DIGITS`](../../docs/core_catalog/bindings/number.lm2#L846):**

  ```lm2
  number\bigint\imath\MP_DIGITS(input_Z)
  ```

  **Implementation in header:** [imath.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-66) · [LMX adapter: number.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-840)

  Source: [imath.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-66) · [LMX adapter: number.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-840) · [imath.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-840)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_cf43fab1583f7689).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:66 (imath: MP_DIGITS)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-66) · [LMX adapter: number.lm2:840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-840)

- [`number\bigint\MP_USED`](../../docs/core_catalog/bindings/number.lm2#L836)

  **Call shape [`MP_USED`](../../docs/core_catalog/bindings/number.lm2#L836):**

  ```lm2
  number\bigint\imath\MP_USED(input_Z)
  ```

  **Implementation in header:** [imath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-68) · [LMX adapter: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824)

  Source: [imath.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-68) · [LMX adapter: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824) · [imath.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-45) · [LMX adapter: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_8259ec6d432ff155).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:68 (imath: MP_USED)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-68) · [LMX adapter: number.lm2:824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-824)

- [`number\bigint\clear`](../../docs/core_catalog/bindings/number.lm2#L3212)

  free a bignum

  **Call shape [`mp_clear`](../../docs/core_catalog/bindings/number.lm2#L3212):**

  ```lm2
  number\bigint\libtommath\clear(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  clear one (frees)

  </details>

  **C implementation:** [bn_mp_clear.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear.c&lang=en#line-7)

  Source: [bn_mp_clear.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear.c&lang=en#line-6) · [tommath.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-270) · [LMX adapter: number.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3201)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b2d0947fc601d6d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\clear_multi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b740e224d8a03aea)

  clear a null terminated series of arguments

  **Call form `mp_clear_multi`:** variadic arguments require a finite typed specialization

  **C implementation:** [bn_mp_clear_multi.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear_multi.c&lang=en#line-8)

  Source: [tommath.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-276) · [LMX description: base_libtommath.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-72) · [tommath.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-277) · [LMX description: base_libtommath.lmx:72](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_b740e224d8a03aea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\copy`](../../docs/core_catalog/bindings/number.lm2#L2369)

  copy, b = a

  **Call shape [`mp_copy`](../../docs/core_catalog/bindings/number.lm2#L2369):**

  ```lm2
  number\bigint\libtommath\copy(input_a input_b)
  ```

  **C implementation:** [bn_mp_copy.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_copy.c&lang=en#line-7)

  Source: [bn_mp_copy.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_copy.c&lang=en#line-6) · [tommath.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-363) · [LMX adapter: number.lm2:2347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_f505c364daa01929).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\exch`](../../docs/core_catalog/bindings/number.lm2#L3229)

  exchange two ints

  **Call shape [`mp_exch`](../../docs/core_catalog/bindings/number.lm2#L3229):**

  ```lm2
  number\bigint\libtommath\exch(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  swap the elements of two integers, for cases where you can't simply swap the
  mp_int pointers around

  </details>

  **C implementation:** [bn_mp_exch.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exch.c&lang=en#line-9)

  Source: [bn_mp_exch.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exch.c&lang=en#line-6) · [tommath.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-279) · [LMX adapter: number.lm2:3222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3222)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_91fa7c0c1f9a25a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\grow`](../../docs/core_catalog/bindings/number.lm2#L2537)

  grow an int to a given size

  **Call shape [`mp_grow`](../../docs/core_catalog/bindings/number.lm2#L2537):**

  ```lm2
  number\bigint\libtommath\grow(input_a input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  grow as required

  </details>

  **C implementation:** [bn_mp_grow.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_grow.c&lang=en#line-7)

  Source: [bn_mp_grow.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_grow.c&lang=en#line-6) · [tommath.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-285) · [LMX adapter: number.lm2:2529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2529)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_07adb676375e08b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init`](../../docs/core_catalog/bindings/number.lm2#L3191)

  init a bignum

  **Call shape [`mp_init`](../../docs/core_catalog/bindings/number.lm2#L3191):**

  ```lm2
  number\bigint\libtommath\init(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  init a new mp_int

  </details>

  **C implementation:** [bn_mp_init.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init.c&lang=en#line-7)

  Source: [bn_mp_init.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init.c&lang=en#line-6) · [tommath.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-267) · [LMX adapter: number.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3173)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_cb2a6d9bbfc3fddf).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_copy`](../../docs/core_catalog/bindings/number.lm2#L2724)

  inits and copies, a = b

  **Call shape [`mp_init_copy`](../../docs/core_catalog/bindings/number.lm2#L2724):**

  ```lm2
  number\bigint\libtommath\init_copy(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  creates "a" then copies b into it

  </details>

  **C implementation:** [bn_mp_init_copy.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_copy.c&lang=en#line-7)

  Source: [bn_mp_init_copy.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_copy.c&lang=en#line-6) · [tommath.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-366) · [LMX adapter: number.lm2:2716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2716)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_53d36f2f4c60e9fb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_i32`](../../docs/core_catalog/bindings/number.lm2#L2587)

  **Call shape [`mp_init_i32`](../../docs/core_catalog/bindings/number.lm2#L2587):**

  ```lm2
  number\bigint\libtommath\init_i32(input_a input_b)
  ```

  **Macro-generated implementation:** [bn_mp_init_i32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i32.c&lang=en#line-6) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX adapter: number.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2580)

  Source: [tommath.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-307) · [LMX adapter: number.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2580)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_8a5a7cf8d76bf5f0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_i64`](../../docs/core_catalog/bindings/number.lm2#L2609)

  **Call shape [`mp_init_i64`](../../docs/core_catalog/bindings/number.lm2#L2609):**

  ```lm2
  number\bigint\libtommath\init_i64(input_a input_b)
  ```

  **Macro-generated implementation:** [bn_mp_init_i64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i64.c&lang=en#line-6) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX adapter: number.lm2:2602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2602)

  Source: [tommath.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-317) · [LMX adapter: number.lm2:2602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2602)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_91a9cbdd4e4e1854).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_l`](../../docs/core_catalog/bindings/number.lm2#L2677)

  **Call shape [`mp_init_l`](../../docs/core_catalog/bindings/number.lm2#L2677):**

  ```lm2
  number\bigint\libtommath\init_l(input_a input_b)
  ```

  **Macro-generated implementation:** [bn_mp_init_l.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_l.c&lang=en#line-6) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX adapter: number.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2670)

  Source: [tommath.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-333) · [LMX adapter: number.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2670)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_dc50ad3b4609725e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_ll`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_599af3be7720a827)

  **Call form `mp_init_ll`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Macro-generated implementation:** [bn_deprecated.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-203) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX description: base_libtommath.lmx:128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-128)

  Source: [tommath.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-343) · [LMX description: base_libtommath.lmx:128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_599af3be7720a827).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_multi`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d55bf0188cd67d83)

  init a null terminated series of arguments

  **Call form `mp_init_multi`:** variadic arguments require a finite typed specialization

  **C implementation:** [bn_mp_init_multi.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_multi.c&lang=en#line-8)

  Source: [tommath.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-273) · [LMX description: base_libtommath.lmx:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-129) · [tommath.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-274) · [LMX description: base_libtommath.lmx:129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-129)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_d55bf0188cd67d83).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_set`](../../docs/core_catalog/bindings/number.lm2#L2700)

  initialize and set a digit

  **Call shape [`mp_init_set`](../../docs/core_catalog/bindings/number.lm2#L2700):**

  ```lm2
  number\bigint\libtommath\init_set(input_a input_b)
  ```

  **C implementation:** [bn_mp_init_set.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_set.c&lang=en#line-7)

  Source: [bn_mp_init_set.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_set.c&lang=en#line-6) · [tommath.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-352) · [LMX adapter: number.lm2:2692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2692)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_3db1938bde4a60f0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_set_int`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_31a7332a96b2a366)

  **Call form `mp_init_set_int`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-152)

  Source: [tommath.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-361) · [LMX description: base_libtommath.lmx:131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_31a7332a96b2a366).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_size`](../../docs/core_catalog/bindings/number.lm2#L2544)

  init to a given number of digits

  **Call shape [`mp_init_size`](../../docs/core_catalog/bindings/number.lm2#L2544):**

  ```lm2
  number\bigint\libtommath\init_size(input_a input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  init an mp_init for a given size

  </details>

  **C implementation:** [bn_mp_init_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_size.c&lang=en#line-7)

  Source: [bn_mp_init_size.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_size.c&lang=en#line-6) · [tommath.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-288) · [LMX adapter: number.lm2:2529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2529)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_e5ca473c67c58de4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_u32`](../../docs/core_catalog/bindings/number.lm2#L2846)

  **Call shape [`mp_init_u32`](../../docs/core_catalog/bindings/number.lm2#L2846):**

  ```lm2
  number\bigint\libtommath\init_u32(input_a input_b)
  ```

  **Macro-generated implementation:** [bn_mp_init_u32.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u32.c&lang=en#line-6) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX adapter: number.lm2:2839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2839)

  Source: [tommath.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-312) · [LMX adapter: number.lm2:2839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2839)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_f47b19ba33c66943).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_u64`](../../docs/core_catalog/bindings/number.lm2#L2869)

  **Call shape [`mp_init_u64`](../../docs/core_catalog/bindings/number.lm2#L2869):**

  ```lm2
  number\bigint\libtommath\init_u64(input_a input_b)
  ```

  **Macro-generated implementation:** [bn_mp_init_u64.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u64.c&lang=en#line-6) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX adapter: number.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2862)

  Source: [tommath.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-322) · [LMX adapter: number.lm2:2862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2862)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_63dfcf291fca99f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_ul`](../../docs/core_catalog/bindings/number.lm2#L2892)

  **Call shape [`mp_init_ul`](../../docs/core_catalog/bindings/number.lm2#L2892):**

  ```lm2
  number\bigint\libtommath\init_ul(input_a input_b)
  ```

  **Macro-generated implementation:** [bn_mp_init_ul.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_ul.c&lang=en#line-6) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX adapter: number.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2885)

  Source: [tommath.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-338) · [LMX adapter: number.lm2:2885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2885)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_dfffac776edb1703).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\init_ull`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c355d766de326d31)

  **Call form `mp_init_ull`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Macro-generated implementation:** [bn_deprecated.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-209) · [macro body: tommath_private.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX description: base_libtommath.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-136)

  Source: [tommath.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-348) · [LMX description: base_libtommath.lmx:136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-136)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_c355d766de326d31).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\mp_int_alloc`](../../docs/core_catalog/bindings/number.lm2#L1572)

  Allocates a fresh zero-valued `mpz_t` on the heap, returning NULL in case of error. The only possible error is out-of-memory.

  **Call shape [`mp_int_alloc`](../../docs/core_catalog/bindings/number.lm2#L1572):**

  ```lm2
  number\bigint\imath\mp_int_alloc()
  ```

  **C implementation:** [imath.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-338)

  Source: [imath.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-117) · [LMX adapter: number.lm2:1565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1565) · [imath.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-119) · [LMX adapter: number.lm2:1565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1565)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_5d2ffadd6783e2b3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:119 (imath: mp_int_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-119) · [LMX adapter: number.lm2:1565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1565)

- [`number\bigint\mp_int_clear`](../../docs/core_catalog/bindings/number.lm2#L1239)

  Releases the storage used by `z`.

  **Call shape [`mp_int_clear`](../../docs/core_catalog/bindings/number.lm2#L1239):**

  ```lm2
  number\bigint\imath\mp_int_clear(input_z)
  ```

  **C implementation:** [imath.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-419)

  Source: [imath.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-142) · [LMX adapter: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233) · [imath.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-143) · [LMX adapter: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_f6555e5f00705415).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:143 (imath: mp_int_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-143) · [LMX adapter: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233)

- [`number\bigint\mp_int_copy`](../../docs/core_catalog/bindings/number.lm2#L1056)

  Replaces the value of `c` with a copy of the value of `a`. No new memory is allocated unless `a` has more significant digits than `c` has allocated.

  **Call shape [`mp_int_copy`](../../docs/core_catalog/bindings/number.lm2#L1056):**

  ```lm2
  number\bigint\imath\mp_int_copy(input_a input_c)
  ```

  **C implementation:** [imath.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-436)

  Source: [imath.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-149) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036) · [imath.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-151) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_d243b2a5a275e3e0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:151 (imath: mp_int_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-151) · [LMX adapter: number.lm2:1036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1036)

- [`number\bigint\mp_int_free`](../../docs/core_catalog/bindings/number.lm2#L1247)

  Releases the storage used by `z` and also `z` itself. This should only be used for `z` allocated by `mp_int_alloc()`.

  **Call shape [`mp_int_free`](../../docs/core_catalog/bindings/number.lm2#L1247):**

  ```lm2
  number\bigint\imath\mp_int_free(input_z)
  ```

  **C implementation:** [imath.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-429)

  Source: [imath.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-145) · [LMX adapter: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233) · [imath.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-147) · [LMX adapter: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_1c6d156e5ad62687).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:147 (imath: mp_int_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-147) · [LMX adapter: number.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1233)

- [`number\bigint\mp_int_init`](../../docs/core_catalog/bindings/number.lm2#L1186)

  Initializes `z` with 1-digit precision and sets it to zero. This function cannot fail unless `z == NULL`.

  **Call shape [`mp_int_init`](../../docs/core_catalog/bindings/number.lm2#L1186):**

  ```lm2
  number\bigint\imath\mp_int_init(input_z)
  ```

  **C implementation:** [imath.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-326)

  Source: [imath.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-113) · [LMX adapter: number.lm2:1179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1179) · [imath.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-115) · [LMX adapter: number.lm2:1179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1179)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_9cd02ab70e1ad721).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:115 (imath: mp_int_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-115) · [LMX adapter: number.lm2:1179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1179)

- [`number\bigint\mp_int_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1157)

  Initializes `z` to be a copy of an already-initialized value in `old`. The new copy does not share storage with the original.

  **Call shape [`mp_int_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1157):**

  ```lm2
  number\bigint\imath\mp_int_init_copy(input_z input_old)
  ```

  **C implementation:** [imath.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-368)

  Source: [imath.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-126) · [LMX adapter: number.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1146) · [imath.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-128) · [LMX adapter: number.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1146)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_70ec603aec211b81).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:128 (imath: mp_int_init_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-128) · [LMX adapter: number.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1146)

- [`number\bigint\mp_int_init_size`](../../docs/core_catalog/bindings/number.lm2#L26)

  Initializes `z` with at least `prec` digits of storage, and sets it to zero. If `prec` is zero, the default precision is used. In either case the size is rounded up to the nearest multiple of the word size.

  **Call shape [`mp_int_init_size`](../../docs/core_catalog/bindings/number.lm2#L26):**

  ```lm2
  number\bigint\imath\mp_int_init_size(input_z input_prec)
  ```

  **C implementation:** [imath.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-346)

  Source: [imath.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-121) · [LMX adapter: number.lm2:16](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16) · [imath.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-124) · [LMX adapter: number.lm2:16](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_59bd4bcdd34f3bda).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:124 (imath: mp_int_init_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-124) · [LMX adapter: number.lm2:16](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16)

- [`number\bigint\mp_int_init_uvalue`](../../docs/core_catalog/bindings/number.lm2#L330)

  Initializes `z` to the specified unsigned `value` at default precision.

  **Call shape [`mp_int_init_uvalue`](../../docs/core_catalog/bindings/number.lm2#L330):**

  ```lm2
  number\bigint\imath\mp_int_init_uvalue(input_z input_uvalue)
  ```

  **C implementation:** [imath.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-395)

  Source: [imath.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-133) · [LMX adapter: number.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321) · [imath.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-134) · [LMX adapter: number.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_5508fc498619a890).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:134 (imath: mp_int_init_uvalue)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-134) · [LMX adapter: number.lm2:321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-321)

- [`number\bigint\mp_int_init_value`](../../docs/core_catalog/bindings/number.lm2#L124)

  Initializes `z` to the specified signed `value` at default precision.

  **Call shape [`mp_int_init_value`](../../docs/core_catalog/bindings/number.lm2#L124):**

  ```lm2
  number\bigint\imath\mp_int_init_value(input_z input_value)
  ```

  **C implementation:** [imath.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-387)

  Source: [imath.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-130) · [LMX adapter: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115) · [imath.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-131) · [LMX adapter: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b56e9ea04452b660).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:131 (imath: mp_int_init_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-131) · [LMX adapter: number.lm2:115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-115)

- [`number\bigint\mp_int_swap`](../../docs/core_catalog/bindings/number.lm2#L1097)

  Swaps the values and storage between `a` and `c`.

  **Call shape [`mp_int_swap`](../../docs/core_catalog/bindings/number.lm2#L1097):**

  ```lm2
  number\bigint\imath\mp_int_swap(input_a input_c)
  ```

  **C implementation:** [imath.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.c&lang=en#line-456)

  Source: [imath.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-153) · [LMX adapter: number.lm2:1088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1088) · [imath.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-154) · [LMX adapter: number.lm2:1088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1088)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_eb88df08dc4c6244).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imath.h:154 (imath: mp_int_swap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimath.h&lang=en#line-154) · [LMX adapter: number.lm2:1088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1088)

- [`number\bigint\radix_size`](../../docs/core_catalog/bindings/number.lm2#L1854)

  returns size of ASCII representation

  **Call shape [`mp_radix_size`](../../docs/core_catalog/bindings/number.lm2#L1854):**

  ```lm2
  number\bigint\libtommath\radix_size(input_a input_radix input_size)
  ```

  **C implementation:** [bn_mp_radix_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_radix_size.c&lang=en#line-7)

  Source: [bn_mp_radix_size.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_radix_size.c&lang=en#line-6) · [tommath.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-756) · [LMX adapter: number.lm2:1844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1844)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_ec510dbc03221436).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\sbin_size`](../../docs/core_catalog/bindings/number.lm2#L3115)

  get the size for an signed equivalent

  **Call shape [`mp_sbin_size`](../../docs/core_catalog/bindings/number.lm2#L3115):**

  ```lm2
  number\bigint\libtommath\sbin_size(input_a)
  ```

  <a id="worked-capi_64f7b3ffed7be063"></a>
  **LMX example · `mp_sbin_size`**

  Compare the result of `sbin_size` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := number\bigint\libtommath\sbin_size(a)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [bn_mp_sbin_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sbin_size.c&lang=en#line-7)

  Source: [bn_mp_sbin_size.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sbin_size.c&lang=en#line-6) · [tommath.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-748) · [LMX adapter: number.lm2:3109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_64f7b3ffed7be063).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\shrink`](../../docs/core_catalog/bindings/number.lm2#L3197)

  shrink ram required for a bignum

  **Call shape [`mp_shrink`](../../docs/core_catalog/bindings/number.lm2#L3197):**

  ```lm2
  number\bigint\libtommath\shrink(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  shrink a bignum

  </details>

  **C implementation:** [bn_mp_shrink.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_shrink.c&lang=en#line-7)

  Source: [bn_mp_shrink.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_shrink.c&lang=en#line-6) · [tommath.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-282) · [LMX adapter: number.lm2:3173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3173)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_f818a2efc282cd70).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\ubin_size`](../../docs/core_catalog/bindings/number.lm2#L3121)

  get the size for an unsigned equivalent

  **Call shape [`mp_ubin_size`](../../docs/core_catalog/bindings/number.lm2#L3121):**

  ```lm2
  number\bigint\libtommath\ubin_size(input_a)
  ```

  **C implementation:** [bn_mp_ubin_size.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_ubin_size.c&lang=en#line-7)

  Source: [bn_mp_ubin_size.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_ubin_size.c&lang=en#line-6) · [tommath.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-744) · [LMX adapter: number.lm2:3109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_626bb659695a1e30).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

- [`number\bigint\unsigned_bin_size`](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_191d70292c07264e)

  **Call form `mp_unsigned_bin_size`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [bn_deprecated.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-287)

  Source: [tommath.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-734) · [LMX description: base_libtommath.lmx:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-248)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libtommath.md#method-capi_191d70292c07264e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)

<a id="family-rational-4"></a>
### Rational numbers

| Arguments | Meaning and use |
| --- | --- |
| `r`, `a`, `c`, `old` | Rational number for memory management, copy source or two objects being swapped. |
| `n_prec`, `d_prec` | Reserved machine-digit counts for numerator and denominator. |

- [`number\bigint\mp_rat_alloc`](../../docs/core_catalog/bindings/number.lm2#L1582)

  Allocates a fresh zero-valued `mpq_t` on the heap, returning NULL in case of error. The only possible error is out-of-memory.

  **Call shape [`mp_rat_alloc`](../../docs/core_catalog/bindings/number.lm2#L1582):**

  ```lm2
  number\bigint\imath\mp_rat_alloc()
  ```

  **C implementation:** [imrat.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-61)

  Source: [imrat.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-61) · [LMX adapter: number.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1575) · [imrat.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-63) · [LMX adapter: number.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1575)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_6f86228b28f84d07).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:63 (imath: mp_rat_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-63) · [LMX adapter: number.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1575)

- [`number\bigint\mp_rat_clear`](../../docs/core_catalog/bindings/number.lm2#L1457)

  Releases the storage used by `r`.

  **Call shape [`mp_rat_clear`](../../docs/core_catalog/bindings/number.lm2#L1457):**

  ```lm2
  number\bigint\imath\mp_rat_clear(input_r)
  ```

  **C implementation:** [imrat.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-154)

  Source: [imrat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-98) · [LMX adapter: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452) · [imrat.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-99) · [LMX adapter: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_30bff19178cfebf1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:99 (imath: mp_rat_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-99) · [LMX adapter: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452)

- [`number\bigint\mp_rat_copy`](../../docs/core_catalog/bindings/number.lm2#L1359)

  Sets `c` to a copy of the value of `a`. No new memory is allocated unless a term of `a` has more significant digits than the corresponding term of `c` has allocated.

  **Call shape [`mp_rat_copy`](../../docs/core_catalog/bindings/number.lm2#L1359):**

  ```lm2
  number\bigint\imath\mp_rat_copy(input_a input_c)
  ```

  **C implementation:** [imrat.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-181)

  Source: [imrat.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-120) · [LMX adapter: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343) · [imrat.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-123) · [LMX adapter: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_7a4fc3b0b31d2e1c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:123 (imath: mp_rat_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-123) · [LMX adapter: number.lm2:1343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1343)

- [`number\bigint\mp_rat_free`](../../docs/core_catalog/bindings/number.lm2#L1464)

  Releases the storage used by `r` and also `r` itself. This should only be used for `r` allocated by `mp_rat_alloc()`.

  **Call shape [`mp_rat_free`](../../docs/core_catalog/bindings/number.lm2#L1464):**

  ```lm2
  number\bigint\imath\mp_rat_free(input_r)
  ```

  **C implementation:** [imrat.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-159)

  Source: [imrat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-101) · [LMX adapter: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452) · [imrat.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-103) · [LMX adapter: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_3b6f7a46509d55ae).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:103 (imath: mp_rat_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-103) · [LMX adapter: number.lm2:1452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1452)

- [`number\bigint\mp_rat_init`](../../docs/core_catalog/bindings/number.lm2#L1422)

  Initializes `r` with 1-digit precision and sets it to zero. This function cannot fail unless `r` is NULL.

  **Call shape [`mp_rat_init`](../../docs/core_catalog/bindings/number.lm2#L1422):**

  ```lm2
  number\bigint\imath\mp_rat_init(input_r)
  ```

  **C implementation:** [imrat.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-49)

  Source: [imrat.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-57) · [LMX adapter: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416) · [imrat.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-59) · [LMX adapter: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_207f48dc405c5b5b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:59 (imath: mp_rat_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-59) · [LMX adapter: number.lm2:1416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1416)

- [`number\bigint\mp_rat_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1386)

  Initializes `r` to be a copy of an already-initialized value in `old`. The new copy does not share storage with the original.

  **Call shape [`mp_rat_init_copy`](../../docs/core_catalog/bindings/number.lm2#L1386):**

  ```lm2
  number\bigint\imath\mp_rat_init_copy(input_r input_old)
  ```

  **C implementation:** [imrat.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-90)

  Source: [imrat.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-78) · [LMX adapter: number.lm2:1377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1377) · [imrat.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-80) · [LMX adapter: number.lm2:1377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1377)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_b8a62edcae53a666).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:80 (imath: mp_rat_init_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-80) · [LMX adapter: number.lm2:1377](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1377)

- [`number\bigint\mp_rat_init_size`](../../docs/core_catalog/bindings/number.lm2#L618)

  Initializes `r` with at least `n_prec` digits of storage for the numerator and `d_prec` digits of storage for the denominator, and value zero.

  **Call shape [`mp_rat_init_size`](../../docs/core_catalog/bindings/number.lm2#L618):**

  ```lm2
  number\bigint\imath\mp_rat_init_size(input_r input_n_prec input_d_prec)
  ```

  <a id="worked-capi_99022c396b0b89b3"></a>
  **LMX example · `mp_rat_init_size`**

  Collect the inputs of `mp_rat_init_size` in one method description.

  ```lm2
  ReadMpRatInitSize:
      number\bigint\imath\mp_rat: r
      number\bigint\imath\mp_size: n_prec
      number\bigint\imath\mp_size: d_prec
      return: number\bigint\imath\mp_result
      run:
          return: number\bigint\imath\mp_rat_init_size(r n_prec d_prec)
  ```

  Calling `run` yields a `mp_result` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  If either precision is zero, the default precision is used, rounded up to
  the nearest word size.

  </details>

  **C implementation:** [imrat.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.c&lang=en#line-76)

  Source: [imrat.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-71) · [LMX adapter: number.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-607) · [imrat.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-76) · [LMX adapter: number.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-607)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_imath.md#method-capi_99022c396b0b89b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: imrat.h:76 (imath: mp_rat_init_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fimath%2Fimrat.h&lang=en#line-76) · [LMX adapter: number.lm2:607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-607)

[All operator groups](../operators.en.md)
