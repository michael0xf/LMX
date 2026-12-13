# Real arithmetic

Real arithmetic — the libbf and LibTomFloat libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `number\real`.

Configurable-precision numbers require prepared storage and calculation parameters. Choose precision and rounding, create operands, perform operations and release them through their corresponding method family.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libbf | [Help](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L15930) | Arbitrary-precision binary floating-point arithmetic. |
| LibTomFloat | [Help](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#example) | [Adapters](../../docs/core_catalog/bindings/number.lm2#L18082) | Multiprecision floating-point arithmetic backed by LibTomMath integer mantissas. |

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

- [`number\real\const_log2`](../../docs/core_catalog/bindings/number.lm2#L16514)

  transcendental functions

  **Call shape [`bf_const_log2`](../../docs/core_catalog/bindings/number.lm2#L16514):**

  ```lm2
  number\real\libbf\const_log2(input_T input_prec input_flags)
  ```

  **C implementation:** [libbf.c:4184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4184)

  Source: [libbf.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-400) · [LMX adapter: number.lm2:16504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16504) · [libbf.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-401) · [LMX adapter: number.lm2:16504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16504)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_276b1f570ec2f057).

  **Further reading:** [DevDocs: log2 (related C operation)](https://devdocs.io/c/numeric/math/log2) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\const_pi`](../../docs/core_catalog/bindings/number.lm2#L16521)

  **Call shape [`bf_const_pi`](../../docs/core_catalog/bindings/number.lm2#L16521):**

  ```lm2
  number\real\libbf\const_pi(input_T input_prec input_flags)
  ```

  **C implementation:** [libbf.c:4198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4198)

  Source: [libbf.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-402) · [LMX adapter: number.lm2:16504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16504)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_2b78612ef40998b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_const_0`](../../docs/core_catalog/bindings/number.lm2#L18216)

  constants

  **Call shape [`mpf_const_0`](../../docs/core_catalog/bindings/number.lm2#L18216):**

  ```lm2
  number\real\libtomfloat\mpf_const_0(input_a)
  ```

  <a id="worked-capi_f730f5dac6fc7c4d"></a>
  **LMX example · `mpf_const_0`**

  Compare the result of `mpf_const_0` with a reference value `expected` of the same type.

  ```lm2
  int: observed := number\real\libtomfloat\mpf_const_0(a)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  zero defined as 0 * 2^1

  </details>

  **C implementation:** [mpf_const_0.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_0.c&lang=en#line-16)

  Source: [mpf_const_0.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_0.c&lang=en#line-15) · [tomfloat.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-42) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_f730f5dac6fc7c4d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:43 (libtomfloat: mpf_const_0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-43) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_const_1pi`](../../docs/core_catalog/bindings/number.lm2#L18222)

  1/Pi

  **Call shape [`mpf_const_1pi`](../../docs/core_catalog/bindings/number.lm2#L18222):**

  ```lm2
  number\real\libtomfloat\mpf_const_1pi(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_1pi.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1pi.c&lang=en#line-15)

  Source: [mpf_const_1pi.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1pi.c&lang=en#line-1) · [tomfloat.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-56) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_98ca656df55090da).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:56 (libtomfloat: mpf_const_1pi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-56) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_const_1r2`](../../docs/core_catalog/bindings/number.lm2#L18228)

  1/sqrt(2)

  **Call shape [`mpf_const_1r2`](../../docs/core_catalog/bindings/number.lm2#L18228):**

  ```lm2
  number\real\libtomfloat\mpf_const_1r2(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_1r2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1r2.c&lang=en#line-15)

  Source: [mpf_const_1r2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1r2.c&lang=en#line-1) · [tomfloat.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-60) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_7b0ed449f1d4ffcc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:60 (libtomfloat: mpf_const_1r2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-60) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_const_2pi`](../../docs/core_catalog/bindings/number.lm2#L18234)

  2/Pi

  **Call shape [`mpf_const_2pi`](../../docs/core_catalog/bindings/number.lm2#L18234):**

  ```lm2
  number\real\libtomfloat\mpf_const_2pi(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_2pi.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2pi.c&lang=en#line-15)

  Source: [mpf_const_2pi.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2pi.c&lang=en#line-1) · [tomfloat.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-57) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_7aa952d7cb6ac57f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:57 (libtomfloat: mpf_const_2pi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-57) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_const_2rpi`](../../docs/core_catalog/bindings/number.lm2#L18240)

  2/sqrt(Pi)

  **Call shape [`mpf_const_2rpi`](../../docs/core_catalog/bindings/number.lm2#L18240):**

  ```lm2
  number\real\libtomfloat\mpf_const_2rpi(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_2rpi.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2rpi.c&lang=en#line-15)

  Source: [mpf_const_2rpi.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2rpi.c&lang=en#line-1) · [tomfloat.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-58) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_c333f3df8b97b454).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:58 (libtomfloat: mpf_const_2rpi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-58) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_const_d`](../../docs/core_catalog/bindings/number.lm2#L18131)

  valid d

  **Call shape [`mpf_const_d`](../../docs/core_catalog/bindings/number.lm2#L18131):**

  ```lm2
  number\real\libtomfloat\mpf_const_d(input_a input_d)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_d.c&lang=en#line-15)

  Source: [mpf_const_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_d.c&lang=en#line-1) · [tomfloat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-44) · [LMX adapter: number.lm2:18123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18123)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_18a254230cc03683).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:44 (libtomfloat: mpf_const_d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-44) · [LMX adapter: number.lm2:18123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18123)

- [`number\real\mpf_const_e`](../../docs/core_catalog/bindings/number.lm2#L18246)

  math constants as they appear in math.h

  **Call shape [`mpf_const_e`](../../docs/core_catalog/bindings/number.lm2#L18246):**

  ```lm2
  number\real\libtomfloat\mpf_const_e(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_e.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_e.c&lang=en#line-15)

  Source: [mpf_const_e.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_e.c&lang=en#line-1) · [tomfloat.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-48) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_a9c26559e130ddba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:49 (libtomfloat: mpf_const_e)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-49) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_const_l10e`](../../docs/core_catalog/bindings/number.lm2#L18252)

  log_10 e

  **Call shape [`mpf_const_l10e`](../../docs/core_catalog/bindings/number.lm2#L18252):**

  ```lm2
  number\real\libtomfloat\mpf_const_l10e(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_l10e.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l10e.c&lang=en#line-15)

  Source: [mpf_const_l10e.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l10e.c&lang=en#line-1) · [tomfloat.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-51) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_d4cf5f51443d88f1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:51 (libtomfloat: mpf_const_l10e)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-51) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_const_l2e`](../../docs/core_catalog/bindings/number.lm2#L18258)

  log_2 e

  **Call shape [`mpf_const_l2e`](../../docs/core_catalog/bindings/number.lm2#L18258):**

  ```lm2
  number\real\libtomfloat\mpf_const_l2e(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_l2e.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l2e.c&lang=en#line-15)

  Source: [mpf_const_l2e.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l2e.c&lang=en#line-1) · [tomfloat.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-50) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_02d37ba18de7d7bc).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:50 (libtomfloat: mpf_const_l2e)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-50) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_const_le2`](../../docs/core_catalog/bindings/number.lm2#L18264)

  log_e 2

  **Call shape [`mpf_const_le2`](../../docs/core_catalog/bindings/number.lm2#L18264):**

  ```lm2
  number\real\libtomfloat\mpf_const_le2(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_le2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_le2.c&lang=en#line-15)

  Source: [mpf_const_le2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_le2.c&lang=en#line-1) · [tomfloat.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-52) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_007bc709b0f5f8a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:52 (libtomfloat: mpf_const_le2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-52) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_const_ln_d`](../../docs/core_catalog/bindings/number.lm2#L18112)

  a = ln(b)

  **Call shape [`mpf_const_ln_d`](../../docs/core_catalog/bindings/number.lm2#L18112):**

  ```lm2
  number\real\libtomfloat\mpf_const_ln_d(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_ln_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_ln_d.c&lang=en#line-15)

  Source: [mpf_const_ln_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_ln_d.c&lang=en#line-1) · [tomfloat.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-45) · [LMX adapter: number.lm2:18104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18104)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_3fbe6e72764f71ef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:45 (libtomfloat: mpf_const_ln_d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-45) · [LMX adapter: number.lm2:18104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18104)

- [`number\real\mpf_const_pi`](../../docs/core_catalog/bindings/number.lm2#L18270)

  Pi

  **Call shape [`mpf_const_pi`](../../docs/core_catalog/bindings/number.lm2#L18270):**

  ```lm2
  number\real\libtomfloat\mpf_const_pi(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Pi = 4arctan(1)

  </details>

  **C implementation:** [mpf_const_pi.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi.c&lang=en#line-17)

  Source: [mpf_const_pi.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi.c&lang=en#line-16) · [tomfloat.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-53) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_84bae14db7413476).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:53 (libtomfloat: mpf_const_pi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-53) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_const_pi2`](../../docs/core_catalog/bindings/number.lm2#L18276)

  Pi/2

  **Call shape [`mpf_const_pi2`](../../docs/core_catalog/bindings/number.lm2#L18276):**

  ```lm2
  number\real\libtomfloat\mpf_const_pi2(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_pi2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi2.c&lang=en#line-15)

  Source: [mpf_const_pi2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi2.c&lang=en#line-1) · [tomfloat.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-54) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_e8c0c280fa256be8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:54 (libtomfloat: mpf_const_pi2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-54) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_const_pi4`](../../docs/core_catalog/bindings/number.lm2#L18282)

  Pi/4

  **Call shape [`mpf_const_pi4`](../../docs/core_catalog/bindings/number.lm2#L18282):**

  ```lm2
  number\real\libtomfloat\mpf_const_pi4(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_pi4.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi4.c&lang=en#line-15)

  Source: [mpf_const_pi4.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi4.c&lang=en#line-1) · [tomfloat.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-55) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_375b1c9ba8112b5c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:55 (libtomfloat: mpf_const_pi4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-55) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_const_r2`](../../docs/core_catalog/bindings/number.lm2#L18288)

  sqrt(2)

  **Call shape [`mpf_const_r2`](../../docs/core_catalog/bindings/number.lm2#L18288):**

  ```lm2
  number\real\libtomfloat\mpf_const_r2(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_r2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_r2.c&lang=en#line-15)

  Source: [mpf_const_r2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_r2.c&lang=en#line-1) · [tomfloat.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-59) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_8a841622c7c8fd55).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:59 (libtomfloat: mpf_const_r2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-59) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_const_sqrt_d`](../../docs/core_catalog/bindings/number.lm2#L18119)

  a = sqrt(b);

  **Call shape [`mpf_const_sqrt_d`](../../docs/core_catalog/bindings/number.lm2#L18119):**

  ```lm2
  number\real\libtomfloat\mpf_const_sqrt_d(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_const_sqrt_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_sqrt_d.c&lang=en#line-15)

  Source: [mpf_const_sqrt_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_sqrt_d.c&lang=en#line-1) · [tomfloat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-46) · [LMX adapter: number.lm2:18104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18104)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_fc0c8b3f89779159).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:46 (libtomfloat: mpf_const_sqrt_d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-46) · [LMX adapter: number.lm2:18104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18104)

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

- [`number\real\atof`](../../docs/core_catalog/bindings/number.lm2#L16432)

  return the exponent separately

  **Call shape [`bf_atof`](../../docs/core_catalog/bindings/number.lm2#L16432):**

  ```lm2
  number\real\libbf\atof(input_a input_str input_pnext input_radix input_prec input_flags)
  ```

  **C implementation:** [libbf.c:3164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3164)

  Source: [libbf.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-315) · [LMX adapter: number.lm2:16415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16415) · [libbf.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-318) · [LMX adapter: number.lm2:16415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16415)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9f888009c89e55f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\atof2`](../../docs/core_catalog/bindings/number.lm2#L16929)

  this version accepts prec = BF_PREC_INF and returns the radix exponent

  **Call shape [`bf_atof2`](../../docs/core_catalog/bindings/number.lm2#L16929):**

  ```lm2
  number\real\libbf\atof2(input_r input_pexponent input_str input_pnext input_radix input_prec input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return (status, n, exp). 'status' is the floating point status. 'n'
  is the parsed number.

  If (flags & BF_ATOF_EXPONENT) and if the radix is not a power of
  two, the parsed number is equal to r *
  (*pexponent)^radix. Otherwise *pexponent = 0.

  </details>

  **C implementation:** [libbf.c:3156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3156)

  Source: [libbf.c:3148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3148) · [libbf.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-320) · [LMX adapter: number.lm2:16910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16910)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9b76c8a8c91e5e13).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\ftoa`](../../docs/core_catalog/bindings/number.lm2#L17425)

  return "Infinity" instead of "Inf" and add a "+" for positive exponents

  **Call shape [`bf_ftoa`](../../docs/core_catalog/bindings/number.lm2#L17425):**

  ```lm2
  number\real\libbf\ftoa(input_plen input_a input_radix input_prec input_flags)
  ```

  **C implementation:** [libbf.c:3991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3991)

  Source: [libbf.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-368) · [LMX adapter: number.lm2:17410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17410) · [libbf.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-372) · [LMX adapter: number.lm2:17410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17410)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0572138ef2b679cb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L15988)

  **Call shape [`bf_get_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L15988):**

  ```lm2
  number\real\libbf\get_exp_bits(input_flags)
  ```

  **Implementation in header:** [libbf.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-152) · [LMX adapter: number.lm2:15983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15983)

  Source: [libbf.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-152) · [LMX adapter: number.lm2:15983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-15983)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_c6f7119684b5d039).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_exp_min`](../../docs/core_catalog/bindings/number.lm2#L17657)

  Return e such as a=m*2^e with m odd integer. return 0 if a is zero, Infinite or Nan.

  **Call shape [`bf_get_exp_min`](../../docs/core_catalog/bindings/number.lm2#L17657):**

  ```lm2
  number\real\libbf\get_exp_min(input_a)
  ```

  **C implementation:** [libbf.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1639)

  Source: [libbf.c:1637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1637) · [libbf.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-303) · [LMX adapter: number.lm2:17651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17651)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_db382467ffe60684).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_fft_size`](../../docs/core_catalog/bindings/number.lm2#L17373)

  **Call shape [`bf_get_fft_size`](../../docs/core_catalog/bindings/number.lm2#L17373):**

  ```lm2
  number\real\libbf\get_fft_size(input_pdpl input_pnb_mods input_len)
  ```

  <a id="worked-capi_191ddf7f12270312"></a>
  **LMX example · `bf_get_fft_size`**

  Compare the result of `get_fft_size` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := number\real\libbf\get_fft_size(pdpl pnb_mods len)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation — source variants:** [libbf.c:8362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-8362) · [libbf.c:8515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-8515)

  Source: [libbf.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-385) · [LMX adapter: number.lm2:17364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17364)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_191ddf7f12270312).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_float64`](../../docs/core_catalog/bindings/number.lm2#L17298)

  **Call shape [`bf_get_float64`](../../docs/core_catalog/bindings/number.lm2#L17298):**

  ```lm2
  number\real\libbf\get_float64(input_a input_pres input_rnd_mode)
  ```

  **C implementation:** [libbf.c:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2452)

  Source: [libbf.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-261) · [LMX adapter: number.lm2:17289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17289)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_89460ca5a3853585).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_int32`](../../docs/core_catalog/bindings/number.lm2#L17345)

  modulo 2^n instead of saturation. NaN and infinity return 0

  **Call shape [`bf_get_int32`](../../docs/core_catalog/bindings/number.lm2#L17345):**

  ```lm2
  number\real\libbf\get_int32(input_pres input_a input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The rounding mode is always BF_RNDZ. Return BF_ST_INVALID_OP if there
  is an overflow and 0 otherwise.

  </details>

  **C implementation:** [libbf.c:2552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2552)

  Source: [libbf.c:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2550) · [libbf.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-375) · [LMX adapter: number.lm2:17335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17335)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b9755024318ed55b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_int64`](../../docs/core_catalog/bindings/number.lm2#L17330)

  The rounding mode is always BF_RNDZ. Return BF_ST_OVERFLOW if there is an overflow and 0 otherwise.

  **Call shape [`bf_get_int64`](../../docs/core_catalog/bindings/number.lm2#L17330):**

  ```lm2
  number\real\libbf\get_int64(input_pres input_a input_flags)
  ```

  **C implementation:** [libbf.c:2596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2596)

  Source: [libbf.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2594) · [libbf.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-378) · [LMX adapter: number.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17320)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_26de958ce1107171).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_uint64`](../../docs/core_catalog/bindings/number.lm2#L17477)

  The rounding mode is always BF_RNDZ. Return BF_ST_INVALID_OP if there is an overflow and 0 otherwise.

  **Call shape [`bf_get_uint64`](../../docs/core_catalog/bindings/number.lm2#L17477):**

  ```lm2
  number\real\libbf\get_uint64(input_pres input_a)
  ```

  **C implementation:** [libbf.c:2657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2657)

  Source: [libbf.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2655) · [libbf.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-379) · [LMX adapter: number.lm2:17469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17469)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b8dfab4e78b286c6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\print_str`](../../docs/core_catalog/bindings/number.lm2#L16130)

  for debugging

  **Call shape [`bf_print_str`](../../docs/core_catalog/bindings/number.lm2#L16130):**

  ```lm2
  number\real\libbf\print_str(input_str input_a)
  ```

  **C implementation:** [libbf.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-730)

  Source: [libbf.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-729) · [libbf.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-383) · [LMX adapter: number.lm2:16123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16123)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e0f2b0069ed0f28b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set`](../../docs/core_catalog/bindings/number.lm2#L16601)

  return 0 or BF_ST_MEM_ERROR

  **Call shape [`bf_set`](../../docs/core_catalog/bindings/number.lm2#L16601):**

  ```lm2
  number\real\libbf\set(input_r input_a)
  ```

  **C implementation:** [libbf.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-303)

  Source: [libbf.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-302) · [libbf.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-259) · [LMX adapter: number.lm2:16593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16593)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_543d821aaf9341eb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L16070)

  **Call shape [`bf_set_exp_bits`](../../docs/core_catalog/bindings/number.lm2#L16070):**

  ```lm2
  number\real\libbf\set_exp_bits(input_n)
  ```

  **Implementation in header:** [libbf.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-162) · [LMX adapter: number.lm2:16065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16065)

  Source: [libbf.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-162) · [LMX adapter: number.lm2:16065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16065)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0ea20f78ba9de14b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_float64`](../../docs/core_catalog/bindings/number.lm2#L16444)

  **Call shape [`bf_set_float64`](../../docs/core_catalog/bindings/number.lm2#L16444):**

  ```lm2
  number\real\libbf\set_float64(input_a input_d)
  ```

  **C implementation:** [libbf.c:2501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2501)

  Source: [libbf.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-262) · [LMX adapter: number.lm2:16437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16437)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0542aec3f2a72265).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_inf`](../../docs/core_catalog/bindings/number.lm2#L16455)

  **Call shape [`bf_set_inf`](../../docs/core_catalog/bindings/number.lm2#L16455):**

  ```lm2
  number\real\libbf\set_inf(input_r input_is_neg)
  ```

  **C implementation:** [libbf.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-295)

  Source: [libbf.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-258) · [LMX adapter: number.lm2:16449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16449)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_81af920de0f98e69).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_nan`](../../docs/core_catalog/bindings/number.lm2#L17587)

  **Call shape [`bf_set_nan`](../../docs/core_catalog/bindings/number.lm2#L17587):**

  ```lm2
  number\real\libbf\set_nan(input_r)
  ```

  **C implementation:** [libbf.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-281)

  Source: [libbf.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-256) · [LMX adapter: number.lm2:17573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17573)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_5dc00a71ef0d0230).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_si`](../../docs/core_catalog/bindings/number.lm2#L16486)

  return 0 or BF_ST_MEM_ERROR

  **Call shape [`bf_set_si`](../../docs/core_catalog/bindings/number.lm2#L16486):**

  ```lm2
  number\real\libbf\set_si(input_r input_a)
  ```

  **C implementation:** [libbf.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-268)

  Source: [libbf.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-267) · [libbf.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-255) · [LMX adapter: number.lm2:16478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16478)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_ebccf2b4e5b03801).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_ui`](../../docs/core_catalog/bindings/number.lm2#L16959)

  return 0 or BF_ST_MEM_ERROR

  **Call shape [`bf_set_ui`](../../docs/core_catalog/bindings/number.lm2#L16959):**

  ```lm2
  number\real\libbf\set_ui(input_r input_a)
  ```

  **C implementation:** [libbf.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-227)

  Source: [libbf.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-226) · [libbf.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-254) · [LMX adapter: number.lm2:16951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16951)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e05ec20c7410f2ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\set_zero`](../../docs/core_catalog/bindings/number.lm2#L16461)

  **Call shape [`bf_set_zero`](../../docs/core_catalog/bindings/number.lm2#L16461):**

  ```lm2
  number\real\libbf\set_zero(input_r input_is_neg)
  ```

  **C implementation:** [libbf.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-288)

  Source: [libbf.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-257) · [LMX adapter: number.lm2:16449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16449)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_efc90be011d59ffa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_error`](../../docs/core_catalog/bindings/number.lm2#L17540)

  **Call shape [`dbuf_error`](../../docs/core_catalog/bindings/number.lm2#L17540):**

  ```lm2
  number\real\libbf\dbuf_error(input_s)
  ```

  **Implementation in header:** [cutils.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-168) · [LMX adapter: number.lm2:17535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17535)

  Source: [cutils.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-168) · [LMX adapter: number.lm2:17535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17535)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_daeafcb0e886021c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_free`](../../docs/core_catalog/bindings/number.lm2#L17548)

  **Call shape [`dbuf_free`](../../docs/core_catalog/bindings/number.lm2#L17548):**

  ```lm2
  number\real\libbf\dbuf_free(input_s)
  ```

  **C implementation:** [cutils.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-240)

  Source: [cutils.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-167) · [LMX adapter: number.lm2:17544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17544)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_24734d37f4d63c22).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_init`](../../docs/core_catalog/bindings/number.lm2#L17553)

  **Call shape [`dbuf_init`](../../docs/core_catalog/bindings/number.lm2#L17553):**

  ```lm2
  number\real\libbf\dbuf_init(input_s)
  ```

  **C implementation:** [cutils.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-155)

  Source: [cutils.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-150) · [LMX adapter: number.lm2:17544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17544)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b6e8d4bacefbee34).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_init2`](../../docs/core_catalog/bindings/number.lm2#L16210)

  **Call shape [`dbuf_init2`](../../docs/core_catalog/bindings/number.lm2#L16210):**

  ```lm2
  number\real\libbf\dbuf_init2(input_s input_opaque input_realloc_func)
  ```

  **C implementation:** [cutils.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-143)

  Source: [cutils.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-151) · [LMX adapter: number.lm2:16202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16202)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_37d4e8eb69b291fe).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_printf`](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_cc04122f1d3d5c9e)

  **Call form `dbuf_printf`:** variadic arguments require a finite typed specialization; result: unbalanced C declarator

  **C implementation:** [cutils.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-215)

  Source: [cutils.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-165) · [LMX description: numeric_extra_libbf.lmx:183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libbf.lmx&lang=en#line-183)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_cc04122f1d3d5c9e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_put`](../../docs/core_catalog/bindings/number.lm2#L16197)

  **Call shape [`dbuf_put`](../../docs/core_catalog/bindings/number.lm2#L16197):**

  ```lm2
  number\real\libbf\dbuf_put(input_s input_data input_len)
  ```

  **C implementation:** [cutils.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-194)

  Source: [cutils.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-154) · [LMX adapter: number.lm2:16188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16188)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_db5f88b4de481195).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_put_u16`](../../docs/core_catalog/bindings/number.lm2#L16251)

  **Call shape [`dbuf_put_u16`](../../docs/core_catalog/bindings/number.lm2#L16251):**

  ```lm2
  number\real\libbf\dbuf_put_u16(input_s input_val)
  ```

  **Implementation in header:** [cutils.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-161) · [LMX adapter: number.lm2:16244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16244)

  Source: [cutils.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-161) · [LMX adapter: number.lm2:16244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16244)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_d587c69df2190991).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_put_u32`](../../docs/core_catalog/bindings/number.lm2#L16263)

  **Call shape [`dbuf_put_u32`](../../docs/core_catalog/bindings/number.lm2#L16263):**

  ```lm2
  number\real\libbf\dbuf_put_u32(input_s input_val)
  ```

  **Implementation in header:** [cutils.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-157) · [LMX adapter: number.lm2:16256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16256)

  Source: [cutils.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-157) · [LMX adapter: number.lm2:16256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16256)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9d21cf271e0c05b3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_putc`](../../docs/core_catalog/bindings/number.lm2#L16275)

  **Call shape [`dbuf_putc`](../../docs/core_catalog/bindings/number.lm2#L16275):**

  ```lm2
  number\real\libbf\dbuf_putc(input_s input_c)
  ```

  **C implementation:** [cutils.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-205)

  Source: [cutils.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-155) · [LMX adapter: number.lm2:16268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16268)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4db99230635cbedd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_putstr`](../../docs/core_catalog/bindings/number.lm2#L16183)

  **Call shape [`dbuf_putstr`](../../docs/core_catalog/bindings/number.lm2#L16183):**

  ```lm2
  number\real\libbf\dbuf_putstr(input_s input_str)
  ```

  **C implementation:** [cutils.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-210)

  Source: [cutils.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-156) · [LMX adapter: number.lm2:16176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16176)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_f5a681b15b72a573).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_realloc`](../../docs/core_catalog/bindings/number.lm2#L16223)

  return < 0 if error

  **Call shape [`dbuf_realloc`](../../docs/core_catalog/bindings/number.lm2#L16223):**

  ```lm2
  number\real\libbf\dbuf_realloc(input_s input_new_size)
  ```

  **C implementation:** [cutils.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-161)

  Source: [cutils.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-160) · [cutils.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-152) · [LMX adapter: number.lm2:16215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16215)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_ba894702a7d1b1cf).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\dbuf_write`](../../docs/core_catalog/bindings/number.lm2#L16239)

  **Call shape [`dbuf_write`](../../docs/core_catalog/bindings/number.lm2#L16239):**

  ```lm2
  number\real\libbf\dbuf_write(input_s input_offset input_data input_len)
  ```

  **C implementation:** [cutils.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-182)

  Source: [cutils.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-153) · [LMX adapter: number.lm2:16228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16228)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_089d2c3ccf35cb00).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_u16`](../../docs/core_catalog/bindings/number.lm2#L16038)

  **Call shape [`get_u16`](../../docs/core_catalog/bindings/number.lm2#L16038):**

  ```lm2
  number\real\libbf\get_u16(input_tab)
  ```

  **Implementation in header:** [cutils.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-129) · [LMX adapter: number.lm2:16033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16033)

  Source: [cutils.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-129) · [LMX adapter: number.lm2:16033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16033)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b2b9719a77e881b7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\get_u32`](../../docs/core_catalog/bindings/number.lm2#L16043)

  **Call shape [`get_u32`](../../docs/core_catalog/bindings/number.lm2#L16043):**

  ```lm2
  number\real\libbf\get_u32(input_tab)
  ```

  **Implementation in header:** [cutils.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-119) · [LMX adapter: number.lm2:16033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16033)

  Source: [cutils.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-119) · [LMX adapter: number.lm2:16033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16033)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a1bf1a3f0c71b441).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mp_print_str`](../../docs/core_catalog/bindings/number.lm2#L16156)

  the following functions are exported for testing only.

  **Call shape [`mp_print_str`](../../docs/core_catalog/bindings/number.lm2#L16156):**

  ```lm2
  number\real\libbf\mp_print_str(input_str input_tab input_n)
  ```

  **C implementation:** [libbf.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-703)

  Source: [libbf.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-381) · [LMX adapter: number.lm2:16147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16147) · [libbf.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-382) · [LMX adapter: number.lm2:16147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16147)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_5bbfe1a319d1ffab).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_from_string`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_5abf8394302bb334)

  **Call form `mpf_from_string`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [tomfloat.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-103) · [LMX description: numeric_extra_libtomfloat.lmx:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-76)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_5abf8394302bb334).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:103 (libtomfloat: mpf_from_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-103) · [LMX description: numeric_extra_libtomfloat.lmx:76](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-76)

- [`number\real\mpf_to_string`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_7ddf466f5c2f9226)

  ASCII <=> mp_float conversions

  **Call form `mpf_to_string`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [tomfloat.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-101) · [LMX description: numeric_extra_libtomfloat.lmx:98](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-98) · [tomfloat.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-102) · [LMX description: numeric_extra_libtomfloat.lmx:98](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-98)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_7ddf466f5c2f9226).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:102 (libtomfloat: mpf_to_string)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-102) · [LMX description: numeric_extra_libtomfloat.lmx:98](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-98)

- [`number\real\pstrcat`](../../docs/core_catalog/bindings/number.lm2#L17272)

  strcat and truncate.

  **Call shape [`pstrcat`](../../docs/core_catalog/bindings/number.lm2#L17272):**

  ```lm2
  number\real\libbf\pstrcat(input_buf input_buf_size input_s)
  ```

  **C implementation:** [cutils.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-48)

  Source: [cutils.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-47) · [cutils.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-58) · [LMX adapter: number.lm2:17262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17262)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4700be90f5073a78).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\pstrcpy`](../../docs/core_catalog/bindings/number.lm2#L17284)

  **Call shape [`pstrcpy`](../../docs/core_catalog/bindings/number.lm2#L17284):**

  ```lm2
  number\real\libbf\pstrcpy(input_buf input_buf_size input_str)
  ```

  **C implementation:** [cutils.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-30)

  Source: [cutils.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-57) · [LMX adapter: number.lm2:17276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17276)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4b70cc672378faa6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\put_u16`](../../docs/core_catalog/bindings/number.lm2#L17501)

  **Call shape [`put_u16`](../../docs/core_catalog/bindings/number.lm2#L17501):**

  ```lm2
  number\real\libbf\put_u16(input_tab input_val)
  ```

  **Implementation in header:** [cutils.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-134) · [LMX adapter: number.lm2:17495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17495)

  Source: [cutils.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-134) · [LMX adapter: number.lm2:17495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17495)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_1de74354ee1a02fa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\put_u32`](../../docs/core_catalog/bindings/number.lm2#L17512)

  **Call shape [`put_u32`](../../docs/core_catalog/bindings/number.lm2#L17512):**

  ```lm2
  number\real\libbf\put_u32(input_tab input_val)
  ```

  **Implementation in header:** [cutils.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-124) · [LMX adapter: number.lm2:17506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17506)

  Source: [cutils.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-124) · [LMX adapter: number.lm2:17506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17506)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_f06e09c4c96a910f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\strstart`](../../docs/core_catalog/bindings/number.lm2#L16118)

  **Call shape [`strstart`](../../docs/core_catalog/bindings/number.lm2#L16118):**

  ```lm2
  number\real\libbf\strstart(input_str input_val input_ptr)
  ```

  **C implementation:** [cutils.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-57)

  Source: [cutils.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-59) · [LMX adapter: number.lm2:16109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16109)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e4216f6ad082ba4b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\unicode_from_utf8`](../../docs/core_catalog/bindings/number.lm2#L16171)

  return -1 if error. *pp is not updated in this case. max_len must be >= 1.

  **Call shape [`unicode_from_utf8`](../../docs/core_catalog/bindings/number.lm2#L16171):**

  ```lm2
  number\real\libbf\unicode_from_utf8(input_p input_max_len input_pp)
  ```

  **C implementation:** [cutils.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-104)

  Source: [cutils.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-102) · [cutils.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-176) · [LMX adapter: number.lm2:16161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16161)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_d828f607eb066697).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\unicode_to_utf8`](../../docs/core_catalog/bindings/number.lm2#L17490)

  Note: at most 21 bits are encoded. At most UTF8_CHAR_LEN_MAX bytes are output.

  **Call shape [`unicode_to_utf8`](../../docs/core_catalog/bindings/number.lm2#L17490):**

  ```lm2
  number\real\libbf\unicode_to_utf8(input_buf input_c)
  ```

  **C implementation:** [cutils.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-75)

  Source: [cutils.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.c&lang=en#line-73) · [cutils.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-175) · [LMX adapter: number.lm2:17482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17482)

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

- [`number\real\bfdec_atof`](../../docs/core_catalog/bindings/number.lm2#L16978)

  **Call shape [`bfdec_atof`](../../docs/core_catalog/bindings/number.lm2#L16978):**

  ```lm2
  number\real\libbf\bfdec_atof(input_r input_str input_pnext input_prec input_flags)
  ```

  **C implementation:** [libbf.c:7208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7208)

  Source: [libbf.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-523) · [LMX adapter: number.lm2:16964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16964)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0a9fc8a04ca610a5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_from_f`](../../docs/core_catalog/bindings/number.lm2#L17100)

  convert a binary float to decimal float.

  **Call shape [`bfdec_from_f`](../../docs/core_catalog/bindings/number.lm2#L17100):**

  ```lm2
  number\real\libbf\bfdec_from_f(input_r input_a input_prec input_flags)
  ```

  **C implementation:** [libbf.c:7243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7243)

  Source: [libbf.c:7242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7242) · [libbf.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-526) · [LMX adapter: number.lm2:17088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17088)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_8cde6e90baae9fd4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_ftoa`](../../docs/core_catalog/bindings/number.lm2#L17442)

  **Call shape [`bfdec_ftoa`](../../docs/core_catalog/bindings/number.lm2#L17442):**

  ```lm2
  number\real\libbf\bfdec_ftoa(input_plen input_a input_prec input_flags)
  ```

  **C implementation:** [libbf.c:7203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7203)

  Source: [libbf.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-522) · [LMX adapter: number.lm2:17430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17430)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_5e8f3d6fcfbc7438).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_get_int32`](../../docs/core_catalog/bindings/number.lm2#L17359)

  The rounding mode is always BF_RNDZ. Return BF_ST_OVERFLOW if there is an overflow and 0 otherwise. No memory error is possible.

  **Call shape [`bfdec_get_int32`](../../docs/core_catalog/bindings/number.lm2#L17359):**

  ```lm2
  number\real\libbf\bfdec_get_int32(input_pres input_a)
  ```

  <a id="worked-capi_bbefd6dc01cb1250"></a>
  **LMX example · `bfdec_get_int32`**

  Compare the result of `bfdec_get_int32` with a reference value `expected` of the same type.

  ```lm2
  int: observed := number\real\libbf\bfdec_get_int32(pres a)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [libbf.c:7138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7138)

  Source: [libbf.c:7136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7136) · [libbf.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-519) · [LMX adapter: number.lm2:17350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17350)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_bbefd6dc01cb1250).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_print_str`](../../docs/core_catalog/bindings/number.lm2#L16142)

  for debugging

  **Call shape [`bfdec_print_str`](../../docs/core_catalog/bindings/number.lm2#L16142):**

  ```lm2
  number\real\libbf\bfdec_print_str(input_str input_a)
  ```

  **C implementation:** [libbf.c:6252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6252)

  Source: [libbf.c:6251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6251) · [libbf.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-530) · [LMX adapter: number.lm2:16135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16135)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_d518c77c391450a3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_set`](../../docs/core_catalog/bindings/number.lm2#L17112)

  **Call shape [`bfdec_set`](../../docs/core_catalog/bindings/number.lm2#L17112):**

  ```lm2
  number\real\libbf\bfdec_set(input_r input_a)
  ```

  **Implementation in header:** [libbf.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-467) · [LMX adapter: number.lm2:17105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17105)

  Source: [libbf.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-467) · [LMX adapter: number.lm2:17105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17105)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_3e68d59ab265b450).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_set_inf`](../../docs/core_catalog/bindings/number.lm2#L16989)

  **Call shape [`bfdec_set_inf`](../../docs/core_catalog/bindings/number.lm2#L16989):**

  ```lm2
  number\real\libbf\bfdec_set_inf(input_r input_is_neg)
  ```

  **Implementation in header:** [libbf.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-463) · [LMX adapter: number.lm2:16983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16983)

  Source: [libbf.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-463) · [LMX adapter: number.lm2:16983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16983)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_d223ca9914128778).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_set_nan`](../../docs/core_catalog/bindings/number.lm2#L17617)

  **Call shape [`bfdec_set_nan`](../../docs/core_catalog/bindings/number.lm2#L17617):**

  ```lm2
  number\real\libbf\bfdec_set_nan(input_r)
  ```

  **Implementation in header:** [libbf.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-455) · [LMX adapter: number.lm2:17603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17603)

  Source: [libbf.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-455) · [LMX adapter: number.lm2:17603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17603)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9dac58158323e931).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_set_si`](../../docs/core_catalog/bindings/number.lm2#L17019)

  **Call shape [`bfdec_set_si`](../../docs/core_catalog/bindings/number.lm2#L17019):**

  ```lm2
  number\real\libbf\bfdec_set_si(input_r input_a)
  ```

  **C implementation:** [libbf.c:6570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6570)

  Source: [libbf.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-453) · [LMX adapter: number.lm2:17012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17012)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_7991ddc3b763cefa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_set_ui`](../../docs/core_catalog/bindings/number.lm2#L17257)

  **Call shape [`bfdec_set_ui`](../../docs/core_catalog/bindings/number.lm2#L17257):**

  ```lm2
  number\real\libbf\bfdec_set_ui(input_r input_a)
  ```

  **C implementation:** [libbf.c:6538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6538)

  Source: [libbf.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-452) · [LMX adapter: number.lm2:17250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17250)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_cf16cf534f9875f5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_set_zero`](../../docs/core_catalog/bindings/number.lm2#L16995)

  **Call shape [`bfdec_set_zero`](../../docs/core_catalog/bindings/number.lm2#L16995):**

  ```lm2
  number\real\libbf\bfdec_set_zero(input_r input_is_neg)
  ```

  **Implementation in header:** [libbf.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-459) · [LMX adapter: number.lm2:16983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16983)

  Source: [libbf.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-459) · [LMX adapter: number.lm2:16983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16983)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_84db3940ff82e735).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_to_f`](../../docs/core_catalog/bindings/number.lm2#L16905)

  convert a decimal float to binary float.

  **Call shape [`bfdec_to_f`](../../docs/core_catalog/bindings/number.lm2#L16905):**

  ```lm2
  number\real\libbf\bfdec_to_f(input_r input_a input_prec input_flags)
  ```

  **C implementation:** [libbf.c:7217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7217)

  Source: [libbf.c:7216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7216) · [libbf.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-525) · [LMX adapter: number.lm2:16893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16893)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4fba6d3872f296b5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

<a id="purpose-comparison"></a>
## Comparison and number classification

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Numbers to compare or test. |
| `val`, `min_val`, `max_val`, `res` | Small value, interval bounds and separate result location in applicable forms. |

- [`number\real\cmp`](../../docs/core_catalog/bindings/number.lm2#L17670)

  Standard floating point comparison: return 2 if one of the operands is NaN (unordered) or -1, 0, 1 depending on the ordering assuming -0 == +0

  **Call shape [`bf_cmp`](../../docs/core_catalog/bindings/number.lm2#L17670):**

  ```lm2
  number\real\libbf\cmp(input_a input_b)
  ```

  **C implementation:** [libbf.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-806)

  Source: [libbf.c:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-803) · [libbf.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-266) · [LMX adapter: number.lm2:17661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_da0b7b16007e4fd2).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L17676)

  **Call shape [`bf_cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L17676):**

  ```lm2
  number\real\libbf\cmp_eq(input_a input_b)
  ```

  **Implementation in header:** [libbf.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-267) · [LMX adapter: number.lm2:17661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

  Source: [libbf.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-267) · [LMX adapter: number.lm2:17661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_72d483ccc0f6925a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\cmp_full`](../../docs/core_catalog/bindings/number.lm2#L17683)

  Full order: -0 < 0, NaN == NaN and NaN is larger than all other numbers

  **Call shape [`bf_cmp_full`](../../docs/core_catalog/bindings/number.lm2#L17683):**

  ```lm2
  number\real\libbf\cmp_full(input_a input_b)
  ```

  **C implementation:** [libbf.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-782)

  Source: [libbf.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-781) · [libbf.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-265) · [LMX adapter: number.lm2:17661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_6e56743d98b2dc2f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\cmp_le`](../../docs/core_catalog/bindings/number.lm2#L17689)

  **Call shape [`bf_cmp_le`](../../docs/core_catalog/bindings/number.lm2#L17689):**

  ```lm2
  number\real\libbf\cmp_le(input_a input_b)
  ```

  **Implementation in header:** [libbf.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-272) · [LMX adapter: number.lm2:17661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

  Source: [libbf.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-272) · [LMX adapter: number.lm2:17661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e0ed8d93d89cac66).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L17695)

  **Call shape [`bf_cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L17695):**

  ```lm2
  number\real\libbf\cmp_lt(input_a input_b)
  ```

  **Implementation in header:** [libbf.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-277) · [LMX adapter: number.lm2:17661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

  Source: [libbf.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-277) · [LMX adapter: number.lm2:17661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_18388a5dd92e3c90).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\cmpu`](../../docs/core_catalog/bindings/number.lm2#L17702)

  compare the absolute value of 'a' and 'b'. Return < 0 if a < b, 0 if a = b and > 0 otherwise.

  **Call shape [`bf_cmpu`](../../docs/core_catalog/bindings/number.lm2#L17702):**

  ```lm2
  number\real\libbf\cmpu(input_a input_b)
  ```

  **C implementation:** [libbf.c:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-756)

  Source: [libbf.c:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-754) · [libbf.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-264) · [LMX adapter: number.lm2:17661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17661)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_d932f4d8cc7c673e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\is_finite`](../../docs/core_catalog/bindings/number.lm2#L17637)

  **Call shape [`bf_is_finite`](../../docs/core_catalog/bindings/number.lm2#L17637):**

  ```lm2
  number\real\libbf\is_finite(input_a)
  ```

  **Implementation in header:** [libbf.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-234) · [LMX adapter: number.lm2:17632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17632)

  Source: [libbf.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-234) · [LMX adapter: number.lm2:17632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17632)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_858e9215d96658f9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\is_nan`](../../docs/core_catalog/bindings/number.lm2#L17642)

  **Call shape [`bf_is_nan`](../../docs/core_catalog/bindings/number.lm2#L17642):**

  ```lm2
  number\real\libbf\is_nan(input_a)
  ```

  <a id="worked-capi_b7b6b7def5381422"></a>
  **LMX example · `bf_is_nan`**

  Compare the result of `is_nan` with a reference value `expected` of the same type.

  ```lm2
  int: observed := number\real\libbf\is_nan(a)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [libbf.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-239) · [LMX adapter: number.lm2:17632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17632)

  Source: [libbf.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-239) · [LMX adapter: number.lm2:17632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17632)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b7b6b7def5381422).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\is_zero`](../../docs/core_catalog/bindings/number.lm2#L17647)

  **Call shape [`bf_is_zero`](../../docs/core_catalog/bindings/number.lm2#L17647):**

  ```lm2
  number\real\libbf\is_zero(input_a)
  ```

  **Implementation in header:** [libbf.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-244) · [LMX adapter: number.lm2:17632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17632)

  Source: [libbf.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-244) · [LMX adapter: number.lm2:17632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17632)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_68347bd44ec60f0b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\isqrt`](../../docs/core_catalog/bindings/number.lm2#L16104)

  return floor(sqrt(a))

  **Call shape [`bf_isqrt`](../../docs/core_catalog/bindings/number.lm2#L16104):**

  ```lm2
  number\real\libbf\isqrt(input_a)
  ```

  **C implementation:** [libbf.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1950)

  Source: [libbf.c:1949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1949) · [libbf.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-398) · [LMX adapter: number.lm2:16098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16098)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_345ed07460974413).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\max`](../../docs/core_catalog/bindings/number.lm2#L17785)

  **Call shape [`bf_max`](../../docs/core_catalog/bindings/number.lm2#L17785):**

  ```lm2
  number\real\libbf\max(input_a input_b)
  ```

  **Implementation in header:** [libbf.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-178) · [LMX adapter: number.lm2:17778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17778)

  Source: [libbf.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-178) · [LMX adapter: number.lm2:17778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17778)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_5f942455c6375ec8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\min`](../../docs/core_catalog/bindings/number.lm2#L17791)

  **Call shape [`bf_min`](../../docs/core_catalog/bindings/number.lm2#L17791):**

  ```lm2
  number\real\libbf\min(input_a input_b)
  ```

  **Implementation in header:** [libbf.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-186) · [LMX adapter: number.lm2:17778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17778)

  Source: [libbf.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-186) · [LMX adapter: number.lm2:17778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17778)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_ceea2093a7c26836).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_cmp`](../../docs/core_catalog/bindings/number.lm2#L17733)

  **Call shape [`bfdec_cmp`](../../docs/core_catalog/bindings/number.lm2#L17733):**

  ```lm2
  number\real\libbf\bfdec_cmp(input_a input_b)
  ```

  **Implementation in header:** [libbf.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-483) · [LMX adapter: number.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

  Source: [libbf.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-483) · [LMX adapter: number.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_68748a2e4fed1df8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L17739)

  **Call shape [`bfdec_cmp_eq`](../../docs/core_catalog/bindings/number.lm2#L17739):**

  ```lm2
  number\real\libbf\bfdec_cmp_eq(input_a input_b)
  ```

  **Implementation in header:** [libbf.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-487) · [LMX adapter: number.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

  Source: [libbf.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-487) · [LMX adapter: number.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_daef5b9c45617055).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_cmp_full`](../../docs/core_catalog/bindings/number.lm2#L17745)

  **Call shape [`bfdec_cmp_full`](../../docs/core_catalog/bindings/number.lm2#L17745):**

  ```lm2
  number\real\libbf\bfdec_cmp_full(input_a input_b)
  ```

  **Implementation in header:** [libbf.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-479) · [LMX adapter: number.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

  Source: [libbf.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-479) · [LMX adapter: number.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_c96fa220e2ed13c5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_cmp_le`](../../docs/core_catalog/bindings/number.lm2#L17751)

  **Call shape [`bfdec_cmp_le`](../../docs/core_catalog/bindings/number.lm2#L17751):**

  ```lm2
  number\real\libbf\bfdec_cmp_le(input_a input_b)
  ```

  **Implementation in header:** [libbf.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-491) · [LMX adapter: number.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

  Source: [libbf.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-491) · [LMX adapter: number.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9ff606d07da55da3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L17757)

  **Call shape [`bfdec_cmp_lt`](../../docs/core_catalog/bindings/number.lm2#L17757):**

  ```lm2
  number\real\libbf\bfdec_cmp_lt(input_a input_b)
  ```

  **Implementation in header:** [libbf.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-495) · [LMX adapter: number.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

  Source: [libbf.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-495) · [LMX adapter: number.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_7c021c27ea610efb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_cmpu`](../../docs/core_catalog/bindings/number.lm2#L17763)

  **Call shape [`bfdec_cmpu`](../../docs/core_catalog/bindings/number.lm2#L17763):**

  ```lm2
  number\real\libbf\bfdec_cmpu(input_a input_b)
  ```

  **Implementation in header:** [libbf.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-475) · [LMX adapter: number.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

  Source: [libbf.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-475) · [LMX adapter: number.lm2:17726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17726)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0eee2c75869d4b56).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_is_finite`](../../docs/core_catalog/bindings/number.lm2#L17712)

  **Call shape [`bfdec_is_finite`](../../docs/core_catalog/bindings/number.lm2#L17712):**

  ```lm2
  number\real\libbf\bfdec_is_finite(input_a)
  ```

  **Implementation in header:** [libbf.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-432) · [LMX adapter: number.lm2:17707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17707)

  Source: [libbf.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-432) · [LMX adapter: number.lm2:17707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17707)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_1c24b4caa6fbd56d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_is_nan`](../../docs/core_catalog/bindings/number.lm2#L17717)

  **Call shape [`bfdec_is_nan`](../../docs/core_catalog/bindings/number.lm2#L17717):**

  ```lm2
  number\real\libbf\bfdec_is_nan(input_a)
  ```

  **Implementation in header:** [libbf.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-437) · [LMX adapter: number.lm2:17707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17707)

  Source: [libbf.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-437) · [LMX adapter: number.lm2:17707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17707)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_99e98c85bda73cb1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_is_zero`](../../docs/core_catalog/bindings/number.lm2#L17722)

  **Call shape [`bfdec_is_zero`](../../docs/core_catalog/bindings/number.lm2#L17722):**

  ```lm2
  number\real\libbf\bfdec_is_zero(input_a)
  ```

  **Implementation in header:** [libbf.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-442) · [LMX adapter: number.lm2:17707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17707)

  Source: [libbf.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-442) · [LMX adapter: number.lm2:17707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17707)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_63cae543134b0467).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\clamp_int`](../../docs/core_catalog/bindings/number.lm2#L16083)

  **Call shape [`clamp_int`](../../docs/core_catalog/bindings/number.lm2#L16083):**

  ```lm2
  number\real\libbf\clamp_int(input_val input_min_val input_max_val)
  ```

  **Implementation in header:** [cutils.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-77) · [LMX adapter: number.lm2:16074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16074)

  Source: [cutils.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-77) · [LMX adapter: number.lm2:16074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16074)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_50ad8168b6ceb3ba).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\max_int`](../../docs/core_catalog/bindings/number.lm2#L16055)

  **Call shape [`max_int`](../../docs/core_catalog/bindings/number.lm2#L16055):**

  ```lm2
  number\real\libbf\max_int(input_a input_b)
  ```

  **Implementation in header:** [cutils.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-61) · [LMX adapter: number.lm2:16048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16048)

  Source: [cutils.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-61) · [LMX adapter: number.lm2:16048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16048)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e2197016912d4fff).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\min_int`](../../docs/core_catalog/bindings/number.lm2#L16061)

  **Call shape [`min_int`](../../docs/core_catalog/bindings/number.lm2#L16061):**

  ```lm2
  number\real\libbf\min_int(input_a input_b)
  ```

  **Implementation in header:** [cutils.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-69) · [LMX adapter: number.lm2:16048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16048)

  Source: [cutils.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-69) · [LMX adapter: number.lm2:16048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16048)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_5b4d32ac5267f622).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_cmp`](../../docs/core_catalog/bindings/number.lm2#L18349)

  compares

  **Call shape [`mpf_cmp`](../../docs/core_catalog/bindings/number.lm2#L18349):**

  ```lm2
  number\real\libtomfloat\mpf_cmp(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_cmp.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp.c&lang=en#line-15)

  Source: [mpf_cmp.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp.c&lang=en#line-1) · [tomfloat.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-80) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_48095c3c0ba9665c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:81 (libtomfloat: mpf_cmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-81) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L18146)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_cmp_d`](../../docs/core_catalog/bindings/number.lm2#L18146):**

  ```lm2
  number\real\libtomfloat\mpf_cmp_d(input_a input_b input_res)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_cmp_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp_d.c&lang=en#line-15)

  Source: [mpf_cmp_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp_d.c&lang=en#line-1) · [tomfloat.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-82) · [LMX adapter: number.lm2:18136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18136)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_2f9408b56a46ad38).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:82 (libtomfloat: mpf_cmp_d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-82) · [LMX adapter: number.lm2:18136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18136)

<a id="example-capi_da0b7b16007e4fd2"></a>
### LMX example · `bf_cmp`

Create two values in the same LibBF context and set them to 2 and 3. Are they in increasing order?

```lm2
AscendingPair:
    const: @number\real\libbf\bf_t: first
    const: @number\real\libbf\bf_t: second
    return: int
    run:
        int: order := number\real\libbf\cmp(first second)
        return: order < 0
```

The comparison returns −1, so the first value is smaller.

[`bf_cmp`](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_da0b7b16007e4fd2) · [Reference inputs](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lm2#L52) · [Call check](../../docs/core_catalog/bindings/numeric_extra_libbf.help.lm2#L66)

**Practical examples**

- [Preserving a tiny increment](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#scenario-more_science_retain_tiny_increment)

<a id="example-capi_48095c3c0ba9665c"></a>
### LMX example · `mpf_cmp`

Create two `mp_float` values with equal precision, set to 1 and 2. Compare them at that precision.

```lm2
ComparePrecise:
    @number\real\libtomfloat\mp_float: first
    @number\real\libtomfloat\mp_float: second
    return: int
    run:
        return: number\real\libtomfloat\mpf_cmp(first second)
```

The negative result −1 places the first number before the second in ascending order.

[`mpf_cmp`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_48095c3c0ba9665c) · [Reference inputs](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lm2#L52) · [Call check](../../docs/core_catalog/bindings/numeric_extra_libtomfloat.help.lm2#L66)

**Practical examples**

- [An increment at extended precision](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#scenario-more_science_extended_precision_increment)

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

- [`number\real\add`](../../docs/core_catalog/bindings/number.lm2#L16788)

  **Call shape [`bf_add`](../../docs/core_catalog/bindings/number.lm2#L16788):**

  ```lm2
  number\real\libbf\add(input_r input_a input_b input_prec input_flags)
  ```

  **C implementation:** [libbf.c:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2225)

  Source: [libbf.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-282) · [LMX adapter: number.lm2:16775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16775)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_40fbf3b4bdad0bea).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

  <a id="scenario-more_science_retain_tiny_increment"></a>
  **Preserving a tiny increment**

  At 256-bit precision, compute (1+2⁻¹⁰⁰)−1. The increment is too small to survive addition to 1 in ordinary binary64.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_libbf.lm2"

  RetainTinyIncrement:
      return: int
      run:
          number\real\libbf\bf_context_t: context
          number\real\libbf\bf_t: one
          number\real\libbf\bf_t: epsilon
          number\real\libbf\bf_t: sum
          number\real\libbf\bf_t: difference
          number\real\context_init(@context LibBfNative\reallocator() 0)
          number\real\init(@context @one)
          number\real\init(@context @epsilon)
          number\real\init(@context @sum)
          number\real\init(@context @difference)
          Standard\assert(number\real\set_ui(@one 1) = 0 && number\real\set_ui(@epsilon 1) = 0)
          Standard\assert(number\real\mul_2exp(@epsilon, -100, 256, LibBfNative\roundToNearest()) = 0)
          Standard\assert(number\real\add(@sum @one @epsilon 256 LibBfNative\roundToNearest()) = 0)
          Standard\assert(number\real\sub(@difference @sum @one 256 LibBfNative\roundToNearest()) = 0)
          Standard\assert(! number\real\is_zero(@difference) && number\real\cmp_eq(@difference @epsilon))
          number\real\delete(@difference)
          number\real\delete(@sum)
          number\real\delete(@epsilon)
          number\real\delete(@one)
          number\real\context_end(@context)
          Standard\puts("256-bit real: (1 + 2^-100) - 1 = 2^-100")
          return: 0
  ```

  LibBF returns a nonzero value exactly equal to 2⁻¹⁰⁰. Check operation statuses, then delete the numbers and their allocation context.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_retain_tiny_increment.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_retain_tiny_increment.lm3&lang=en&ref=main#line-1)

- [`number\real\add_si`](../../docs/core_catalog/bindings/number.lm2#L16629)

  **Call shape [`bf_add_si`](../../docs/core_catalog/bindings/number.lm2#L16629):**

  ```lm2
  number\real\libbf\add_si(input_r input_a input_b1 input_prec input_flags)
  ```

  **C implementation:** [libbf.c:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2267)

  Source: [libbf.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-284) · [LMX adapter: number.lm2:16616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16616)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_11151dd089183532).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\div`](../../docs/core_catalog/bindings/number.lm2#L16797)

  **Call shape [`bf_div`](../../docs/core_catalog/bindings/number.lm2#L16797):**

  ```lm2
  number\real\libbf\div(input_r input_a input_b input_prec input_flags)
  ```

  **C implementation:** [libbf.c:2237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2237)

  Source: [libbf.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-290) · [LMX adapter: number.lm2:16775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16775)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b8f10be2d77b158a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\divrem`](../../docs/core_catalog/bindings/number.lm2#L16588)

  division and remainder.

  **Call shape [`bf_divrem`](../../docs/core_catalog/bindings/number.lm2#L16588):**

  ```lm2
  number\real\libbf\divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  rnd_mode is the rounding mode for the quotient. The additional
  rounding mode BF_RND_EUCLIDIAN is supported.

  'q' is an integer. 'r' is rounded with prec and flags (prec can be
  BF_PREC_INF).

  </details>

  **C implementation:** [libbf.c:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1751)

  Source: [libbf.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1743) · [libbf.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-292) · [LMX adapter: number.lm2:16570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16570)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_1035c68376448cbb).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mul`](../../docs/core_catalog/bindings/number.lm2#L16806)

  **Call shape [`bf_mul`](../../docs/core_catalog/bindings/number.lm2#L16806):**

  ```lm2
  number\real\libbf\mul(input_r input_a input_b input_prec input_flags)
  ```

  **C implementation:** [libbf.c:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1541)

  Source: [libbf.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-285) · [LMX adapter: number.lm2:16775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16775)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b8b79c72bfa05c6e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mul_2exp`](../../docs/core_catalog/bindings/number.lm2#L16946)

  multiply 'r' by 2^e

  **Call shape [`bf_mul_2exp`](../../docs/core_catalog/bindings/number.lm2#L16946):**

  ```lm2
  number\real\libbf\mul_2exp(input_r input_e input_prec input_flags)
  ```

  **C implementation:** [libbf.c:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1625)

  Source: [libbf.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1624) · [libbf.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-289) · [LMX adapter: number.lm2:16934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16934)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_30083e3c852a611f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mul_log2_radix`](../../docs/core_catalog/bindings/number.lm2#L17530)

  compute floor(a*b) or ceil(a*b) with b = log2(radix) or b=1/log2(radix). For is_inv = 0, strict accuracy is not guaranteed when radix is not a power of two.

  **Call shape [`bf_mul_log2_radix`](../../docs/core_catalog/bindings/number.lm2#L17530):**

  ```lm2
  number\real\libbf\mul_log2_radix(input_a1 input_radix input_is_inv input_is_ceil1)
  ```

  **C implementation:** [libbf.c:3334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3334)

  Source: [libbf.c:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-3331) · [libbf.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-388) · [LMX adapter: number.lm2:17517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17517)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_20ae7197e6d55e04).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mul_pow_radix`](../../docs/core_catalog/bindings/number.lm2#L16739)

  compute and round T * radix^expn.

  **Call shape [`bf_mul_pow_radix`](../../docs/core_catalog/bindings/number.lm2#L16739):**

  ```lm2
  number\real\libbf\mul_pow_radix(input_r input_T input_radix input_expn input_prec input_flags)
  ```

  **C implementation:** [libbf.c:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2775)

  Source: [libbf.c:2774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2774) · [libbf.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-325) · [LMX adapter: number.lm2:16723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16723)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_f8d9dbe3a5deb830).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mul_si`](../../docs/core_catalog/bindings/number.lm2#L16638)

  **Call shape [`bf_mul_si`](../../docs/core_catalog/bindings/number.lm2#L16638):**

  ```lm2
  number\real\libbf\mul_si(input_r input_a input_b1 input_prec input_flags)
  ```

  **C implementation:** [libbf.c:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2255)

  Source: [libbf.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-287) · [LMX adapter: number.lm2:16616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16616)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_1c0a505e70244aa1).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mul_ui`](../../docs/core_catalog/bindings/number.lm2#L16888)

  **Call shape [`bf_mul_ui`](../../docs/core_catalog/bindings/number.lm2#L16888):**

  ```lm2
  number\real\libbf\mul_ui(input_r input_a input_b1 input_prec input_flags)
  ```

  **C implementation:** [libbf.c:2243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2243)

  Source: [libbf.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-286) · [LMX adapter: number.lm2:16875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16875)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_692e7d836ebc10c9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\neg`](../../docs/core_catalog/bindings/number.lm2#L17582)

  **Call shape [`bf_neg`](../../docs/core_catalog/bindings/number.lm2#L17582):**

  ```lm2
  number\real\libbf\neg(input_r)
  ```

  **Implementation in header:** [libbf.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-229) · [LMX adapter: number.lm2:17573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17573)

  Source: [libbf.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-229) · [LMX adapter: number.lm2:17573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17573)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_3757aac35f030522).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\rem`](../../docs/core_catalog/bindings/number.lm2#L16870)

  **Call shape [`bf_rem`](../../docs/core_catalog/bindings/number.lm2#L16870):**

  ```lm2
  number\real\libbf\rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  **C implementation:** [libbf.c:1845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1845)

  Source: [libbf.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-294) · [LMX adapter: number.lm2:16855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16855)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_2f8afe2a7c6198aa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\remquo`](../../docs/core_catalog/bindings/number.lm2#L17464)

  **Call shape [`bf_remquo`](../../docs/core_catalog/bindings/number.lm2#L17464):**

  ```lm2
  number\real\libbf\remquo(input_pq input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  **C implementation:** [libbf.c:1866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1866)

  Source: [libbf.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-296) · [LMX adapter: number.lm2:17447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17447)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_8a660ec350654cc7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\sub`](../../docs/core_catalog/bindings/number.lm2#L16815)

  **Call shape [`bf_sub`](../../docs/core_catalog/bindings/number.lm2#L16815):**

  ```lm2
  number\real\libbf\sub(input_r input_a input_b input_prec input_flags)
  ```

  **C implementation:** [libbf.c:2231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2231)

  Source: [libbf.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-283) · [LMX adapter: number.lm2:16775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16775)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a57b85c5788a183e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mp_add`](../../docs/core_catalog/bindings/number.lm2#L17405)

  **Call shape [`mp_add`](../../docs/core_catalog/bindings/number.lm2#L17405):**

  ```lm2
  number\real\libbf\mp_add(input_res input_op1 input_op2 input_n input_carry)
  ```

  **C implementation:** [libbf.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1042)

  Source: [libbf.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-393) · [LMX adapter: number.lm2:17392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17392)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_8312182933c41b88).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mp_add_ui`](../../docs/core_catalog/bindings/number.lm2#L17387)

  **Call shape [`mp_add_ui`](../../docs/core_catalog/bindings/number.lm2#L17387):**

  ```lm2
  number\real\libbf\mp_add_ui(input_tab input_b input_n)
  ```

  **C implementation:** [libbf.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1060)

  Source: [libbf.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-395) · [LMX adapter: number.lm2:17378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17378)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_f6eec8629a9d1111).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mp_mul`](../../docs/core_catalog/bindings/number.lm2#L16379)

  XXX: change API so that result can be allocated

  **Call shape [`mp_mul`](../../docs/core_catalog/bindings/number.lm2#L16379):**

  ```lm2
  number\real\libbf\mp_mul(input_s input_result input_op1 input_op1_size input_op2 input_op2_size)
  ```

  **C implementation:** [libbf.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1194)

  Source: [libbf.c:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1193) · [libbf.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-390) · [LMX adapter: number.lm2:16361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16361)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_cdfa10d0667a4a68).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mp_recip`](../../docs/core_catalog/bindings/number.lm2#L16356)

  compute r=B^(2*n)/a such as a*r < B^(2*n) < a*r + 2 with n >= 1. 'a' has n limbs with a[n-1] >= B/2 and 'r' has n+1 limbs with r[n] = 1.

  **Call shape [`mp_recip`](../../docs/core_catalog/bindings/number.lm2#L16356):**

  ```lm2
  number\real\libbf\mp_recip(input_s input_tabr input_taba input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See Modern Computer Arithmetic by Richard P. Brent and Paul
  Zimmermann, algorithm 3.5

  </details>

  **C implementation:** [libbf.c:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1367)

  Source: [libbf.c:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-1362) · [libbf.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-397) · [LMX adapter: number.lm2:16342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16342)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e648f88c0ca0576a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_abs`](../../docs/core_catalog/bindings/number.lm2#L18321)

  sign operators

  **Call shape [`mpf_abs`](../../docs/core_catalog/bindings/number.lm2#L18321):**

  ```lm2
  number\real\libtomfloat\mpf_abs(input_a input_b)
  ```

  <a id="worked-capi_87cafad4034d4a0a"></a>
  **LMX example · `mpf_abs`**

  Compare the result of `mpf_abs` with a reference value `expected` of the same type.

  ```lm2
  int: observed := number\real\libtomfloat\mpf_abs(a b)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_abs.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_abs.c&lang=en#line-15)

  Source: [mpf_abs.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_abs.c&lang=en#line-1) · [tomfloat.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-62) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_87cafad4034d4a0a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:63 (libtomfloat: mpf_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-63) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_add`](../../docs/core_catalog/bindings/number.lm2#L18465)

  c = a + b

  **Call shape [`mpf_add`](../../docs/core_catalog/bindings/number.lm2#L18465):**

  ```lm2
  number\real\libtomfloat\mpf_add(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_add.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add.c&lang=en#line-15)

  Source: [mpf_add.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add.c&lang=en#line-1) · [tomfloat.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-69) · [LMX adapter: number.lm2:18455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_ffcea5ccf6129986).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:69 (libtomfloat: mpf_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-69) · [LMX adapter: number.lm2:18455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

  <a id="scenario-more_science_extended_precision_increment"></a>
  **An increment at extended precision**

  Give LibTomFloat a 256-bit mantissa and form 2⁻¹⁰⁰ by reducing the binary exponent of one. Add it to 1, then subtract 1.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/numeric_extra_libtomfloat.lm2"

  ExtendedPrecisionIncrement:
      return: int
      run:
          number\real\libtomfloat\mp_float: one
          number\real\libtomfloat\mp_float: epsilon
          number\real\libtomfloat\mp_float: sum
          number\real\libtomfloat\mp_float: difference
          Standard\assert(number\real\mpf_init(@one 256) = LibTomFloatNative\okay() && number\real\mpf_init(@epsilon 256) = LibTomFloatNative\okay())
          Standard\assert(number\real\mpf_init(@sum 256) = LibTomFloatNative\okay() && number\real\mpf_init(@difference 256) = LibTomFloatNative\okay())
          Standard\assert(number\real\mpf_const_d(@one 1) = LibTomFloatNative\okay() && number\real\mpf_const_d(@epsilon 1) = LibTomFloatNative\okay())
          epsilon\exp := epsilon\exp - 100
          Standard\assert(number\real\mpf_add(@one @epsilon @sum) = LibTomFloatNative\okay())
          Standard\assert(number\real\mpf_sub(@sum @one @difference) = LibTomFloatNative\okay())
          Standard\assert(number\real\mpf_cmp(@difference @epsilon) = LibTomFloatNative\equal())
          Standard\assert(LibTomFloatNative\isZero(@difference) = LibTomFloatNative\no())
          number\real\mpf_clear(@difference)
          number\real\mpf_clear(@sum)
          number\real\mpf_clear(@epsilon)
          number\real\mpf_clear(@one)
          Standard\puts("LibTomFloat: 2^-100 survives addition to and subtraction from 1")
          return: 0
  ```

  The recovered increment exactly matches the original nonzero value. This checks preservation of bits that binary64 would lose; clear all four numbers afterward.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_extended_precision_increment.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_extended_precision_increment.lm3&lang=en&ref=main#line-1)

- [`number\real\mpf_add_d`](../../docs/core_catalog/bindings/number.lm2#L18161)

  c = a + b

  **Call shape [`mpf_add_d`](../../docs/core_catalog/bindings/number.lm2#L18161):**

  ```lm2
  number\real\libtomfloat\mpf_add_d(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_add_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add_d.c&lang=en#line-15)

  Source: [mpf_add_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add_d.c&lang=en#line-1) · [tomfloat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-75) · [LMX adapter: number.lm2:18151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_f44fa6912feb2c9e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:75 (libtomfloat: mpf_add_d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-75) · [LMX adapter: number.lm2:18151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)

- [`number\real\mpf_div`](../../docs/core_catalog/bindings/number.lm2#L18473)

  c = a / b

  **Call shape [`mpf_div`](../../docs/core_catalog/bindings/number.lm2#L18473):**

  ```lm2
  number\real\libtomfloat\mpf_div(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_div.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div.c&lang=en#line-15)

  Source: [mpf_div.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div.c&lang=en#line-1) · [tomfloat.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-72) · [LMX adapter: number.lm2:18455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_03ccb17d61954630).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:72 (libtomfloat: mpf_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-72) · [LMX adapter: number.lm2:18455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

- [`number\real\mpf_div_2`](../../docs/core_catalog/bindings/number.lm2#L18363)

  b = a/2

  **Call shape [`mpf_div_2`](../../docs/core_catalog/bindings/number.lm2#L18363):**

  ```lm2
  number\real\libtomfloat\mpf_div_2(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_div_2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_2.c&lang=en#line-15)

  Source: [mpf_div_2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_2.c&lang=en#line-1) · [tomfloat.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-68) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_0aa63fe908b6a181).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:68 (libtomfloat: mpf_div_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-68) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_div_d`](../../docs/core_catalog/bindings/number.lm2#L18169)

  c = a / b

  **Call shape [`mpf_div_d`](../../docs/core_catalog/bindings/number.lm2#L18169):**

  ```lm2
  number\real\libtomfloat\mpf_div_d(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_div_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_d.c&lang=en#line-15)

  Source: [mpf_div_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_d.c&lang=en#line-1) · [tomfloat.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-78) · [LMX adapter: number.lm2:18151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_2744afd3163b7aa4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:78 (libtomfloat: mpf_div_d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-78) · [LMX adapter: number.lm2:18151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)

- [`number\real\mpf_inv`](../../docs/core_catalog/bindings/number.lm2#L18384)

  b = 1/a

  **Call shape [`mpf_inv`](../../docs/core_catalog/bindings/number.lm2#L18384):**

  ```lm2
  number\real\libtomfloat\mpf_inv(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compute 1/x by (1/sqrt(x))^2

  </details>

  **C implementation:** [mpf_inv.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_inv.c&lang=en#line-16)

  Source: [mpf_inv.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_inv.c&lang=en#line-15) · [tomfloat.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-90) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_19dc811c7ef17da6).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:90 (libtomfloat: mpf_inv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-90) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_mul`](../../docs/core_catalog/bindings/number.lm2#L18481)

  c = a * b

  **Call shape [`mpf_mul`](../../docs/core_catalog/bindings/number.lm2#L18481):**

  ```lm2
  number\real\libtomfloat\mpf_mul(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_mul.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul.c&lang=en#line-15)

  Source: [mpf_mul.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul.c&lang=en#line-1) · [tomfloat.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-71) · [LMX adapter: number.lm2:18455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_2186c8ebda070eb5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:71 (libtomfloat: mpf_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-71) · [LMX adapter: number.lm2:18455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

- [`number\real\mpf_mul_2`](../../docs/core_catalog/bindings/number.lm2#L18405)

  basic math

  **Call shape [`mpf_mul_2`](../../docs/core_catalog/bindings/number.lm2#L18405):**

  ```lm2
  number\real\libtomfloat\mpf_mul_2(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_mul_2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_2.c&lang=en#line-15)

  Source: [mpf_mul_2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_2.c&lang=en#line-1) · [tomfloat.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-66) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_e6f12c286aebde9a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:67 (libtomfloat: mpf_mul_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-67) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_mul_d`](../../docs/core_catalog/bindings/number.lm2#L18177)

  c = a * b

  **Call shape [`mpf_mul_d`](../../docs/core_catalog/bindings/number.lm2#L18177):**

  ```lm2
  number\real\libtomfloat\mpf_mul_d(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_mul_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_d.c&lang=en#line-15)

  Source: [mpf_mul_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_d.c&lang=en#line-1) · [tomfloat.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-77) · [LMX adapter: number.lm2:18151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_e6c67d24cd0d5706).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:77 (libtomfloat: mpf_mul_d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-77) · [LMX adapter: number.lm2:18151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)

- [`number\real\mpf_neg`](../../docs/core_catalog/bindings/number.lm2#L18412)

  negation

  **Call shape [`mpf_neg`](../../docs/core_catalog/bindings/number.lm2#L18412):**

  ```lm2
  number\real\libtomfloat\mpf_neg(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_neg.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_neg.c&lang=en#line-15)

  Source: [mpf_neg.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_neg.c&lang=en#line-1) · [tomfloat.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-64) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_9df98605170586f7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:64 (libtomfloat: mpf_neg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-64) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_sqr`](../../docs/core_catalog/bindings/number.lm2#L18426)

  b = a^2

  **Call shape [`mpf_sqr`](../../docs/core_catalog/bindings/number.lm2#L18426):**

  ```lm2
  number\real\libtomfloat\mpf_sqr(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_sqr.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqr.c&lang=en#line-15)

  Source: [mpf_sqr.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqr.c&lang=en#line-1) · [tomfloat.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-73) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_f6f51896f924bded).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:73 (libtomfloat: mpf_sqr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-73) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_sub`](../../docs/core_catalog/bindings/number.lm2#L18497)

  c = a - b

  **Call shape [`mpf_sub`](../../docs/core_catalog/bindings/number.lm2#L18497):**

  ```lm2
  number\real\libtomfloat\mpf_sub(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_sub.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub.c&lang=en#line-15)

  Source: [mpf_sub.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub.c&lang=en#line-1) · [tomfloat.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-70) · [LMX adapter: number.lm2:18455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_12cbe832d8704371).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:70 (libtomfloat: mpf_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-70) · [LMX adapter: number.lm2:18455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

- [`number\real\mpf_sub_d`](../../docs/core_catalog/bindings/number.lm2#L18185)

  c = a - b

  **Call shape [`mpf_sub_d`](../../docs/core_catalog/bindings/number.lm2#L18185):**

  ```lm2
  number\real\libtomfloat\mpf_sub_d(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_sub_d.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub_d.c&lang=en#line-15)

  Source: [mpf_sub_d.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub_d.c&lang=en#line-1) · [tomfloat.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-76) · [LMX adapter: number.lm2:18151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_82f606dc7085092e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:76 (libtomfloat: mpf_sub_d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-76) · [LMX adapter: number.lm2:18151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)

<a id="family-decimal-2"></a>
### Decimal values

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `b1` | Input decimal numbers; `b1` is a machine integer for mixed operations. |
| `r`, `q` | Destination; `divrem` writes quotient to `q` and remainder to `r`. `bfdec_neg` changes the sign of `r` in place. |
| `prec` | Result precision in decimal digits. |
| `flags`, `rnd_mode` | Rounding mode and result-representation limits. |

- [`number\real\bfdec_add`](../../docs/core_catalog/bindings/number.lm2#L17198)

  **Call shape [`bfdec_add`](../../docs/core_catalog/bindings/number.lm2#L17198):**

  ```lm2
  number\real\libbf\bfdec_add(input_r input_a input_b input_prec input_flags)
  ```

  **C implementation:** [libbf.c:6709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6709)

  Source: [libbf.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-500) · [LMX adapter: number.lm2:17185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17185)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_b935cc3e8bb22c57).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_add_si`](../../docs/core_catalog/bindings/number.lm2#L17140)

  **Call shape [`bfdec_add_si`](../../docs/core_catalog/bindings/number.lm2#L17140):**

  ```lm2
  number\real\libbf\bfdec_add_si(input_r input_a input_b1 input_prec input_flags)
  ```

  **C implementation:** [libbf.c:6795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6795)

  Source: [libbf.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-504) · [LMX adapter: number.lm2:17127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17127)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4f2f6e001edf7d6d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_div`](../../docs/core_catalog/bindings/number.lm2#L17207)

  **Call shape [`bfdec_div`](../../docs/core_catalog/bindings/number.lm2#L17207):**

  ```lm2
  number\real\libbf\bfdec_div(input_r input_a input_b input_prec input_flags)
  ```

  **C implementation:** [libbf.c:6901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6901)

  Source: [libbf.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-510) · [LMX adapter: number.lm2:17185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17185)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_6dd19e96cf628012).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_divrem`](../../docs/core_catalog/bindings/number.lm2#L17083)

  division and remainder.

  **Call shape [`bfdec_divrem`](../../docs/core_catalog/bindings/number.lm2#L17083):**

  ```lm2
  number\real\libbf\bfdec_divrem(input_q input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  rnd_mode is the rounding mode for the quotient. The additional
  rounding mode BF_RND_EUCLIDIAN is supported.

  'q' is an integer. 'r' is rounded with prec and flags (prec can be
  BF_PREC_INF).

  </details>

  **C implementation:** [libbf.c:6931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6931)

  Source: [libbf.c:6923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6923) · [libbf.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-512) · [LMX adapter: number.lm2:17065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17065)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_edd2de0aa5e8c2c8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_mul`](../../docs/core_catalog/bindings/number.lm2#L17216)

  **Call shape [`bfdec_mul`](../../docs/core_catalog/bindings/number.lm2#L17216):**

  ```lm2
  number\real\libbf\bfdec_mul(input_r input_a input_b input_prec input_flags)
  ```

  **C implementation:** [libbf.c:6723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6723)

  Source: [libbf.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-506) · [LMX adapter: number.lm2:17185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17185)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_f0bdfa54c8acb96c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_mul_si`](../../docs/core_catalog/bindings/number.lm2#L17149)

  **Call shape [`bfdec_mul_si`](../../docs/core_catalog/bindings/number.lm2#L17149):**

  ```lm2
  number\real\libbf\bfdec_mul_si(input_r input_a input_b1 input_prec input_flags)
  ```

  **C implementation:** [libbf.c:6783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6783)

  Source: [libbf.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-508) · [LMX adapter: number.lm2:17127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17127)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_8d9f06075530acf5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_neg`](../../docs/core_catalog/bindings/number.lm2#L17612)

  **Call shape [`bfdec_neg`](../../docs/core_catalog/bindings/number.lm2#L17612):**

  ```lm2
  number\real\libbf\bfdec_neg(input_r)
  ```

  <a id="worked-capi_ec0d3338f87c168e"></a>
  **LMX example · `bfdec_neg`**

  Count calls to `bfdec_neg` while processing the next item.

  ```lm2
  if: hasItem
      number\real\libbf\bfdec_neg(r)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [libbf.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-427) · [LMX adapter: number.lm2:17603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17603)

  Source: [libbf.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-427) · [LMX adapter: number.lm2:17603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17603)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_ec0d3338f87c168e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_rem`](../../docs/core_catalog/bindings/number.lm2#L17245)

  **Call shape [`bfdec_rem`](../../docs/core_catalog/bindings/number.lm2#L17245):**

  ```lm2
  number\real\libbf\bfdec_rem(input_r input_a input_b input_prec input_flags input_rnd_mode)
  ```

  **C implementation:** [libbf.c:7036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7036)

  Source: [libbf.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-514) · [LMX adapter: number.lm2:17230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17230)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_5db9bb540f23fe41).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_sub`](../../docs/core_catalog/bindings/number.lm2#L17225)

  **Call shape [`bfdec_sub`](../../docs/core_catalog/bindings/number.lm2#L17225):**

  ```lm2
  number\real\libbf\bfdec_sub(input_r input_a input_b input_prec input_flags)
  ```

  **C implementation:** [libbf.c:6716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6716)

  Source: [libbf.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-502) · [LMX adapter: number.lm2:17185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17185)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4d2a7af96201d181).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

<a id="purpose-bits"></a>
## Bit operations and shifts

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b` | Input integer values. `clz32`/`clz64` and `ctz32`/`ctz64` take a machine word `a`. |
| `r` | Destination for the bitwise operation on `a` and `b`. |

- [`number\real\logic_or`](../../docs/core_catalog/bindings/number.lm2#L16762)

  'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

  **Call shape [`bf_logic_or`](../../docs/core_catalog/bindings/number.lm2#L16762):**

  ```lm2
  number\real\libbf\logic_or(input_r input_a input_b)
  ```

  **C implementation:** [libbf.c:2428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2428)

  Source: [libbf.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2427) · [libbf.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-304) · [LMX adapter: number.lm2:16744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16744)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_bb593c1ff96d9cfd).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\logic_and`](../../docs/core_catalog/bindings/number.lm2#L16754)

  'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

  **Call shape [`bf_logic_and`](../../docs/core_catalog/bindings/number.lm2#L16754):**

  ```lm2
  number\real\libbf\logic_and(input_r input_a input_b)
  ```

  **C implementation:** [libbf.c:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2440)

  Source: [libbf.c:2439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2439) · [libbf.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-306) · [LMX adapter: number.lm2:16744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16744)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_6cba8d131c3a6d77).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\logic_xor`](../../docs/core_catalog/bindings/number.lm2#L16770)

  'a' and 'b' must be integers. Return 0 or BF_ST_MEM_ERROR.

  **Call shape [`bf_logic_xor`](../../docs/core_catalog/bindings/number.lm2#L16770):**

  ```lm2
  number\real\libbf\logic_xor(input_r input_a input_b)
  ```

  **C implementation:** [libbf.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2434)

  Source: [libbf.c:2433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2433) · [libbf.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-305) · [LMX adapter: number.lm2:16744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16744)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a4d27fb2ccb12955).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\clz32`](../../docs/core_catalog/bindings/number.lm2#L17802)

  WARNING: undefined if a = 0

  **Call shape [`clz32`](../../docs/core_catalog/bindings/number.lm2#L17802):**

  ```lm2
  number\real\libbf\clz32(input_a)
  ```

  <a id="worked-capi_a78e57fb2a55e230"></a>
  **LMX example · `clz32`**

  How many binary digits does 37 need? Subtract the leading zeros from the 32-bit word length.

  ```lm2
  uint: value := 37
  int: digits := 32 - number\real\libbf\clz32(value)
  ```

  The binary value 100101 takes six bits.

  **Implementation in header:** [cutils.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-88) · [LMX adapter: number.lm2:17796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17796)

  Source: [cutils.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-87) · [LMX adapter: number.lm2:17796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17796) · [cutils.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-88) · [LMX adapter: number.lm2:17796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17796)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a78e57fb2a55e230).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\clz64`](../../docs/core_catalog/bindings/number.lm2#L17819)

  WARNING: undefined if a = 0

  **Call shape [`clz64`](../../docs/core_catalog/bindings/number.lm2#L17819):**

  ```lm2
  number\real\libbf\clz64(input_a)
  ```

  **Implementation in header:** [cutils.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-94) · [LMX adapter: number.lm2:17813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17813)

  Source: [cutils.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-93) · [LMX adapter: number.lm2:17813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17813) · [cutils.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-94) · [LMX adapter: number.lm2:17813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17813)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_94c0b73bb37c7b47).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\ctz32`](../../docs/core_catalog/bindings/number.lm2#L17808)

  WARNING: undefined if a = 0

  **Call shape [`ctz32`](../../docs/core_catalog/bindings/number.lm2#L17808):**

  ```lm2
  number\real\libbf\ctz32(input_a)
  ```

  **Implementation in header:** [cutils.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-100) · [LMX adapter: number.lm2:17796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17796)

  Source: [cutils.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-99) · [LMX adapter: number.lm2:17796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17796) · [cutils.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-100) · [LMX adapter: number.lm2:17796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17796)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_aa932435fa2a5e51).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\ctz64`](../../docs/core_catalog/bindings/number.lm2#L17825)

  WARNING: undefined if a = 0

  **Call shape [`ctz64`](../../docs/core_catalog/bindings/number.lm2#L17825):**

  ```lm2
  number\real\libbf\ctz64(input_a)
  ```

  **Implementation in header:** [cutils.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-106) · [LMX adapter: number.lm2:17813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17813)

  Source: [cutils.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-105) · [LMX adapter: number.lm2:17813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17813) · [cutils.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Fcutils.h&lang=en#line-106) · [LMX adapter: number.lm2:17813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17813)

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

- [`number\real\can_round`](../../docs/core_catalog/bindings/number.lm2#L17315)

  XXX: check the case where the exponent would be incremented by the rounding

  **Call shape [`bf_can_round`](../../docs/core_catalog/bindings/number.lm2#L17315):**

  ```lm2
  number\real\libbf\can_round(input_a input_prec input_rnd_mode input_k)
  ```

  **C implementation:** [libbf.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-649)

  Source: [libbf.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-647) · [libbf.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-387) · [LMX adapter: number.lm2:17303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17303)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_1f94194f44ff425d).

  **Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L16535)

  'r' must be a finite number.

  **Call shape [`bf_normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L16535):**

  ```lm2
  number\real\libbf\normalize_and_round(input_r input_prec1 input_flags)
  ```

  **C implementation:** [libbf.c:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-610)

  Source: [libbf.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-609) · [libbf.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-386) · [LMX adapter: number.lm2:16525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16525)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_af2ec6c129d47d06).

  **Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\rint`](../../docs/core_catalog/bindings/number.lm2#L16473)

  round to integer with infinite precision

  **Call shape [`bf_rint`](../../docs/core_catalog/bindings/number.lm2#L16473):**

  ```lm2
  number\real\libbf\rint(input_r input_rnd_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  convert to integer (infinite precision)

  </details>

  **C implementation:** [libbf.c:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2318)

  Source: [libbf.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2317) · [libbf.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-298) · [LMX adapter: number.lm2:16465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16465)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_75fbac45f1fa7937).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\round`](../../docs/core_catalog/bindings/number.lm2#L16549)

  Cannot fail with BF_ST_MEM_ERROR.

  **Call shape [`bf_round`](../../docs/core_catalog/bindings/number.lm2#L16549):**

  ```lm2
  number\real\libbf\round(input_r input_prec input_flags)
  ```

  **C implementation:** [libbf.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-685)

  Source: [libbf.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-684) · [libbf.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-300) · [LMX adapter: number.lm2:16539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16539)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_91408160fff3fef6).

  **Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L17046)

  'r' must be a finite number. Cannot fail with BF_ST_MEM_ERROR.

  **Call shape [`bfdec_normalize_and_round`](../../docs/core_catalog/bindings/number.lm2#L17046):**

  ```lm2
  number\real\libbf\bfdec_normalize_and_round(input_r input_prec1 input_flags)
  ```

  **C implementation:** [libbf.c:6509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6509)

  Source: [libbf.c:6508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6508) · [libbf.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-535) · [LMX adapter: number.lm2:17036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17036)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_2b573dc88d5868fd).

  **Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_rint`](../../docs/core_catalog/bindings/number.lm2#L17007)

  convert to integer (infinite precision)

  **Call shape [`bfdec_rint`](../../docs/core_catalog/bindings/number.lm2#L17007):**

  ```lm2
  number\real\libbf\bfdec_rint(input_r input_rnd_mode)
  ```

  **C implementation:** [libbf.c:7049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7049)

  Source: [libbf.c:7048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7048) · [libbf.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-516) · [LMX adapter: number.lm2:16999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16999)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a50ce035e8b8625f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_round`](../../docs/core_catalog/bindings/number.lm2#L17060)

  Cannot fail with BF_ST_MEM_ERROR.

  **Call shape [`bfdec_round`](../../docs/core_catalog/bindings/number.lm2#L17060):**

  ```lm2
  number\real\libbf\bfdec_round(input_r input_prec input_flags)
  ```

  **C implementation:** [libbf.c:6501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6501)

  Source: [libbf.c:6500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-6500) · [libbf.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-518) · [LMX adapter: number.lm2:17050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17050)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4e67051435674471).

  **Further reading:** [DevDocs: round (related C operation)](https://devdocs.io/c/numeric/math/round) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_normalize`](../../docs/core_catalog/bindings/number.lm2#L18300)

  maintainers/misc

  **Call shape [`mpf_normalize`](../../docs/core_catalog/bindings/number.lm2#L18300):**

  ```lm2
  number\real\libtomfloat\mpf_normalize(input_a)
  ```

  <a id="worked-capi_84d532432567cdf5"></a>
  **LMX example · `mpf_normalize`**

  Compare the result of `mpf_normalize` with a reference value `expected` of the same type.

  ```lm2
  int: observed := number\real\libtomfloat\mpf_normalize(a)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_normalize.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize.c&lang=en#line-15)

  Source: [mpf_normalize.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize.c&lang=en#line-1) · [tomfloat.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-37) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_84d532432567cdf5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:38 (libtomfloat: mpf_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-38) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

- [`number\real\mpf_normalize_to`](../../docs/core_catalog/bindings/number.lm2#L18100)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_normalize_to`](../../docs/core_catalog/bindings/number.lm2#L18100):**

  ```lm2
  number\real\libtomfloat\mpf_normalize_to(input_a input_radix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_normalize_to.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize_to.c&lang=en#line-15)

  Source: [mpf_normalize_to.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize_to.c&lang=en#line-1) · [tomfloat.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-39) · [LMX adapter: number.lm2:18085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18085)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_936f2bedaf895c87).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:39 (libtomfloat: mpf_normalize_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-39) · [LMX adapter: number.lm2:18085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18085)

<a id="purpose-trigonometry"></a>
## Trigonometric functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y` | Input number; direct trigonometric functions accept radians and inverse functions return radians. `atan2` takes coordinates in `y, x` order. |
| `r`, `b` | Destination: `r` in libbf, `b` in LibTomFloat. |
| `prec`, `flags` | libbf bit precision, rounding mode and representation limits. |

- [`number\real\acos`](../../docs/core_catalog/bindings/number.lm2#L16654)

  **Call shape [`bf_acos`](../../docs/core_catalog/bindings/number.lm2#L16654):**

  ```lm2
  number\real\libbf\acos(input_r input_a input_prec input_flags)
  ```

  **C implementation:** [libbf.c:5298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5298)

  Source: [libbf.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-414) · [LMX adapter: number.lm2:16643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_d2d973366e726240).

  **Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\asin`](../../docs/core_catalog/bindings/number.lm2#L16662)

  **Call shape [`bf_asin`](../../docs/core_catalog/bindings/number.lm2#L16662):**

  ```lm2
  number\real\libbf\asin(input_r input_a input_prec input_flags)
  ```

  **C implementation:** [libbf.c:5257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5257)

  Source: [libbf.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-413) · [LMX adapter: number.lm2:16643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4f5d4530d6164277).

  **Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\atan`](../../docs/core_catalog/bindings/number.lm2#L16670)

  **Call shape [`bf_atan`](../../docs/core_catalog/bindings/number.lm2#L16670):**

  ```lm2
  number\real\libbf\atan(input_r input_a input_prec input_flags)
  ```

  **C implementation:** [libbf.c:5136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5136)

  Source: [libbf.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-410) · [LMX adapter: number.lm2:16643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_222a546fd2c86a66).

  **Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\atan2`](../../docs/core_catalog/bindings/number.lm2#L16850)

  **Call shape [`bf_atan2`](../../docs/core_catalog/bindings/number.lm2#L16850):**

  ```lm2
  number\real\libbf\atan2(input_r input_y input_x input_prec input_flags)
  ```

  **C implementation:** [libbf.c:5220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5220)

  Source: [libbf.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-411) · [LMX adapter: number.lm2:16837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16837)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_c922f0bed533db98).

  **Further reading:** [DevDocs: atan2 (related C operation)](https://devdocs.io/c/numeric/math/atan2) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\cos`](../../docs/core_catalog/bindings/number.lm2#L16678)

  **Call shape [`bf_cos`](../../docs/core_catalog/bindings/number.lm2#L16678):**

  ```lm2
  number\real\libbf\cos(input_r input_a input_prec input_flags)
  ```

  **C implementation:** [libbf.c:4940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4940)

  Source: [libbf.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-407) · [LMX adapter: number.lm2:16643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_2c50a2d45866896e).

  **Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\sin`](../../docs/core_catalog/bindings/number.lm2#L16702)

  **Call shape [`bf_sin`](../../docs/core_catalog/bindings/number.lm2#L16702):**

  ```lm2
  number\real\libbf\sin(input_r input_a input_prec input_flags)
  ```

  **C implementation:** [libbf.c:4974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4974)

  Source: [libbf.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-408) · [LMX adapter: number.lm2:16643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9bb0678881715dc8).

  **Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\tan`](../../docs/core_catalog/bindings/number.lm2#L16718)

  **Call shape [`bf_tan`](../../docs/core_catalog/bindings/number.lm2#L16718):**

  ```lm2
  number\real\libbf\tan(input_r input_a input_prec input_flags)
  ```

  **C implementation:** [libbf.c:5018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-5018)

  Source: [libbf.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-409) · [LMX adapter: number.lm2:16643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_09b1affb58faf55d).

  **Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_acos`](../../docs/core_catalog/bindings/number.lm2#L18328)

  b = acos(a)

  **Call shape [`mpf_acos`](../../docs/core_catalog/bindings/number.lm2#L18328):**

  ```lm2
  number\real\libtomfloat\mpf_acos(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_acos.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_acos.c&lang=en#line-15)

  Source: [mpf_acos.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_acos.c&lang=en#line-1) · [tomfloat.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-97) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_688b08b1817f98c5).

  **Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:97 (libtomfloat: mpf_acos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-97) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_asin`](../../docs/core_catalog/bindings/number.lm2#L18335)

  b = asin(a)

  **Call shape [`mpf_asin`](../../docs/core_catalog/bindings/number.lm2#L18335):**

  ```lm2
  number\real\libtomfloat\mpf_asin(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_asin.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_asin.c&lang=en#line-15)

  Source: [mpf_asin.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_asin.c&lang=en#line-1) · [tomfloat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-98) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_e70f465842658115).

  **Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:98 (libtomfloat: mpf_asin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-98) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_atan`](../../docs/core_catalog/bindings/number.lm2#L18342)

  b = atan(a)

  **Call shape [`mpf_atan`](../../docs/core_catalog/bindings/number.lm2#L18342):**

  ```lm2
  number\real\libtomfloat\mpf_atan(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  y = y - (tan(y) - x)/(tan(y+0.1)-tan(x))

  </details>

  **C implementation:** [mpf_atan.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_atan.c&lang=en#line-17)

  Source: [mpf_atan.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_atan.c&lang=en#line-15) · [tomfloat.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-99) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_fc987d7507330bc2).

  **Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:99 (libtomfloat: mpf_atan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-99) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_cos`](../../docs/core_catalog/bindings/number.lm2#L18356)

  Trig

  **Call shape [`mpf_cos`](../../docs/core_catalog/bindings/number.lm2#L18356):**

  ```lm2
  number\real\libtomfloat\mpf_cos(input_a input_b)
  ```

  <a id="worked-capi_d5aa6643b3cc0f87"></a>
  **LMX example · `mpf_cos`**

  Compare the result of `mpf_cos` with a reference value `expected` of the same type.

  ```lm2
  int: observed := number\real\libtomfloat\mpf_cos(a b)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  using cos x == \sum_{n=0}^{\infty} ((-1)^n/(2n)!) * x^2n

  </details>

  **C implementation:** [mpf_cos.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cos.c&lang=en#line-16)

  Source: [mpf_cos.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cos.c&lang=en#line-15) · [tomfloat.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-93) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_d5aa6643b3cc0f87).

  **Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:94 (libtomfloat: mpf_cos)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-94) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_sin`](../../docs/core_catalog/bindings/number.lm2#L18419)

  b = sin(a)

  **Call shape [`mpf_sin`](../../docs/core_catalog/bindings/number.lm2#L18419):**

  ```lm2
  number\real\libtomfloat\mpf_sin(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  using sin x == \sum_{n=0}^{\infty} ((-1)^n/(2n+1)!) * x^(2n+1)

  </details>

  **C implementation:** [mpf_sin.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sin.c&lang=en#line-16)

  Source: [mpf_sin.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sin.c&lang=en#line-15) · [tomfloat.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-95) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_466d7935555a7392).

  **Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:95 (libtomfloat: mpf_sin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-95) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_tan`](../../docs/core_catalog/bindings/number.lm2#L18440)

  b = tan(a)

  **Call shape [`mpf_tan`](../../docs/core_catalog/bindings/number.lm2#L18440):**

  ```lm2
  number\real\libtomfloat\mpf_tan(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  tan = sin/cos, prolly fix this up later

  </details>

  **C implementation:** [mpf_tan.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_tan.c&lang=en#line-16)

  Source: [mpf_tan.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_tan.c&lang=en#line-15) · [tomfloat.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-96) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_d08816e66a905e52).

  **Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:96 (libtomfloat: mpf_tan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-96) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

<a id="purpose-transcendental"></a>
## Powers, roots and special functions

| Arguments | Meaning and use |
| --- | --- |
| `a`, `x`, `y`, `b` | Input number or base and exponent. In unary LibTomFloat `mpf_exp`/`mpf_ln`/`mpf_sqrt`/`mpf_invsqrt`, `b` is the destination. |
| `r`, `c`, `rem1` | Result in libbf `r` or `mpf_pow` `c`; `bf_sqrtrem` separately writes the remainder to `rem1`. |
| `prec`, `flags` | Result precision: bits for `bf_*`, decimal digits for `bfdec_*`; `flags` selects rounding and representation limits. |
| `tabs`, `taba`, `n` | In `mp_sqrtrem`, `taba` holds 2n input limbs; `tabs` receives n root limbs and the low limbs of `taba` receive the remainder. |

- [`number\real\exp`](../../docs/core_catalog/bindings/number.lm2#L16686)

  **Call shape [`bf_exp`](../../docs/core_catalog/bindings/number.lm2#L16686):**

  ```lm2
  number\real\libbf\exp(input_r input_a input_prec input_flags)
  ```

  **C implementation:** [libbf.c:4397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4397)

  Source: [libbf.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-403) · [LMX adapter: number.lm2:16643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_9bf952830b155e9c).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\log`](../../docs/core_catalog/bindings/number.lm2#L16694)

  **Call shape [`bf_log`](../../docs/core_catalog/bindings/number.lm2#L16694):**

  ```lm2
  number\real\libbf\log(input_r input_a input_prec input_flags)
  ```

  **C implementation:** [libbf.c:4527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4527)

  Source: [libbf.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-404) · [LMX adapter: number.lm2:16643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4d061f477eb79022).

  **Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\pow`](../../docs/core_catalog/bindings/number.lm2#L16833)

  prec = BF_PREC_INF is accepted for x and y integers and y >= 0

  **Call shape [`bf_pow`](../../docs/core_catalog/bindings/number.lm2#L16833):**

  ```lm2
  number\real\libbf\pow(input_r input_x input_y input_prec input_flags)
  ```

  **C implementation:** [libbf.c:4653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4653)

  Source: [libbf.c:4652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4652) · [libbf.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-406) · [LMX adapter: number.lm2:16819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16819)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0182f6ab12e9f336).

  **Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\sqrt`](../../docs/core_catalog/bindings/number.lm2#L16710)

  **Call shape [`bf_sqrt`](../../docs/core_catalog/bindings/number.lm2#L16710):**

  ```lm2
  number\real\libbf\sqrt(input_r input_a input_prec input_flags)
  ```

  **C implementation:** [libbf.c:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2145)

  Source: [libbf.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-302) · [LMX adapter: number.lm2:16643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16643)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_44c211ab62339d27).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L16565)

  Integer square root with remainder. 'a' must be an integer. r = floor(sqrt(a)) and rem = a - r^2. BF_ST_INEXACT is set if the result is inexact. 'rem' can be NULL if the remainder is not needed.

  **Call shape [`bf_sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L16565):**

  ```lm2
  number\real\libbf\sqrtrem(input_r input_rem1 input_a)
  ```

  **C implementation:** [libbf.c:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2092)

  Source: [libbf.c:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2089) · [libbf.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-301) · [LMX adapter: number.lm2:16554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16554)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_959def0550091688).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_pow_ui`](../../docs/core_catalog/bindings/number.lm2#L17164)

  power to an integer with infinite precision

  **Call shape [`bfdec_pow_ui`](../../docs/core_catalog/bindings/number.lm2#L17164):**

  ```lm2
  number\real\libbf\bfdec_pow_ui(input_r input_a input_b)
  ```

  **C implementation:** [libbf.c:7186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7186)

  Source: [libbf.c:7185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7185) · [libbf.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-520) · [LMX adapter: number.lm2:17154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17154)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_e451b242b811ff66).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_sqrt`](../../docs/core_catalog/bindings/number.lm2#L17180)

  **Call shape [`bfdec_sqrt`](../../docs/core_catalog/bindings/number.lm2#L17180):**

  ```lm2
  number\real\libbf\bfdec_sqrt(input_r input_a input_prec input_flags)
  ```

  **C implementation:** [libbf.c:7054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-7054)

  Source: [libbf.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-517) · [LMX adapter: number.lm2:17169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17169)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a9964ff9e4118428).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mp_sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L16397)

  Algorithm from the article "Karatsuba Square Root" by Paul Zimmermann and inspirated from its GMP implementation

  **Call shape [`mp_sqrtrem`](../../docs/core_catalog/bindings/number.lm2#L16397):**

  ```lm2
  number\real\libbf\mp_sqrtrem(input_s input_tabs input_taba input_n)
  ```

  **C implementation:** [libbf.c:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2069)

  Source: [libbf.c:2067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-2067) · [libbf.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-396) · [LMX adapter: number.lm2:16384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16384)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_f9f1ec93d6bc034e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_exp`](../../docs/core_catalog/bindings/number.lm2#L18370)

  Algebra

  **Call shape [`mpf_exp`](../../docs/core_catalog/bindings/number.lm2#L18370):**

  ```lm2
  number\real\libtomfloat\mpf_exp(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compute b = e^a using e^x == \sum_{n=0}^{\infty} {1 \over n!}x^n

  </details>

  **C implementation:** [mpf_exp.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exp.c&lang=en#line-17)

  Source: [mpf_exp.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exp.c&lang=en#line-16) · [tomfloat.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-85) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_8cd3d17e7e95bc52).

  **Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:86 (libtomfloat: mpf_exp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-86) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_invsqrt`](../../docs/core_catalog/bindings/number.lm2#L18391)

  b = 1/sqrt(a)

  **Call shape [`mpf_invsqrt`](../../docs/core_catalog/bindings/number.lm2#L18391):**

  ```lm2
  number\real\libtomfloat\mpf_invsqrt(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  using newtons method we have 1/sqrt(x) = Y_{n+1} = y_n * ((3 - xy^2_n)/2)

  </details>

  **C implementation:** [mpf_invsqrt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_invsqrt.c&lang=en#line-16)

  Source: [mpf_invsqrt.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_invsqrt.c&lang=en#line-15) · [tomfloat.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-89) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_afce5d2174c7764a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:89 (libtomfloat: mpf_invsqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-89) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_ln`](../../docs/core_catalog/bindings/number.lm2#L18398)

  b = ln a

  **Call shape [`mpf_ln`](../../docs/core_catalog/bindings/number.lm2#L18398):**

  ```lm2
  number\real\libtomfloat\mpf_ln(input_a input_b)
  ```

  <a id="worked-capi_69c7250e3bd01b34"></a>
  **LMX example · `mpf_ln`**

  Compare the result of `mpf_ln` with a reference value `expected` of the same type.

  ```lm2
  int: observed := number\real\libtomfloat\mpf_ln(a b)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Using the newton approximation y1 = y - (e^y - x)/e^y

  Which converges quickly and we can reuse e^y so we only calc it once per loop

  </details>

  **C implementation:** [mpf_ln.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_ln.c&lang=en#line-22)

  Source: [mpf_ln.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_ln.c&lang=en#line-15) · [tomfloat.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-88) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_69c7250e3bd01b34).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:88 (libtomfloat: mpf_ln)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-88) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_pow`](../../docs/core_catalog/bindings/number.lm2#L18489)

  c = a^b

  **Call shape [`mpf_pow`](../../docs/core_catalog/bindings/number.lm2#L18489):**

  ```lm2
  number\real\libtomfloat\mpf_pow(input_a input_b input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  we have e^x, so why not write a^b as e^(lna * b) ;-) w00t w00t

  </details>

  **C implementation:** [mpf_pow.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_pow.c&lang=en#line-16)

  Source: [mpf_pow.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_pow.c&lang=en#line-15) · [tomfloat.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-87) · [LMX adapter: number.lm2:18455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_b586c0bbce1f11e6).

  **Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:87 (libtomfloat: mpf_pow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-87) · [LMX adapter: number.lm2:18455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

- [`number\real\mpf_sqrt`](../../docs/core_catalog/bindings/number.lm2#L18433)

  b = sqrt(a)

  **Call shape [`mpf_sqrt`](../../docs/core_catalog/bindings/number.lm2#L18433):**

  ```lm2
  number\real\libtomfloat\mpf_sqrt(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  compute using sqrt(x) = y_{n+1} = 0.5 * (y_{n} + x/y_{n})

  </details>

  **C implementation:** [mpf_sqrt.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqrt.c&lang=en#line-16)

  Source: [mpf_sqrt.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqrt.c&lang=en#line-15) · [tomfloat.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-91) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_82518e7ce3f7f104).

  **Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:91 (libtomfloat: mpf_sqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-91) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

<a id="purpose-context"></a>
## Contexts, memory and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `s` | libbf context owning allocation settings and constant caches. |
| `a`, `r`, `src`, `dest` | Numbers to initialize, copy or release. |
| `radix`, `len`, `size`, `ptr` | In LibTomFloat, `radix` is mantissa precision in bits; `len`/`size` and `ptr` control storage. |
| `realloc_func`, `realloc_opaque` | Context reallocation function and its user data. |

- [`number\real\clear_cache`](../../docs/core_catalog/bindings/number.lm2#L17563)

  free memory allocated for the bf cache data

  **Call shape [`bf_clear_cache`](../../docs/core_catalog/bindings/number.lm2#L17563):**

  ```lm2
  number\real\libbf\clear_cache(input_s)
  ```

  **C implementation:** [libbf.c:4203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-4203)

  Source: [libbf.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-197) · [LMX adapter: number.lm2:17558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17558) · [libbf.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-198) · [LMX adapter: number.lm2:17558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17558)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_47bbd9dc90a56774).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\context_end`](../../docs/core_catalog/bindings/number.lm2#L17568)

  **Call shape [`bf_context_end`](../../docs/core_catalog/bindings/number.lm2#L17568):**

  ```lm2
  number\real\libbf\context_end(input_s)
  ```

  **C implementation:** [libbf.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-197)

  Source: [libbf.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-196) · [LMX adapter: number.lm2:17558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17558)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_4ed51b1f7bfdc6a8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\context_init`](../../docs/core_catalog/bindings/number.lm2#L16314)

  **Call shape [`bf_context_init`](../../docs/core_catalog/bindings/number.lm2#L16314):**

  ```lm2
  number\real\libbf\context_init(input_s input_realloc_func input_realloc_opaque)
  ```

  **C implementation:** [libbf.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-189)

  Source: [libbf.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-194) · [LMX adapter: number.lm2:16305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16305)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_6ff60e60e0353b1c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\delete`](../../docs/core_catalog/bindings/number.lm2#L17577)

  **Call shape [`bf_delete`](../../docs/core_catalog/bindings/number.lm2#L17577):**

  ```lm2
  number\real\libbf\delete(input_r)
  ```

  **Implementation in header:** [libbf.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-220) · [LMX adapter: number.lm2:17573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17573)

  Source: [libbf.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-220) · [LMX adapter: number.lm2:17573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17573)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_487d280ed8a51e14).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\free`](../../docs/core_catalog/bindings/number.lm2#L16286)

  **Call shape [`bf_free`](../../docs/core_catalog/bindings/number.lm2#L16286):**

  ```lm2
  number\real\libbf\free(input_s input_ptr)
  ```

  **Implementation in header:** [libbf.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-211) · [LMX adapter: number.lm2:16280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16280)

  Source: [libbf.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-211) · [LMX adapter: number.lm2:16280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16280)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a915f313b72729a0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\init`](../../docs/core_catalog/bindings/number.lm2#L16325)

  **Call shape [`bf_init`](../../docs/core_catalog/bindings/number.lm2#L16325):**

  ```lm2
  number\real\libbf\init(input_s input_r)
  ```

  **C implementation:** [libbf.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-202)

  Source: [libbf.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-218) · [LMX adapter: number.lm2:16319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16319)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_7f930b09ea096b4e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\malloc`](../../docs/core_catalog/bindings/number.lm2#L16410)

  'size' must be != 0

  **Call shape [`bf_malloc`](../../docs/core_catalog/bindings/number.lm2#L16410):**

  ```lm2
  number\real\libbf\malloc(input_s input_size)
  ```

  **Implementation in header:** [libbf.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-206) · [LMX adapter: number.lm2:16402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16402)

  Source: [libbf.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-205) · [LMX adapter: number.lm2:16402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16402) · [libbf.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-206) · [LMX adapter: number.lm2:16402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16402)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_a9cb5a4804cd5372).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\memcpy`](../../docs/core_catalog/bindings/number.lm2#L16611)

  **Call shape [`bf_memcpy`](../../docs/core_catalog/bindings/number.lm2#L16611):**

  ```lm2
  number\real\libbf\memcpy(input_r input_a)
  ```

  **Implementation in header:** [libbf.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-249) · [LMX adapter: number.lm2:16605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16605)

  Source: [libbf.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-249) · [LMX adapter: number.lm2:16605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16605)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_016aac46c700d1ac).

  **Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\move`](../../docs/core_catalog/bindings/number.lm2#L17598)

  equivalent to bf_set(r, a); bf_delete(a)

  **Call shape [`bf_move`](../../docs/core_catalog/bindings/number.lm2#L17598):**

  ```lm2
  number\real\libbf\move(input_r input_a)
  ```

  **C implementation:** [libbf.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-318)

  Source: [libbf.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-317) · [libbf.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-260) · [LMX adapter: number.lm2:17591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17591)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_adc5f17dcd68908d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\realloc`](../../docs/core_catalog/bindings/number.lm2#L16300)

  **Call shape [`bf_realloc`](../../docs/core_catalog/bindings/number.lm2#L16300):**

  ```lm2
  number\real\libbf\realloc(input_s input_ptr input_size)
  ```

  **Implementation in header:** [libbf.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-200) · [LMX adapter: number.lm2:16291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16291)

  Source: [libbf.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-200) · [LMX adapter: number.lm2:16291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16291)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_de97c4bb9a40f8dc).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\resize`](../../docs/core_catalog/bindings/number.lm2#L16499)

  return 0 if OK, -1 if alloc error

  **Call shape [`bf_resize`](../../docs/core_catalog/bindings/number.lm2#L16499):**

  ```lm2
  number\real\libbf\resize(input_r input_len)
  ```

  <a id="worked-capi_0817dbcfc406c738"></a>
  **LMX example · `bf_resize`**

  Compare the result of `resize` with a reference value `expected` of the same type.

  ```lm2
  int: observed := number\real\libbf\resize(r len)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [libbf.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-212)

  Source: [libbf.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.c&lang=en#line-211) · [libbf.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-384) · [LMX adapter: number.lm2:16491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16491)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_0817dbcfc406c738).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_delete`](../../docs/core_catalog/bindings/number.lm2#L17607)

  **Call shape [`bfdec_delete`](../../docs/core_catalog/bindings/number.lm2#L17607):**

  ```lm2
  number\real\libbf\bfdec_delete(input_r)
  ```

  **Implementation in header:** [libbf.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-422) · [LMX adapter: number.lm2:17603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17603)

  Source: [libbf.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-422) · [LMX adapter: number.lm2:17603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17603)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_cf1e4849947b38bf).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_init`](../../docs/core_catalog/bindings/number.lm2#L16337)

  decimal floating point

  **Call shape [`bfdec_init`](../../docs/core_catalog/bindings/number.lm2#L16337):**

  ```lm2
  number\real\libbf\bfdec_init(input_s input_r)
  ```

  **Implementation in header:** [libbf.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-418) · [LMX adapter: number.lm2:16330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16330)

  Source: [libbf.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-416) · [LMX adapter: number.lm2:16330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16330) · [libbf.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-418) · [LMX adapter: number.lm2:16330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-16330)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_260405adae2be8c3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_memcpy`](../../docs/core_catalog/bindings/number.lm2#L17122)

  **Call shape [`bfdec_memcpy`](../../docs/core_catalog/bindings/number.lm2#L17122):**

  ```lm2
  number\real\libbf\bfdec_memcpy(input_r input_a)
  ```

  **Implementation in header:** [libbf.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-447) · [LMX adapter: number.lm2:17116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17116)

  Source: [libbf.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-447) · [LMX adapter: number.lm2:17116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17116)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_cc9862ef86beeb78).

  **Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_move`](../../docs/core_catalog/bindings/number.lm2#L17627)

  **Call shape [`bfdec_move`](../../docs/core_catalog/bindings/number.lm2#L17627):**

  ```lm2
  number\real\libbf\bfdec_move(input_r input_a)
  ```

  **Implementation in header:** [libbf.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-471) · [LMX adapter: number.lm2:17621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17621)

  Source: [libbf.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-471) · [LMX adapter: number.lm2:17621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17621)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_479c50cc8742a857).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\bfdec_resize`](../../docs/core_catalog/bindings/number.lm2#L17031)

  **Call shape [`bfdec_resize`](../../docs/core_catalog/bindings/number.lm2#L17031):**

  ```lm2
  number\real\libbf\bfdec_resize(input_r input_len)
  ```

  **Implementation in header:** [libbf.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-531) · [LMX adapter: number.lm2:17024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17024)

  Source: [libbf.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibbf%2Flibbf.h&lang=en#line-531) · [LMX adapter: number.lm2:17024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-17024)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libbf.md#method-capi_420dd0ba183f77a4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Author's source: libbf](https://bellard.org/libbf/)

- [`number\real\mpf_clear`](../../docs/core_catalog/bindings/number.lm2#L18309)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_clear`](../../docs/core_catalog/bindings/number.lm2#L18309):**

  ```lm2
  number\real\libtomfloat\mpf_clear(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_clear.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear.c&lang=en#line-15)

  Source: [mpf_clear.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear.c&lang=en#line-1) · [tomfloat.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-27) · [LMX adapter: number.lm2:18304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18304)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_20240fc501ba4d4f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:27 (libtomfloat: mpf_clear)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-27) · [LMX adapter: number.lm2:18304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18304)

- [`number\real\mpf_clear_multi`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_2f1b4a09677d8ef8)

  **Call form `mpf_clear_multi`:** variadic arguments require a finite typed specialization

  **C implementation:** [mpf_clear_multi.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear_multi.c&lang=en#line-16)

  Source: [tomfloat.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-30) · [LMX description: numeric_extra_libtomfloat.lmx:50](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-50)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_2f1b4a09677d8ef8).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:30 (libtomfloat: mpf_clear_multi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-30) · [LMX description: numeric_extra_libtomfloat.lmx:50](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-50)

- [`number\real\mpf_copy`](../../docs/core_catalog/bindings/number.lm2#L18509)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_copy`](../../docs/core_catalog/bindings/number.lm2#L18509):**

  ```lm2
  number\real\libtomfloat\mpf_copy(input_src input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_copy.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_copy.c&lang=en#line-15)

  Source: [mpf_copy.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_copy.c&lang=en#line-1) · [tomfloat.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-34) · [LMX adapter: number.lm2:18501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18501)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_2f421e9a36dd92d9).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:34 (libtomfloat: mpf_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-34) · [LMX adapter: number.lm2:18501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18501)

- [`number\real\mpf_exch`](../../docs/core_catalog/bindings/number.lm2#L18451)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_exch`](../../docs/core_catalog/bindings/number.lm2#L18451):**

  ```lm2
  number\real\libtomfloat\mpf_exch(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_exch.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exch.c&lang=en#line-15)

  Source: [mpf_exch.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exch.c&lang=en#line-1) · [tomfloat.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-35) · [LMX adapter: number.lm2:18444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18444)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_8c46b35b56ad2f9b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:35 (libtomfloat: mpf_exch)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-35) · [LMX adapter: number.lm2:18444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18444)

- [`number\real\mpf_init`](../../docs/core_catalog/bindings/number.lm2#L18093)

  initializers

  **Call shape [`mpf_init`](../../docs/core_catalog/bindings/number.lm2#L18093):**

  ```lm2
  number\real\libtomfloat\mpf_init(input_a input_radix)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat, multiple-precision floating-point library

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_init.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init.c&lang=en#line-15)

  Source: [mpf_init.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init.c&lang=en#line-1) · [tomfloat.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-25) · [LMX adapter: number.lm2:18085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18085)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_8e03711a1c8704c5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:26 (libtomfloat: mpf_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-26) · [LMX adapter: number.lm2:18085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18085)

- [`number\real\mpf_init_copy`](../../docs/core_catalog/bindings/number.lm2#L18377)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_init_copy`](../../docs/core_catalog/bindings/number.lm2#L18377):**

  ```lm2
  number\real\libtomfloat\mpf_init_copy(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_init_copy.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_copy.c&lang=en#line-15)

  Source: [mpf_init_copy.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_copy.c&lang=en#line-1) · [tomfloat.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-32) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_7311b870ffdbb78e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:32 (libtomfloat: mpf_init_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-32) · [LMX adapter: number.lm2:18313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

- [`number\real\mpf_init_multi`](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_b27014a0c9682c7b)

  **Call form `mpf_init_multi`:** variadic arguments require a finite typed specialization

  **C implementation:** [mpf_init_multi.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_multi.c&lang=en#line-16)

  Source: [tomfloat.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-29) · [LMX description: numeric_extra_libtomfloat.lmx:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_b27014a0c9682c7b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:29 (libtomfloat: mpf_init_multi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-29) · [LMX description: numeric_extra_libtomfloat.lmx:79](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-79)

- [`number\real\mpf_iterations`](../../docs/core_catalog/bindings/number.lm2#L18294)

  LibTomFloat, multiple-precision floating-point library

  **Call shape [`mpf_iterations`](../../docs/core_catalog/bindings/number.lm2#L18294):**

  ```lm2
  number\real\libtomfloat\mpf_iterations(input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LibTomFloat is a library that provides multiple-precision
  floating-point artihmetic as well as trigonometric functionality.

  This library requires the public domain LibTomMath to be installed.

  This library is free for all purposes without any express
  gurantee it works

  Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

  </details>

  **C implementation:** [mpf_iterations.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_iterations.c&lang=en#line-15)

  Source: [mpf_iterations.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_iterations.c&lang=en#line-1) · [tomfloat.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-40) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libtomfloat.md#method-capi_582d2cacdc5ad7c3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:40 (libtomfloat: mpf_iterations)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-40) · [LMX adapter: number.lm2:18210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

[All operator groups](../operators.en.md)
