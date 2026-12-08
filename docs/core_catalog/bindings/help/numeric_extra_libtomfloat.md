# numeric_extra:libtomfloat — method reference

Pinned source version: `0.02 / e7812b59bbe1`. License: Public Domain OR WTFPL-2.0 (upstream dual license).

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_87cafad4034d4a0a"></a>
## `mpf_abs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_abs ( mp_float * a , mp_float * b )
```

sign operators

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_abs`](../number.lm2#L18102):**

```lm2
number\real\libtomfloat\mpf_abs(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_abs.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_abs.c&lang=en#line-15)

Source: [mpf_abs.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_abs.c#L1) · [tomfloat.h:62](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L62) · [tomfloat.h:63](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L63)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_abs](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L63)


<a id="method-capi_688b08b1817f98c5"></a>
## `mpf_acos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_acos ( mp_float * a , mp_float * b )
```

b = acos(a)

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_acos`](../number.lm2#L18109):**

```lm2
number\real\libtomfloat\mpf_acos(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_acos.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_acos.c&lang=en#line-15)

Source: [mpf_acos.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_acos.c#L1) · [tomfloat.h:97](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L97)

**Further reading:** [DevDocs: acos (related C operation)](https://devdocs.io/c/numeric/math/acos) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_acos](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L97)


<a id="method-capi_ffcea5ccf6129986"></a>
## `mpf_add`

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

c = a + b

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_add`](../number.lm2#L18246):**

```lm2
number\real\libtomfloat\mpf_add(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_add.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add.c&lang=en#line-15)

Source: [mpf_add.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_add.c#L1) · [tomfloat.h:69](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L69)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_add](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L69)


<a id="method-capi_f44fa6912feb2c9e"></a>
## `mpf_add_d`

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

c = a + b

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_add_d`](../number.lm2#L17942):**

```lm2
number\real\libtomfloat\mpf_add_d(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_add_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_add_d.c&lang=en#line-15)

Source: [mpf_add_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_add_d.c#L1) · [tomfloat.h:75](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L75)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_add_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L75)


<a id="method-capi_e70f465842658115"></a>
## `mpf_asin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_asin ( mp_float * a , mp_float * b )
```

b = asin(a)

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_asin`](../number.lm2#L18116):**

```lm2
number\real\libtomfloat\mpf_asin(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_asin.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_asin.c&lang=en#line-15)

Source: [mpf_asin.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_asin.c#L1) · [tomfloat.h:98](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L98)

**Further reading:** [DevDocs: asin (related C operation)](https://devdocs.io/c/numeric/math/asin) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_asin](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L98)


<a id="method-capi_fc987d7507330bc2"></a>
## `mpf_atan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_atan ( mp_float * a , mp_float * b )
```

b = atan(a)

y = y - (tan(y) - x)/(tan(y+0.1)-tan(x))

**Native result:** `int`.

**Call shape [`mpf_atan`](../number.lm2#L18123):**

```lm2
number\real\libtomfloat\mpf_atan(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_atan.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_atan.c&lang=en#line-17)

Source: [mpf_atan.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_atan.c#L15) · [tomfloat.h:99](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L99)

**Further reading:** [DevDocs: atan (related C operation)](https://devdocs.io/c/numeric/math/atan) · [Wikipedia: Inverse trigonometric functions](https://en.wikipedia.org/wiki/Inverse_trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_atan](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L99)


<a id="method-capi_20240fc501ba4d4f"></a>
## `mpf_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

```c
void mpf_clear ( mp_float * a )
```

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `void`.

**Call shape [`mpf_clear`](../number.lm2#L18090):**

```lm2
number\real\libtomfloat\mpf_clear(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_clear.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_clear.c&lang=en#line-15)

Source: [mpf_clear.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_clear.c#L1) · [tomfloat.h:27](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L27)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_clear](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L27)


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

Source: [tomfloat.h:30](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L30)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_clear_multi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L30)


<a id="method-capi_48095c3c0ba9665c"></a>
## `mpf_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_cmp ( mp_float * a , mp_float * b )
```

compares

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_cmp`](../number.lm2#L18130):**

```lm2
number\real\libtomfloat\mpf_cmp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_cmp.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp.c&lang=en#line-15)

Source: [mpf_cmp.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_cmp.c#L1) · [tomfloat.h:80](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L80) · [tomfloat.h:81](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L81)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_cmp](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L81)


<a id="method-capi_2f9408b56a46ad38"></a>
## `mpf_cmp_d`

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

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_cmp_d`](../number.lm2#L17927):**

```lm2
number\real\libtomfloat\mpf_cmp_d(input_a input_b input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_cmp_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cmp_d.c&lang=en#line-15)

Source: [mpf_cmp_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_cmp_d.c#L1) · [tomfloat.h:82](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L82)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_cmp_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L82)


<a id="method-capi_f730f5dac6fc7c4d"></a>
## `mpf_const_0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_0 ( mp_float * a )
```

constants

zero defined as 0 * 2^1

**Native result:** `int`.

**Call shape [`mpf_const_0`](../number.lm2#L17997):**

```lm2
number\real\libtomfloat\mpf_const_0(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_0.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_0.c&lang=en#line-16)

Source: [mpf_const_0.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_0.c#L15) · [tomfloat.h:42](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L42) · [tomfloat.h:43](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L43)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_0](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L43)


<a id="method-capi_98ca656df55090da"></a>
## `mpf_const_1pi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_1pi ( mp_float * a )
```

1/Pi

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_1pi`](../number.lm2#L18003):**

```lm2
number\real\libtomfloat\mpf_const_1pi(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_1pi.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1pi.c&lang=en#line-15)

Source: [mpf_const_1pi.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_1pi.c#L1) · [tomfloat.h:56](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L56)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_1pi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L56)


<a id="method-capi_7b0ed449f1d4ffcc"></a>
## `mpf_const_1r2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_1r2 ( mp_float * a )
```

1/sqrt(2)

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_1r2`](../number.lm2#L18009):**

```lm2
number\real\libtomfloat\mpf_const_1r2(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_1r2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_1r2.c&lang=en#line-15)

Source: [mpf_const_1r2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_1r2.c#L1) · [tomfloat.h:60](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L60)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_1r2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L60)


<a id="method-capi_7aa952d7cb6ac57f"></a>
## `mpf_const_2pi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_2pi ( mp_float * a )
```

2/Pi

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_2pi`](../number.lm2#L18015):**

```lm2
number\real\libtomfloat\mpf_const_2pi(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_2pi.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2pi.c&lang=en#line-15)

Source: [mpf_const_2pi.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_2pi.c#L1) · [tomfloat.h:57](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L57)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_2pi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L57)


<a id="method-capi_c333f3df8b97b454"></a>
## `mpf_const_2rpi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_2rpi ( mp_float * a )
```

2/sqrt(Pi)

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_2rpi`](../number.lm2#L18021):**

```lm2
number\real\libtomfloat\mpf_const_2rpi(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_2rpi.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_2rpi.c&lang=en#line-15)

Source: [mpf_const_2rpi.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_2rpi.c#L1) · [tomfloat.h:58](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L58)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_2rpi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L58)


<a id="method-capi_18a254230cc03683"></a>
## `mpf_const_d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `d` | `long` | Native integer constant to represent in the multiprecision format. † |

**LMX result type:** `int`.

```c
int mpf_const_d ( mp_float * a , long d )
```

valid d

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_d`](../number.lm2#L17912):**

```lm2
number\real\libtomfloat\mpf_const_d(input_a input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_d.c&lang=en#line-15)

Source: [mpf_const_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_d.c#L1) · [tomfloat.h:44](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L44)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L44)


<a id="method-capi_a9c26559e130ddba"></a>
## `mpf_const_e`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_e ( mp_float * a )
```

math constants as they appear in math.h

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_e`](../number.lm2#L18027):**

```lm2
number\real\libtomfloat\mpf_const_e(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_e.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_e.c&lang=en#line-15)

Source: [mpf_const_e.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_e.c#L1) · [tomfloat.h:48](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L48) · [tomfloat.h:49](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L49)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_e](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L49)


<a id="method-capi_d4cf5f51443d88f1"></a>
## `mpf_const_l10e`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_l10e ( mp_float * a )
```

log_10 e

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_l10e`](../number.lm2#L18033):**

```lm2
number\real\libtomfloat\mpf_const_l10e(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_l10e.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l10e.c&lang=en#line-15)

Source: [mpf_const_l10e.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_l10e.c#L1) · [tomfloat.h:51](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L51)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_l10e](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L51)


<a id="method-capi_02d37ba18de7d7bc"></a>
## `mpf_const_l2e`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_l2e ( mp_float * a )
```

log_2 e

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_l2e`](../number.lm2#L18039):**

```lm2
number\real\libtomfloat\mpf_const_l2e(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_l2e.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_l2e.c&lang=en#line-15)

Source: [mpf_const_l2e.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_l2e.c#L1) · [tomfloat.h:50](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L50)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_l2e](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L50)


<a id="method-capi_007bc709b0f5f8a4"></a>
## `mpf_const_le2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_le2 ( mp_float * a )
```

log_e 2

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_le2`](../number.lm2#L18045):**

```lm2
number\real\libtomfloat\mpf_const_le2(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_le2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_le2.c&lang=en#line-15)

Source: [mpf_const_le2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_le2.c#L1) · [tomfloat.h:52](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L52)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_le2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L52)


<a id="method-capi_3fbe6e72764f71ef"></a>
## `mpf_const_ln_d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `long` | Integer whose natural logarithm is constructed. † |

**LMX result type:** `int`.

```c
int mpf_const_ln_d ( mp_float * a , long b )
```

a = ln(b)

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_ln_d`](../number.lm2#L17893):**

```lm2
number\real\libtomfloat\mpf_const_ln_d(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_ln_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_ln_d.c&lang=en#line-15)

Source: [mpf_const_ln_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_ln_d.c#L1) · [tomfloat.h:45](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L45)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_ln_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L45)


<a id="method-capi_84bae14db7413476"></a>
## `mpf_const_pi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_pi ( mp_float * a )
```

Pi

Pi = 4arctan(1)

**Native result:** `int`.

**Call shape [`mpf_const_pi`](../number.lm2#L18051):**

```lm2
number\real\libtomfloat\mpf_const_pi(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_pi.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi.c&lang=en#line-17)

Source: [mpf_const_pi.c:16](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_pi.c#L16) · [tomfloat.h:53](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L53)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_pi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L53)


<a id="method-capi_e8c0c280fa256be8"></a>
## `mpf_const_pi2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_pi2 ( mp_float * a )
```

Pi/2

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_pi2`](../number.lm2#L18057):**

```lm2
number\real\libtomfloat\mpf_const_pi2(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_pi2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi2.c&lang=en#line-15)

Source: [mpf_const_pi2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_pi2.c#L1) · [tomfloat.h:54](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L54)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_pi2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L54)


<a id="method-capi_375b1c9ba8112b5c"></a>
## `mpf_const_pi4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_pi4 ( mp_float * a )
```

Pi/4

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_pi4`](../number.lm2#L18063):**

```lm2
number\real\libtomfloat\mpf_const_pi4(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_pi4.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_pi4.c&lang=en#line-15)

Source: [mpf_const_pi4.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_pi4.c#L1) · [tomfloat.h:55](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L55)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_pi4](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L55)


<a id="method-capi_8a841622c7c8fd55"></a>
## `mpf_const_r2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_const_r2 ( mp_float * a )
```

sqrt(2)

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_r2`](../number.lm2#L18069):**

```lm2
number\real\libtomfloat\mpf_const_r2(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_r2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_r2.c&lang=en#line-15)

Source: [mpf_const_r2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_r2.c#L1) · [tomfloat.h:59](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L59)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_r2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L59)


<a id="method-capi_fc0c8b3f89779159"></a>
## `mpf_const_sqrt_d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `long` | Integer whose square root is constructed. † |

**LMX result type:** `int`.

```c
int mpf_const_sqrt_d ( mp_float * a , long b )
```

a = sqrt(b);

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_const_sqrt_d`](../number.lm2#L17900):**

```lm2
number\real\libtomfloat\mpf_const_sqrt_d(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_const_sqrt_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_const_sqrt_d.c&lang=en#line-15)

Source: [mpf_const_sqrt_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_sqrt_d.c#L1) · [tomfloat.h:46](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L46)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_const_sqrt_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L46)


<a id="method-capi_2f421e9a36dd92d9"></a>
## `mpf_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `dest` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_copy ( mp_float * src , mp_float * dest )
```

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_copy`](../number.lm2#L18290):**

```lm2
number\real\libtomfloat\mpf_copy(input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_copy.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_copy.c&lang=en#line-15)

Source: [mpf_copy.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_copy.c#L1) · [tomfloat.h:34](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L34)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_copy](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L34)


<a id="method-capi_d5aa6643b3cc0f87"></a>
## `mpf_cos`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_cos ( mp_float * a , mp_float * b )
```

Trig

using cos x == \sum_{n=0}^{\infty} ((-1)^n/(2n)!) * x^2n

**Native result:** `int`.

**Call shape [`mpf_cos`](../number.lm2#L18137):**

```lm2
number\real\libtomfloat\mpf_cos(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_cos.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_cos.c&lang=en#line-16)

Source: [mpf_cos.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_cos.c#L15) · [tomfloat.h:93](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L93) · [tomfloat.h:94](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L94)

**Further reading:** [DevDocs: cos (related C operation)](https://devdocs.io/c/numeric/math/cos) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_cos](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L94)


<a id="method-capi_03ccb17d61954630"></a>
## `mpf_div`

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

c = a / b

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_div`](../number.lm2#L18254):**

```lm2
number\real\libtomfloat\mpf_div(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_div.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div.c&lang=en#line-15)

Source: [mpf_div.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_div.c#L1) · [tomfloat.h:72](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L72)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_div](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L72)


<a id="method-capi_0aa63fe908b6a181"></a>
## `mpf_div_2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_div_2 ( mp_float * a , mp_float * b )
```

b = a/2

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_div_2`](../number.lm2#L18144):**

```lm2
number\real\libtomfloat\mpf_div_2(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_div_2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_2.c&lang=en#line-15)

Source: [mpf_div_2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_div_2.c#L1) · [tomfloat.h:68](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L68)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_div_2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L68)


<a id="method-capi_2744afd3163b7aa4"></a>
## `mpf_div_d`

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

c = a / b

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_div_d`](../number.lm2#L17950):**

```lm2
number\real\libtomfloat\mpf_div_d(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_div_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_div_d.c&lang=en#line-15)

Source: [mpf_div_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_div_d.c#L1) · [tomfloat.h:78](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L78)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_div_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L78)


<a id="method-capi_8c46b35b56ad2f9b"></a>
## `mpf_exch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

```c
void mpf_exch ( mp_float * a , mp_float * b )
```

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `void`.

**Call shape [`mpf_exch`](../number.lm2#L18232):**

```lm2
number\real\libtomfloat\mpf_exch(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_exch.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exch.c&lang=en#line-15)

Source: [mpf_exch.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_exch.c#L1) · [tomfloat.h:35](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L35)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_exch](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L35)


<a id="method-capi_8cd3d17e7e95bc52"></a>
## `mpf_exp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_exp ( mp_float * a , mp_float * b )
```

Algebra

compute b = e^a using e^x == \sum_{n=0}^{\infty} {1 \over n!}x^n

**Native result:** `int`.

**Call shape [`mpf_exp`](../number.lm2#L18151):**

```lm2
number\real\libtomfloat\mpf_exp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_exp.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_exp.c&lang=en#line-17)

Source: [mpf_exp.c:16](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_exp.c#L16) · [tomfloat.h:85](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L85) · [tomfloat.h:86](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L86)

**Further reading:** [DevDocs: exp (related C operation)](https://devdocs.io/c/numeric/math/exp) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_exp](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L86)


<a id="method-capi_5abf8394302bb334"></a>
## `mpf_from_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `radix` | `mp_digit` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `int`.

```c
int mpf_from_string ( mp_float * a , const char * str , mp_digit radix )
```

**Native result:** `int`.

**Call form `mpf_from_string`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [tomfloat.h:103](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L103)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_from_string](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L103)


<a id="method-capi_8e03711a1c8704c5"></a>
## `mpf_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `radix` | `long` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `int`.

```c
int mpf_init ( mp_float * a , long radix )
```

initializers

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_init`](../number.lm2#L17874):**

```lm2
number\real\libtomfloat\mpf_init(input_a input_radix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_init.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init.c&lang=en#line-15)

Source: [mpf_init.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_init.c#L1) · [tomfloat.h:25](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L25) · [tomfloat.h:26](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L26)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_init](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L26)


<a id="method-capi_7311b870ffdbb78e"></a>
## `mpf_init_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_init_copy ( mp_float * a , mp_float * b )
```

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_init_copy`](../number.lm2#L18158):**

```lm2
number\real\libtomfloat\mpf_init_copy(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_init_copy.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_init_copy.c&lang=en#line-15)

Source: [mpf_init_copy.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_init_copy.c#L1) · [tomfloat.h:32](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L32)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_init_copy](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L32)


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

Source: [tomfloat.h:29](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L29)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_init_multi](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L29)


<a id="method-capi_19dc811c7ef17da6"></a>
## `mpf_inv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_inv ( mp_float * a , mp_float * b )
```

b = 1/a

compute 1/x by (1/sqrt(x))^2

**Native result:** `int`.

**Call shape [`mpf_inv`](../number.lm2#L18165):**

```lm2
number\real\libtomfloat\mpf_inv(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_inv.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_inv.c&lang=en#line-16)

Source: [mpf_inv.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_inv.c#L15) · [tomfloat.h:90](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L90)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_inv](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L90)


<a id="method-capi_afce5d2174c7764a"></a>
## `mpf_invsqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_invsqrt ( mp_float * a , mp_float * b )
```

b = 1/sqrt(a)

using newtons method we have 1/sqrt(x) = Y_{n+1} = y_n * ((3 - xy^2_n)/2)

**Native result:** `int`.

**Call shape [`mpf_invsqrt`](../number.lm2#L18172):**

```lm2
number\real\libtomfloat\mpf_invsqrt(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_invsqrt.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_invsqrt.c&lang=en#line-16)

Source: [mpf_invsqrt.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_invsqrt.c#L15) · [tomfloat.h:89](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L89)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_invsqrt](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L89)


<a id="method-capi_582d2cacdc5ad7c3"></a>
## `mpf_iterations`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_iterations ( mp_float * a )
```

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_iterations`](../number.lm2#L18075):**

```lm2
number\real\libtomfloat\mpf_iterations(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_iterations.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_iterations.c&lang=en#line-15)

Source: [mpf_iterations.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_iterations.c#L1) · [tomfloat.h:40](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L40)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_iterations](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L40)


<a id="method-capi_69c7250e3bd01b34"></a>
## `mpf_ln`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_ln ( mp_float * a , mp_float * b )
```

b = ln a

Using the newton approximation y1 = y - (e^y - x)/e^y

Which converges quickly and we can reuse e^y so we only calc it once per loop

**Native result:** `int`.

**Call shape [`mpf_ln`](../number.lm2#L18179):**

```lm2
number\real\libtomfloat\mpf_ln(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_ln.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_ln.c&lang=en#line-22)

Source: [mpf_ln.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_ln.c#L15) · [tomfloat.h:88](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L88)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_ln](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L88)


<a id="method-capi_2186c8ebda070eb5"></a>
## `mpf_mul`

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

c = a * b

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_mul`](../number.lm2#L18262):**

```lm2
number\real\libtomfloat\mpf_mul(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_mul.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul.c&lang=en#line-15)

Source: [mpf_mul.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_mul.c#L1) · [tomfloat.h:71](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L71)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_mul](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L71)


<a id="method-capi_e6f12c286aebde9a"></a>
## `mpf_mul_2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_mul_2 ( mp_float * a , mp_float * b )
```

basic math

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_mul_2`](../number.lm2#L18186):**

```lm2
number\real\libtomfloat\mpf_mul_2(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_mul_2.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_2.c&lang=en#line-15)

Source: [mpf_mul_2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_mul_2.c#L1) · [tomfloat.h:66](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L66) · [tomfloat.h:67](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L67)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_mul_2](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L67)


<a id="method-capi_e6c67d24cd0d5706"></a>
## `mpf_mul_d`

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

c = a * b

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_mul_d`](../number.lm2#L17958):**

```lm2
number\real\libtomfloat\mpf_mul_d(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_mul_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_mul_d.c&lang=en#line-15)

Source: [mpf_mul_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_mul_d.c#L1) · [tomfloat.h:77](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L77)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_mul_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L77)


<a id="method-capi_9df98605170586f7"></a>
## `mpf_neg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_neg ( mp_float * a , mp_float * b )
```

negation

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_neg`](../number.lm2#L18193):**

```lm2
number\real\libtomfloat\mpf_neg(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_neg.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_neg.c&lang=en#line-15)

Source: [mpf_neg.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_neg.c#L1) · [tomfloat.h:64](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L64)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_neg](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L64)


<a id="method-capi_84d532432567cdf5"></a>
## `mpf_normalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_normalize ( mp_float * a )
```

maintainers/misc

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_normalize`](../number.lm2#L18081):**

```lm2
number\real\libtomfloat\mpf_normalize(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_normalize.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize.c&lang=en#line-15)

Source: [mpf_normalize.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_normalize.c#L1) · [tomfloat.h:37](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L37) · [tomfloat.h:38](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L38)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_normalize](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L38)


<a id="method-capi_936f2bedaf895c87"></a>
## `mpf_normalize_to`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `radix` | `long` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `int`.

```c
int mpf_normalize_to ( mp_float * a , long radix )
```

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_normalize_to`](../number.lm2#L17881):**

```lm2
number\real\libtomfloat\mpf_normalize_to(input_a input_radix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_normalize_to.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_normalize_to.c&lang=en#line-15)

Source: [mpf_normalize_to.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_normalize_to.c#L1) · [tomfloat.h:39](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L39)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_normalize_to](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L39)


<a id="method-capi_b586c0bbce1f11e6"></a>
## `mpf_pow`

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

c = a^b

we have e^x, so why not write a^b as e^(lna * b) ;-) w00t w00t

**Native result:** `int`.

**Call shape [`mpf_pow`](../number.lm2#L18270):**

```lm2
number\real\libtomfloat\mpf_pow(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_pow.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_pow.c&lang=en#line-16)

Source: [mpf_pow.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_pow.c#L15) · [tomfloat.h:87](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L87)

**Further reading:** [DevDocs: pow (related C operation)](https://devdocs.io/c/numeric/math/pow) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_pow](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L87)


<a id="method-capi_466d7935555a7392"></a>
## `mpf_sin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_sin ( mp_float * a , mp_float * b )
```

b = sin(a)

using sin x == \sum_{n=0}^{\infty} ((-1)^n/(2n+1)!) * x^(2n+1)

**Native result:** `int`.

**Call shape [`mpf_sin`](../number.lm2#L18200):**

```lm2
number\real\libtomfloat\mpf_sin(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_sin.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sin.c&lang=en#line-16)

Source: [mpf_sin.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sin.c#L15) · [tomfloat.h:95](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L95)

**Further reading:** [DevDocs: sin (related C operation)](https://devdocs.io/c/numeric/math/sin) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_sin](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L95)


<a id="method-capi_f6f51896f924bded"></a>
## `mpf_sqr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_sqr ( mp_float * a , mp_float * b )
```

b = a^2

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_sqr`](../number.lm2#L18207):**

```lm2
number\real\libtomfloat\mpf_sqr(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_sqr.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqr.c&lang=en#line-15)

Source: [mpf_sqr.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sqr.c#L1) · [tomfloat.h:73](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L73)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_sqr](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L73)


<a id="method-capi_82518e7ce3f7f104"></a>
## `mpf_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_sqrt ( mp_float * a , mp_float * b )
```

b = sqrt(a)

compute using sqrt(x) = y_{n+1} = 0.5 * (y_{n} + x/y_{n})

**Native result:** `int`.

**Call shape [`mpf_sqrt`](../number.lm2#L18214):**

```lm2
number\real\libtomfloat\mpf_sqrt(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_sqrt.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sqrt.c&lang=en#line-16)

Source: [mpf_sqrt.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sqrt.c#L15) · [tomfloat.h:91](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L91)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_sqrt](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L91)


<a id="method-capi_12cbe832d8704371"></a>
## `mpf_sub`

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

c = a - b

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_sub`](../number.lm2#L18278):**

```lm2
number\real\libtomfloat\mpf_sub(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_sub.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub.c&lang=en#line-15)

Source: [mpf_sub.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sub.c#L1) · [tomfloat.h:70](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L70)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_sub](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L70)


<a id="method-capi_82f606dc7085092e"></a>
## `mpf_sub_d`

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

c = a - b

LibTomFloat, multiple-precision floating-point library

LibTomFloat is a library that provides multiple-precision
floating-point artihmetic as well as trigonometric functionality.

This library requires the public domain LibTomMath to be installed.

This library is free for all purposes without any express
gurantee it works

Tom St Denis, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Call shape [`mpf_sub_d`](../number.lm2#L17966):**

```lm2
number\real\libtomfloat\mpf_sub_d(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_sub_d.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_sub_d.c&lang=en#line-15)

Source: [mpf_sub_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sub_d.c#L1) · [tomfloat.h:76](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L76)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_sub_d](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L76)


<a id="method-capi_d08816e66a905e52"></a>
## `mpf_tan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `b` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |

**LMX result type:** `int`.

```c
int mpf_tan ( mp_float * a , mp_float * b )
```

b = tan(a)

tan = sin/cos, prolly fix this up later

**Native result:** `int`.

**Call shape [`mpf_tan`](../number.lm2#L18221):**

```lm2
number\real\libtomfloat\mpf_tan(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [mpf_tan.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtomfloat%2Fmpf_tan.c&lang=en#line-16)

Source: [mpf_tan.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_tan.c#L15) · [tomfloat.h:96](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L96)

**Further reading:** [DevDocs: tan (related C operation)](https://devdocs.io/c/numeric/math/tan) · [Wikipedia: Trigonometric functions](https://en.wikipedia.org/wiki/Trigonometric_functions) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_tan](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L96)


<a id="method-capi_7ddf466f5c2f9226"></a>
## `mpf_to_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_float` | Multiple-precision floating-point value used by LibTomFloat arithmetic. † |
| `radix` | `mp_digit` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `@char`.

```c
char * mpf_to_string ( mp_float * a , mp_digit radix )
```

ASCII <=> mp_float conversions

**Native result:** `char *`.

**Call form `mpf_to_string`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

Source: [tomfloat.h:101](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L101) · [tomfloat.h:102](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L102)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtomfloat: mpf_to_string](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L102)
