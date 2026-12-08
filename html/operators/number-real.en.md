# Real arithmetic

Real arithmetic — the libbf and LibTomFloat libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\real`.

Configurable-precision numbers require prepared storage and calculation parameters. Choose precision and rounding, create operands, perform operations and release them through their corresponding method family.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbf | [Help](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L15691) | Arbitrary-precision binary floating-point arithmetic. |
| LibTomFloat | [Help](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lm2) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L17863) | Multiprecision floating-point arithmetic backed by LibTomMath integer mantissas. |

## Contents

- [Numeric constants](#purpose-constants)
- [Conversion and formatting](#purpose-conversion)
- [Comparison and number classification](#purpose-comparison)
- [Arithmetic](#purpose-arithmetic)
- [Bit operations and shifts](#purpose-bits)
- [Rounding and precision](#purpose-rounding)
- [Trigonometric functions](#purpose-trigonometry)
- [Powers, roots and special functions](#purpose-transcendental)
- [Contexts, memory and diagnostics](#purpose-context)

<a id="purpose-constants"></a>
## Numeric constants

Mathematical constants are computed with specified precision and rounding so their representations suit subsequent operations.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `T` | Number receiving the selected constant. |
| `prec`, `flags` | libbf precision in bits and rounding/exponent-limit flags. |

- [`number\real\const_log2`](../../docs/core_catalog/bindings/number.lm2#L16299)

  transcendental functions

  **Call shape [`bf_const_log2`](../../docs/core_catalog/bindings/number.lm2#L16299):**

  ```lm2
  number\real\libbf\const_log2(input_T input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:4184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4184)

  Source: [libbf.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L400) · [libbf.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_276b1f570ec2f057).

  **Further reading:** [DevDocs: log2 (related C operation)](https://devdocs.io/c/numeric/math/log2) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\const_pi`](../../docs/core_catalog/bindings/number.lm2#L16306)

  **Call shape [`bf_const_pi`](../../docs/core_catalog/bindings/number.lm2#L16306):**

  ```lm2
  number\real\libbf\const_pi(input_T input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:4198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4198)

  Source: [libbf.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L402)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_2b78612ef40998b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_const_0`](../../docs/core_catalog/bindings/number.lm2#L17997)

  constants

  **Call shape [`mpf_const_0`](../../docs/core_catalog/bindings/number.lm2#L17997):**

  ```lm2
  number\real\libtomfloat\mpf_const_0(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_0.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_0.c&lang=en#line-16)

  Source: [mpf_const_0.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_0.c#L15) · [tomfloat.h:42](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_f730f5dac6fc7c4d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_0](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L43)

- [`number\real\mpf_const_1pi`](../../docs/core_catalog/bindings/number.lm2#L18003)

  1/Pi

  **Call shape [`mpf_const_1pi`](../../docs/core_catalog/bindings/number.lm2#L18003):**

  ```lm2
  number\real\libtomfloat\mpf_const_1pi(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_1pi.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1pi.c&lang=en#line-15)

  Source: [mpf_const_1pi.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_1pi.c#L1) · [tomfloat.h:56](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_98ca656df55090da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_1pi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L56)

- [`number\real\mpf_const_1r2`](../../docs/core_catalog/bindings/number.lm2#L18009)

  1/sqrt(2)

  **Call shape [`mpf_const_1r2`](../../docs/core_catalog/bindings/number.lm2#L18009):**

  ```lm2
  number\real\libtomfloat\mpf_const_1r2(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_1r2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1r2.c&lang=en#line-15)

  Source: [mpf_const_1r2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_1r2.c#L1) · [tomfloat.h:60](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_7b0ed449f1d4ffcc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_1r2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L60)

- [`number\real\mpf_const_2pi`](../../docs/core_catalog/bindings/number.lm2#L18015)

  2/Pi

  **Call shape [`mpf_const_2pi`](../../docs/core_catalog/bindings/number.lm2#L18015):**

  ```lm2
  number\real\libtomfloat\mpf_const_2pi(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_2pi.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2pi.c&lang=en#line-15)

  Source: [mpf_const_2pi.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_2pi.c#L1) · [tomfloat.h:57](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_7aa952d7cb6ac57f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_2pi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L57)

- [`number\real\mpf_const_2rpi`](../../docs/core_catalog/bindings/number.lm2#L18021)

  2/sqrt(Pi)

  **Call shape [`mpf_const_2rpi`](../../docs/core_catalog/bindings/number.lm2#L18021):**

  ```lm2
  number\real\libtomfloat\mpf_const_2rpi(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_2rpi.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2rpi.c&lang=en#line-15)

  Source: [mpf_const_2rpi.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_2rpi.c#L1) · [tomfloat.h:58](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_c333f3df8b97b454).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_2rpi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L58)

- [`number\real\mpf_const_d`](../../docs/core_catalog/bindings/number.lm2#L17912)

  valid d

  **Call shape [`mpf_const_d`](../../docs/core_catalog/bindings/number.lm2#L17912):**

  ```lm2
  number\real\libtomfloat\mpf_const_d(input_a input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_d.c&lang=en#line-15)

  Source: [mpf_const_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_d.c#L1) · [tomfloat.h:44](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_18a254230cc03683).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L44)

- [`number\real\mpf_const_e`](../../docs/core_catalog/bindings/number.lm2#L18027)

  math constants as they appear in math.h

  **Call shape [`mpf_const_e`](../../docs/core_catalog/bindings/number.lm2#L18027):**

  ```lm2
  number\real\libtomfloat\mpf_const_e(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_e.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_e.c&lang=en#line-15)

  Source: [mpf_const_e.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_e.c#L1) · [tomfloat.h:48](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_a9c26559e130ddba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_e](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L49)

- [`number\real\mpf_const_l10e`](../../docs/core_catalog/bindings/number.lm2#L18033)

  log_10 e

  **Call shape [`mpf_const_l10e`](../../docs/core_catalog/bindings/number.lm2#L18033):**

  ```lm2
  number\real\libtomfloat\mpf_const_l10e(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_l10e.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l10e.c&lang=en#line-15)

  Source: [mpf_const_l10e.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_l10e.c#L1) · [tomfloat.h:51](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_d4cf5f51443d88f1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_l10e](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L51)

- [`number\real\mpf_const_l2e`](../../docs/core_catalog/bindings/number.lm2#L18039)

  log_2 e

  **Call shape [`mpf_const_l2e`](../../docs/core_catalog/bindings/number.lm2#L18039):**

  ```lm2
  number\real\libtomfloat\mpf_const_l2e(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_l2e.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l2e.c&lang=en#line-15)

  Source: [mpf_const_l2e.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_l2e.c#L1) · [tomfloat.h:50](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_02d37ba18de7d7bc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_l2e](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L50)

- [`number\real\mpf_const_le2`](../../docs/core_catalog/bindings/number.lm2#L18045)

  log_e 2

  **Call shape [`mpf_const_le2`](../../docs/core_catalog/bindings/number.lm2#L18045):**

  ```lm2
  number\real\libtomfloat\mpf_const_le2(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_le2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_le2.c&lang=en#line-15)

  Source: [mpf_const_le2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_le2.c#L1) · [tomfloat.h:52](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_007bc709b0f5f8a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_le2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L52)

- [`number\real\mpf_const_ln_d`](../../docs/core_catalog/bindings/number.lm2#L17893)

  a = ln(b)

  **Call shape [`mpf_const_ln_d`](../../docs/core_catalog/bindings/number.lm2#L17893):**

  ```lm2
  number\real\libtomfloat\mpf_const_ln_d(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_ln_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_ln_d.c&lang=en#line-15)

  Source: [mpf_const_ln_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_ln_d.c#L1) · [tomfloat.h:45](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_3fbe6e72764f71ef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_ln_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L45)

- [`number\real\mpf_const_pi`](../../docs/core_catalog/bindings/number.lm2#L18051)

  Pi

  **Call shape [`mpf_const_pi`](../../docs/core_catalog/bindings/number.lm2#L18051):**

  ```lm2
  number\real\libtomfloat\mpf_const_pi(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_pi.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi.c&lang=en#line-17)

  Source: [mpf_const_pi.c:16](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_pi.c#L16) · [tomfloat.h:53](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_84bae14db7413476).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_pi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L53)

- [`number\real\mpf_const_pi2`](../../docs/core_catalog/bindings/number.lm2#L18057)

  Pi/2

  **Call shape [`mpf_const_pi2`](../../docs/core_catalog/bindings/number.lm2#L18057):**

  ```lm2
  number\real\libtomfloat\mpf_const_pi2(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_pi2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi2.c&lang=en#line-15)

  Source: [mpf_const_pi2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_pi2.c#L1) · [tomfloat.h:54](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_e8c0c280fa256be8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_pi2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L54)

- [`number\real\mpf_const_pi4`](../../docs/core_catalog/bindings/number.lm2#L18063)

  Pi/4

  **Call shape [`mpf_const_pi4`](../../docs/core_catalog/bindings/number.lm2#L18063):**

  ```lm2
  number\real\libtomfloat\mpf_const_pi4(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_pi4.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi4.c&lang=en#line-15)

  Source: [mpf_const_pi4.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_pi4.c#L1) · [tomfloat.h:55](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_375b1c9ba8112b5c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_pi4](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L55)

- [`number\real\mpf_const_r2`](../../docs/core_catalog/bindings/number.lm2#L18069)

  sqrt(2)

  **Call shape [`mpf_const_r2`](../../docs/core_catalog/bindings/number.lm2#L18069):**

  ```lm2
  number\real\libtomfloat\mpf_const_r2(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_r2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_r2.c&lang=en#line-15)

  Source: [mpf_const_r2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_r2.c#L1) · [tomfloat.h:59](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_8a841622c7c8fd55).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_r2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L59)

- [`number\real\mpf_const_sqrt_d`](../../docs/core_catalog/bindings/number.lm2#L17900)

  a = sqrt(b);

  **Call shape [`mpf_const_sqrt_d`](../../docs/core_catalog/bindings/number.lm2#L17900):**

  ```lm2
  number\real\libtomfloat\mpf_const_sqrt_d(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_const_sqrt_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_sqrt_d.c&lang=en#line-15)

  Source: [mpf_const_sqrt_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_sqrt_d.c#L1) · [tomfloat.h:46](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_fc0c8b3f89779159).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_sqrt_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L46)

<a id="purpose-conversion"></a>
## Conversion and formatting


<a id="family-binary"></a>
### Binary values

| Arguments | Meaning and use |
| --- | --- |
| `r`, `a` | Destination for parsing in `bf_atof`/`bf_atof2`; destination and source in `bf_set(r, a)`. In `bf_get_*`/`bf_ftoa`, `a` is the source number. |
| `str`, `pnext`, `pexponent`, `radix` | Numeric text, parse-end output, separately returned exponent and radix. In `print_str`, `str` is a label. |
| `pres`, `plen` | `pres` receives the converted machine number; `plen` receives the length of the string returned by `bf_ftoa`. |
| `prec`, `flags`, `rnd_mode` | Parsing uses `prec` bits. Formatting selects significant digits (`FIXED`), fractional digits (`FRAC`) or round-trip precision (`FREE`). `flags`/`rnd_mode` select formatting and rounding. |
| `s`, `data`, `len`, `offset`, `new_size`, `buf`, `buf_size` | In `dbuf_*`, `s` is mutable buffer state, `data`/`len` are input bytes and count, `offset` is the write position and `new_size` the capacity. String-copy forms write `buf` with byte capacity `buf_size`. |
| `val`, `d`, `is_neg`, `c` | Machine number or byte to store; `is_neg` selects the sign of zero or infinity. In `unicode_to_utf8`, `c` is a Unicode code point. |
| `p`, `max_len`, `pp` | UTF-8 start, available byte count and output address of the next character in `unicode_from_utf8`. |

- [`number\real\atof`](../../docs/core_catalog/bindings/number.lm2#L16217)

  return the exponent separately

  **Call shape [`bf_atof`](../../docs/core_catalog/bindings/number.lm2#L16217):**

  ```lm2
  number\real\libbf\atof(input_a input_str input_pnext input_radix input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:3164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3164)

  Source: [libbf.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L315) · [libbf.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9f888009c89e55f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\atof2`](../../docs/core_catalog/bindings/number.lm2#L16713)

  this version accepts prec = BF_PREC_INF and returns the radix exponent

  **Call shape [`bf_atof2`](../../docs/core_catalog/bindings/number.lm2#L16713):**

  ```lm2
  number\real\libbf\atof2(input_r input_pexponent input_str input_pnext input_radix input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:3156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3156)

  Source: [libbf.c:3148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L3148) · [libbf.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9b76c8a8c91e5e13).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\ftoa`](../../docs/core_catalog/bindings/number.lm2#L17207)

  return "Infinity" instead of "Inf" and add a "+" for positive exponents

  **Call shape [`bf_ftoa`](../../docs/core_catalog/bindings/number.lm2#L17207):**

  ```lm2
  number\real\libbf\ftoa(input_plen input_a input_radix input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:3991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3991)

  Source: [libbf.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L368) · [libbf.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L372)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0572138ef2b679cb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L15749)

  **Call shape [`bf_get_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L15749):**

  ```lm2
  number\real\libbf\get_exp_bits(input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-152)

  Source: [libbf.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_c6f7119684b5d039).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_exp_min`](../../docs/core_catalog/bindings/number.lm2#L17438)

  Return e such as a=m*2^e with m odd integer. return 0 if a is zero, Infinite or Nan.

  **Call shape [`bf_get_exp_min`](../../docs/core_catalog/bindings/number.lm2#L17438):**

  ```lm2
  number\real\libbf\get_exp_min(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1639)

  Source: [libbf.c:1637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1637) · [libbf.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_db382467ffe60684).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_fft_size`](../../docs/core_catalog/bindings/number.lm2#L17156)

  **Call shape [`bf_get_fft_size`](../../docs/core_catalog/bindings/number.lm2#L17156):**

  ```lm2
  number\real\libbf\get_fft_size(input_pdpl input_pnb_mods input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [libbf.c:8362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-8362) · [libbf.c:8515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-8515)

  Source: [libbf.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_191ddf7f12270312).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_float64`](../../docs/core_catalog/bindings/number.lm2#L17081)

  **Call shape [`bf_get_float64`](../../docs/core_catalog/bindings/number.lm2#L17081):**

  ```lm2
  number\real\libbf\get_float64(input_a input_pres input_rnd_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2452)

  Source: [libbf.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_89460ca5a3853585).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_int32`](../../docs/core_catalog/bindings/number.lm2#L17128)

  modulo 2^n instead of saturation. NaN and infinity return 0

  **Call shape [`bf_get_int32`](../../docs/core_catalog/bindings/number.lm2#L17128):**

  ```lm2
  number\real\libbf\get_int32(input_pres input_a input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2552)

  Source: [libbf.c:2550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2550) · [libbf.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b9755024318ed55b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_int64`](../../docs/core_catalog/bindings/number.lm2#L17113)

  The rounding mode is always BF_RNDZ. Return BF_ST_OVERFLOW if there is an overflow and 0 otherwise.

  **Call shape [`bf_get_int64`](../../docs/core_catalog/bindings/number.lm2#L17113):**

  ```lm2
  number\real\libbf\get_int64(input_pres input_a input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2596)

  Source: [libbf.c:2594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2594) · [libbf.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_26de958ce1107171).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_uint64`](../../docs/core_catalog/bindings/number.lm2#L17258)

  The rounding mode is always BF_RNDZ. Return BF_ST_INVALID_OP if there is an overflow and 0 otherwise.

  **Call shape [`bf_get_uint64`](../../docs/core_catalog/bindings/number.lm2#L17258):**

  ```lm2
  number\real\libbf\get_uint64(input_pres input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2657)

  Source: [libbf.c:2655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2655) · [libbf.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b8dfab4e78b286c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\print_str`](../../docs/core_catalog/bindings/number.lm2#L15921)

  for debugging

  **Call shape [`bf_print_str`](../../docs/core_catalog/bindings/number.lm2#L15921):**

  ```lm2
  number\real\libbf\print_str(input_str input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-730)

  Source: [libbf.c:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L729) · [libbf.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L383)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e0f2b0069ed0f28b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set`](../../docs/core_catalog/bindings/number.lm2#L16386)

  return 0 or BF_ST_MEM_ERROR

  **Call shape [`bf_set`](../../docs/core_catalog/bindings/number.lm2#L16386):**

  ```lm2
  number\real\libbf\set(input_r input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-303)

  Source: [libbf.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L302) · [libbf.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_543d821aaf9341eb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L15861)

  **Call shape [`bf_set_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L15861):**

  ```lm2
  number\real\libbf\set_exp_bits(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-162)

  Source: [libbf.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0ea20f78ba9de14b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_float64`](../../docs/core_catalog/bindings/number.lm2#L16229)

  **Call shape [`bf_set_float64`](../../docs/core_catalog/bindings/number.lm2#L16229):**

  ```lm2
  number\real\libbf\set_float64(input_a input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2501)

  Source: [libbf.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0542aec3f2a72265).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_inf`](../../docs/core_catalog/bindings/number.lm2#L16240)

  **Call shape [`bf_set_inf`](../../docs/core_catalog/bindings/number.lm2#L16240):**

  ```lm2
  number\real\libbf\set_inf(input_r input_is_neg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-295)

  Source: [libbf.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_81af920de0f98e69).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_nan`](../../docs/core_catalog/bindings/number.lm2#L17368)

  **Call shape [`bf_set_nan`](../../docs/core_catalog/bindings/number.lm2#L17368):**

  ```lm2
  number\real\libbf\set_nan(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-281)

  Source: [libbf.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_5dc00a71ef0d0230).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_si`](../../docs/core_catalog/bindings/number.lm2#L16271)

  return 0 or BF_ST_MEM_ERROR

  **Call shape [`bf_set_si`](../../docs/core_catalog/bindings/number.lm2#L16271):**

  ```lm2
  number\real\libbf\set_si(input_r input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-268)

  Source: [libbf.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L267) · [libbf.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L255)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_ebccf2b4e5b03801).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_ui`](../../docs/core_catalog/bindings/number.lm2#L16743)

  return 0 or BF_ST_MEM_ERROR

  **Call shape [`bf_set_ui`](../../docs/core_catalog/bindings/number.lm2#L16743):**

  ```lm2
  number\real\libbf\set_ui(input_r input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-227)

  Source: [libbf.c:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L226) · [libbf.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e05ec20c7410f2ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_zero`](../../docs/core_catalog/bindings/number.lm2#L16246)

  **Call shape [`bf_set_zero`](../../docs/core_catalog/bindings/number.lm2#L16246):**

  ```lm2
  number\real\libbf\set_zero(input_r input_is_neg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-288)

  Source: [libbf.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_efc90be011d59ffa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_error`](../../docs/core_catalog/bindings/number.lm2#L17321)

  **Call shape [`dbuf_error`](../../docs/core_catalog/bindings/number.lm2#L17321):**

  ```lm2
  number\real\libbf\dbuf_error(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-168)

  Source: [cutils.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_daeafcb0e886021c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_free`](../../docs/core_catalog/bindings/number.lm2#L17329)

  **Call shape [`dbuf_free`](../../docs/core_catalog/bindings/number.lm2#L17329):**

  ```lm2
  number\real\libbf\dbuf_free(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cutils.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-240)

  Source: [cutils.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_24734d37f4d63c22).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_init`](../../docs/core_catalog/bindings/number.lm2#L17334)

  **Call shape [`dbuf_init`](../../docs/core_catalog/bindings/number.lm2#L17334):**

  ```lm2
  number\real\libbf\dbuf_init(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cutils.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-155)

  Source: [cutils.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b6e8d4bacefbee34).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_init2`](../../docs/core_catalog/bindings/number.lm2#L16001)

  **Call shape [`dbuf_init2`](../../docs/core_catalog/bindings/number.lm2#L16001):**

  ```lm2
  number\real\libbf\dbuf_init2(input_s input_opaque input_realloc_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cutils.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-143)

  Source: [cutils.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_37d4e8eb69b291fe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_printf`](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_cc04122f1d3d5c9e)

  **Call form `dbuf_printf`:** variadic arguments require a finite typed specialization; result: unbalanced C declarator

  **C implementation:** [cutils.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-215)

  Source: [cutils.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_cc04122f1d3d5c9e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_put`](../../docs/core_catalog/bindings/number.lm2#L15988)

  **Call shape [`dbuf_put`](../../docs/core_catalog/bindings/number.lm2#L15988):**

  ```lm2
  number\real\libbf\dbuf_put(input_s input_data input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cutils.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-194)

  Source: [cutils.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_db5f88b4de481195).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_put_u16`](../../docs/core_catalog/bindings/number.lm2#L16042)

  **Call shape [`dbuf_put_u16`](../../docs/core_catalog/bindings/number.lm2#L16042):**

  ```lm2
  number\real\libbf\dbuf_put_u16(input_s input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-161)

  Source: [cutils.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_d587c69df2190991).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_put_u32`](../../docs/core_catalog/bindings/number.lm2#L16054)

  **Call shape [`dbuf_put_u32`](../../docs/core_catalog/bindings/number.lm2#L16054):**

  ```lm2
  number\real\libbf\dbuf_put_u32(input_s input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-157)

  Source: [cutils.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9d21cf271e0c05b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_putc`](../../docs/core_catalog/bindings/number.lm2#L16066)

  **Call shape [`dbuf_putc`](../../docs/core_catalog/bindings/number.lm2#L16066):**

  ```lm2
  number\real\libbf\dbuf_putc(input_s input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cutils.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-205)

  Source: [cutils.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4db99230635cbedd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_putstr`](../../docs/core_catalog/bindings/number.lm2#L15974)

  **Call shape [`dbuf_putstr`](../../docs/core_catalog/bindings/number.lm2#L15974):**

  ```lm2
  number\real\libbf\dbuf_putstr(input_s input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cutils.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-210)

  Source: [cutils.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_f5a681b15b72a573).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_realloc`](../../docs/core_catalog/bindings/number.lm2#L16014)

  return < 0 if error

  **Call shape [`dbuf_realloc`](../../docs/core_catalog/bindings/number.lm2#L16014):**

  ```lm2
  number\real\libbf\dbuf_realloc(input_s input_new_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cutils.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-161)

  Source: [cutils.c:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L160) · [cutils.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_ba894702a7d1b1cf).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_write`](../../docs/core_catalog/bindings/number.lm2#L16030)

  **Call shape [`dbuf_write`](../../docs/core_catalog/bindings/number.lm2#L16030):**

  ```lm2
  number\real\libbf\dbuf_write(input_s input_offset input_data input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cutils.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-182)

  Source: [cutils.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_089d2c3ccf35cb00).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_u16`](../../docs/core_catalog/bindings/number.lm2#L15829)

  **Call shape [`get_u16`](../../docs/core_catalog/bindings/number.lm2#L15829):**

  ```lm2
  number\real\libbf\get_u16(input_tab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-129)

  Source: [cutils.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b2b9719a77e881b7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_u32`](../../docs/core_catalog/bindings/number.lm2#L15834)

  **Call shape [`get_u32`](../../docs/core_catalog/bindings/number.lm2#L15834):**

  ```lm2
  number\real\libbf\get_u32(input_tab)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-119)

  Source: [cutils.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a1bf1a3f0c71b441).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mp_print_str`](../../docs/core_catalog/bindings/number.lm2#L15947)

  the following functions are exported for testing only.

  **Call shape [`mp_print_str`](../../docs/core_catalog/bindings/number.lm2#L15947):**

  ```lm2
  number\real\libbf\mp_print_str(input_str input_tab input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-703)

  Source: [libbf.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L381) · [libbf.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_5bbfe1a319d1ffab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_from_string`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_5abf8394302bb334)

  **Call form `mpf_from_string`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [tomfloat.h:103](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_5abf8394302bb334).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_from_string](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L103)

- [`number\real\mpf_to_string`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_7ddf466f5c2f9226)

  ASCII <=> mp_float conversions

  **Call form `mpf_to_string`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [tomfloat.h:101](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L101) · [tomfloat.h:102](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_7ddf466f5c2f9226).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_to_string](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L102)

- [`number\real\pstrcat`](../../docs/core_catalog/bindings/number.lm2#L17055)

  strcat and truncate.

  **Call shape [`pstrcat`](../../docs/core_catalog/bindings/number.lm2#L17055):**

  ```lm2
  number\real\libbf\pstrcat(input_buf input_buf_size input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cutils.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-48)

  Source: [cutils.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L47) · [cutils.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4700be90f5073a78).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\pstrcpy`](../../docs/core_catalog/bindings/number.lm2#L17067)

  **Call shape [`pstrcpy`](../../docs/core_catalog/bindings/number.lm2#L17067):**

  ```lm2
  number\real\libbf\pstrcpy(input_buf input_buf_size input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cutils.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-30)

  Source: [cutils.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4b70cc672378faa6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\put_u16`](../../docs/core_catalog/bindings/number.lm2#L17282)

  **Call shape [`put_u16`](../../docs/core_catalog/bindings/number.lm2#L17282):**

  ```lm2
  number\real\libbf\put_u16(input_tab input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-134)

  Source: [cutils.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_1de74354ee1a02fa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\put_u32`](../../docs/core_catalog/bindings/number.lm2#L17293)

  **Call shape [`put_u32`](../../docs/core_catalog/bindings/number.lm2#L17293):**

  ```lm2
  number\real\libbf\put_u32(input_tab input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-124)

  Source: [cutils.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_f06e09c4c96a910f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\strstart`](../../docs/core_catalog/bindings/number.lm2#L15909)

  **Call shape [`strstart`](../../docs/core_catalog/bindings/number.lm2#L15909):**

  ```lm2
  number\real\libbf\strstart(input_str input_val input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cutils.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-57)

  Source: [cutils.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e4216f6ad082ba4b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\unicode_from_utf8`](../../docs/core_catalog/bindings/number.lm2#L15962)

  return -1 if error. *pp is not updated in this case. max_len must be >= 1.

  **Call shape [`unicode_from_utf8`](../../docs/core_catalog/bindings/number.lm2#L15962):**

  ```lm2
  number\real\libbf\unicode_from_utf8(input_p input_max_len input_pp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cutils.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-104)

  Source: [cutils.c:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L102) · [cutils.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_d828f607eb066697).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\unicode_to_utf8`](../../docs/core_catalog/bindings/number.lm2#L17271)

  Note: at most 21 bits are encoded. At most UTF8_CHAR_LEN_MAX bytes are output.

  **Call shape [`unicode_to_utf8`](../../docs/core_catalog/bindings/number.lm2#L17271):**

  ```lm2
  number\real\libbf\unicode_to_utf8(input_buf input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cutils.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-75)

  Source: [cutils.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.c#L73) · [cutils.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_d7e23a9e8940c7b4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

<a id="family-decimal"></a>
### Decimal values

| Arguments | Meaning and use |
| --- | --- |
| `r`, `a` | `r` is the destination and `a` the source; `set_si`/`set_ui` take a machine integer as source. |
| `str`, `pnext` | Numeric text and parse-end output; in `print_str`, `str` is a label. |
| `pres`, `plen` | `pres` receives the integer result of `get_int32`; `plen` receives the returned `ftoa` string length. |
| `prec`, `flags` | Decimal computation precision is in decimal digits; `bfdec_to_f` produces a binary result and takes bit precision. Formatting flags select the format and `prec` specifies significant or fractional digits. |
| `is_neg` | Sign of the zero or infinity being set. |

- [`number\real\bfdec_atof`](../../docs/core_catalog/bindings/number.lm2#L16761)

  **Call shape [`bfdec_atof`](../../docs/core_catalog/bindings/number.lm2#L16761):**

  ```lm2
  number\real\libbf\bfdec_atof(input_r input_str input_pnext input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:7208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7208)

  Source: [libbf.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0a9fc8a04ca610a5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_from_f`](../../docs/core_catalog/bindings/number.lm2#L16883)

  convert a binary float to decimal float.

  **Call shape [`bfdec_from_f`](../../docs/core_catalog/bindings/number.lm2#L16883):**

  ```lm2
  number\real\libbf\bfdec_from_f(input_r input_a input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:7243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7243)

  Source: [libbf.c:7242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7242) · [libbf.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_8cde6e90baae9fd4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_ftoa`](../../docs/core_catalog/bindings/number.lm2#L17223)

  **Call shape [`bfdec_ftoa`](../../docs/core_catalog/bindings/number.lm2#L17223):**

  ```lm2
  number\real\libbf\bfdec_ftoa(input_plen input_a input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:7203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7203)

  Source: [libbf.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_5e8f3d6fcfbc7438).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_get_int32`](../../docs/core_catalog/bindings/number.lm2#L17142)

  The rounding mode is always BF_RNDZ. Return BF_ST_OVERFLOW if there is an overflow and 0 otherwise. No memory error is possible.

  **Call shape [`bfdec_get_int32`](../../docs/core_catalog/bindings/number.lm2#L17142):**

  ```lm2
  number\real\libbf\bfdec_get_int32(input_pres input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:7138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7138)

  Source: [libbf.c:7136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7136) · [libbf.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_bbefd6dc01cb1250).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_print_str`](../../docs/core_catalog/bindings/number.lm2#L15933)

  for debugging

  **Call shape [`bfdec_print_str`](../../docs/core_catalog/bindings/number.lm2#L15933):**

  ```lm2
  number\real\libbf\bfdec_print_str(input_str input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:6252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6252)

  Source: [libbf.c:6251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6251) · [libbf.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L530)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_d518c77c391450a3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_set`](../../docs/core_catalog/bindings/number.lm2#L16895)

  **Call shape [`bfdec_set`](../../docs/core_catalog/bindings/number.lm2#L16895):**

  ```lm2
  number\real\libbf\bfdec_set(input_r input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-467)

  Source: [libbf.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_3e68d59ab265b450).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_set_inf`](../../docs/core_catalog/bindings/number.lm2#L16772)

  **Call shape [`bfdec_set_inf`](../../docs/core_catalog/bindings/number.lm2#L16772):**

  ```lm2
  number\real\libbf\bfdec_set_inf(input_r input_is_neg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-463)

  Source: [libbf.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L463)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_d223ca9914128778).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_set_nan`](../../docs/core_catalog/bindings/number.lm2#L17398)

  **Call shape [`bfdec_set_nan`](../../docs/core_catalog/bindings/number.lm2#L17398):**

  ```lm2
  number\real\libbf\bfdec_set_nan(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-455)

  Source: [libbf.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L455)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9dac58158323e931).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_set_si`](../../docs/core_catalog/bindings/number.lm2#L16802)

  **Call shape [`bfdec_set_si`](../../docs/core_catalog/bindings/number.lm2#L16802):**

  ```lm2
  number\real\libbf\bfdec_set_si(input_r input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:6570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6570)

  Source: [libbf.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_7991ddc3b763cefa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_set_ui`](../../docs/core_catalog/bindings/number.lm2#L17040)

  **Call shape [`bfdec_set_ui`](../../docs/core_catalog/bindings/number.lm2#L17040):**

  ```lm2
  number\real\libbf\bfdec_set_ui(input_r input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:6538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6538)

  Source: [libbf.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_cf16cf534f9875f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_set_zero`](../../docs/core_catalog/bindings/number.lm2#L16778)

  **Call shape [`bfdec_set_zero`](../../docs/core_catalog/bindings/number.lm2#L16778):**

  ```lm2
  number\real\libbf\bfdec_set_zero(input_r input_is_neg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-459)

  Source: [libbf.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_84db3940ff82e735).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_to_f`](../../docs/core_catalog/bindings/number.lm2#L16690)

  convert a decimal float to binary float.

  **Call shape [`bfdec_to_f`](../../docs/core_catalog/bindings/number.lm2#L16690):**

  ```lm2
  number\real\libbf\bfdec_to_f(input_r input_a input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:7217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7217)

  Source: [libbf.c:7216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7216) · [libbf.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4fba6d3872f296b5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

<a id="purpose-comparison"></a>
## Comparison and number classification

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Numbers to compare or test. |
| `val`, `min_val`, `max_val`, `res` | Small value, interval bounds and separate result location in applicable forms. |

- [`number\real\cmp`](../../docs/core_catalog/bindings/number.lm2#L17451)

  Standard floating point comparison: return 2 if one of the operands is NaN (unordered) or -1, 0, 1 depending on the ordering assuming -0 == +0

  **Call shape [`bf_cmp`](../../docs/core_catalog/bindings/number.lm2#L17451):**

  ```lm2
  number\real\libbf\cmp(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-806)

  Source: [libbf.c:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L803) · [libbf.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_da0b7b16007e4fd2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L17457)

  **Call shape [`bf_cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L17457):**

  ```lm2
  number\real\libbf\cmp_eq(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-267)

  Source: [libbf.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_72d483ccc0f6925a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\cmp_full`](../../docs/core_catalog/bindings/number.lm2#L17464)

  Full order: -0 < 0, NaN == NaN and NaN is larger than all other numbers

  **Call shape [`bf_cmp_full`](../../docs/core_catalog/bindings/number.lm2#L17464):**

  ```lm2
  number\real\libbf\cmp_full(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-782)

  Source: [libbf.c:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L781) · [libbf.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_6e56743d98b2dc2f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\cmp_le`](../../docs/core_catalog/bindings/number.lm2#L17470)

  **Call shape [`bf_cmp_le`](../../docs/core_catalog/bindings/number.lm2#L17470):**

  ```lm2
  number\real\libbf\cmp_le(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-272)

  Source: [libbf.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e0ed8d93d89cac66).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L17476)

  **Call shape [`bf_cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L17476):**

  ```lm2
  number\real\libbf\cmp_lt(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-277)

  Source: [libbf.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_18388a5dd92e3c90).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\cmpu`](../../docs/core_catalog/bindings/number.lm2#L17483)

  compare the absolute value of 'a' and 'b'. Return < 0 if a < b, 0 if a = b and > 0 otherwise.

  **Call shape [`bf_cmpu`](../../docs/core_catalog/bindings/number.lm2#L17483):**

  ```lm2
  number\real\libbf\cmpu(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-756)

  Source: [libbf.c:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L754) · [libbf.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_d932f4d8cc7c673e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\is_finite`](../../docs/core_catalog/bindings/number.lm2#L17418)

  **Call shape [`bf_is_finite`](../../docs/core_catalog/bindings/number.lm2#L17418):**

  ```lm2
  number\real\libbf\is_finite(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-234)

  Source: [libbf.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_858e9215d96658f9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\is_nan`](../../docs/core_catalog/bindings/number.lm2#L17423)

  **Call shape [`bf_is_nan`](../../docs/core_catalog/bindings/number.lm2#L17423):**

  ```lm2
  number\real\libbf\is_nan(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-239)

  Source: [libbf.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b7b6b7def5381422).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\is_zero`](../../docs/core_catalog/bindings/number.lm2#L17428)

  **Call shape [`bf_is_zero`](../../docs/core_catalog/bindings/number.lm2#L17428):**

  ```lm2
  number\real\libbf\is_zero(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-244)

  Source: [libbf.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_68347bd44ec60f0b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\isqrt`](../../docs/core_catalog/bindings/number.lm2#L15895)

  return floor(sqrt(a))

  **Call shape [`bf_isqrt`](../../docs/core_catalog/bindings/number.lm2#L15895):**

  ```lm2
  number\real\libbf\isqrt(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1950)

  Source: [libbf.c:1949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1949) · [libbf.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_345ed07460974413).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\max`](../../docs/core_catalog/bindings/number.lm2#L17566)

  **Call shape [`bf_max`](../../docs/core_catalog/bindings/number.lm2#L17566):**

  ```lm2
  number\real\libbf\max(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-178)

  Source: [libbf.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_5f942455c6375ec8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\min`](../../docs/core_catalog/bindings/number.lm2#L17572)

  **Call shape [`bf_min`](../../docs/core_catalog/bindings/number.lm2#L17572):**

  ```lm2
  number\real\libbf\min(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-186)

  Source: [libbf.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_ceea2093a7c26836).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_cmp`](../../docs/core_catalog/bindings/number.lm2#L17514)

  **Call shape [`bfdec_cmp`](../../docs/core_catalog/bindings/number.lm2#L17514):**

  ```lm2
  number\real\libbf\bfdec_cmp(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-483)

  Source: [libbf.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_68748a2e4fed1df8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L17520)

  **Call shape [`bfdec_cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L17520):**

  ```lm2
  number\real\libbf\bfdec_cmp_eq(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-487)

  Source: [libbf.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_daef5b9c45617055).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_cmp_full`](../../docs/core_catalog/bindings/number.lm2#L17526)

  **Call shape [`bfdec_cmp_full`](../../docs/core_catalog/bindings/number.lm2#L17526):**

  ```lm2
  number\real\libbf\bfdec_cmp_full(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-479)

  Source: [libbf.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_c96fa220e2ed13c5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_cmp_le`](../../docs/core_catalog/bindings/number.lm2#L17532)

  **Call shape [`bfdec_cmp_le`](../../docs/core_catalog/bindings/number.lm2#L17532):**

  ```lm2
  number\real\libbf\bfdec_cmp_le(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-491)

  Source: [libbf.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9ff606d07da55da3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L17538)

  **Call shape [`bfdec_cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L17538):**

  ```lm2
  number\real\libbf\bfdec_cmp_lt(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-495)

  Source: [libbf.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_7c021c27ea610efb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_cmpu`](../../docs/core_catalog/bindings/number.lm2#L17544)

  **Call shape [`bfdec_cmpu`](../../docs/core_catalog/bindings/number.lm2#L17544):**

  ```lm2
  number\real\libbf\bfdec_cmpu(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-475)

  Source: [libbf.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0eee2c75869d4b56).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_is_finite`](../../docs/core_catalog/bindings/number.lm2#L17493)

  **Call shape [`bfdec_is_finite`](../../docs/core_catalog/bindings/number.lm2#L17493):**

  ```lm2
  number\real\libbf\bfdec_is_finite(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-432)

  Source: [libbf.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_1c24b4caa6fbd56d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_is_nan`](../../docs/core_catalog/bindings/number.lm2#L17498)

  **Call shape [`bfdec_is_nan`](../../docs/core_catalog/bindings/number.lm2#L17498):**

  ```lm2
  number\real\libbf\bfdec_is_nan(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-437)

  Source: [libbf.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_99e98c85bda73cb1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_is_zero`](../../docs/core_catalog/bindings/number.lm2#L17503)

  **Call shape [`bfdec_is_zero`](../../docs/core_catalog/bindings/number.lm2#L17503):**

  ```lm2
  number\real\libbf\bfdec_is_zero(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-442)

  Source: [libbf.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L442)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_63cae543134b0467).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\clamp_int`](../../docs/core_catalog/bindings/number.lm2#L15874)

  **Call shape [`clamp_int`](../../docs/core_catalog/bindings/number.lm2#L15874):**

  ```lm2
  number\real\libbf\clamp_int(input_val input_min_val input_max_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-77)

  Source: [cutils.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_50ad8168b6ceb3ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\max_int`](../../docs/core_catalog/bindings/number.lm2#L15846)

  **Call shape [`max_int`](../../docs/core_catalog/bindings/number.lm2#L15846):**

  ```lm2
  number\real\libbf\max_int(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-61)

  Source: [cutils.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e2197016912d4fff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\min_int`](../../docs/core_catalog/bindings/number.lm2#L15852)

  **Call shape [`min_int`](../../docs/core_catalog/bindings/number.lm2#L15852):**

  ```lm2
  number\real\libbf\min_int(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-69)

  Source: [cutils.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_5b4d32ac5267f622).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_cmp`](../../docs/core_catalog/bindings/number.lm2#L18130)

  compares

  **Call shape [`mpf_cmp`](../../docs/core_catalog/bindings/number.lm2#L18130):**

  ```lm2
  number\real\libtomfloat\mpf_cmp(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_cmp.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp.c&lang=en#line-15)

  Source: [mpf_cmp.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_cmp.c#L1) · [tomfloat.h:80](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_48095c3c0ba9665c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_cmp](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L81)

- [`number\real\mpf_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L17927)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L17927):**

  ```lm2
  number\real\libtomfloat\mpf_cmp_d(input_a input_b input_res)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_cmp_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp_d.c&lang=en#line-15)

  Source: [mpf_cmp_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_cmp_d.c#L1) · [tomfloat.h:82](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_2f9408b56a46ad38).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_cmp_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L82)

<a id="example-capi_da0b7b16007e4fd2"></a>
### Call template: `number\real\cmp`

Compare finite LibBF values 2 and 3.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @number\real\libbf\const_bf_t: a
        @number\real\libbf\const_bf_t: b
        return: int
        run:
            return: number\real\cmp(a b)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `a` | A live bf_t set exactly to 2 with bf_set_ui after bf_init. |
| `b` | A live bf_t in the same valid allocation context, set exactly to 3. |

Conditions of this example:

- The fixture checks both initializations and setters; the values contain neither NaN nor infinity.
- The comparison borrows both values. Call bf_delete for each before ending its owning context.

The check expects the native result: `-1`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lm2#L52) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lm2#L66)

Test execution status: `NOT_RUN`.

<a id="example-capi_48095c3c0ba9665c"></a>
### Call template: `number\real\mpf_cmp`

Compare normalized finite mp_float values 1 and 2 at the same precision.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @number\real\libtomfloat\mp_float: a
        @number\real\libtomfloat\mp_float: b
        return: int
        run:
            return: number\real\mpf_cmp(a b)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `a` | An initialized normalized mp_float representing exactly 1. |
| `b` | An initialized normalized mp_float representing exactly 2 at the same precision. |

Conditions of this example:

- Use the retained LibTomMath ABI with this LibTomFloat build; prepare both values with successful library setters.
- The fixture clears both mp_float values after comparison; the comparison does not transfer ownership.

The check expects the native result: `-1`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lm2#L52) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lm2#L66)

Test execution status: `NOT_RUN`.

<a id="purpose-arithmetic"></a>
## Arithmetic


<a id="family-binary-2"></a>
### Binary values

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `b1` | Input operands. In unary `mpf_abs`/`mpf_neg`/`mpf_inv`/`mpf_sqr` and `mpf_mul_2`/`mpf_div_2`, `b` receives the result. |
| `r`, `c`, `q`, `pq` | `r` is the libbf result, `c` the binary LibTomFloat result; `divrem` writes quotient/remainder to `q`/`r`. `pq` receives low quotient bits in `remquo`. `bf_neg` and `bf_mul_2exp` modify `r` in place. |
| `prec`, `flags`, `rnd_mode` | Bit precision, result-format flags and rounding mode; division uses `rnd_mode` to round the quotient. |
| `T`, `radix`, `expn`, `e`, `a1`, `is_inv`, `is_ceil1` | `mul_pow_radix` computes `T × radix^expn`; `mul_2exp` computes `r × 2^e`. `mul_log2_radix` scales `a1` by `log2(radix)` or its reciprocal (`is_inv`), rounding upward when `is_ceil1` is set. |
| `op1`, `op2`, `op1_size`, `op2_size`, `n`, `carry` | For limb-array integers: input arrays and lengths in `limb_t` elements; `mp_add` reads `n` limbs from each array and the input `carry`. |
| `res`, `result`, `tab`, `tabr`, `taba` | `res`/`result` receive the sum/product; `mp_add_ui` modifies `tab`. `mp_recip` reads `n` limbs from `taba` and writes `n+1` limbs to `tabr`. |

- [`number\real\add`](../../docs/core_catalog/bindings/number.lm2#L16573)

  **Call shape [`bf_add`](../../docs/core_catalog/bindings/number.lm2#L16573):**

  ```lm2
  number\real\libbf\add(input_r input_a input_b input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2225)

  Source: [libbf.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_40fbf3b4bdad0bea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\add_si`](../../docs/core_catalog/bindings/number.lm2#L16414)

  **Call shape [`bf_add_si`](../../docs/core_catalog/bindings/number.lm2#L16414):**

  ```lm2
  number\real\libbf\add_si(input_r input_a input_b1 input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2267)

  Source: [libbf.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_11151dd089183532).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\div`](../../docs/core_catalog/bindings/number.lm2#L16582)

  **Call shape [`bf_div`](../../docs/core_catalog/bindings/number.lm2#L16582):**

  ```lm2
  number\real\libbf\div(input_r input_a input_b input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2237)

  Source: [libbf.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b8f10be2d77b158a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\divrem`](../../docs/core_catalog/bindings/number.lm2#L16373)

  division and remainder.

  **Call shape [`bf_divrem`](../../docs/core_catalog/bindings/number.lm2#L16373):**

  ```lm2
  number\real\libbf\divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1751)

  Source: [libbf.c:1743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1743) · [libbf.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_1035c68376448cbb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mul`](../../docs/core_catalog/bindings/number.lm2#L16591)

  **Call shape [`bf_mul`](../../docs/core_catalog/bindings/number.lm2#L16591):**

  ```lm2
  number\real\libbf\mul(input_r input_a input_b input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1541)

  Source: [libbf.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b8b79c72bfa05c6e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mul_2exp`](../../docs/core_catalog/bindings/number.lm2#L16730)

  multiply 'r' by 2^e

  **Call shape [`bf_mul_2exp`](../../docs/core_catalog/bindings/number.lm2#L16730):**

  ```lm2
  number\real\libbf\mul_2exp(input_r input_e input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1625)

  Source: [libbf.c:1624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1624) · [libbf.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_30083e3c852a611f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mul_log2_radix`](../../docs/core_catalog/bindings/number.lm2#L17311)

  compute floor(a*b) or ceil(a*b) with b = log2(radix) or b=1/log2(radix). For is_inv = 0, strict accuracy is not guaranteed when radix is not a power of two.

  **Call shape [`bf_mul_log2_radix`](../../docs/core_catalog/bindings/number.lm2#L17311):**

  ```lm2
  number\real\libbf\mul_log2_radix(input_a1 input_radix input_is_inv input_is_ceil1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:3334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3334)

  Source: [libbf.c:3331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L3331) · [libbf.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_20ae7197e6d55e04).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mul_pow_radix`](../../docs/core_catalog/bindings/number.lm2#L16524)

  compute and round T * radix^expn.

  **Call shape [`bf_mul_pow_radix`](../../docs/core_catalog/bindings/number.lm2#L16524):**

  ```lm2
  number\real\libbf\mul_pow_radix(input_r input_T input_radix input_expn input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2775)

  Source: [libbf.c:2774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2774) · [libbf.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_f8d9dbe3a5deb830).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mul_si`](../../docs/core_catalog/bindings/number.lm2#L16423)

  **Call shape [`bf_mul_si`](../../docs/core_catalog/bindings/number.lm2#L16423):**

  ```lm2
  number\real\libbf\mul_si(input_r input_a input_b1 input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2255)

  Source: [libbf.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_1c0a505e70244aa1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mul_ui`](../../docs/core_catalog/bindings/number.lm2#L16673)

  **Call shape [`bf_mul_ui`](../../docs/core_catalog/bindings/number.lm2#L16673):**

  ```lm2
  number\real\libbf\mul_ui(input_r input_a input_b1 input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2243)

  Source: [libbf.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_692e7d836ebc10c9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\neg`](../../docs/core_catalog/bindings/number.lm2#L17363)

  **Call shape [`bf_neg`](../../docs/core_catalog/bindings/number.lm2#L17363):**

  ```lm2
  number\real\libbf\neg(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-229)

  Source: [libbf.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_3757aac35f030522).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\rem`](../../docs/core_catalog/bindings/number.lm2#L16655)

  **Call shape [`bf_rem`](../../docs/core_catalog/bindings/number.lm2#L16655):**

  ```lm2
  number\real\libbf\rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1845)

  Source: [libbf.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_2f8afe2a7c6198aa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\remquo`](../../docs/core_catalog/bindings/number.lm2#L17245)

  **Call shape [`bf_remquo`](../../docs/core_catalog/bindings/number.lm2#L17245):**

  ```lm2
  number\real\libbf\remquo(input_pq input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:1866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1866)

  Source: [libbf.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_8a660ec350654cc7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\sub`](../../docs/core_catalog/bindings/number.lm2#L16600)

  **Call shape [`bf_sub`](../../docs/core_catalog/bindings/number.lm2#L16600):**

  ```lm2
  number\real\libbf\sub(input_r input_a input_b input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2231)

  Source: [libbf.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a57b85c5788a183e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mp_add`](../../docs/core_catalog/bindings/number.lm2#L17188)

  **Call shape [`mp_add`](../../docs/core_catalog/bindings/number.lm2#L17188):**

  ```lm2
  number\real\libbf\mp_add(input_res input_op1 input_op2 input_n input_carry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1042)

  Source: [libbf.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_8312182933c41b88).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mp_add_ui`](../../docs/core_catalog/bindings/number.lm2#L17170)

  **Call shape [`mp_add_ui`](../../docs/core_catalog/bindings/number.lm2#L17170):**

  ```lm2
  number\real\libbf\mp_add_ui(input_tab input_b input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1060)

  Source: [libbf.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_f6eec8629a9d1111).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mp_mul`](../../docs/core_catalog/bindings/number.lm2#L16166)

  XXX: change API so that result can be allocated

  **Call shape [`mp_mul`](../../docs/core_catalog/bindings/number.lm2#L16166):**

  ```lm2
  number\real\libbf\mp_mul(input_s input_result input_op1 input_op1_size input_op2 input_op2_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1194)

  Source: [libbf.c:1193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1193) · [libbf.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_cdfa10d0667a4a68).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mp_recip`](../../docs/core_catalog/bindings/number.lm2#L16145)

  compute r=B^(2*n)/a such as a*r < B^(2*n) < a*r + 2 with n >= 1. 'a' has n limbs with a[n-1] >= B/2 and 'r' has n+1 limbs with r[n] = 1.

  **Call shape [`mp_recip`](../../docs/core_catalog/bindings/number.lm2#L16145):**

  ```lm2
  number\real\libbf\mp_recip(input_s input_tabr input_taba input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1367)

  Source: [libbf.c:1362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L1362) · [libbf.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e648f88c0ca0576a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_abs`](../../docs/core_catalog/bindings/number.lm2#L18102)

  sign operators

  **Call shape [`mpf_abs`](../../docs/core_catalog/bindings/number.lm2#L18102):**

  ```lm2
  number\real\libtomfloat\mpf_abs(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_abs.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_abs.c&lang=en#line-15)

  Source: [mpf_abs.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_abs.c#L1) · [tomfloat.h:62](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_87cafad4034d4a0a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_abs](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L63)

- [`number\real\mpf_add`](../../docs/core_catalog/bindings/number.lm2#L18246)

  c = a + b

  **Call shape [`mpf_add`](../../docs/core_catalog/bindings/number.lm2#L18246):**

  ```lm2
  number\real\libtomfloat\mpf_add(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_add.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add.c&lang=en#line-15)

  Source: [mpf_add.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_add.c#L1) · [tomfloat.h:69](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_ffcea5ccf6129986).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_add](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L69)

- [`number\real\mpf_add_d`](../../docs/core_catalog/bindings/number.lm2#L17942)

  c = a + b

  **Call shape [`mpf_add_d`](../../docs/core_catalog/bindings/number.lm2#L17942):**

  ```lm2
  number\real\libtomfloat\mpf_add_d(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_add_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add_d.c&lang=en#line-15)

  Source: [mpf_add_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_add_d.c#L1) · [tomfloat.h:75](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_f44fa6912feb2c9e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_add_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L75)

- [`number\real\mpf_div`](../../docs/core_catalog/bindings/number.lm2#L18254)

  c = a / b

  **Call shape [`mpf_div`](../../docs/core_catalog/bindings/number.lm2#L18254):**

  ```lm2
  number\real\libtomfloat\mpf_div(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_div.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div.c&lang=en#line-15)

  Source: [mpf_div.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_div.c#L1) · [tomfloat.h:72](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_03ccb17d61954630).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_div](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L72)

- [`number\real\mpf_div_2`](../../docs/core_catalog/bindings/number.lm2#L18144)

  b = a/2

  **Call shape [`mpf_div_2`](../../docs/core_catalog/bindings/number.lm2#L18144):**

  ```lm2
  number\real\libtomfloat\mpf_div_2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_div_2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_2.c&lang=en#line-15)

  Source: [mpf_div_2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_div_2.c#L1) · [tomfloat.h:68](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_0aa63fe908b6a181).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_div_2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L68)

- [`number\real\mpf_div_d`](../../docs/core_catalog/bindings/number.lm2#L17950)

  c = a / b

  **Call shape [`mpf_div_d`](../../docs/core_catalog/bindings/number.lm2#L17950):**

  ```lm2
  number\real\libtomfloat\mpf_div_d(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_div_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_d.c&lang=en#line-15)

  Source: [mpf_div_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_div_d.c#L1) · [tomfloat.h:78](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_2744afd3163b7aa4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_div_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L78)

- [`number\real\mpf_inv`](../../docs/core_catalog/bindings/number.lm2#L18165)

  b = 1/a

  **Call shape [`mpf_inv`](../../docs/core_catalog/bindings/number.lm2#L18165):**

  ```lm2
  number\real\libtomfloat\mpf_inv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_inv.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_inv.c&lang=en#line-16)

  Source: [mpf_inv.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_inv.c#L15) · [tomfloat.h:90](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_19dc811c7ef17da6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_inv](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L90)

- [`number\real\mpf_mul`](../../docs/core_catalog/bindings/number.lm2#L18262)

  c = a * b

  **Call shape [`mpf_mul`](../../docs/core_catalog/bindings/number.lm2#L18262):**

  ```lm2
  number\real\libtomfloat\mpf_mul(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_mul.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul.c&lang=en#line-15)

  Source: [mpf_mul.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_mul.c#L1) · [tomfloat.h:71](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_2186c8ebda070eb5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_mul](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L71)

- [`number\real\mpf_mul_2`](../../docs/core_catalog/bindings/number.lm2#L18186)

  basic math

  **Call shape [`mpf_mul_2`](../../docs/core_catalog/bindings/number.lm2#L18186):**

  ```lm2
  number\real\libtomfloat\mpf_mul_2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_mul_2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_2.c&lang=en#line-15)

  Source: [mpf_mul_2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_mul_2.c#L1) · [tomfloat.h:66](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_e6f12c286aebde9a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_mul_2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L67)

- [`number\real\mpf_mul_d`](../../docs/core_catalog/bindings/number.lm2#L17958)

  c = a * b

  **Call shape [`mpf_mul_d`](../../docs/core_catalog/bindings/number.lm2#L17958):**

  ```lm2
  number\real\libtomfloat\mpf_mul_d(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_mul_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_d.c&lang=en#line-15)

  Source: [mpf_mul_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_mul_d.c#L1) · [tomfloat.h:77](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_e6c67d24cd0d5706).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_mul_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L77)

- [`number\real\mpf_neg`](../../docs/core_catalog/bindings/number.lm2#L18193)

  negation

  **Call shape [`mpf_neg`](../../docs/core_catalog/bindings/number.lm2#L18193):**

  ```lm2
  number\real\libtomfloat\mpf_neg(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_neg.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_neg.c&lang=en#line-15)

  Source: [mpf_neg.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_neg.c#L1) · [tomfloat.h:64](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_9df98605170586f7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_neg](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L64)

- [`number\real\mpf_sqr`](../../docs/core_catalog/bindings/number.lm2#L18207)

  b = a^2

  **Call shape [`mpf_sqr`](../../docs/core_catalog/bindings/number.lm2#L18207):**

  ```lm2
  number\real\libtomfloat\mpf_sqr(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_sqr.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqr.c&lang=en#line-15)

  Source: [mpf_sqr.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sqr.c#L1) · [tomfloat.h:73](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_f6f51896f924bded).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_sqr](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L73)

- [`number\real\mpf_sub`](../../docs/core_catalog/bindings/number.lm2#L18278)

  c = a - b

  **Call shape [`mpf_sub`](../../docs/core_catalog/bindings/number.lm2#L18278):**

  ```lm2
  number\real\libtomfloat\mpf_sub(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_sub.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub.c&lang=en#line-15)

  Source: [mpf_sub.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sub.c#L1) · [tomfloat.h:70](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_12cbe832d8704371).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_sub](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L70)

- [`number\real\mpf_sub_d`](../../docs/core_catalog/bindings/number.lm2#L17966)

  c = a - b

  **Call shape [`mpf_sub_d`](../../docs/core_catalog/bindings/number.lm2#L17966):**

  ```lm2
  number\real\libtomfloat\mpf_sub_d(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_sub_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub_d.c&lang=en#line-15)

  Source: [mpf_sub_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sub_d.c#L1) · [tomfloat.h:76](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_82f606dc7085092e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_sub_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L76)

<a id="family-decimal-2"></a>
### Decimal values

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `b1` | Input decimal numbers; `b1` is a machine integer for mixed operations. |
| `r`, `q` | Destination; `divrem` writes quotient to `q` and remainder to `r`. `bfdec_neg` changes the sign of `r` in place. |
| `prec` | Result precision in decimal digits. |
| `flags`, `rnd_mode` | Rounding mode and result-representation limits. |

- [`number\real\bfdec_add`](../../docs/core_catalog/bindings/number.lm2#L16981)

  **Call shape [`bfdec_add`](../../docs/core_catalog/bindings/number.lm2#L16981):**

  ```lm2
  number\real\libbf\bfdec_add(input_r input_a input_b input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:6709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6709)

  Source: [libbf.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b935cc3e8bb22c57).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_add_si`](../../docs/core_catalog/bindings/number.lm2#L16923)

  **Call shape [`bfdec_add_si`](../../docs/core_catalog/bindings/number.lm2#L16923):**

  ```lm2
  number\real\libbf\bfdec_add_si(input_r input_a input_b1 input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:6795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6795)

  Source: [libbf.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4f2f6e001edf7d6d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_div`](../../docs/core_catalog/bindings/number.lm2#L16990)

  **Call shape [`bfdec_div`](../../docs/core_catalog/bindings/number.lm2#L16990):**

  ```lm2
  number\real\libbf\bfdec_div(input_r input_a input_b input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:6901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6901)

  Source: [libbf.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_6dd19e96cf628012).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_divrem`](../../docs/core_catalog/bindings/number.lm2#L16866)

  division and remainder.

  **Call shape [`bfdec_divrem`](../../docs/core_catalog/bindings/number.lm2#L16866):**

  ```lm2
  number\real\libbf\bfdec_divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:6931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6931)

  Source: [libbf.c:6923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6923) · [libbf.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_edd2de0aa5e8c2c8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_mul`](../../docs/core_catalog/bindings/number.lm2#L16999)

  **Call shape [`bfdec_mul`](../../docs/core_catalog/bindings/number.lm2#L16999):**

  ```lm2
  number\real\libbf\bfdec_mul(input_r input_a input_b input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:6723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6723)

  Source: [libbf.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_f0bdfa54c8acb96c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_mul_si`](../../docs/core_catalog/bindings/number.lm2#L16932)

  **Call shape [`bfdec_mul_si`](../../docs/core_catalog/bindings/number.lm2#L16932):**

  ```lm2
  number\real\libbf\bfdec_mul_si(input_r input_a input_b1 input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:6783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6783)

  Source: [libbf.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_8d9f06075530acf5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_neg`](../../docs/core_catalog/bindings/number.lm2#L17393)

  **Call shape [`bfdec_neg`](../../docs/core_catalog/bindings/number.lm2#L17393):**

  ```lm2
  number\real\libbf\bfdec_neg(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-427)

  Source: [libbf.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_ec0d3338f87c168e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_rem`](../../docs/core_catalog/bindings/number.lm2#L17028)

  **Call shape [`bfdec_rem`](../../docs/core_catalog/bindings/number.lm2#L17028):**

  ```lm2
  number\real\libbf\bfdec_rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:7036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7036)

  Source: [libbf.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_5db9bb540f23fe41).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_sub`](../../docs/core_catalog/bindings/number.lm2#L17008)

  **Call shape [`bfdec_sub`](../../docs/core_catalog/bindings/number.lm2#L17008):**

  ```lm2
  number\real\libbf\bfdec_sub(input_r input_a input_b input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:6716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6716)

  Source: [libbf.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4d2a7af96201d181).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

<a id="purpose-bits"></a>
## Bit operations and shifts

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Input integer values. `clz32`/`clz64` and `ctz32`/`ctz64` take a machine word `a`. |
| `r` | Destination for the bitwise operation on `a` and `b`. |

- [`number\real\logic_or`](../../docs/core_catalog/bindings/number.lm2#L16547)

  'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

  **Call shape [`bf_logic_or`](../../docs/core_catalog/bindings/number.lm2#L16547):**

  ```lm2
  number\real\libbf\logic_or(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2428)

  Source: [libbf.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2427) · [libbf.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_bb593c1ff96d9cfd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\logic_and`](../../docs/core_catalog/bindings/number.lm2#L16539)

  'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

  **Call shape [`bf_logic_and`](../../docs/core_catalog/bindings/number.lm2#L16539):**

  ```lm2
  number\real\libbf\logic_and(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2440)

  Source: [libbf.c:2439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2439) · [libbf.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_6cba8d131c3a6d77).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\logic_xor`](../../docs/core_catalog/bindings/number.lm2#L16555)

  'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

  **Call shape [`bf_logic_xor`](../../docs/core_catalog/bindings/number.lm2#L16555):**

  ```lm2
  number\real\libbf\logic_xor(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2434)

  Source: [libbf.c:2433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2433) · [libbf.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a4d27fb2ccb12955).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\clz32`](../../docs/core_catalog/bindings/number.lm2#L17583)

  WARNING: undefined if a = 0

  **Call shape [`clz32`](../../docs/core_catalog/bindings/number.lm2#L17583):**

  ```lm2
  number\real\libbf\clz32(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-88)

  Source: [cutils.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L87) · [cutils.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a78e57fb2a55e230).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\clz64`](../../docs/core_catalog/bindings/number.lm2#L17600)

  WARNING: undefined if a = 0

  **Call shape [`clz64`](../../docs/core_catalog/bindings/number.lm2#L17600):**

  ```lm2
  number\real\libbf\clz64(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-94)

  Source: [cutils.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L93) · [cutils.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_94c0b73bb37c7b47).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\ctz32`](../../docs/core_catalog/bindings/number.lm2#L17589)

  WARNING: undefined if a = 0

  **Call shape [`ctz32`](../../docs/core_catalog/bindings/number.lm2#L17589):**

  ```lm2
  number\real\libbf\ctz32(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-100)

  Source: [cutils.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L99) · [cutils.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_aa932435fa2a5e51).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\ctz64`](../../docs/core_catalog/bindings/number.lm2#L17606)

  WARNING: undefined if a = 0

  **Call shape [`ctz64`](../../docs/core_catalog/bindings/number.lm2#L17606):**

  ```lm2
  number\real\libbf\ctz64(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cutils.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-106)

  Source: [cutils.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L105) · [cutils.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/cutils.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_94c5bffbfa030b78).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

<a id="purpose-rounding"></a>
## Rounding and precision

| Arguments | Meaning and use |
| --- | --- |
| `a`, `r` | Number normalized or rounded in place; `bf_can_round` only inspects `a`. |
| `prec`, `prec1`, `radix` | Precision: bits for binary libbf/LibTomFloat, decimal digits for `bfdec_*`. |
| `flags`, `rnd_mode` | Rounding mode and result-representation limits. |
| `k` | In `bf_can_round`, specifies the known approximation-error bound: `\|exact − a\| ≤ 2^(EXP(a)−k)`. |

- [`number\real\can_round`](../../docs/core_catalog/bindings/number.lm2#L17098)

  XXX: check the case where the exponent would be incremented by the rounding

  **Call shape [`bf_can_round`](../../docs/core_catalog/bindings/number.lm2#L17098):**

  ```lm2
  number\real\libbf\can_round(input_a input_prec input_rnd_mode input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-649)

  Source: [libbf.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L647) · [libbf.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_1f94194f44ff425d).

  **Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L16320)

  'r' must be a finite number.

  **Call shape [`bf_normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L16320):**

  ```lm2
  number\real\libbf\normalize_and_round(input_r input_prec1 input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-610)

  Source: [libbf.c:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L609) · [libbf.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_af2ec6c129d47d06).

  **Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\rint`](../../docs/core_catalog/bindings/number.lm2#L16258)

  round to integer with infinite precision

  **Call shape [`bf_rint`](../../docs/core_catalog/bindings/number.lm2#L16258):**

  ```lm2
  number\real\libbf\rint(input_r input_rnd_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2318)

  Source: [libbf.c:2317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2317) · [libbf.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_75fbac45f1fa7937).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\round`](../../docs/core_catalog/bindings/number.lm2#L16334)

  Cannot fail with BF_ST_MEM_ERROR.

  **Call shape [`bf_round`](../../docs/core_catalog/bindings/number.lm2#L16334):**

  ```lm2
  number\real\libbf\round(input_r input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-685)

  Source: [libbf.c:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L684) · [libbf.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_91408160fff3fef6).

  **Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L16829)

  'r' must be a finite number. Cannot fail with BF_ST_MEM_ERROR.

  **Call shape [`bfdec_normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L16829):**

  ```lm2
  number\real\libbf\bfdec_normalize_and_round(input_r input_prec1 input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:6509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6509)

  Source: [libbf.c:6508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6508) · [libbf.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L535)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_2b573dc88d5868fd).

  **Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_rint`](../../docs/core_catalog/bindings/number.lm2#L16790)

  convert to integer (infinite precision)

  **Call shape [`bfdec_rint`](../../docs/core_catalog/bindings/number.lm2#L16790):**

  ```lm2
  number\real\libbf\bfdec_rint(input_r input_rnd_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:7049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7049)

  Source: [libbf.c:7048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7048) · [libbf.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a50ce035e8b8625f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_round`](../../docs/core_catalog/bindings/number.lm2#L16843)

  Cannot fail with BF_ST_MEM_ERROR.

  **Call shape [`bfdec_round`](../../docs/core_catalog/bindings/number.lm2#L16843):**

  ```lm2
  number\real\libbf\bfdec_round(input_r input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:6501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6501)

  Source: [libbf.c:6500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L6500) · [libbf.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4e67051435674471).

  **Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_normalize`](../../docs/core_catalog/bindings/number.lm2#L18081)

  maintainers/misc

  **Call shape [`mpf_normalize`](../../docs/core_catalog/bindings/number.lm2#L18081):**

  ```lm2
  number\real\libtomfloat\mpf_normalize(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_normalize.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize.c&lang=en#line-15)

  Source: [mpf_normalize.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_normalize.c#L1) · [tomfloat.h:37](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_84d532432567cdf5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_normalize](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L38)

- [`number\real\mpf_normalize_to`](../../docs/core_catalog/bindings/number.lm2#L17881)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_normalize_to`](../../docs/core_catalog/bindings/number.lm2#L17881):**

  ```lm2
  number\real\libtomfloat\mpf_normalize_to(input_a input_radix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_normalize_to.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize_to.c&lang=en#line-15)

  Source: [mpf_normalize_to.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_normalize_to.c#L1) · [tomfloat.h:39](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_936f2bedaf895c87).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_normalize_to](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L39)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y` | Input number; direct trigonometric functions accept radians and inverse functions return radians. `atan2` takes coordinates in `y, x` order. |
| `r`, `b` | Destination: `r` in libbf, `b` in LibTomFloat. |
| `prec`, `flags` | libbf bit precision, rounding mode and representation limits. |

- [`number\real\acos`](../../docs/core_catalog/bindings/number.lm2#L16439)

  **Call shape [`bf_acos`](../../docs/core_catalog/bindings/number.lm2#L16439):**

  ```lm2
  number\real\libbf\acos(input_r input_a input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:5298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5298)

  Source: [libbf.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L414)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_d2d973366e726240).

  **Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\asin`](../../docs/core_catalog/bindings/number.lm2#L16447)

  **Call shape [`bf_asin`](../../docs/core_catalog/bindings/number.lm2#L16447):**

  ```lm2
  number\real\libbf\asin(input_r input_a input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:5257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5257)

  Source: [libbf.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4f5d4530d6164277).

  **Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\atan`](../../docs/core_catalog/bindings/number.lm2#L16455)

  **Call shape [`bf_atan`](../../docs/core_catalog/bindings/number.lm2#L16455):**

  ```lm2
  number\real\libbf\atan(input_r input_a input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5136)

  Source: [libbf.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_222a546fd2c86a66).

  **Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\atan2`](../../docs/core_catalog/bindings/number.lm2#L16635)

  **Call shape [`bf_atan2`](../../docs/core_catalog/bindings/number.lm2#L16635):**

  ```lm2
  number\real\libbf\atan2(input_r input_y input_x input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:5220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5220)

  Source: [libbf.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_c922f0bed533db98).

  **Further reading:** [DevDocs: atan2 (related C operation)](https://devdocs.io/c/numeric/math/atan2) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\cos`](../../docs/core_catalog/bindings/number.lm2#L16463)

  **Call shape [`bf_cos`](../../docs/core_catalog/bindings/number.lm2#L16463):**

  ```lm2
  number\real\libbf\cos(input_r input_a input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:4940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4940)

  Source: [libbf.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_2c50a2d45866896e).

  **Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\sin`](../../docs/core_catalog/bindings/number.lm2#L16487)

  **Call shape [`bf_sin`](../../docs/core_catalog/bindings/number.lm2#L16487):**

  ```lm2
  number\real\libbf\sin(input_r input_a input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:4974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4974)

  Source: [libbf.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9bb0678881715dc8).

  **Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\tan`](../../docs/core_catalog/bindings/number.lm2#L16503)

  **Call shape [`bf_tan`](../../docs/core_catalog/bindings/number.lm2#L16503):**

  ```lm2
  number\real\libbf\tan(input_r input_a input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:5018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5018)

  Source: [libbf.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_09b1affb58faf55d).

  **Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_acos`](../../docs/core_catalog/bindings/number.lm2#L18109)

  b = acos(a)

  **Call shape [`mpf_acos`](../../docs/core_catalog/bindings/number.lm2#L18109):**

  ```lm2
  number\real\libtomfloat\mpf_acos(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_acos.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_acos.c&lang=en#line-15)

  Source: [mpf_acos.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_acos.c#L1) · [tomfloat.h:97](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_688b08b1817f98c5).

  **Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_acos](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L97)

- [`number\real\mpf_asin`](../../docs/core_catalog/bindings/number.lm2#L18116)

  b = asin(a)

  **Call shape [`mpf_asin`](../../docs/core_catalog/bindings/number.lm2#L18116):**

  ```lm2
  number\real\libtomfloat\mpf_asin(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_asin.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_asin.c&lang=en#line-15)

  Source: [mpf_asin.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_asin.c#L1) · [tomfloat.h:98](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_e70f465842658115).

  **Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_asin](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L98)

- [`number\real\mpf_atan`](../../docs/core_catalog/bindings/number.lm2#L18123)

  b = atan(a)

  **Call shape [`mpf_atan`](../../docs/core_catalog/bindings/number.lm2#L18123):**

  ```lm2
  number\real\libtomfloat\mpf_atan(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_atan.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_atan.c&lang=en#line-17)

  Source: [mpf_atan.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_atan.c#L15) · [tomfloat.h:99](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_fc987d7507330bc2).

  **Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_atan](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L99)

- [`number\real\mpf_cos`](../../docs/core_catalog/bindings/number.lm2#L18137)

  Trig

  **Call shape [`mpf_cos`](../../docs/core_catalog/bindings/number.lm2#L18137):**

  ```lm2
  number\real\libtomfloat\mpf_cos(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_cos.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cos.c&lang=en#line-16)

  Source: [mpf_cos.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_cos.c#L15) · [tomfloat.h:93](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_d5aa6643b3cc0f87).

  **Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_cos](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L94)

- [`number\real\mpf_sin`](../../docs/core_catalog/bindings/number.lm2#L18200)

  b = sin(a)

  **Call shape [`mpf_sin`](../../docs/core_catalog/bindings/number.lm2#L18200):**

  ```lm2
  number\real\libtomfloat\mpf_sin(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_sin.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sin.c&lang=en#line-16)

  Source: [mpf_sin.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sin.c#L15) · [tomfloat.h:95](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_466d7935555a7392).

  **Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_sin](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L95)

- [`number\real\mpf_tan`](../../docs/core_catalog/bindings/number.lm2#L18221)

  b = tan(a)

  **Call shape [`mpf_tan`](../../docs/core_catalog/bindings/number.lm2#L18221):**

  ```lm2
  number\real\libtomfloat\mpf_tan(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_tan.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_tan.c&lang=en#line-16)

  Source: [mpf_tan.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_tan.c#L15) · [tomfloat.h:96](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_d08816e66a905e52).

  **Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_tan](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L96)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y`, `b` | Input number or base and exponent. In unary LibTomFloat `mpf_exp`/`mpf_ln`/`mpf_sqrt`/`mpf_invsqrt`, `b` is the destination. |
| `r`, `c`, `rem1` | Result in libbf `r` or `mpf_pow` `c`; `bf_sqrtrem` separately writes the remainder to `rem1`. |
| `prec`, `flags` | Result precision: bits for `bf_*`, decimal digits for `bfdec_*`; `flags` selects rounding and representation limits. |
| `tabs`, `taba`, `n` | In `mp_sqrtrem`, `taba` holds 2n input limbs; `tabs` receives n root limbs and the low limbs of `taba` receive the remainder. |

- [`number\real\exp`](../../docs/core_catalog/bindings/number.lm2#L16471)

  **Call shape [`bf_exp`](../../docs/core_catalog/bindings/number.lm2#L16471):**

  ```lm2
  number\real\libbf\exp(input_r input_a input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:4397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4397)

  Source: [libbf.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9bf952830b155e9c).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\log`](../../docs/core_catalog/bindings/number.lm2#L16479)

  **Call shape [`bf_log`](../../docs/core_catalog/bindings/number.lm2#L16479):**

  ```lm2
  number\real\libbf\log(input_r input_a input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:4527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4527)

  Source: [libbf.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L404)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4d061f477eb79022).

  **Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\pow`](../../docs/core_catalog/bindings/number.lm2#L16618)

  prec = BF_PREC_INF is accepted for x and y integers and y >= 0

  **Call shape [`bf_pow`](../../docs/core_catalog/bindings/number.lm2#L16618):**

  ```lm2
  number\real\libbf\pow(input_r input_x input_y input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:4653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4653)

  Source: [libbf.c:4652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L4652) · [libbf.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0182f6ab12e9f336).

  **Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\sqrt`](../../docs/core_catalog/bindings/number.lm2#L16495)

  **Call shape [`bf_sqrt`](../../docs/core_catalog/bindings/number.lm2#L16495):**

  ```lm2
  number\real\libbf\sqrt(input_r input_a input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2145)

  Source: [libbf.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_44c211ab62339d27).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L16350)

  Integer square root with remainder. 'a' must be an integer. r = floor(sqrt(a)) and rem = a - r^2. BF_ST_INEXACT is set if the result is inexact. 'rem' can be NULL if the remainder is not needed.

  **Call shape [`bf_sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L16350):**

  ```lm2
  number\real\libbf\sqrtrem(input_r input_rem1 input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2092)

  Source: [libbf.c:2089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2089) · [libbf.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_959def0550091688).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_pow_ui`](../../docs/core_catalog/bindings/number.lm2#L16947)

  power to an integer with infinite precision

  **Call shape [`bfdec_pow_ui`](../../docs/core_catalog/bindings/number.lm2#L16947):**

  ```lm2
  number\real\libbf\bfdec_pow_ui(input_r input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:7186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7186)

  Source: [libbf.c:7185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L7185) · [libbf.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e451b242b811ff66).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_sqrt`](../../docs/core_catalog/bindings/number.lm2#L16963)

  **Call shape [`bfdec_sqrt`](../../docs/core_catalog/bindings/number.lm2#L16963):**

  ```lm2
  number\real\libbf\bfdec_sqrt(input_r input_a input_prec input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:7054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7054)

  Source: [libbf.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a9964ff9e4118428).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mp_sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L16183)

  Algorithm from the article "Karatsuba Square Root" by Paul Zimmermann and inspirated from its GMP implementation

  **Call shape [`mp_sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L16183):**

  ```lm2
  number\real\libbf\mp_sqrtrem(input_s input_tabs input_taba input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2069)

  Source: [libbf.c:2067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L2067) · [libbf.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_f9f1ec93d6bc034e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_exp`](../../docs/core_catalog/bindings/number.lm2#L18151)

  Algebra

  **Call shape [`mpf_exp`](../../docs/core_catalog/bindings/number.lm2#L18151):**

  ```lm2
  number\real\libtomfloat\mpf_exp(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_exp.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exp.c&lang=en#line-17)

  Source: [mpf_exp.c:16](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_exp.c#L16) · [tomfloat.h:85](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_8cd3d17e7e95bc52).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_exp](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L86)

- [`number\real\mpf_invsqrt`](../../docs/core_catalog/bindings/number.lm2#L18172)

  b = 1/sqrt(a)

  **Call shape [`mpf_invsqrt`](../../docs/core_catalog/bindings/number.lm2#L18172):**

  ```lm2
  number\real\libtomfloat\mpf_invsqrt(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_invsqrt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_invsqrt.c&lang=en#line-16)

  Source: [mpf_invsqrt.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_invsqrt.c#L15) · [tomfloat.h:89](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_afce5d2174c7764a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_invsqrt](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L89)

- [`number\real\mpf_ln`](../../docs/core_catalog/bindings/number.lm2#L18179)

  b = ln a

  **Call shape [`mpf_ln`](../../docs/core_catalog/bindings/number.lm2#L18179):**

  ```lm2
  number\real\libtomfloat\mpf_ln(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_ln.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_ln.c&lang=en#line-22)

  Source: [mpf_ln.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_ln.c#L15) · [tomfloat.h:88](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_69c7250e3bd01b34).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_ln](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L88)

- [`number\real\mpf_pow`](../../docs/core_catalog/bindings/number.lm2#L18270)

  c = a^b

  **Call shape [`mpf_pow`](../../docs/core_catalog/bindings/number.lm2#L18270):**

  ```lm2
  number\real\libtomfloat\mpf_pow(input_a input_b input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_pow.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_pow.c&lang=en#line-16)

  Source: [mpf_pow.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_pow.c#L15) · [tomfloat.h:87](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_b586c0bbce1f11e6).

  **Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_pow](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L87)

- [`number\real\mpf_sqrt`](../../docs/core_catalog/bindings/number.lm2#L18214)

  b = sqrt(a)

  **Call shape [`mpf_sqrt`](../../docs/core_catalog/bindings/number.lm2#L18214):**

  ```lm2
  number\real\libtomfloat\mpf_sqrt(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_sqrt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqrt.c&lang=en#line-16)

  Source: [mpf_sqrt.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sqrt.c#L15) · [tomfloat.h:91](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_82518e7ce3f7f104).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_sqrt](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L91)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `s` | libbf context owning allocation settings and constant caches. |
| `a`, `r`, `src`, `dest` | Numbers to initialize, copy or release. |
| `radix`, `len`, `size`, `ptr` | In LibTomFloat, `radix` is mantissa precision in bits; `len`/`size` and `ptr` control storage. |
| `realloc_func`, `realloc_opaque` | Context reallocation function and its user data. |

- [`number\real\clear_cache`](../../docs/core_catalog/bindings/number.lm2#L17344)

  free memory allocated for the bf cache data

  **Call shape [`bf_clear_cache`](../../docs/core_catalog/bindings/number.lm2#L17344):**

  ```lm2
  number\real\libbf\clear_cache(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:4203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4203)

  Source: [libbf.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L197) · [libbf.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_47bbd9dc90a56774).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\context_end`](../../docs/core_catalog/bindings/number.lm2#L17349)

  **Call shape [`bf_context_end`](../../docs/core_catalog/bindings/number.lm2#L17349):**

  ```lm2
  number\real\libbf\context_end(input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-197)

  Source: [libbf.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4ed51b1f7bfdc6a8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\context_init`](../../docs/core_catalog/bindings/number.lm2#L16104)

  **Call shape [`bf_context_init`](../../docs/core_catalog/bindings/number.lm2#L16104):**

  ```lm2
  number\real\libbf\context_init(input_s input_realloc_func input_realloc_opaque)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-189)

  Source: [libbf.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_6ff60e60e0353b1c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\delete`](../../docs/core_catalog/bindings/number.lm2#L17358)

  **Call shape [`bf_delete`](../../docs/core_catalog/bindings/number.lm2#L17358):**

  ```lm2
  number\real\libbf\delete(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-220)

  Source: [libbf.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L220)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_487d280ed8a51e14).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\free`](../../docs/core_catalog/bindings/number.lm2#L16077)

  **Call shape [`bf_free`](../../docs/core_catalog/bindings/number.lm2#L16077):**

  ```lm2
  number\real\libbf\free(input_s input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-211)

  Source: [libbf.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a915f313b72729a0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\init`](../../docs/core_catalog/bindings/number.lm2#L16115)

  **Call shape [`bf_init`](../../docs/core_catalog/bindings/number.lm2#L16115):**

  ```lm2
  number\real\libbf\init(input_s input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-202)

  Source: [libbf.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_7f930b09ea096b4e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\malloc`](../../docs/core_catalog/bindings/number.lm2#L16196)

  'size' must be != 0

  **Call shape [`bf_malloc`](../../docs/core_catalog/bindings/number.lm2#L16196):**

  ```lm2
  number\real\libbf\malloc(input_s input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-206)

  Source: [libbf.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L205) · [libbf.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a9cb5a4804cd5372).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\memcpy`](../../docs/core_catalog/bindings/number.lm2#L16396)

  **Call shape [`bf_memcpy`](../../docs/core_catalog/bindings/number.lm2#L16396):**

  ```lm2
  number\real\libbf\memcpy(input_r input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-249)

  Source: [libbf.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_016aac46c700d1ac).

  **Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\move`](../../docs/core_catalog/bindings/number.lm2#L17379)

  equivalent to bf_set(r, a); bf_delete(a)

  **Call shape [`bf_move`](../../docs/core_catalog/bindings/number.lm2#L17379):**

  ```lm2
  number\real\libbf\move(input_r input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-318)

  Source: [libbf.c:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L317) · [libbf.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_adc5f17dcd68908d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\realloc`](../../docs/core_catalog/bindings/number.lm2#L16091)

  **Call shape [`bf_realloc`](../../docs/core_catalog/bindings/number.lm2#L16091):**

  ```lm2
  number\real\libbf\realloc(input_s input_ptr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-200)

  Source: [libbf.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_de97c4bb9a40f8dc).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\resize`](../../docs/core_catalog/bindings/number.lm2#L16284)

  return 0 if OK, -1 if alloc error

  **Call shape [`bf_resize`](../../docs/core_catalog/bindings/number.lm2#L16284):**

  ```lm2
  number\real\libbf\resize(input_r input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [libbf.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-212)

  Source: [libbf.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.c#L211) · [libbf.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0817dbcfc406c738).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_delete`](../../docs/core_catalog/bindings/number.lm2#L17388)

  **Call shape [`bfdec_delete`](../../docs/core_catalog/bindings/number.lm2#L17388):**

  ```lm2
  number\real\libbf\bfdec_delete(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-422)

  Source: [libbf.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L422)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_cf1e4849947b38bf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_init`](../../docs/core_catalog/bindings/number.lm2#L16127)

  decimal floating point

  **Call shape [`bfdec_init`](../../docs/core_catalog/bindings/number.lm2#L16127):**

  ```lm2
  number\real\libbf\bfdec_init(input_s input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-418)

  Source: [libbf.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L416) · [libbf.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_260405adae2be8c3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_memcpy`](../../docs/core_catalog/bindings/number.lm2#L16905)

  **Call shape [`bfdec_memcpy`](../../docs/core_catalog/bindings/number.lm2#L16905):**

  ```lm2
  number\real\libbf\bfdec_memcpy(input_r input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-447)

  Source: [libbf.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_cc9862ef86beeb78).

  **Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_move`](../../docs/core_catalog/bindings/number.lm2#L17408)

  **Call shape [`bfdec_move`](../../docs/core_catalog/bindings/number.lm2#L17408):**

  ```lm2
  number\real\libbf\bfdec_move(input_r input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-471)

  Source: [libbf.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_479c50cc8742a857).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_resize`](../../docs/core_catalog/bindings/number.lm2#L16814)

  **Call shape [`bfdec_resize`](../../docs/core_catalog/bindings/number.lm2#L16814):**

  ```lm2
  number\real\libbf\bfdec_resize(input_r input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [libbf.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-531)

  Source: [libbf.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libbf/libbf.h#L531)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_420dd0ba183f77a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_clear`](../../docs/core_catalog/bindings/number.lm2#L18090)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_clear`](../../docs/core_catalog/bindings/number.lm2#L18090):**

  ```lm2
  number\real\libtomfloat\mpf_clear(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_clear.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear.c&lang=en#line-15)

  Source: [mpf_clear.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_clear.c#L1) · [tomfloat.h:27](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_20240fc501ba4d4f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_clear](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L27)

- [`number\real\mpf_clear_multi`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_2f1b4a09677d8ef8)

  **Call form `mpf_clear_multi`:** variadic arguments require a finite typed specialization

  **C implementation:** [mpf_clear_multi.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear_multi.c&lang=en#line-16)

  Source: [tomfloat.h:30](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_2f1b4a09677d8ef8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_clear_multi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L30)

- [`number\real\mpf_copy`](../../docs/core_catalog/bindings/number.lm2#L18290)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_copy`](../../docs/core_catalog/bindings/number.lm2#L18290):**

  ```lm2
  number\real\libtomfloat\mpf_copy(input_src input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_copy.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_copy.c&lang=en#line-15)

  Source: [mpf_copy.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_copy.c#L1) · [tomfloat.h:34](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_2f421e9a36dd92d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_copy](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L34)

- [`number\real\mpf_exch`](../../docs/core_catalog/bindings/number.lm2#L18232)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_exch`](../../docs/core_catalog/bindings/number.lm2#L18232):**

  ```lm2
  number\real\libtomfloat\mpf_exch(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_exch.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exch.c&lang=en#line-15)

  Source: [mpf_exch.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_exch.c#L1) · [tomfloat.h:35](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_8c46b35b56ad2f9b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_exch](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L35)

- [`number\real\mpf_init`](../../docs/core_catalog/bindings/number.lm2#L17874)

  initializers

  **Call shape [`mpf_init`](../../docs/core_catalog/bindings/number.lm2#L17874):**

  ```lm2
  number\real\libtomfloat\mpf_init(input_a input_radix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_init.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init.c&lang=en#line-15)

  Source: [mpf_init.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_init.c#L1) · [tomfloat.h:25](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_8e03711a1c8704c5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_init](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L26)

- [`number\real\mpf_init_copy`](../../docs/core_catalog/bindings/number.lm2#L18158)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_init_copy`](../../docs/core_catalog/bindings/number.lm2#L18158):**

  ```lm2
  number\real\libtomfloat\mpf_init_copy(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_init_copy.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_copy.c&lang=en#line-15)

  Source: [mpf_init_copy.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_init_copy.c#L1) · [tomfloat.h:32](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_7311b870ffdbb78e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_init_copy](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L32)

- [`number\real\mpf_init_multi`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_b27014a0c9682c7b)

  **Call form `mpf_init_multi`:** variadic arguments require a finite typed specialization

  **C implementation:** [mpf_init_multi.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_multi.c&lang=en#line-16)

  Source: [tomfloat.h:29](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_b27014a0c9682c7b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_init_multi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L29)

- [`number\real\mpf_iterations`](../../docs/core_catalog/bindings/number.lm2#L18075)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_iterations`](../../docs/core_catalog/bindings/number.lm2#L18075):**

  ```lm2
  number\real\libtomfloat\mpf_iterations(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpf_iterations.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_iterations.c&lang=en#line-15)

  Source: [mpf_iterations.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_iterations.c#L1) · [tomfloat.h:40](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_582d2cacdc5ad7c3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_iterations](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L40)

[All operator groups](../operators.en.md)
