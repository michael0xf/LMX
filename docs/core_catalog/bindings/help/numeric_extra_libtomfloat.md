# numeric_extra:libtomfloat — method reference

Pinned source version: `0.02 / e7812b59bbe1`. License: Public Domain OR WTFPL-2.0 (upstream dual license).

<a id="example"></a>
## LMX example · `mpf_cmp`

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

[`mpf_cmp`](#method-capi_48095c3c0ba9665c)

## Practical examples

- [An increment at extended precision](#scenario-more_science_extended_precision_increment)

## Function examples

[`mpf_abs`](#worked-capi_87cafad4034d4a0a) · [`mpf_const_0`](#worked-capi_f730f5dac6fc7c4d) · [`mpf_cos`](#worked-capi_d5aa6643b3cc0f87) · [`mpf_ln`](#worked-capi_69c7250e3bd01b34)

[`mpf_normalize`](#worked-capi_84d532432567cdf5)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_87cafad4034d4a0a"></a>
## `mpf_abs`

sign operators

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_abs ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_abs`](../number.lm2#L18321):**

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

**C implementation:** [mpf_abs.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_abs.c&lang=en#line-15)

Source: [mpf_abs.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_abs.c&lang=en#line-1) · [tomfloat.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-62) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313) · [tomfloat.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-63) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:63 (libtomfloat: mpf_abs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-63) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_688b08b1817f98c5"></a>
## `mpf_acos`

b = acos(a)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_acos ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_acos`](../number.lm2#L18328):**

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

**C implementation:** [mpf_acos.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_acos.c&lang=en#line-15)

Source: [mpf_acos.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_acos.c&lang=en#line-1) · [tomfloat.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-97) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:97 (libtomfloat: mpf_acos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-97) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_ffcea5ccf6129986"></a>
## `mpf_add`

c = a + b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `c` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_add ( mp_float * a , mp_float * b , mp_float * c )
```

**Native result:** `int`.

**Call shape [`mpf_add`](../number.lm2#L18465):**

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

**C implementation:** [mpf_add.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add.c&lang=en#line-15)

Source: [mpf_add.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add.c&lang=en#line-1) · [tomfloat.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-69) · [LMX adapter: number.lm2:18455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:69 (libtomfloat: mpf_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-69) · [LMX adapter: number.lm2:18455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_extended_precision_increment.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_extended_precision_increment.lm3&lang=en&ref=main#line-1)


<a id="method-capi_f44fa6912feb2c9e"></a>
## `mpf_add_d`

c = a + b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `long` | Native integer addend to the multiprecision floating-point value. † |
| `c` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_add_d ( mp_float * a , long b , mp_float * c )
```

**Native result:** `int`.

**Call shape [`mpf_add_d`](../number.lm2#L18161):**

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

**C implementation:** [mpf_add_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add_d.c&lang=en#line-15)

Source: [mpf_add_d.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add_d.c&lang=en#line-1) · [tomfloat.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-75) · [LMX adapter: number.lm2:18151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:75 (libtomfloat: mpf_add_d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-75) · [LMX adapter: number.lm2:18151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)


<a id="method-capi_e70f465842658115"></a>
## `mpf_asin`

b = asin(a)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_asin ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_asin`](../number.lm2#L18335):**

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

**C implementation:** [mpf_asin.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_asin.c&lang=en#line-15)

Source: [mpf_asin.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_asin.c&lang=en#line-1) · [tomfloat.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-98) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:98 (libtomfloat: mpf_asin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-98) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_fc987d7507330bc2"></a>
## `mpf_atan`

b = atan(a)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_atan ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_atan`](../number.lm2#L18342):**

```lm2
number\real\libtomfloat\mpf_atan(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

y = y - (tan(y) - x)/(tan(y+0.1)-tan(x))

</details>

**C implementation:** [mpf_atan.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_atan.c&lang=en#line-17)

Source: [mpf_atan.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_atan.c&lang=en#line-15) · [tomfloat.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-99) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:99 (libtomfloat: mpf_atan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-99) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_20240fc501ba4d4f"></a>
## `mpf_clear`

LibTomFloat, multiple-precision floating-point library

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

```c
void mpf_clear ( mp_float * a )
```

**Native result:** `void`.

**Call shape [`mpf_clear`](../number.lm2#L18309):**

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

**C implementation:** [mpf_clear.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear.c&lang=en#line-15)

Source: [mpf_clear.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear.c&lang=en#line-1) · [tomfloat.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-27) · [LMX adapter: number.lm2:18304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18304)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:27 (libtomfloat: mpf_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-27) · [LMX adapter: number.lm2:18304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18304)


<a id="method-capi_2f1b4a09677d8ef8"></a>
## `mpf_clear_multi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
void mpf_clear_multi ( mp_float * a , ... )
```

**Native result:** `void`.

**Call form `mpf_clear_multi`:** variadic arguments require a finite typed specialization

**C implementation:** [mpf_clear_multi.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear_multi.c&lang=en#line-16)

Source: [tomfloat.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-30) · [LMX description: numeric_extra_libtomfloat.lmx:50](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-50)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:30 (libtomfloat: mpf_clear_multi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-30) · [LMX description: numeric_extra_libtomfloat.lmx:50](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-50)


<a id="method-capi_48095c3c0ba9665c"></a>
## `mpf_cmp`

compares

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_cmp ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_cmp`](../number.lm2#L18349):**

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

**C implementation:** [mpf_cmp.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp.c&lang=en#line-15)

Source: [mpf_cmp.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp.c&lang=en#line-1) · [tomfloat.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-80) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313) · [tomfloat.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-81) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:81 (libtomfloat: mpf_cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-81) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_2f9408b56a46ad38"></a>
## `mpf_cmp_d`

LibTomFloat, multiple-precision floating-point library

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `long` | Native integer against which the floating-point value is compared. † |
| `res` | `@int` | Destination for the comparison ordering result. † |

**LMX result type:** `int`.

```c
int mpf_cmp_d ( mp_float * a , long b , int * res )
```

**Native result:** `int`.

**Call shape [`mpf_cmp_d`](../number.lm2#L18146):**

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

**C implementation:** [mpf_cmp_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp_d.c&lang=en#line-15)

Source: [mpf_cmp_d.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp_d.c&lang=en#line-1) · [tomfloat.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-82) · [LMX adapter: number.lm2:18136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18136)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:82 (libtomfloat: mpf_cmp_d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-82) · [LMX adapter: number.lm2:18136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18136)


<a id="method-capi_f730f5dac6fc7c4d"></a>
## `mpf_const_0`

constants

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_0 ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_const_0`](../number.lm2#L18216):**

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

**C implementation:** [mpf_const_0.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_0.c&lang=en#line-16)

Source: [mpf_const_0.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_0.c&lang=en#line-15) · [tomfloat.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-42) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210) · [tomfloat.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-43) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:43 (libtomfloat: mpf_const_0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-43) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_98ca656df55090da"></a>
## `mpf_const_1pi`

1/Pi

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_1pi ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_const_1pi`](../number.lm2#L18222):**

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

**C implementation:** [mpf_const_1pi.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1pi.c&lang=en#line-15)

Source: [mpf_const_1pi.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1pi.c&lang=en#line-1) · [tomfloat.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-56) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:56 (libtomfloat: mpf_const_1pi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-56) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_7b0ed449f1d4ffcc"></a>
## `mpf_const_1r2`

1/sqrt(2)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_1r2 ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_const_1r2`](../number.lm2#L18228):**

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

**C implementation:** [mpf_const_1r2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1r2.c&lang=en#line-15)

Source: [mpf_const_1r2.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1r2.c&lang=en#line-1) · [tomfloat.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-60) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:60 (libtomfloat: mpf_const_1r2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-60) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_7aa952d7cb6ac57f"></a>
## `mpf_const_2pi`

2/Pi

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_2pi ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_const_2pi`](../number.lm2#L18234):**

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

**C implementation:** [mpf_const_2pi.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2pi.c&lang=en#line-15)

Source: [mpf_const_2pi.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2pi.c&lang=en#line-1) · [tomfloat.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-57) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:57 (libtomfloat: mpf_const_2pi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-57) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_c333f3df8b97b454"></a>
## `mpf_const_2rpi`

2/sqrt(Pi)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_2rpi ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_const_2rpi`](../number.lm2#L18240):**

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

**C implementation:** [mpf_const_2rpi.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2rpi.c&lang=en#line-15)

Source: [mpf_const_2rpi.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2rpi.c&lang=en#line-1) · [tomfloat.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-58) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:58 (libtomfloat: mpf_const_2rpi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-58) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_18a254230cc03683"></a>
## `mpf_const_d`

valid d

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `d` | `long` | Native integer constant to represent in the multiprecision format. † |

**LMX result type:** `int`.

```c
int mpf_const_d ( mp_float * a , long d )
```

**Native result:** `int`.

**Call shape [`mpf_const_d`](../number.lm2#L18131):**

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

**C implementation:** [mpf_const_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_d.c&lang=en#line-15)

Source: [mpf_const_d.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_d.c&lang=en#line-1) · [tomfloat.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-44) · [LMX adapter: number.lm2:18123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18123)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:44 (libtomfloat: mpf_const_d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-44) · [LMX adapter: number.lm2:18123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18123)


<a id="method-capi_a9c26559e130ddba"></a>
## `mpf_const_e`

math constants as they appear in math.h

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_e ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_const_e`](../number.lm2#L18246):**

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

**C implementation:** [mpf_const_e.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_e.c&lang=en#line-15)

Source: [mpf_const_e.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_e.c&lang=en#line-1) · [tomfloat.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-48) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210) · [tomfloat.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-49) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:49 (libtomfloat: mpf_const_e)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-49) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_d4cf5f51443d88f1"></a>
## `mpf_const_l10e`

log_10 e

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_l10e ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_const_l10e`](../number.lm2#L18252):**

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

**C implementation:** [mpf_const_l10e.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l10e.c&lang=en#line-15)

Source: [mpf_const_l10e.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l10e.c&lang=en#line-1) · [tomfloat.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-51) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:51 (libtomfloat: mpf_const_l10e)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-51) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_02d37ba18de7d7bc"></a>
## `mpf_const_l2e`

log_2 e

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_l2e ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_const_l2e`](../number.lm2#L18258):**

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

**C implementation:** [mpf_const_l2e.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l2e.c&lang=en#line-15)

Source: [mpf_const_l2e.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l2e.c&lang=en#line-1) · [tomfloat.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-50) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:50 (libtomfloat: mpf_const_l2e)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-50) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_007bc709b0f5f8a4"></a>
## `mpf_const_le2`

log_e 2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_le2 ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_const_le2`](../number.lm2#L18264):**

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

**C implementation:** [mpf_const_le2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_le2.c&lang=en#line-15)

Source: [mpf_const_le2.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_le2.c&lang=en#line-1) · [tomfloat.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-52) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:52 (libtomfloat: mpf_const_le2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-52) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_3fbe6e72764f71ef"></a>
## `mpf_const_ln_d`

a = ln(b)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `long` | Integer whose natural logarithm is constructed. † |

**LMX result type:** `int`.

```c
int mpf_const_ln_d ( mp_float * a , long b )
```

**Native result:** `int`.

**Call shape [`mpf_const_ln_d`](../number.lm2#L18112):**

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

**C implementation:** [mpf_const_ln_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_ln_d.c&lang=en#line-15)

Source: [mpf_const_ln_d.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_ln_d.c&lang=en#line-1) · [tomfloat.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-45) · [LMX adapter: number.lm2:18104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18104)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:45 (libtomfloat: mpf_const_ln_d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-45) · [LMX adapter: number.lm2:18104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18104)


<a id="method-capi_84bae14db7413476"></a>
## `mpf_const_pi`

Pi

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_pi ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_const_pi`](../number.lm2#L18270):**

```lm2
number\real\libtomfloat\mpf_const_pi(input_a)
```

<details>
<summary>Details from the library documentation</summary>

Pi = 4arctan(1)

</details>

**C implementation:** [mpf_const_pi.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi.c&lang=en#line-17)

Source: [mpf_const_pi.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi.c&lang=en#line-16) · [tomfloat.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-53) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:53 (libtomfloat: mpf_const_pi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-53) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_e8c0c280fa256be8"></a>
## `mpf_const_pi2`

Pi/2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_pi2 ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_const_pi2`](../number.lm2#L18276):**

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

**C implementation:** [mpf_const_pi2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi2.c&lang=en#line-15)

Source: [mpf_const_pi2.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi2.c&lang=en#line-1) · [tomfloat.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-54) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:54 (libtomfloat: mpf_const_pi2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-54) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_375b1c9ba8112b5c"></a>
## `mpf_const_pi4`

Pi/4

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_pi4 ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_const_pi4`](../number.lm2#L18282):**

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

**C implementation:** [mpf_const_pi4.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi4.c&lang=en#line-15)

Source: [mpf_const_pi4.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi4.c&lang=en#line-1) · [tomfloat.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-55) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:55 (libtomfloat: mpf_const_pi4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-55) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_8a841622c7c8fd55"></a>
## `mpf_const_r2`

sqrt(2)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_r2 ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_const_r2`](../number.lm2#L18288):**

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

**C implementation:** [mpf_const_r2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_r2.c&lang=en#line-15)

Source: [mpf_const_r2.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_r2.c&lang=en#line-1) · [tomfloat.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-59) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:59 (libtomfloat: mpf_const_r2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-59) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_fc0c8b3f89779159"></a>
## `mpf_const_sqrt_d`

a = sqrt(b);

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `long` | Integer whose square root is constructed. † |

**LMX result type:** `int`.

```c
int mpf_const_sqrt_d ( mp_float * a , long b )
```

**Native result:** `int`.

**Call shape [`mpf_const_sqrt_d`](../number.lm2#L18119):**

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

**C implementation:** [mpf_const_sqrt_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_sqrt_d.c&lang=en#line-15)

Source: [mpf_const_sqrt_d.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_sqrt_d.c&lang=en#line-1) · [tomfloat.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-46) · [LMX adapter: number.lm2:18104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18104)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:46 (libtomfloat: mpf_const_sqrt_d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-46) · [LMX adapter: number.lm2:18104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18104)


<a id="method-capi_2f421e9a36dd92d9"></a>
## `mpf_copy`

LibTomFloat, multiple-precision floating-point library

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `dest` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_copy ( mp_float * src , mp_float * dest )
```

**Native result:** `int`.

**Call shape [`mpf_copy`](../number.lm2#L18509):**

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

**C implementation:** [mpf_copy.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_copy.c&lang=en#line-15)

Source: [mpf_copy.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_copy.c&lang=en#line-1) · [tomfloat.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-34) · [LMX adapter: number.lm2:18501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18501)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:34 (libtomfloat: mpf_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-34) · [LMX adapter: number.lm2:18501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18501)


<a id="method-capi_d5aa6643b3cc0f87"></a>
## `mpf_cos`

Trig

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_cos ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_cos`](../number.lm2#L18356):**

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

**C implementation:** [mpf_cos.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cos.c&lang=en#line-16)

Source: [mpf_cos.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cos.c&lang=en#line-15) · [tomfloat.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-93) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313) · [tomfloat.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-94) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:94 (libtomfloat: mpf_cos)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-94) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_03ccb17d61954630"></a>
## `mpf_div`

c = a / b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `c` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_div ( mp_float * a , mp_float * b , mp_float * c )
```

**Native result:** `int`.

**Call shape [`mpf_div`](../number.lm2#L18473):**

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

**C implementation:** [mpf_div.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div.c&lang=en#line-15)

Source: [mpf_div.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div.c&lang=en#line-1) · [tomfloat.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-72) · [LMX adapter: number.lm2:18455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:72 (libtomfloat: mpf_div)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-72) · [LMX adapter: number.lm2:18455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)


<a id="method-capi_0aa63fe908b6a181"></a>
## `mpf_div_2`

b = a/2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_div_2 ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_div_2`](../number.lm2#L18363):**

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

**C implementation:** [mpf_div_2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_2.c&lang=en#line-15)

Source: [mpf_div_2.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_2.c&lang=en#line-1) · [tomfloat.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-68) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:68 (libtomfloat: mpf_div_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-68) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_2744afd3163b7aa4"></a>
## `mpf_div_d`

c = a / b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `long` | Native integer divisor. † |
| `c` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_div_d ( mp_float * a , long b , mp_float * c )
```

**Native result:** `int`.

**Call shape [`mpf_div_d`](../number.lm2#L18169):**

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

**C implementation:** [mpf_div_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_d.c&lang=en#line-15)

Source: [mpf_div_d.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_d.c&lang=en#line-1) · [tomfloat.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-78) · [LMX adapter: number.lm2:18151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:78 (libtomfloat: mpf_div_d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-78) · [LMX adapter: number.lm2:18151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)


<a id="method-capi_8c46b35b56ad2f9b"></a>
## `mpf_exch`

LibTomFloat, multiple-precision floating-point library

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

```c
void mpf_exch ( mp_float * a , mp_float * b )
```

**Native result:** `void`.

**Call shape [`mpf_exch`](../number.lm2#L18451):**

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

**C implementation:** [mpf_exch.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exch.c&lang=en#line-15)

Source: [mpf_exch.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exch.c&lang=en#line-1) · [tomfloat.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-35) · [LMX adapter: number.lm2:18444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18444)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:35 (libtomfloat: mpf_exch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-35) · [LMX adapter: number.lm2:18444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18444)


<a id="method-capi_8cd3d17e7e95bc52"></a>
## `mpf_exp`

Algebra

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_exp ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_exp`](../number.lm2#L18370):**

```lm2
number\real\libtomfloat\mpf_exp(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

compute b = e^a using e^x == \sum_{n=0}^{\infty} {1 \over n!}x^n

</details>

**C implementation:** [mpf_exp.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exp.c&lang=en#line-17)

Source: [mpf_exp.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exp.c&lang=en#line-16) · [tomfloat.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-85) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313) · [tomfloat.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-86) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:86 (libtomfloat: mpf_exp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-86) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_5abf8394302bb334"></a>
## `mpf_from_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `radix` | `mp_digit` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `int`.

```c
int mpf_from_string ( mp_float * a , const char * str , mp_digit radix )
```

**Native result:** `int`.

**Call form `mpf_from_string`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [tomfloat.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-103) · [LMX description: numeric_extra_libtomfloat.lmx:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-76)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:103 (libtomfloat: mpf_from_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-103) · [LMX description: numeric_extra_libtomfloat.lmx:76](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-76)


<a id="method-capi_8e03711a1c8704c5"></a>
## `mpf_init`

initializers

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `radix` | `long` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `int`.

```c
int mpf_init ( mp_float * a , long radix )
```

**Native result:** `int`.

**Call shape [`mpf_init`](../number.lm2#L18093):**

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

**C implementation:** [mpf_init.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init.c&lang=en#line-15)

Source: [mpf_init.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init.c&lang=en#line-1) · [tomfloat.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-25) · [LMX adapter: number.lm2:18085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18085) · [tomfloat.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-26) · [LMX adapter: number.lm2:18085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18085)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:26 (libtomfloat: mpf_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-26) · [LMX adapter: number.lm2:18085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18085)


<a id="method-capi_7311b870ffdbb78e"></a>
## `mpf_init_copy`

LibTomFloat, multiple-precision floating-point library

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_init_copy ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_init_copy`](../number.lm2#L18377):**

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

**C implementation:** [mpf_init_copy.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_copy.c&lang=en#line-15)

Source: [mpf_init_copy.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_copy.c&lang=en#line-1) · [tomfloat.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-32) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:32 (libtomfloat: mpf_init_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-32) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_b27014a0c9682c7b"></a>
## `mpf_init_multi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `radix` | `long` | Numeral-system base used for numeric conversion. † |
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
int mpf_init_multi ( long radix , mp_float * a , ... )
```

**Native result:** `int`.

**Call form `mpf_init_multi`:** variadic arguments require a finite typed specialization

**C implementation:** [mpf_init_multi.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_multi.c&lang=en#line-16)

Source: [tomfloat.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-29) · [LMX description: numeric_extra_libtomfloat.lmx:79](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-79)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:29 (libtomfloat: mpf_init_multi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-29) · [LMX description: numeric_extra_libtomfloat.lmx:79](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-79)


<a id="method-capi_19dc811c7ef17da6"></a>
## `mpf_inv`

b = 1/a

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_inv ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_inv`](../number.lm2#L18384):**

```lm2
number\real\libtomfloat\mpf_inv(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

compute 1/x by (1/sqrt(x))^2

</details>

**C implementation:** [mpf_inv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_inv.c&lang=en#line-16)

Source: [mpf_inv.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_inv.c&lang=en#line-15) · [tomfloat.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-90) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:90 (libtomfloat: mpf_inv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-90) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_afce5d2174c7764a"></a>
## `mpf_invsqrt`

b = 1/sqrt(a)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_invsqrt ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_invsqrt`](../number.lm2#L18391):**

```lm2
number\real\libtomfloat\mpf_invsqrt(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

using newtons method we have 1/sqrt(x) = Y_{n+1} = y_n * ((3 - xy^2_n)/2)

</details>

**C implementation:** [mpf_invsqrt.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_invsqrt.c&lang=en#line-16)

Source: [mpf_invsqrt.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_invsqrt.c&lang=en#line-15) · [tomfloat.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-89) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:89 (libtomfloat: mpf_invsqrt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-89) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_582d2cacdc5ad7c3"></a>
## `mpf_iterations`

LibTomFloat, multiple-precision floating-point library

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_iterations ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_iterations`](../number.lm2#L18294):**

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

**C implementation:** [mpf_iterations.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_iterations.c&lang=en#line-15)

Source: [mpf_iterations.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_iterations.c&lang=en#line-1) · [tomfloat.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-40) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:40 (libtomfloat: mpf_iterations)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-40) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_69c7250e3bd01b34"></a>
## `mpf_ln`

b = ln a

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_ln ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_ln`](../number.lm2#L18398):**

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

**C implementation:** [mpf_ln.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_ln.c&lang=en#line-22)

Source: [mpf_ln.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_ln.c&lang=en#line-15) · [tomfloat.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-88) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:88 (libtomfloat: mpf_ln)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-88) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_2186c8ebda070eb5"></a>
## `mpf_mul`

c = a * b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `c` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_mul ( mp_float * a , mp_float * b , mp_float * c )
```

**Native result:** `int`.

**Call shape [`mpf_mul`](../number.lm2#L18481):**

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

**C implementation:** [mpf_mul.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul.c&lang=en#line-15)

Source: [mpf_mul.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul.c&lang=en#line-1) · [tomfloat.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-71) · [LMX adapter: number.lm2:18455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:71 (libtomfloat: mpf_mul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-71) · [LMX adapter: number.lm2:18455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)


<a id="method-capi_e6f12c286aebde9a"></a>
## `mpf_mul_2`

basic math

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_mul_2 ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_mul_2`](../number.lm2#L18405):**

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

**C implementation:** [mpf_mul_2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_2.c&lang=en#line-15)

Source: [mpf_mul_2.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_2.c&lang=en#line-1) · [tomfloat.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-66) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313) · [tomfloat.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-67) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:67 (libtomfloat: mpf_mul_2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-67) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_e6c67d24cd0d5706"></a>
## `mpf_mul_d`

c = a * b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `long` | Native integer multiplier. † |
| `c` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_mul_d ( mp_float * a , long b , mp_float * c )
```

**Native result:** `int`.

**Call shape [`mpf_mul_d`](../number.lm2#L18177):**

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

**C implementation:** [mpf_mul_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_d.c&lang=en#line-15)

Source: [mpf_mul_d.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_d.c&lang=en#line-1) · [tomfloat.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-77) · [LMX adapter: number.lm2:18151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:77 (libtomfloat: mpf_mul_d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-77) · [LMX adapter: number.lm2:18151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)


<a id="method-capi_9df98605170586f7"></a>
## `mpf_neg`

negation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_neg ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_neg`](../number.lm2#L18412):**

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

**C implementation:** [mpf_neg.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_neg.c&lang=en#line-15)

Source: [mpf_neg.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_neg.c&lang=en#line-1) · [tomfloat.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-64) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:64 (libtomfloat: mpf_neg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-64) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_84d532432567cdf5"></a>
## `mpf_normalize`

maintainers/misc

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_normalize ( mp_float * a )
```

**Native result:** `int`.

**Call shape [`mpf_normalize`](../number.lm2#L18300):**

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

**C implementation:** [mpf_normalize.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize.c&lang=en#line-15)

Source: [mpf_normalize.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize.c&lang=en#line-1) · [tomfloat.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-37) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210) · [tomfloat.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-38) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:38 (libtomfloat: mpf_normalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-38) · [LMX adapter: number.lm2:18210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18210)


<a id="method-capi_936f2bedaf895c87"></a>
## `mpf_normalize_to`

LibTomFloat, multiple-precision floating-point library

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `radix` | `long` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `int`.

```c
int mpf_normalize_to ( mp_float * a , long radix )
```

**Native result:** `int`.

**Call shape [`mpf_normalize_to`](../number.lm2#L18100):**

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

**C implementation:** [mpf_normalize_to.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize_to.c&lang=en#line-15)

Source: [mpf_normalize_to.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize_to.c&lang=en#line-1) · [tomfloat.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-39) · [LMX adapter: number.lm2:18085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18085)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:39 (libtomfloat: mpf_normalize_to)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-39) · [LMX adapter: number.lm2:18085](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18085)


<a id="method-capi_b586c0bbce1f11e6"></a>
## `mpf_pow`

c = a^b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `c` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_pow ( mp_float * a , mp_float * b , mp_float * c )
```

**Native result:** `int`.

**Call shape [`mpf_pow`](../number.lm2#L18489):**

```lm2
number\real\libtomfloat\mpf_pow(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

we have e^x, so why not write a^b as e^(lna * b) ;-) w00t w00t

</details>

**C implementation:** [mpf_pow.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_pow.c&lang=en#line-16)

Source: [mpf_pow.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_pow.c&lang=en#line-15) · [tomfloat.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-87) · [LMX adapter: number.lm2:18455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

**Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:87 (libtomfloat: mpf_pow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-87) · [LMX adapter: number.lm2:18455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)


<a id="method-capi_466d7935555a7392"></a>
## `mpf_sin`

b = sin(a)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_sin ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_sin`](../number.lm2#L18419):**

```lm2
number\real\libtomfloat\mpf_sin(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

using sin x == \sum_{n=0}^{\infty} ((-1)^n/(2n+1)!) * x^(2n+1)

</details>

**C implementation:** [mpf_sin.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sin.c&lang=en#line-16)

Source: [mpf_sin.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sin.c&lang=en#line-15) · [tomfloat.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-95) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:95 (libtomfloat: mpf_sin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-95) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_f6f51896f924bded"></a>
## `mpf_sqr`

b = a^2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_sqr ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_sqr`](../number.lm2#L18426):**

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

**C implementation:** [mpf_sqr.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqr.c&lang=en#line-15)

Source: [mpf_sqr.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqr.c&lang=en#line-1) · [tomfloat.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-73) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:73 (libtomfloat: mpf_sqr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-73) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_82518e7ce3f7f104"></a>
## `mpf_sqrt`

b = sqrt(a)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_sqrt ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_sqrt`](../number.lm2#L18433):**

```lm2
number\real\libtomfloat\mpf_sqrt(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

compute using sqrt(x) = y_{n+1} = 0.5 * (y_{n} + x/y_{n})

</details>

**C implementation:** [mpf_sqrt.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqrt.c&lang=en#line-16)

Source: [mpf_sqrt.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqrt.c&lang=en#line-15) · [tomfloat.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-91) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:91 (libtomfloat: mpf_sqrt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-91) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_12cbe832d8704371"></a>
## `mpf_sub`

c = a - b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `c` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_sub ( mp_float * a , mp_float * b , mp_float * c )
```

**Native result:** `int`.

**Call shape [`mpf_sub`](../number.lm2#L18497):**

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

**C implementation:** [mpf_sub.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub.c&lang=en#line-15)

Source: [mpf_sub.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub.c&lang=en#line-1) · [tomfloat.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-70) · [LMX adapter: number.lm2:18455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:70 (libtomfloat: mpf_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-70) · [LMX adapter: number.lm2:18455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18455)


<a id="method-capi_82f606dc7085092e"></a>
## `mpf_sub_d`

c = a - b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `long` | Native integer subtrahend from the multiprecision floating-point value. † |
| `c` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_sub_d ( mp_float * a , long b , mp_float * c )
```

**Native result:** `int`.

**Call shape [`mpf_sub_d`](../number.lm2#L18185):**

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

**C implementation:** [mpf_sub_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub_d.c&lang=en#line-15)

Source: [mpf_sub_d.c:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub_d.c&lang=en#line-1) · [tomfloat.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-76) · [LMX adapter: number.lm2:18151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:76 (libtomfloat: mpf_sub_d)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-76) · [LMX adapter: number.lm2:18151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18151)


<a id="method-capi_d08816e66a905e52"></a>
## `mpf_tan`

b = tan(a)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_tan ( mp_float * a , mp_float * b )
```

**Native result:** `int`.

**Call shape [`mpf_tan`](../number.lm2#L18440):**

```lm2
number\real\libtomfloat\mpf_tan(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

tan = sin/cos, prolly fix this up later

</details>

**C implementation:** [mpf_tan.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_tan.c&lang=en#line-16)

Source: [mpf_tan.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_tan.c&lang=en#line-15) · [tomfloat.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-96) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)

**Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:96 (libtomfloat: mpf_tan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-96) · [LMX adapter: number.lm2:18313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-18313)


<a id="method-capi_7ddf466f5c2f9226"></a>
## `mpf_to_string`

ASCII <=> mp_float conversions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `radix` | `mp_digit` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `@char`.

```c
char * mpf_to_string ( mp_float * a , mp_digit radix )
```

**Native result:** `char *`.

**Call form `mpf_to_string`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [tomfloat.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-101) · [LMX description: numeric_extra_libtomfloat.lmx:98](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-98) · [tomfloat.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-102) · [LMX description: numeric_extra_libtomfloat.lmx:98](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-98)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [C source: tomfloat.h:102 (libtomfloat: mpf_to_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Ftomfloat.h&lang=en#line-102) · [LMX description: numeric_extra_libtomfloat.lmx:98](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnumeric_extra_libtomfloat.lmx&lang=en#line-98)
