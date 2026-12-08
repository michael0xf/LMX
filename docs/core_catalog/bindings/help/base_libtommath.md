# base:libtommath — method reference

Pinned source version: `1.3.0`. License: Unlicense.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_7bf0305c58d102b4"></a>
## `mp_2expt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Nonnegative integer exponent; 2expt uses base two and the other variants use the supplied multiprecision base. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_2expt ( mp_int * a , int b ) MP_WUR
```

computes a = 2**b

computes a = 2**b

Simple algorithm which zeroes the int, grows it then just sets one bit
as required.

**Native result:** `mp_err`.

**Call shape [`mp_2expt`](../number.lm2#L2440):**

```lm2
number\bigint\libtommath\op_2expt(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_2expt.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_2expt.c&lang=en#line-11)

Source: [bn_mp_2expt.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_2expt.c#L6) · [tommath.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L417) · [tommath.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L418)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f48f701633b0e71e"></a>
## `mp_abs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_abs ( const mp_int * a , mp_int * b ) MP_WUR
```

b = |a|

b = |a|

Simple function copies the input and fixes the sign to positive

**Native result:** `mp_err`.

**Call shape [`mp_abs`](../number.lm2#L2232):**

```lm2
number\bigint\libtommath\abs(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_abs.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_abs.c&lang=en#line-10)

Source: [bn_mp_abs.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_abs.c#L6) · [tommath.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L474) · [tommath.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L475)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_03a2cbfe161da319"></a>
## `mp_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_add ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a + b

high level addition (handles signs)

**Native result:** `mp_err`.

**Call shape [`mp_add`](../number.lm2#L2015):**

```lm2
number\bigint\libtommath\add(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_add.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add.c&lang=en#line-7)

Source: [bn_mp_add.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_add.c#L6) · [tommath.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L483) · [tommath.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L484)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_6c2c62ecfa3479fe"></a>
## `mp_add_d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Single-digit addend. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_add_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

c = a + b

single digit addition

**Native result:** `mp_err`.

**Call shape [`mp_add_d`](../number.lm2#L1859):**

```lm2
number\bigint\libtommath\add_d(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_add_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add_d.c&lang=en#line-7)

Source: [bn_mp_add_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_add_d.c#L6) · [tommath.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L512) · [tommath.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L513)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9255715cc5162f3a"></a>
## `mp_addmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_addmod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

d = a + b (mod c)

**Native result:** `mp_err`.

**Call shape [`mp_addmod`](../number.lm2#L1944):**

```lm2
number\bigint\libtommath\addmod(input_a input_b input_c input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_addmod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_addmod.c&lang=en#line-7)

Source: [bn_mp_addmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_addmod.c#L6) · [tommath.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L529) · [tommath.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L530)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a961e3c61cc8ca81"></a>
## `mp_and`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_and ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

two complement and

**Native result:** `mp_err`.

**Call shape [`mp_and`](../number.lm2#L2023):**

```lm2
number\bigint\libtommath\and(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_and.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_and.c&lang=en#line-7)

Source: [bn_mp_and.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_and.c#L6) · [tommath.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L460)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f8d948a89afb2526"></a>
## `mp_clamp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
void mp_clamp ( mp_int * a )
```

trim unused digits

trim unused digits

This is used to ensure that leading zero digits are
trimed and the leading "used" digit will be non-zero
Typically very fast.  Also fixes the sign if there
are no more leading digits

**Native result:** `void`.

**Call shape [`mp_clamp`](../number.lm2#L3081):**

```lm2
number\bigint\libtommath\clamp(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_clamp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clamp.c&lang=en#line-13)

Source: [bn_mp_clamp.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_clamp.c#L6) · [tommath.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L369) · [tommath.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L370)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b2d0947fc601d6d9"></a>
## `mp_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
void mp_clear ( mp_int * a )
```

free a bignum

clear one (frees)

**Native result:** `void`.

**Call shape [`mp_clear`](../number.lm2#L3087):**

```lm2
number\bigint\libtommath\clear(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_clear.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear.c&lang=en#line-7)

Source: [bn_mp_clear.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_clear.c#L6) · [tommath.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L270) · [tommath.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L271)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b740e224d8a03aea"></a>
## `mp_clear_multi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mp` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
void mp_clear_multi ( mp_int * mp , ... ) MP_NULL_TERMINATED
```

clear a null terminated series of arguments

**Native result:** `void`.

**Call form `mp_clear_multi`:** variadic arguments require a finite typed specialization

**C implementation:** [bn_mp_clear_multi.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear_multi.c&lang=en#line-8)

Source: [tommath.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L276) · [tommath.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L277)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_704cd97626f0a092"></a>
## `mp_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_ord`.

```c
mp_ord mp_cmp ( const mp_int * a , const mp_int * b ) MP_WUR
```

compare a to b

compare two ints (signed)

**Native result:** `mp_ord`.

**Call shape [`mp_cmp`](../number.lm2#L3036):**

```lm2
number\bigint\libtommath\cmp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_cmp.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp.c&lang=en#line-7)

Source: [bn_mp_cmp.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp.c#L6) · [tommath.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L477) · [tommath.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L478)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_534f0222676992be"></a>
## `mp_cmp_d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Single-digit value compared with the multiprecision operand. † |

**LMX result type:** `mp_ord`.

```c
mp_ord mp_cmp_d ( const mp_int * a , mp_digit b ) MP_WUR
```

compare against a single digit

compare a digit

**Native result:** `mp_ord`.

**Call shape [`mp_cmp_d`](../number.lm2#L1829):**

```lm2
number\bigint\libtommath\cmp_d(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_cmp_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_d.c&lang=en#line-7)

Source: [bn_mp_cmp_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp_d.c#L6) · [tommath.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L509) · [tommath.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L510)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9c6423daf619404a"></a>
## `mp_cmp_mag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_ord`.

```c
mp_ord mp_cmp_mag ( const mp_int * a , const mp_int * b ) MP_WUR
```

compare |a| to |b|

compare maginitude of two ints (unsigned)

**Native result:** `mp_ord`.

**Call shape [`mp_cmp_mag`](../number.lm2#L3043):**

```lm2
number\bigint\libtommath\cmp_mag(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_cmp_mag.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_mag.c&lang=en#line-7)

Source: [bn_mp_cmp_mag.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp_mag.c#L6) · [tommath.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L480) · [tommath.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L481)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9670897f3a7aa1e7"></a>
## `mp_cnt_lsb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `int`.

```c
int mp_cnt_lsb ( const mp_int * a ) MP_WUR
```

Counts the number of lsbs which are zero before the first zero bit

**Native result:** `int`.

**Call shape [`mp_cnt_lsb`](../number.lm2#L2911):**

```lm2
number\bigint\libtommath\cnt_lsb(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_cnt_lsb.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cnt_lsb.c&lang=en#line-11)

Source: [bn_mp_cnt_lsb.c:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cnt_lsb.c#L10) · [tommath.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L420) · [tommath.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L421)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_43aee53d3bdb5673"></a>
## `mp_complement`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_complement ( const mp_int * a , mp_int * b ) MP_WUR
```

b = ~a (bitwise not, two complement)

b = ~a

**Native result:** `mp_err`.

**Call shape [`mp_complement`](../number.lm2#L2239):**

```lm2
number\bigint\libtommath\complement(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_complement.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_complement.c&lang=en#line-7)

Source: [bn_mp_complement.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_complement.c#L6) · [tommath.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L462) · [tommath.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L463)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f505c364daa01929"></a>
## `mp_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_copy ( const mp_int * a , mp_int * b ) MP_WUR
```

copy, b = a

**Native result:** `mp_err`.

**Call shape [`mp_copy`](../number.lm2#L2246):**

```lm2
number\bigint\libtommath\copy(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_copy.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_copy.c&lang=en#line-7)

Source: [bn_mp_copy.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_copy.c#L6) · [tommath.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L363) · [tommath.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L364)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4bbad46bb4a08c8e"></a>
## `mp_count_bits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `int`.

```c
int mp_count_bits ( const mp_int * a ) MP_WUR
```

---> radix conversion <---

returns the number of bits in an int

**Native result:** `int`.

**Call shape [`mp_count_bits`](../number.lm2#L2917):**

```lm2
number\bigint\libtommath\count_bits(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_count_bits.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_count_bits.c&lang=en#line-7)

Source: [bn_mp_count_bits.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_count_bits.c#L6) · [tommath.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L730) · [tommath.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L731)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4f3c05bc6a799252"></a>
## `mp_decr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_decr ( mp_int * a ) MP_WUR
```

Decrement "a" by one like "a--". Changes input!

**Native result:** `mp_err`.

**Call shape [`mp_decr`](../number.lm2#L3054):**

```lm2
number\bigint\libtommath\decr(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_decr.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_decr.c&lang=en#line-7)

Source: [bn_mp_decr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_decr.c#L6) · [tommath.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L504) · [tommath.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L505)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c19155abc8c40dd9"></a>
## `mp_div`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_div ( const mp_int * a , const mp_int * b , mp_int * c , mp_int * d ) MP_WUR
```

a/b => cb + d == a

**Native result:** `mp_err`.

**Call shape [`mp_div`](../number.lm2#L2126):**

```lm2
number\bigint\libtommath\div(input_a input_b input_c input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [bn_mp_div.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=en#line-9) · [bn_mp_div.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=en#line-86)

Source: [tommath.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L495) · [tommath.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L496)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_64a128886b35665d"></a>
## `mp_div_2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_div_2 ( const mp_int * a , mp_int * b ) MP_WUR
```

b = a/2

**Native result:** `mp_err`.

**Call shape [`mp_div_2`](../number.lm2#L2253):**

```lm2
number\bigint\libtommath\div_2(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_div_2.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2.c&lang=en#line-7)

Source: [bn_mp_div_2.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_2.c#L6) · [tommath.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L402) · [tommath.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L403)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d587a1e8459aa0f1"></a>
## `mp_div_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of binary bit positions to shift or retain for the power-of-two operation. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_div_2d ( const mp_int * a , int b , mp_int * c , mp_int * d ) MP_WUR
```

c = a / 2**b, implemented as c = a >> b

shift right by a certain bit count (store quotient in c, optional remainder in d)

**Native result:** `mp_err`.

**Call shape [`mp_div_2d`](../number.lm2#L1816):**

```lm2
number\bigint\libtommath\div_2d(input_a input_b input_c input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_div_2d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2d.c&lang=en#line-7)

Source: [bn_mp_div_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_2d.c#L6) · [tommath.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L399) · [tommath.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L400)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3f7d19478fbf95a1"></a>
## `mp_div_3`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_digit` | Destination for the single-digit remainder of the integer division. † |

```c
MP_DEPRECATED ( mp_div_d ) mp_err mp_div_3 ( const mp_int * a , mp_int * c , mp_digit * d ) MP_WUR
```

a/3 => 3c + d == a

**Native result:** `MP_DEPRECATED ( mp_div_d ) mp_err`.

**Call form `mp_div_3`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-78)

Source: [tommath.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L405) · [tommath.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L406)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_23b30b0685478908"></a>
## `mp_div_d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Single-digit divisor. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_digit` | Destination for the single-digit remainder of the integer division. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_div_d ( const mp_int * a , mp_digit b , mp_int * c , mp_digit * d ) MP_WUR
```

a/b => cb + d == a

single digit division (based on routine from MPI)

**Native result:** `mp_err`.

**Call shape [`mp_div_d`](../number.lm2#L1892):**

```lm2
number\bigint\libtommath\div_d(input_a input_b input_c input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_div_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_d.c&lang=en#line-7)

Source: [bn_mp_div_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_d.c#L6) · [tommath.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L521) · [tommath.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L522)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1fcb3bc6774ec982"></a>
## `mp_dr_is_modulus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_bool`.

```c
mp_bool mp_dr_is_modulus ( const mp_int * a ) MP_WUR
```

returns 1 if a is a valid DR modulus

determines if a number is a valid DR modulus

**Native result:** `mp_bool`.

**Call shape [`mp_dr_is_modulus`](../number.lm2#L2957):**

```lm2
number\bigint\libtommath\dr_is_modulus(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_dr_is_modulus.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_is_modulus.c&lang=en#line-7)

Source: [bn_mp_dr_is_modulus.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_is_modulus.c#L6) · [tommath.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L608) · [tommath.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L609)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9978f7ce57f85710"></a>
## `mp_dr_reduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `n` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `k` | `mp_digit` | Previously computed reduction constant for the same modulus. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_dr_reduce ( mp_int * x , const mp_int * n , mp_digit k ) MP_WUR
```

reduces a modulo n using the Diminished Radix method

reduce "x" in place modulo "n" using the Diminished Radix algorithm.

Based on algorithm from the paper

"Generating Efficient Primes for Discrete Log Cryptosystems"
Chae Hoon Lim, Pil Joong Lee,
POSTECH Information Research Laboratories

The modulus must be of a special format [see manual]

Has been modified to use algorithm 7.10 from the LTM book instead

Input x must be in the range 0 <= x <= (n-1)**2

**Native result:** `mp_err`.

**Call shape [`mp_dr_reduce`](../number.lm2#L2658):**

```lm2
number\bigint\libtommath\dr_reduce(input_x input_n input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_dr_reduce.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_reduce.c&lang=en#line-20)

Source: [bn_mp_dr_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_reduce.c#L6) · [tommath.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L614) · [tommath.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L615)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9ad190ad064b1d0c"></a>
## `mp_dr_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_digit` | Destination for the precomputed modular-reduction constant associated with the supplied modulus. † |

```c
void mp_dr_setup ( const mp_int * a , mp_digit * d )
```

sets the value of "d" required for mp_dr_reduce

determines the setup value

**Native result:** `void`.

**Call shape [`mp_dr_setup`](../number.lm2#L2207):**

```lm2
number\bigint\libtommath\dr_setup(input_a input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_dr_setup.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_setup.c&lang=en#line-7)

Source: [bn_mp_dr_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_setup.c#L6) · [tommath.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L611) · [tommath.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L612)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_55f02c9fae6fb6c6"></a>
## `mp_error_to_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `mp_err` | LibTomMath status code whose explanatory string is requested. † |

**LMX result type:** `const_char_ptr`.

```c
const char * mp_error_to_string ( mp_err code ) MP_WUR
```

error code to char* string

return a char * string for a given code

**Native result:** `const char *`.

**Call shape [`mp_error_to_string`](../number.lm2#L2830):**

```lm2
number\bigint\libtommath\error_to_string(input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_error_to_string.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_error_to_string.c&lang=en#line-7)

Source: [bn_mp_error_to_string.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_error_to_string.c#L6) · [tommath.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L263) · [tommath.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L264)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_91fa7c0c1f9a25a4"></a>
## `mp_exch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
void mp_exch ( mp_int * a , mp_int * b )
```

exchange two ints

swap the elements of two integers, for cases where you can't simply swap the
mp_int pointers around

**Native result:** `void`.

**Call shape [`mp_exch`](../number.lm2#L3104):**

```lm2
number\bigint\libtommath\exch(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_exch.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exch.c&lang=en#line-9)

Source: [bn_mp_exch.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exch.c#L6) · [tommath.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L279) · [tommath.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L280)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0fc6532b84edda47"></a>
## `mp_export`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rop` | `@` | Destination buffer for the packed multiprecision integer representation. † |
| `countp` | `@size_t` | Destination for the number of packed words emitted. † |
| `order` | `int` | Packed-word significance order: most-significant or least-significant word first. † |
| `size` | `size_t` | Size of one packed external word in bytes. † |
| `endian` | `int` | Byte order inside each packed external word. † |
| `nails` | `size_t` | Number of unused high bits in each packed external word. † |
| `op` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_pack ) mp_err mp_export ( void * rop , size_t * countp , int order , size_t size , int endian , size_t nails , const mp_int * op ) MP_WUR
```

export binary data

**Native result:** `MP_DEPRECATED ( mp_pack ) mp_err`.

**Call form `mp_export`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-367)

Source: [tommath.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L373) · [tommath.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L374)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e51991dbf753d87d"></a>
## `mp_expt_d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Nonnegative integer exponent; 2expt uses base two and the other variants use the supplied multiprecision base. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Call form `mp_expt_d`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-244)

Source: [tommath.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L560)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_faa180432200c00b"></a>
## `mp_expt_d_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Nonnegative integer exponent; 2expt uses base two and the other variants use the supplied multiprecision base. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `fast` | `int` | Legacy algorithm-selection argument retained for API compatibility; the pinned implementation explicitly ignores it. † |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_d_ex ( const mp_int * a , mp_digit b , mp_int * c , int fast ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Call form `mp_expt_d_ex`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-234)

Source: [tommath.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L561) · [bn_deprecated.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_deprecated.c#L234) · [bn_deprecated.c:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_deprecated.c#L262)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a780d15b3d001aeb"></a>
## `mp_expt_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Nonnegative integer exponent; 2expt uses base two and the other variants use the supplied multiprecision base. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_expt_n ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

c = a**b

calculate c = a**b  using a square-multiply algorithm

**Native result:** `mp_err`.

**Call shape [`mp_expt_n`](../number.lm2#L1767):**

```lm2
number\bigint\libtommath\expt_n(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_expt_n.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_expt_n.c&lang=en#line-7)

Source: [bn_mp_expt_n.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_expt_n.c#L6) · [tommath.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L557) · [tommath.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L558)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e96d4cc438076720"></a>
## `mp_expt_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `uint32_t` | Nonnegative integer exponent; 2expt uses base two and the other variants use the supplied multiprecision base. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_u32 ( const mp_int * a , uint32_t b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Call form `mp_expt_u32`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-253)

Source: [tommath.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L559)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5d958ebb15a49453"></a>
## `mp_exptmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `G` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `X` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `P` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `Y` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_exptmod ( const mp_int * G , const mp_int * X , const mp_int * P , mp_int * Y ) MP_WUR
```

Y = G**X (mod P)

this is a shell function that calls either the normal or Montgomery
exptmod functions.  Originally the call to the montgomery code was
embedded in the normal function but that wasted alot of stack space
for nothing (since 99% of the time the Montgomery code would be called)

**Native result:** `mp_err`.

**Call shape [`mp_exptmod`](../number.lm2#L1928):**

```lm2
number\bigint\libtommath\exptmod(input_G input_X input_P input_Y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_exptmod.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exptmod.c&lang=en#line-11)

Source: [bn_mp_exptmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exptmod.c#L6) · [tommath.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L635) · [tommath.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L636)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cf3d22fd7e46915b"></a>
## `mp_exteuclid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `U1` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `U2` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `U3` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_exteuclid ( const mp_int * a , const mp_int * b , mp_int * U1 , mp_int * U2 , mp_int * U3 ) MP_WUR
```

produces value such that U1*a + U2*b = U3

Extended euclidean algorithm of (a, b) produces
a*u1 + b*u2 = u3

**Native result:** `mp_err`.

**Call shape [`mp_exteuclid`](../number.lm2#L2145):**

```lm2
number\bigint\libtommath\exteuclid(input_a input_b input_U1 input_U2 input_U3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_exteuclid.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exteuclid.c&lang=en#line-9)

Source: [bn_mp_exteuclid.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exteuclid.c#L6) · [tommath.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L547) · [tommath.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L548)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_608cf2ee02bed00d"></a>
## `mp_fread`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |
| `stream` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_fread ( mp_int * a , int radix , FILE * stream ) MP_WUR
```

read a bigint from a file stream in ASCII

**Native result:** `mp_err`.

**Call shape [`mp_fread`](../number.lm2#L2541):**

```lm2
number\bigint\libtommath\fread(input_a input_radix input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_fread.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fread.c&lang=en#line-8)

Source: [bn_mp_fread.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_fread.c#L7) · [tommath.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L759)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_426a4324c0e76b23"></a>
## `mp_from_sbin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `buf` | `const_uchar_ptr` | Input bytes encoding the signed or unsigned multiprecision integer. † |
| `size` | `size_t` | Length of the binary input representation in bytes. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_from_sbin ( mp_int * a , const unsigned char * buf , size_t size ) MP_WUR
```

read signed bin, big endian, first byte is 0==positive or 1==negative

**Native result:** `mp_err`.

**Call shape [`mp_from_sbin`](../number.lm2#L2369):**

```lm2
number\bigint\libtommath\from_sbin(input_a input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_from_sbin.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_sbin.c&lang=en#line-7)

Source: [bn_mp_from_sbin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_from_sbin.c#L6) · [tommath.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L749)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_09b55f04473abaa4"></a>
## `mp_from_ubin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `buf` | `const_uchar_ptr` | Input bytes encoding the signed or unsigned multiprecision integer. † |
| `size` | `size_t` | Length of the binary input representation in bytes. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_from_ubin ( mp_int * a , const unsigned char * buf , size_t size ) MP_WUR
```

reads a unsigned char array, assumes the msb is stored first [big endian]

**Native result:** `mp_err`.

**Call shape [`mp_from_ubin`](../number.lm2#L2377):**

```lm2
number\bigint\libtommath\from_ubin(input_a input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_from_ubin.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_ubin.c&lang=en#line-7)

Source: [bn_mp_from_ubin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_from_ubin.c#L6) · [tommath.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L745)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_925a00adad70bbc7"></a>
## `mp_fwrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |
| `stream` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_fwrite ( const mp_int * a , int radix , FILE * stream ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_fwrite`](../number.lm2#L1706):**

```lm2
number\bigint\libtommath\fwrite(input_a input_radix input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_fwrite.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fwrite.c&lang=en#line-7)

Source: [tommath.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L760)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_957948db98088987"></a>
## `mp_gcd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_gcd ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = (a, b)

Greatest Common Divisor using the binary method

**Native result:** `mp_err`.

**Call shape [`mp_gcd`](../number.lm2#L2031):**

```lm2
number\bigint\libtommath\gcd(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_gcd.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_gcd.c&lang=en#line-7)

Source: [bn_mp_gcd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_gcd.c#L6) · [tommath.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L544) · [tommath.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L545)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_32cab9aadde67e17"></a>
## `mp_get_bit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Zero-based bit position to inspect. † |

```c
MP_DEPRECATED ( s_mp_get_bit ) int mp_get_bit ( const mp_int * a , int b ) MP_WUR
```

Checks the bit at position b and returns MP_YES if the bit is 1, MP_NO if it is 0 and MP_VAL in case of error

**Native result:** `MP_DEPRECATED ( s_mp_get_bit ) int`.

**Call form `mp_get_bit`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-7)

Source: [tommath.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L444) · [tommath.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L448)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_7bb8b38fbbb2da64"></a>
## `mp_get_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `double`.

```c
double mp_get_double ( const mp_int * a ) MP_WUR
```

get and set doubles

**Native result:** `double`.

**Call shape [`mp_get_double`](../number.lm2#L2901):**

```lm2
number\bigint\libtommath\get_double(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_get_double.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_double.c&lang=en#line-6)

Source: [tommath.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L300) · [tommath.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L301)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e7123a0906c409f3"></a>
## `mp_get_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `int32_t`.

```c
int32_t mp_get_i32 ( const mp_int * a ) MP_WUR
```

get integer, set integer and init with integer (int32_t)

**Native result:** `int32_t`.

**Call shape [`mp_get_i32`](../number.lm2#L2927):**

```lm2
number\bigint\libtommath\get_i32(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_get_i32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i32.c&lang=en#line-6) · [macro body: tommath_private.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302)

Source: [tommath.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L304) · [tommath.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L305)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c9350ec5cc24ef65"></a>
## `mp_get_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `int64_t`.

```c
int64_t mp_get_i64 ( const mp_int * a ) MP_WUR
```

get integer, set integer and init with integer (int64_t)

**Native result:** `int64_t`.

**Call shape [`mp_get_i64`](../number.lm2#L2937):**

```lm2
number\bigint\libtommath\get_i64(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_get_i64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i64.c&lang=en#line-6) · [macro body: tommath_private.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302)

Source: [tommath.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L314) · [tommath.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L315)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_08da9e5ced56110e"></a>
## `mp_get_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_get_mag_u32 / mp_get_u32 ) unsigned long mp_get_int ( const mp_int * a ) MP_WUR
```

get integer, set integer and init with integer (deprecated)

**Native result:** `MP_DEPRECATED ( mp_get_mag_u32 / mp_get_u32 ) unsigned long`.

**Call form `mp_get_int`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-179)

Source: [tommath.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L354) · [tommath.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L355)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_067256a088606b31"></a>
## `mp_get_l`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `long`.

```c
long mp_get_l ( const mp_int * a ) MP_WUR
```

get integer, set integer (long)

**Native result:** `long`.

**Call shape [`mp_get_l`](../number.lm2#L2947):**

```lm2
number\bigint\libtommath\get_l(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_get_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_l.c&lang=en#line-6) · [macro body: tommath_private.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302)

Source: [tommath.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L330) · [tommath.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L331)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_98c2e1e97bce49da"></a>
## `mp_get_ll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_get_i64 ) long long mp_get_ll ( const mp_int * a ) MP_WUR
```

get integer, set integer (long long)

**Native result:** `MP_DEPRECATED ( mp_get_i64 ) long long`.

**Call form `mp_get_ll`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Macro-generated implementation:** [bn_deprecated.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-197) · [macro body: tommath_private.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302)

Source: [tommath.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L340) · [tommath.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L341)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e22a4119a07b9d1e"></a>
## `mp_get_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_get_mag_ul / mp_get_ul ) unsigned long mp_get_long ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_mag_ul / mp_get_ul ) unsigned long`.

**Call form `mp_get_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-185)

Source: [tommath.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L356)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d8e24dc8034caa63"></a>
## `mp_get_long_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_get_mag_u64 / mp_get_u64 ) unsigned long long mp_get_long_long ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_mag_u64 / mp_get_u64 ) unsigned long long`.

**Call form `mp_get_long_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-191)

Source: [tommath.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L357)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2981800eef7812b1"></a>
## `mp_get_mag_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mp_get_mag_u32 ( const mp_int * a ) MP_WUR
```

get magnitude

**Native result:** `uint32_t`.

**Call shape [`mp_get_mag_u32`](../number.lm2#L3006):**

```lm2
number\bigint\libtommath\get_mag_u32(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_get_mag_u32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u32.c&lang=en#line-6) · [macro body: tommath_private.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289)

Source: [tommath.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L324) · [tommath.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L325)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_7f39d6886f66be56"></a>
## `mp_get_mag_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `uint64_t`.

```c
uint64_t mp_get_mag_u64 ( const mp_int * a ) MP_WUR
```

**Native result:** `uint64_t`.

**Call shape [`mp_get_mag_u64`](../number.lm2#L3015):**

```lm2
number\bigint\libtommath\get_mag_u64(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_get_mag_u64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u64.c&lang=en#line-6) · [macro body: tommath_private.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289)

Source: [tommath.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L326)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1c72f443e540b268"></a>
## `mp_get_mag_ul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `ulong`.

```c
unsigned long mp_get_mag_ul ( const mp_int * a ) MP_WUR
```

**Native result:** `unsigned long`.

**Call shape [`mp_get_mag_ul`](../number.lm2#L3024):**

```lm2
number\bigint\libtommath\get_mag_ul(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_get_mag_ul.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_ul.c&lang=en#line-6) · [macro body: tommath_private.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289)

Source: [tommath.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L327)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_80db944468b6045c"></a>
## `mp_get_mag_ull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_get_mag_u64 ) unsigned long long mp_get_mag_ull ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_mag_u64 ) unsigned long long`.

**Call form `mp_get_mag_ull`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Macro-generated implementation:** [bn_deprecated.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-200) · [macro body: tommath_private.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289)

Source: [tommath.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L328)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_07adb676375e08b3"></a>
## `mp_grow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `size` | `int` | Requested capacity in internal mp_digit limbs. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_grow ( mp_int * a , int size ) MP_WUR
```

grow an int to a given size

grow as required

**Native result:** `mp_err`.

**Call shape [`mp_grow`](../number.lm2#L2414):**

```lm2
number\bigint\libtommath\grow(input_a input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_grow.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_grow.c&lang=en#line-7)

Source: [bn_mp_grow.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_grow.c#L6) · [tommath.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L285) · [tommath.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L286)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c6f34384de7490a4"></a>
## `mp_import`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rop` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `count` | `size_t` | Number of packed source words to import. † |
| `order` | `int` | Packed-word significance order: most-significant or least-significant word first. † |
| `size` | `size_t` | Size of one packed external word in bytes. † |
| `endian` | `int` | Byte order inside each packed external word. † |
| `nails` | `size_t` | Number of unused high bits in each packed external word. † |
| `op` | `const_void_ptr` | Source packed-word representation of the multiprecision integer. † |

```c
MP_DEPRECATED ( mp_unpack ) mp_err mp_import ( mp_int * rop , size_t count , int order , size_t size , int endian , size_t nails , const void * op ) MP_WUR
```

import binary data

**Native result:** `MP_DEPRECATED ( mp_unpack ) mp_err`.

**Call form `mp_import`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-360)

Source: [tommath.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L377) · [tommath.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L378)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1f7658d910c8c9ee"></a>
## `mp_incr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_incr ( mp_int * a ) MP_WUR
```

Increment "a" by one like "a++". Changes input!

**Native result:** `mp_err`.

**Call shape [`mp_incr`](../number.lm2#L3060):**

```lm2
number\bigint\libtommath\incr(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_incr.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_incr.c&lang=en#line-7)

Source: [bn_mp_incr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_incr.c#L6) · [tommath.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L501) · [tommath.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L502)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cb2a6d9bbfc3fddf"></a>
## `mp_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init ( mp_int * a ) MP_WUR
```

init a bignum

init a new mp_int

**Native result:** `mp_err`.

**Call shape [`mp_init`](../number.lm2#L3066):**

```lm2
number\bigint\libtommath\init(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_init.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init.c&lang=en#line-7)

Source: [bn_mp_init.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init.c#L6) · [tommath.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L267) · [tommath.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L268)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_53d36f2f4c60e9fb"></a>
## `mp_init_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init_copy ( mp_int * a , const mp_int * b ) MP_WUR
```

inits and copies, a = b

creates "a" then copies b into it

**Native result:** `mp_err`.

**Call shape [`mp_init_copy`](../number.lm2#L2600):**

```lm2
number\bigint\libtommath\init_copy(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_init_copy.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_copy.c&lang=en#line-7)

Source: [bn_mp_init_copy.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_copy.c#L6) · [tommath.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L366) · [tommath.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L367)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_8a5a7cf8d76bf5f0"></a>
## `mp_init_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int32_t` | Native numeric value assigned to the multiprecision integer. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init_i32 ( mp_int * a , int32_t b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_init_i32`](../number.lm2#L2463):**

```lm2
number\bigint\libtommath\init_i32(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_init_i32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i32.c&lang=en#line-6) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

Source: [tommath.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L307)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_91a9cbdd4e4e1854"></a>
## `mp_init_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int64_t` | Native numeric value assigned to the multiprecision integer. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init_i64 ( mp_int * a , int64_t b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_init_i64`](../number.lm2#L2485):**

```lm2
number\bigint\libtommath\init_i64(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_init_i64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i64.c&lang=en#line-6) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

Source: [tommath.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L317)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_dc50ad3b4609725e"></a>
## `mp_init_l`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `long` | Native numeric value assigned to the multiprecision integer. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init_l ( mp_int * a , long b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_init_l`](../number.lm2#L2553):**

```lm2
number\bigint\libtommath\init_l(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_init_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_l.c&lang=en#line-6) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

Source: [tommath.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L333)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_599af3be7720a827"></a>
## `mp_init_ll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `longlong` | Native numeric value assigned to the multiprecision integer. † |

```c
MP_DEPRECATED ( mp_init_i64 ) mp_err mp_init_ll ( mp_int * a , long long b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_init_i64 ) mp_err`.

**Call form `mp_init_ll`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Macro-generated implementation:** [bn_deprecated.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-203) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

Source: [tommath.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L343)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d55bf0188cd67d83"></a>
## `mp_init_multi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mp` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `mp_err`.

```c
mp_err mp_init_multi ( mp_int * mp , ... ) MP_NULL_TERMINATED MP_WUR
```

init a null terminated series of arguments

**Native result:** `mp_err`.

**Call form `mp_init_multi`:** variadic arguments require a finite typed specialization

**C implementation:** [bn_mp_init_multi.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_multi.c&lang=en#line-8)

Source: [tommath.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L273) · [tommath.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L274)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3db1938bde4a60f0"></a>
## `mp_init_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Native numeric value assigned to the multiprecision integer. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init_set ( mp_int * a , mp_digit b ) MP_WUR
```

initialize and set a digit

**Native result:** `mp_err`.

**Call shape [`mp_init_set`](../number.lm2#L2576):**

```lm2
number\bigint\libtommath\init_set(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_init_set.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_set.c&lang=en#line-7)

Source: [bn_mp_init_set.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_set.c#L6) · [tommath.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L352)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_31a7332a96b2a366"></a>
## `mp_init_set_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `ulong` | Native numeric value assigned to the multiprecision integer. † |

```c
MP_DEPRECATED ( mp_init_ul ) mp_err mp_init_set_int ( mp_int * a , unsigned long b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_init_ul ) mp_err`.

**Call form `mp_init_set_int`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-152)

Source: [tommath.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L361)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e5ca473c67c58de4"></a>
## `mp_init_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `size` | `int` | Requested capacity in internal mp_digit limbs. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init_size ( mp_int * a , int size ) MP_WUR
```

init to a given number of digits

init an mp_init for a given size

**Native result:** `mp_err`.

**Call shape [`mp_init_size`](../number.lm2#L2421):**

```lm2
number\bigint\libtommath\init_size(input_a input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_init_size.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_size.c&lang=en#line-7)

Source: [bn_mp_init_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_size.c#L6) · [tommath.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L288) · [tommath.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L289)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f47b19ba33c66943"></a>
## `mp_init_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `uint32_t` | Native numeric value assigned to the multiprecision integer. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init_u32 ( mp_int * a , uint32_t b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_init_u32`](../number.lm2#L2722):**

```lm2
number\bigint\libtommath\init_u32(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_init_u32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u32.c&lang=en#line-6) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

Source: [tommath.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L312)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_63dfcf291fca99f5"></a>
## `mp_init_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `uint64_t` | Native numeric value assigned to the multiprecision integer. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init_u64 ( mp_int * a , uint64_t b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_init_u64`](../number.lm2#L2745):**

```lm2
number\bigint\libtommath\init_u64(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_init_u64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u64.c&lang=en#line-6) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

Source: [tommath.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L322)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_dfffac776edb1703"></a>
## `mp_init_ul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `ulong` | Native numeric value assigned to the multiprecision integer. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init_ul ( mp_int * a , unsigned long b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_init_ul`](../number.lm2#L2768):**

```lm2
number\bigint\libtommath\init_ul(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_init_ul.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_ul.c&lang=en#line-6) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

Source: [tommath.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L338)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c355d766de326d31"></a>
## `mp_init_ull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `ulonglong` | Native numeric value assigned to the multiprecision integer. † |

```c
MP_DEPRECATED ( mp_init_u64 ) mp_err mp_init_ull ( mp_int * a , unsigned long long b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_init_u64 ) mp_err`.

**Call form `mp_init_ull`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Macro-generated implementation:** [bn_deprecated.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-209) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278)

Source: [tommath.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L348)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2c63e5d25bbf9a8d"></a>
## `mp_invmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_invmod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = 1/a (mod b)

hac 14.61, pp608

**Native result:** `mp_err`.

**Call shape [`mp_invmod`](../number.lm2#L2039):**

```lm2
number\bigint\libtommath\invmod(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_invmod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_invmod.c&lang=en#line-7)

Source: [bn_mp_invmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_invmod.c#L6) · [tommath.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L541) · [tommath.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L542)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular multiplicative inverse](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3cb3a209ffa2e9ec"></a>
## `mp_is_square`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `ret` | `@mp_bool` | Destination indicating whether the input integer is a perfect square. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_is_square ( const mp_int * arg , mp_bool * ret ) MP_WUR
```

is number a square?

Store non-zero to ret if arg is square, and zero if not

**Native result:** `mp_err`.

**Call shape [`mp_is_square`](../number.lm2#L2183):**

```lm2
number\bigint\libtommath\is_square(input_arg input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_is_square.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_is_square.c&lang=en#line-29)

Source: [bn_mp_is_square.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_is_square.c#L28) · [tommath.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L578) · [tommath.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L579)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_61830b6d38b9039d"></a>
## `mp_iseven`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_bool`.

```c
mp_bool mp_iseven ( const mp_int * a ) MP_WUR
```

---> Basic Manipulations <---

**Native result:** `mp_bool`.

**Call shape [`mp_iseven`](../number.lm2#L2963):**

```lm2
number\bigint\libtommath\iseven(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_iseven.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_iseven.c&lang=en#line-6)

Source: [tommath.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L291) · [tommath.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L293)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d7e4ae3a77aee60e"></a>
## `mp_isodd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_bool`.

```c
mp_bool mp_isodd ( const mp_int * a ) MP_WUR
```

**Native result:** `mp_bool`.

**Call shape [`mp_isodd`](../number.lm2#L2968):**

```lm2
number\bigint\libtommath\isodd(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_isodd.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_isodd.c&lang=en#line-6)

Source: [tommath.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L294)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_07e0ef36e514c2ef"></a>
## `mp_jacobi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `n` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@int` | Destination for the Jacobi or Kronecker symbol, an integer in {-1,0,1}. † |

```c
MP_DEPRECATED ( mp_kronecker ) mp_err mp_jacobi ( const mp_int * a , const mp_int * n , int * c ) MP_WUR
```

computes the jacobi c = (a | n) (or Legendre if b is prime)

**Native result:** `MP_DEPRECATED ( mp_kronecker ) mp_err`.

**Call form `mp_jacobi`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-16)

Source: [tommath.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L581) · [tommath.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L582)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_fad1032de6d70a03"></a>
## `mp_kronecker`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `p` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@int` | Destination for the Jacobi or Kronecker symbol, an integer in {-1,0,1}. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_kronecker ( const mp_int * a , const mp_int * p , int * c ) MP_WUR
```

computes the Kronecker symbol c = (a | p) (like jacobi() but with {a,p} in Z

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

**Native result:** `mp_err`.

**Call shape [`mp_kronecker`](../number.lm2#L1977):**

```lm2
number\bigint\libtommath\kronecker(input_a input_p input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_kronecker.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_kronecker.c&lang=en#line-20)

Source: [bn_mp_kronecker.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_kronecker.c#L7) · [tommath.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L584) · [tommath.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L585)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_fb359c2124716241"></a>
## `mp_lcm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_lcm ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = [a, b] or (a*b)/(a, b)

computes least common multiple as |a*b|/(a, b)

**Native result:** `mp_err`.

**Call shape [`mp_lcm`](../number.lm2#L2047):**

```lm2
number\bigint\libtommath\lcm(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_lcm.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lcm.c&lang=en#line-7)

Source: [bn_mp_lcm.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_lcm.c#L6) · [tommath.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L550) · [tommath.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L551)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d5b4081c9fd2e24d"></a>
## `mp_log_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `base` | `int` | Integer logarithm base. † |
| `c` | `@int` | Destination for the integer logarithm of the multiprecision operand. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_log_n ( const mp_int * a , int base , int * c ) MP_WUR
```

Integer logarithm to integer base

**Native result:** `mp_err`.

**Call shape [`mp_log_n`](../number.lm2#L1721):**

```lm2
number\bigint\libtommath\log_n(input_a input_base input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_log_n.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_log_n.c&lang=en#line-6)

Source: [tommath.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L553) · [tommath.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L554)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_77d4ecf2485fd4db"></a>
## `mp_log_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `base` | `uint32_t` | Integer logarithm base. † |
| `c` | `@uint32_t` | Destination for the integer logarithm of the multiprecision operand. † |

```c
MP_DEPRECATED ( mp_log_n ) mp_err mp_log_u32 ( const mp_int * a , uint32_t base , uint32_t * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_log_n ) mp_err`.

**Call form `mp_log_u32`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-221)

Source: [tommath.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L555)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b09432b6bd8cbebd"></a>
## `mp_lshd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of whole internal mp_digit limbs to shift. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_lshd ( mp_int * a , int b ) MP_WUR
```

left shift by "b" digits

shift left a certain amount of digits

**Native result:** `mp_err`.

**Call shape [`mp_lshd`](../number.lm2#L2433):**

```lm2
number\bigint\libtommath\lshd(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_lshd.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lshd.c&lang=en#line-7)

Source: [bn_mp_lshd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_lshd.c#L6) · [tommath.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L396) · [tommath.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L397)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3eefdf9ddf1279f9"></a>
## `mp_mod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a mod b, 0 <= c < b

c = a mod b, 0 <= c < b if b > 0, b < c <= 0 if b < 0

**Native result:** `mp_err`.

**Call shape [`mp_mod`](../number.lm2#L2055):**

```lm2
number\bigint\libtommath\mod(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_mod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod.c&lang=en#line-7)

Source: [bn_mp_mod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mod.c#L6) · [tommath.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L498) · [tommath.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L499)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9134862c7215b2b2"></a>
## `mp_mod_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of binary bit positions to shift or retain for the power-of-two operation. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mod_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

c = a mod 2**b

calc a value mod 2**b

**Native result:** `mp_err`.

**Call shape [`mp_mod_2d`](../number.lm2#L1775):**

```lm2
number\bigint\libtommath\mod_2d(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_mod_2d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_2d.c&lang=en#line-7)

Source: [bn_mp_mod_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mod_2d.c#L6) · [tommath.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L414) · [tommath.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L415)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_244c199681f044b3"></a>
## `mp_mod_d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Single-digit modulus. † |
| `c` | `@mp_digit` | Destination for the single-digit remainder of the integer division. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mod_d ( const mp_int * a , mp_digit b , mp_digit * c ) MP_WUR
```

c = a mod b, 0 <= c < b

**Native result:** `mp_err`.

**Call shape [`mp_mod_d`](../number.lm2#L1844):**

```lm2
number\bigint\libtommath\mod_d(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_mod_d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_d.c&lang=en#line-6)

Source: [tommath.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L524) · [tommath.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L525)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_266cc35cff4714bc"></a>
## `mp_montgomery_calc_normalization`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_montgomery_calc_normalization ( mp_int * a , const mp_int * b ) MP_WUR
```

computes a = B**n mod b without division or multiplication useful for normalizing numbers in a Montgomery system.

shifts with subtractions when the result is greater than b.

The method is slightly modified to shift B unconditionally upto just under
the leading bit of b.  This saves alot of multiple precision shifting.

**Native result:** `mp_err`.

**Call shape [`mp_montgomery_calc_normalization`](../number.lm2#L2608):**

```lm2
number\bigint\libtommath\montgomery_calc_normalization(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_montgomery_calc_normalization.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_calc_normalization.c&lang=en#line-12)

Source: [bn_mp_montgomery_calc_normalization.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_calc_normalization.c#L6) · [tommath.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L600) · [tommath.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L603)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b5f6805170af69c2"></a>
## `mp_montgomery_reduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `n` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `rho` | `mp_digit` | Previously computed reduction constant for the same modulus. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_montgomery_reduce ( mp_int * x , const mp_int * n , mp_digit rho ) MP_WUR
```

computes x/R == x (mod N) via Montgomery Reduction

computes xR**-1 == x (mod N) via Montgomery Reduction

**Native result:** `mp_err`.

**Call shape [`mp_montgomery_reduce`](../number.lm2#L2644):**

```lm2
number\bigint\libtommath\montgomery_reduce(input_x input_n input_rho)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_montgomery_reduce.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_reduce.c&lang=en#line-7)

Source: [bn_mp_montgomery_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_reduce.c#L6) · [tommath.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L605) · [tommath.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L606)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_049ed31fad62616e"></a>
## `mp_montgomery_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `rho` | `@mp_digit` | Destination for the precomputed modular-reduction constant associated with the supplied modulus. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_montgomery_setup ( const mp_int * n , mp_digit * rho ) MP_WUR
```

setups the montgomery reduction

setups the montgomery reduction stuff

**Native result:** `mp_err`.

**Call shape [`mp_montgomery_setup`](../number.lm2#L2219):**

```lm2
number\bigint\libtommath\montgomery_setup(input_n input_rho)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_montgomery_setup.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_setup.c&lang=en#line-7)

Source: [bn_mp_montgomery_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_setup.c#L6) · [tommath.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L597) · [tommath.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L598)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_36b2e2a232e5145c"></a>
## `mp_mul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mul ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a * b

high level multiplication (handles sign)

**Native result:** `mp_err`.

**Call shape [`mp_mul`](../number.lm2#L2063):**

```lm2
number\bigint\libtommath\mul(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_mul.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul.c&lang=en#line-7)

Source: [bn_mp_mul.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul.c#L6) · [tommath.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L489) · [tommath.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L490)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_486af8a475fa80f7"></a>
## `mp_mul_2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mul_2 ( const mp_int * a , mp_int * b ) MP_WUR
```

b = a*2

**Native result:** `mp_err`.

**Call shape [`mp_mul_2`](../number.lm2#L2260):**

```lm2
number\bigint\libtommath\mul_2(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_mul_2.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2.c&lang=en#line-7)

Source: [bn_mp_mul_2.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_2.c#L6) · [tommath.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L411) · [tommath.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L412)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_20dda597d58ddc90"></a>
## `mp_mul_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of binary bit positions to shift or retain for the power-of-two operation. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mul_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

c = a * 2**b, implemented as c = a << b

shift left by a certain bit count

**Native result:** `mp_err`.

**Call shape [`mp_mul_2d`](../number.lm2#L1783):**

```lm2
number\bigint\libtommath\mul_2d(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_mul_2d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2d.c&lang=en#line-7)

Source: [bn_mp_mul_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_2d.c#L6) · [tommath.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L408) · [tommath.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L409)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e80714d0610555ea"></a>
## `mp_mul_d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Single-digit multiplier. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mul_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

c = a * b

multiply by a digit

**Native result:** `mp_err`.

**Call shape [`mp_mul_d`](../number.lm2#L1867):**

```lm2
number\bigint\libtommath\mul_d(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_mul_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_d.c&lang=en#line-7)

Source: [bn_mp_mul_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_d.c#L6) · [tommath.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L518) · [tommath.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L519)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b3cc9f9592b75f54"></a>
## `mp_mulmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mulmod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

d = a * b (mod c)

**Native result:** `mp_err`.

**Call shape [`mp_mulmod`](../number.lm2#L1953):**

```lm2
number\bigint\libtommath\mulmod(input_a input_b input_c input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_mulmod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mulmod.c&lang=en#line-7)

Source: [bn_mp_mulmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mulmod.c#L6) · [tommath.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L535) · [tommath.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L536)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d91ded948cc87e45"></a>
## `mp_n_root`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Positive degree of the integer root to compute. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_n_root ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Call form `mp_n_root`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-272)

Source: [tommath.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L569)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c0e5e0c8808e062d"></a>
## `mp_n_root_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Positive degree of the integer root to compute. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `fast` | `int` | Legacy algorithm-selection argument retained for API compatibility; the pinned implementation explicitly ignores it. † |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_n_root_ex ( const mp_int * a , mp_digit b , mp_int * c , int fast ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Call form `mp_n_root_ex`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-262)

Source: [tommath.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L570) · [bn_deprecated.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_deprecated.c#L234) · [bn_deprecated.c:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_deprecated.c#L262)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_500cb103e5b222ac"></a>
## `mp_neg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_neg ( const mp_int * a , mp_int * b ) MP_WUR
```

b = -a

**Native result:** `mp_err`.

**Call shape [`mp_neg`](../number.lm2#L2267):**

```lm2
number\bigint\libtommath\neg(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_neg.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_neg.c&lang=en#line-7)

Source: [bn_mp_neg.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_neg.c#L6) · [tommath.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L471) · [tommath.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L472)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3681e4c001570eff"></a>
## `mp_or`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_or ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

two complement or

**Native result:** `mp_err`.

**Call shape [`mp_or`](../number.lm2#L2071):**

```lm2
number\bigint\libtommath\or(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_or.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_or.c&lang=en#line-7)

Source: [bn_mp_or.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_or.c#L6) · [tommath.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L456)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c27f9d4f1a89b30f"></a>
## `mp_pack`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rop` | `@` | Destination buffer for the packed multiprecision integer representation. † |
| `maxcount` | `size_t` | Capacity of rop measured in packed output words. † |
| `written` | `@size_t` | Destination for the number of packed words emitted. † |
| `order` | `mp_order` | Packed-word significance order: most-significant or least-significant word first. † |
| `size` | `size_t` | Size of one packed external word in bytes. † |
| `endian` | `mp_endian` | Byte order inside each packed external word. † |
| `nails` | `size_t` | Number of unused high bits in each packed external word. † |
| `op` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_pack ( void * rop , size_t maxcount , size_t * written , mp_order order , size_t size , mp_endian endian , size_t nails , const mp_int * op ) MP_WUR
```

based on gmp's mpz_export. see http://gmplib.org/manual/Integer-Import-and-Export.html

**Native result:** `mp_err`.

**Call shape [`mp_pack`](../number.lm2#L1692):**

```lm2
number\bigint\libtommath\pack(input_rop input_maxcount input_written input_order input_size input_endian input_nails input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_pack.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack.c&lang=en#line-9)

Source: [bn_mp_pack.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_pack.c#L6) · [tommath.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L388)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_83901ec919793590"></a>
## `mp_pack_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `nails` | `size_t` | Number of unused high bits in each packed external word. † |
| `size` | `size_t` | Size of one packed external word in bytes. † |

**LMX result type:** `size_t`.

```c
size_t mp_pack_count ( const mp_int * a , size_t nails , size_t size ) MP_WUR
```

pack binary data

**Native result:** `size_t`.

**Call shape [`mp_pack_count`](../number.lm2#L2339):**

```lm2
number\bigint\libtommath\pack_count(input_a input_nails input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_pack_count.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack_count.c&lang=en#line-6)

Source: [tommath.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L386) · [tommath.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L387)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c0a71bb2daac7a72"></a>
## `mp_prime_fermat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `result` | `@mp_bool` | Destination for the probable-primality test outcome. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_prime_fermat ( const mp_int * a , const mp_int * b , mp_bool * result ) MP_WUR
```

performs one Fermat test of "a" using base "b". Sets result to 0 if composite or 1 if probable prime

performs one Fermat test.

If "a" were prime then b**a == b (mod a) since the order of
the multiplicative sub-group would be phi(a) = a-1.  That means
it would be the same as b**(a mod (a-1)) == b**1 == b (mod a).

Sets result to 1 if the congruence holds, or zero otherwise.

**Native result:** `mp_err`.

**Call shape [`mp_prime_fermat`](../number.lm2#L1992):**

```lm2
number\bigint\libtommath\prime_fermat(input_a input_b input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_prime_fermat.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_fermat.c&lang=en#line-14)

Source: [bn_mp_prime_fermat.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_fermat.c#L6) · [tommath.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L654) · [tommath.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L657)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_78856e9a69c32405"></a>
## `mp_prime_frobenius_underwood`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `result` | `@mp_bool` | Destination for the probable-primality test outcome. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_prime_frobenius_underwood ( const mp_int * N , mp_bool * result ) MP_WUR
```

performs one Frobenius test of "a" as described by Paul Underwood. Sets result to 0 if composite or 1 if probable prime

floor of positive solution of
(2^16)-1 = (a+4)*(2*a+5)
TODO: Both values are smaller than N^(1/4), would have to use a bigint
for a instead but any a biger than about 120 are already so rare that
it is possible to ignore them and still get enough pseudoprimes.
But it is still a restriction of the set of available pseudoprimes
which makes this implementation less secure if used stand-alone.

**Native result:** `mp_err`.

**Call shape [`mp_prime_frobenius_underwood`](../number.lm2#L2159):**

```lm2
number\bigint\libtommath\prime_frobenius_underwood(input_N input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_prime_frobenius_underwood.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_frobenius_underwood.c&lang=en#line-26)

Source: [bn_mp_prime_frobenius_underwood.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_frobenius_underwood.c#L13) · [tommath.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L674) · [tommath.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L677)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3643562065c28013"></a>
## `mp_prime_is_divisible`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `result` | `@mp_bool` | Destination indicating whether a small trial prime divides the candidate. † |

```c
MP_DEPRECATED ( mp_prime_is_prime ) mp_err mp_prime_is_divisible ( const mp_int * a , mp_bool * result ) MP_WUR
```

result=1 if a is divisible by one of the first PRIME_SIZE primes

**Native result:** `MP_DEPRECATED ( mp_prime_is_prime ) mp_err`.

**Call form `mp_prime_is_divisible`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-215)

Source: [tommath.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L651) · [tommath.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L652)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_641289b3554a64c4"></a>
## `mp_prime_is_prime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `t` | `int` | Requested count/control of probabilistic primality-test rounds. † |
| `result` | `@mp_bool` | Destination for the probable-primality test outcome. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_prime_is_prime ( const mp_int * a , int t , mp_bool * result ) MP_WUR
```

performs t random rounds of Miller-Rabin on "a" additional to bases 2 and 3. Also performs an initial sieve of trial division. Determines if "a" is prime with probability of error no more than (1/4)**t. Both a strong Lucas-Selfridge to complete the BPSW test and a separate Frobenius test are available at compile time. With t<0 a deterministic test is run for primes up to 318665857834031151167461. With t<13 (abs(t)-13) additional tests with sequential small primes are run starting at 43. Is Fips 186.4 compliant if called with t as computed by mp_prime_rabin_miller_trials();

Sets result to 1 if probably prime, 0 otherwise

**Native result:** `mp_err`.

**Call shape [`mp_prime_is_prime`](../number.lm2#L1752):**

```lm2
number\bigint\libtommath\prime_is_prime(input_a input_t input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_prime_is_prime.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_is_prime.c&lang=en#line-17)

Source: [tommath.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L679) · [tommath.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L693)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_016e56216d0bc901"></a>
## `mp_prime_miller_rabin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `result` | `@mp_bool` | Destination for the probable-primality test outcome. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_prime_miller_rabin ( const mp_int * a , const mp_int * b , mp_bool * result ) MP_WUR
```

performs one Miller-Rabin test of "a" using base "b". Sets result to 0 if composite or 1 if probable prime

Miller-Rabin test of "a" to the base of "b" as described in
HAC pp. 139 Algorithm 4.24

Sets result to 0 if definitely composite or 1 if probably prime.
Randomly the chance of error is no more than 1/4 and often
very much lower.

**Native result:** `mp_err`.

**Call shape [`mp_prime_miller_rabin`](../number.lm2#L2000):**

```lm2
number\bigint\libtommath\prime_miller_rabin(input_a input_b input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_prime_miller_rabin.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_miller_rabin.c&lang=en#line-13)

Source: [bn_mp_prime_miller_rabin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_miller_rabin.c#L6) · [tommath.h:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L659) · [tommath.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L662)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1b4d6b38da939111"></a>
## `mp_prime_next_prime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `t` | `int` | Requested count/control of probabilistic primality-test rounds. † |
| `bbs_style` | `int` | Nonzero requests a prime congruent to 3 modulo 4. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_prime_next_prime ( mp_int * a , int t , int bbs_style ) MP_WUR
```

finds the next prime after the number "a" using "t" trials of Miller-Rabin.

bbs_style = 1 means the prime must be congruent to 3 mod 4

**Native result:** `mp_err`.

**Call shape [`mp_prime_next_prime`](../number.lm2#L2510):**

```lm2
number\bigint\libtommath\prime_next_prime(input_a input_t input_bbs_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_prime_next_prime.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_next_prime.c&lang=en#line-11)

Source: [bn_mp_prime_next_prime.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_next_prime.c#L6) · [tommath.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L695) · [tommath.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L700)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b86a2b9115a978ef"></a>
## `mp_prime_rabin_miller_trials`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `int` | Candidate prime size in bits. † |

**LMX result type:** `int`.

```c
int mp_prime_rabin_miller_trials ( int size ) MP_WUR
```

This gives [for a given bit size] the number of trials required such that Miller-Rabin gives a prob of failure lower than 2^-96

returns # of RM trials required for a given bit size

**Native result:** `int`.

**LMX example:**

```lm2
number\bigint\libtommath\prime_rabin_miller_trials(2048)
```

Source-grounded example from the component help. Expected result: 6. Execution: NOT_RUN.

**Call shape [`mp_prime_rabin_miller_trials`](../number.lm2#L1667):**

```lm2
number\bigint\libtommath\prime_rabin_miller_trials(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_prime_rabin_miller_trials.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rabin_miller_trials.c&lang=en#line-32)

Source: [bn_mp_prime_rabin_miller_trials.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_rabin_miller_trials.c#L31) · [tommath.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L664) · [tommath.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L667)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0946b56af6bba175"></a>
## `mp_prime_rand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `t` | `int` | Requested count/control of probabilistic primality-test rounds. † |
| `size` | `int` | Candidate prime size in bits. † |
| `flags` | `int` | Prime-generation constraints such as safe-prime or congruence-to-three-modulo-four requirements. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_prime_rand ( mp_int * a , int t , int size , int flags ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_prime_rand`](../number.lm2#L2526):**

```lm2
number\bigint\libtommath\prime_rand(input_a input_t input_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_prime_rand.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rand.c&lang=en#line-139)

Source: [tommath.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L728)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0363f1f66d54e477"></a>
## `mp_prime_random_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `t` | `int` | Requested count/control of probabilistic primality-test rounds. † |
| `size` | `int` | Candidate prime size in bits. † |
| `flags` | `int` | Prime-generation constraints such as safe-prime or congruence-to-three-modulo-four requirements. † |
| `cb` | `private_mp_prime_callback` | Callback supplying random bytes for candidate-prime generation. † |
| `dat` | `@` | Application context passed to the random-byte callback. † |

```c
MP_DEPRECATED ( mp_prime_rand ) mp_err mp_prime_random_ex ( mp_int * a , int t , int size , int flags , private_mp_prime_callback cb , void * dat ) MP_WUR
```

makes a truly random prime of a given size (bits),

Flags are as follows:

MP_PRIME_BBS      - make prime congruent to 3 mod 4
MP_PRIME_SAFE     - make sure (p-1)/2 is prime as well (implies MP_PRIME_BBS)
MP_PRIME_2MSB_ON  - make the 2nd highest bit one

You have to supply a callback which fills in a buffer with random bytes.  "dat" is a parameter you can
have passed to the callback (e.g. a state or something).  This function doesn't use "dat" itself
so it can be NULL

**Native result:** `MP_DEPRECATED ( mp_prime_rand ) mp_err`.

**Call form `mp_prime_random_ex`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-28)

Source: [tommath.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L713) · [tommath.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L726)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_97f5ed29ae1080d9"></a>
## `mp_prime_strong_lucas_selfridge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `result` | `@mp_bool` | Destination for the probable-primality test outcome. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_prime_strong_lucas_selfridge ( const mp_int * a , mp_bool * result ) MP_WUR
```

performs one strong Lucas-Selfridge test of "a". Sets result to 0 if composite or 1 if probable prime

**Native result:** `mp_err`.

**Call shape [`mp_prime_strong_lucas_selfridge`](../number.lm2#L2171):**

```lm2
number\bigint\libtommath\prime_strong_lucas_selfridge(input_a input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_prime_strong_lucas_selfridge.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_strong_lucas_selfridge.c&lang=en#line-57)

Source: [tommath.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L669) · [tommath.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L672)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ec510dbc03221436"></a>
## `mp_radix_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |
| `size` | `@int` | Destination for the required string-buffer size for the selected radix. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_radix_size ( const mp_int * a , int radix , int * size ) MP_WUR
```

returns size of ASCII representation

**Native result:** `mp_err`.

**Call shape [`mp_radix_size`](../number.lm2#L1735):**

```lm2
number\bigint\libtommath\radix_size(input_a input_radix input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_radix_size.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_radix_size.c&lang=en#line-7)

Source: [bn_mp_radix_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_radix_size.c#L6) · [tommath.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L756)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3214e93c519f4119"></a>
## `mp_rand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `digits` | `int` | Number of internal mp_digit limbs in the generated random integer. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_rand ( mp_int * a , int digits ) MP_WUR
```

makes a pseudo-random mp_int of a given size

**Native result:** `mp_err`.

**Call shape [`mp_rand`](../number.lm2#L2402):**

```lm2
number\bigint\libtommath\rand(input_a input_digits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_rand.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=en#line-13)

Source: [tommath.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L425) · [tommath.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L426)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5b82b6295ee2ce15"></a>
## `mp_rand_digit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@mp_digit` | Destination for one random internal mp_digit limb. † |

```c
MP_DEPRECATED ( mp_rand ) mp_err mp_rand_digit ( mp_digit * r ) MP_WUR
```

makes a pseudo-random small int of a given size

**Native result:** `MP_DEPRECATED ( mp_rand ) mp_err`.

**Call form `mp_rand_digit`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-34)

Source: [tommath.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L427) · [tommath.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L428)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_12ca1caf1f2a83a0"></a>
## `mp_rand_source`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `source` | `mp_rand_source_source_callback` | Callback that supplies random bytes for arbitrary-precision integer generation. † |

```c
void mp_rand_source ( mp_err ( * source ) ( void * out , size_t size ) )
```

use custom random data source instead of source provided the platform

**Native result:** `void`.

**Call shape [`mp_rand_source`](../number.lm2#L2880):**

```lm2
number\bigint\libtommath\rand_source(input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_rand.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=en#line-8)

Source: [tommath.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L429) · [tommath.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L430)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1d401281a99d3c40"></a>
## `mp_read_radix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_read_radix ( mp_int * a , const char * str , int radix ) MP_WUR
```

read a string [ASCII] in a given radix

**Native result:** `mp_err`.

**Call shape [`mp_read_radix`](../number.lm2#L2354):**

```lm2
number\bigint\libtommath\read_radix(input_a input_str input_radix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_read_radix.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_read_radix.c&lang=en#line-9)

Source: [bn_mp_read_radix.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_read_radix.c#L8) · [tommath.h:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L752)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a9c9a7811d664895"></a>
## `mp_read_signed_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const_uchar_ptr` | Input bytes encoding the signed or unsigned multiprecision integer. † |
| `c` | `int` | Length of the binary input representation in bytes. † |

```c
MP_DEPRECATED ( mp_from_sbin ) mp_err mp_read_signed_bin ( mp_int * a , const unsigned char * b , int c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_from_sbin ) mp_err`.

**Call form `mp_read_signed_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-322)

Source: [tommath.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L740)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a9efc5ed0670483a"></a>
## `mp_read_unsigned_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const_uchar_ptr` | Input bytes encoding the signed or unsigned multiprecision integer. † |
| `c` | `int` | Length of the binary input representation in bytes. † |

```c
MP_DEPRECATED ( mp_from_ubin ) mp_err mp_read_unsigned_bin ( mp_int * a , const unsigned char * b , int c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_from_ubin ) mp_err`.

**Call form `mp_read_unsigned_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-293)

Source: [tommath.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L735)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5e685ac402914bfd"></a>
## `mp_reduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `m` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `mu` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_reduce ( mp_int * x , const mp_int * m , const mp_int * mu ) MP_WUR
```

Barrett Reduction, computes a (mod b) with a precomputed value c

Assumes that 0 < x <= m*m, note if 0 > x > -(m*m) then you can merely
compute the reduction as -1 * mp_reduce(mp_abs(x)) [pseudo code].

reduces x mod m, assumes 0 < x < m**2, mu is
precomputed via mp_reduce_setup.
From HAC pp.604 Algorithm 14.42

**Native result:** `mp_err`.

**Call shape [`mp_reduce`](../number.lm2#L2687):**

```lm2
number\bigint\libtommath\reduce(input_x input_m input_mu)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_reduce.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce.c&lang=en#line-10)

Source: [bn_mp_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce.c#L6) · [tommath.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L590) · [tommath.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L595)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d8f07865e7540aba"></a>
## `mp_reduce_2k`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `n` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `mp_digit` | Previously computed reduction constant for the same modulus. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_reduce_2k ( mp_int * a , const mp_int * n , mp_digit d ) MP_WUR
```

reduces a modulo b where b is of the form 2**p - k [0 <= a]

reduces a modulo n where n is of the form 2**p - d

**Native result:** `mp_err`.

**Call shape [`mp_reduce_2k`](../number.lm2#L2630):**

```lm2
number\bigint\libtommath\reduce_2k(input_a input_n input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_reduce_2k.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k.c&lang=en#line-7)

Source: [bn_mp_reduce_2k.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k.c#L6) · [tommath.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L623) · [tommath.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L624)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a7c481b0834a2316"></a>
## `mp_reduce_2k_l`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `n` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_reduce_2k_l ( mp_int * a , const mp_int * n , const mp_int * d ) MP_WUR
```

reduces a modulo b where b is of the form 2**p - k [0 <= a]

reduces a modulo n where n is of the form 2**p - d
This differs from reduce_2k since "d" can be larger
than a single digit.

**Native result:** `mp_err`.

**Call shape [`mp_reduce_2k_l`](../number.lm2#L2673):**

```lm2
number\bigint\libtommath\reduce_2k_l(input_a input_n input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_reduce_2k_l.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_l.c&lang=en#line-10)

Source: [bn_mp_reduce_2k_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_l.c#L6) · [tommath.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L632) · [tommath.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L633)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_6feb6fffda545ecc"></a>
## `mp_reduce_2k_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_digit` | Destination for the precomputed modular-reduction constant associated with the supplied modulus. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_reduce_2k_setup ( const mp_int * a , mp_digit * d ) MP_WUR
```

determines k value for 2k reduction

determines the setup value

**Native result:** `mp_err`.

**Call shape [`mp_reduce_2k_setup`](../number.lm2#L2196):**

```lm2
number\bigint\libtommath\reduce_2k_setup(input_a input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_reduce_2k_setup.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup.c&lang=en#line-7)

Source: [bn_mp_reduce_2k_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_setup.c#L6) · [tommath.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L620) · [tommath.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L621)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2870094ed61a8b14"></a>
## `mp_reduce_2k_setup_l`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_reduce_2k_setup_l ( const mp_int * a , mp_int * d ) MP_WUR
```

determines k value for 2k reduction

determines the setup value

**Native result:** `mp_err`.

**Call shape [`mp_reduce_2k_setup_l`](../number.lm2#L2286):**

```lm2
number\bigint\libtommath\reduce_2k_setup_l(input_a input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_reduce_2k_setup_l.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup_l.c&lang=en#line-7)

Source: [bn_mp_reduce_2k_setup_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_setup_l.c#L6) · [tommath.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L629) · [tommath.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L630)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f6114f046903487d"></a>
## `mp_reduce_is_2k`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_bool`.

```c
mp_bool mp_reduce_is_2k ( const mp_int * a ) MP_WUR
```

returns true if a can be reduced with mp_reduce_2k

determines if mp_reduce_2k can be used

**Native result:** `mp_bool`.

**Call shape [`mp_reduce_is_2k`](../number.lm2#L2974):**

```lm2
number\bigint\libtommath\reduce_is_2k(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_reduce_is_2k.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k.c&lang=en#line-7)

Source: [bn_mp_reduce_is_2k.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_is_2k.c#L6) · [tommath.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L617) · [tommath.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L618)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ddf698368aa81c27"></a>
## `mp_reduce_is_2k_l`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_bool`.

```c
mp_bool mp_reduce_is_2k_l ( const mp_int * a ) MP_WUR
```

returns true if a can be reduced with mp_reduce_2k_l

determines if reduce_2k_l can be used

**Native result:** `mp_bool`.

**Call shape [`mp_reduce_is_2k_l`](../number.lm2#L2980):**

```lm2
number\bigint\libtommath\reduce_is_2k_l(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_reduce_is_2k_l.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k_l.c&lang=en#line-7)

Source: [bn_mp_reduce_is_2k_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_is_2k_l.c#L6) · [tommath.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L626) · [tommath.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L627)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cb1c0ff43043e897"></a>
## `mp_reduce_setup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_reduce_setup ( mp_int * a , const mp_int * b ) MP_WUR
```

used to setup the Barrett reduction for a given modulus b

pre-calculate the value required for Barrett reduction
For a given modulus "b" it calulates the value required in "a"

**Native result:** `mp_err`.

**Call shape [`mp_reduce_setup`](../number.lm2#L2615):**

```lm2
number\bigint\libtommath\reduce_setup(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_reduce_setup.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_setup.c&lang=en#line-9)

Source: [bn_mp_reduce_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_setup.c#L6) · [tommath.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L587) · [tommath.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L588)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_30716cd3a5c41069"></a>
## `mp_root_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Positive degree of the integer root to compute. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_root_n ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

finds one of the b'th root of a, such that |c|**b <= |a|

returns error if a < 0 and b is even

find the n'th root of an integer

Result found such that (c)**b <= a and (c+1)**b > a

This algorithm uses Newton's approximation
x[i+1] = x[i] - f(x[i])/f'(x[i])
which will find the root in log(N) time where
each step involves a fair bit.

**Native result:** `mp_err`.

**Call shape [`mp_root_n`](../number.lm2#L1791):**

```lm2
number\bigint\libtommath\root_n(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_root_n.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_root_n.c&lang=en#line-15)

Source: [bn_mp_root_n.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_root_n.c#L6) · [tommath.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L563) · [tommath.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L567)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0b572148d32896ad"></a>
## `mp_root_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `uint32_t` | Positive degree of the integer root to compute. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_root_u32 ( const mp_int * a , uint32_t b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Call form `mp_root_u32`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-281)

Source: [tommath.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L568)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ec89ea52dda71902"></a>
## `mp_rshd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of whole internal mp_digit limbs to shift. † |

```c
void mp_rshd ( mp_int * a , int b )
```

right shift by "b" digits

shift right a certain amount of digits

**Native result:** `void`.

**Call shape [`mp_rshd`](../number.lm2#L2451):**

```lm2
number\bigint\libtommath\rshd(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_rshd.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rshd.c&lang=en#line-7)

Source: [bn_mp_rshd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_rshd.c#L6) · [tommath.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L393) · [tommath.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L394)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_64f7b3ffed7be063"></a>
## `mp_sbin_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `size_t`.

```c
size_t mp_sbin_size ( const mp_int * a ) MP_WUR
```

get the size for an signed equivalent

**Native result:** `size_t`.

**Call shape [`mp_sbin_size`](../number.lm2#L2990):**

```lm2
number\bigint\libtommath\sbin_size(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_sbin_size.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sbin_size.c&lang=en#line-7)

Source: [bn_mp_sbin_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sbin_size.c#L6) · [tommath.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L748)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_23260085fb192654"></a>
## `mp_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Native numeric value assigned to the multiprecision integer. † |

```c
void mp_set ( mp_int * a , mp_digit b )
```

set to single unsigned digit, up to MP_DIGIT_MAX

set to a digit

**Native result:** `void`.

**Call shape [`mp_set`](../number.lm2#L2587):**

```lm2
number\bigint\libtommath\set(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_set.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set.c&lang=en#line-7)

Source: [bn_mp_set.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_set.c#L6) · [tommath.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L350) · [tommath.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L351)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d97b97682247eeac"></a>
## `mp_set_double`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `double` | Native numeric value assigned to the multiprecision integer. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_set_double ( mp_int * a , double b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_set_double`](../number.lm2#L2389):**

```lm2
number\bigint\libtommath\set_double(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_set_double.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_double.c&lang=en#line-7)

Source: [tommath.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L302)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ba41119b5e7d809f"></a>
## `mp_set_i32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int32_t` | Native numeric value assigned to the multiprecision integer. † |

```c
void mp_set_i32 ( mp_int * a , int32_t b )
```

**Native result:** `void`.

**Call shape [`mp_set_i32`](../number.lm2#L2473):**

```lm2
number\bigint\libtommath\set_i32(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_set_i32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i32.c&lang=en#line-6) · [macro body: tommath_private.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271)

Source: [tommath.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L306)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_72d23b83bfefec63"></a>
## `mp_set_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int64_t` | Native numeric value assigned to the multiprecision integer. † |

```c
void mp_set_i64 ( mp_int * a , int64_t b )
```

**Native result:** `void`.

**Call shape [`mp_set_i64`](../number.lm2#L2495):**

```lm2
number\bigint\libtommath\set_i64(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_set_i64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i64.c&lang=en#line-6) · [macro body: tommath_private.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271)

Source: [tommath.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L316)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5144b5e315e767c4"></a>
## `mp_set_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `ulong` | Native numeric value assigned to the multiprecision integer. † |

```c
MP_DEPRECATED ( mp_set_ul ) mp_err mp_set_int ( mp_int * a , unsigned long b )
```

**Native result:** `MP_DEPRECATED ( mp_set_ul ) mp_err`.

**Call form `mp_set_int`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-158)

Source: [tommath.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L358)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4c4b5eaab6bdf421"></a>
## `mp_set_l`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `long` | Native numeric value assigned to the multiprecision integer. † |

```c
void mp_set_l ( mp_int * a , long b )
```

**Native result:** `void`.

**Call shape [`mp_set_l`](../number.lm2#L2563):**

```lm2
number\bigint\libtommath\set_l(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_set_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_l.c&lang=en#line-6) · [macro body: tommath_private.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271)

Source: [tommath.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L332)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_fca3e4b3bec760a3"></a>
## `mp_set_ll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `longlong` | Native numeric value assigned to the multiprecision integer. † |

```c
MP_DEPRECATED ( mp_set_i64 ) void mp_set_ll ( mp_int * a , long long b )
```

**Native result:** `MP_DEPRECATED ( mp_set_i64 ) void`.

**Call form `mp_set_ll`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Macro-generated implementation:** [bn_deprecated.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-206) · [macro body: tommath_private.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271)

Source: [tommath.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L342)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_fe203695bb62caa7"></a>
## `mp_set_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `ulong` | Native numeric value assigned to the multiprecision integer. † |

```c
MP_DEPRECATED ( mp_set_ul ) mp_err mp_set_long ( mp_int * a , unsigned long b )
```

**Native result:** `MP_DEPRECATED ( mp_set_ul ) mp_err`.

**Call form `mp_set_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-165)

Source: [tommath.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L359)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cfef607d4d87abd1"></a>
## `mp_set_long_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `ulonglong` | Native numeric value assigned to the multiprecision integer. † |

```c
MP_DEPRECATED ( mp_set_ull ) mp_err mp_set_long_long ( mp_int * a , unsigned long long b )
```

**Native result:** `MP_DEPRECATED ( mp_set_ull ) mp_err`.

**Call form `mp_set_long_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-172)

Source: [tommath.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L360)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_29c46e11ec87e5ad"></a>
## `mp_set_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `uint32_t` | Native numeric value assigned to the multiprecision integer. † |

```c
void mp_set_u32 ( mp_int * a , uint32_t b )
```

get integer, set integer and init with integer, behaves like two complement for negative numbers (uint32_t)

**Native result:** `void`.

**Call shape [`mp_set_u32`](../number.lm2#L2733):**

```lm2
number\bigint\libtommath\set_u32(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_set_u32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u32.c&lang=en#line-6) · [macro body: tommath_private.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257)

Source: [tommath.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L309) · [tommath.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L311)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1cb43a1015d00d1c"></a>
## `mp_set_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `uint64_t` | Native numeric value assigned to the multiprecision integer. † |

```c
void mp_set_u64 ( mp_int * a , uint64_t b )
```

get integer, set integer and init with integer, behaves like two complement for negative numbers (uint64_t)

**Native result:** `void`.

**Call shape [`mp_set_u64`](../number.lm2#L2756):**

```lm2
number\bigint\libtommath\set_u64(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_set_u64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u64.c&lang=en#line-6) · [macro body: tommath_private.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257)

Source: [tommath.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L319) · [tommath.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L321)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a775c3d9381ff682"></a>
## `mp_set_ul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `ulong` | Native numeric value assigned to the multiprecision integer. † |

```c
void mp_set_ul ( mp_int * a , unsigned long b )
```

get integer, set integer (unsigned long)

**Native result:** `void`.

**Call shape [`mp_set_ul`](../number.lm2#L2779):**

```lm2
number\bigint\libtommath\set_ul(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Macro-generated implementation:** [bn_mp_set_ul.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_ul.c&lang=en#line-6) · [macro body: tommath_private.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257)

Source: [tommath.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L335) · [tommath.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L337)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_65d0c1ad7749ee64"></a>
## `mp_set_ull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `ulonglong` | Native numeric value assigned to the multiprecision integer. † |

```c
MP_DEPRECATED ( mp_set_u64 ) void mp_set_ull ( mp_int * a , unsigned long long b )
```

get integer, set integer (unsigned long long)

**Native result:** `MP_DEPRECATED ( mp_set_u64 ) void`.

**Call form `mp_set_ull`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Macro-generated implementation:** [bn_deprecated.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-212) · [macro body: tommath_private.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257)

Source: [tommath.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L345) · [tommath.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L347)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f818a2efc282cd70"></a>
## `mp_shrink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_shrink ( mp_int * a ) MP_WUR
```

shrink ram required for a bignum

shrink a bignum

**Native result:** `mp_err`.

**Call shape [`mp_shrink`](../number.lm2#L3072):**

```lm2
number\bigint\libtommath\shrink(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_shrink.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_shrink.c&lang=en#line-7)

Source: [bn_mp_shrink.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_shrink.c#L6) · [tommath.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L282) · [tommath.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L283)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4947d9db285bfb16"></a>
## `mp_signed_bin_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_sbin_size ) int mp_signed_bin_size ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_sbin_size ) int`.

**Call form `mp_signed_bin_size`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-316)

Source: [tommath.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L739)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ef0347ba0b973f26"></a>
## `mp_signed_rsh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of binary bit positions to shift or retain for the power-of-two operation. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_signed_rsh ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

shift right by a certain bit count with sign extension

**Native result:** `mp_err`.

**Call shape [`mp_signed_rsh`](../number.lm2#L1799):**

```lm2
number\bigint\libtommath\signed_rsh(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_signed_rsh.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_signed_rsh.c&lang=en#line-7)

Source: [bn_mp_signed_rsh.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_signed_rsh.c#L6) · [tommath.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L467)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_29d19bbe125cfcf4"></a>
## `mp_sqr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_sqr ( const mp_int * a , mp_int * b ) MP_WUR
```

b = a*a

computes b = a*a

**Native result:** `mp_err`.

**Call shape [`mp_sqr`](../number.lm2#L2274):**

```lm2
number\bigint\libtommath\sqr(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_sqr.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqr.c&lang=en#line-7)

Source: [bn_mp_sqr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqr.c#L6) · [tommath.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L492) · [tommath.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L493)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0f563d79693cd2c7"></a>
## `mp_sqrmod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_sqrmod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a * a (mod b)

**Native result:** `mp_err`.

**Call shape [`mp_sqrmod`](../number.lm2#L2079):**

```lm2
number\bigint\libtommath\sqrmod(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_sqrmod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrmod.c&lang=en#line-7)

Source: [bn_mp_sqrmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrmod.c#L6) · [tommath.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L538) · [tommath.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L539)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3961f3d228006c26"></a>
## `mp_sqrt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `ret` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_sqrt ( const mp_int * arg , mp_int * ret ) MP_WUR
```

special sqrt algo

this function is less generic than mp_n_root, simpler and faster

**Native result:** `mp_err`.

**Call shape [`mp_sqrt`](../number.lm2#L2298):**

```lm2
number\bigint\libtommath\sqrt(input_arg input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_sqrt.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrt.c&lang=en#line-7)

Source: [bn_mp_sqrt.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrt.c#L6) · [tommath.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L572) · [tommath.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L573)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_20dde80af74fdca1"></a>
## `mp_sqrtmod_prime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `prime` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `ret` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_sqrtmod_prime ( const mp_int * n , const mp_int * prime , mp_int * ret ) MP_WUR
```

special sqrt (mod prime)

Tonelli-Shanks algorithm
https://en.wikipedia.org/wiki/Tonelli%E2%80%93Shanks_algorithm
https://gmplib.org/list-archives/gmp-discuss/2013-April/005300.html

**Native result:** `mp_err`.

**Call shape [`mp_sqrtmod_prime`](../number.lm2#L2109):**

```lm2
number\bigint\libtommath\sqrtmod_prime(input_n input_prime input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_sqrtmod_prime.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrtmod_prime.c&lang=en#line-12)

Source: [bn_mp_sqrtmod_prime.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrtmod_prime.c#L6) · [tommath.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L575) · [tommath.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L576)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_bd98e352b1f932dd"></a>
## `mp_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_sub ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a - b

high level subtraction (handles signs)

**Native result:** `mp_err`.

**Call shape [`mp_sub`](../number.lm2#L2087):**

```lm2
number\bigint\libtommath\sub(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_sub.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub.c&lang=en#line-7)

Source: [bn_mp_sub.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sub.c#L6) · [tommath.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L486) · [tommath.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L487)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_7d7b4366cdb86145"></a>
## `mp_sub_d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Single-digit subtrahend. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_sub_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

c = a - b

single digit subtraction

**Native result:** `mp_err`.

**Call shape [`mp_sub_d`](../number.lm2#L1875):**

```lm2
number\bigint\libtommath\sub_d(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_sub_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub_d.c&lang=en#line-7)

Source: [bn_mp_sub_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sub_d.c#L6) · [tommath.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L515) · [tommath.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L516)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4840fb75a07decef"></a>
## `mp_submod`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_submod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

d = a - b (mod c)

**Native result:** `mp_err`.

**Call shape [`mp_submod`](../number.lm2#L1962):**

```lm2
number\bigint\libtommath\submod(input_a input_b input_c input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_submod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_submod.c&lang=en#line-7)

Source: [bn_mp_submod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_submod.c#L6) · [tommath.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L532) · [tommath.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L533)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2b330026a0a322c8"></a>
## `mp_tc_and`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_and ) mp_err mp_tc_and ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a AND b (two complement)

**Native result:** `MP_DEPRECATED ( mp_and ) mp_err`.

**Call form `mp_tc_and`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-128)

Source: [tommath.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L458) · [tommath.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L459)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_29a3ec7f5530c3d9"></a>
## `mp_tc_div_2d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of binary bit positions to shift or retain for the power-of-two operation. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_signed_rsh ) mp_err mp_tc_div_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

right shift with sign extension

**Native result:** `MP_DEPRECATED ( mp_signed_rsh ) mp_err`.

**Call form `mp_tc_div_2d`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-146)

Source: [tommath.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L465) · [tommath.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L466)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9b41d7077a18fb99"></a>
## `mp_tc_or`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_or ) mp_err mp_tc_or ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a OR b (two complement)

**Native result:** `MP_DEPRECATED ( mp_or ) mp_err`.

**Call form `mp_tc_or`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-134)

Source: [tommath.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L454) · [tommath.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L455)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_daec448a93946ab0"></a>
## `mp_tc_xor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_xor ) mp_err mp_tc_xor ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a XOR b (two complement)

**Native result:** `MP_DEPRECATED ( mp_xor ) mp_err`.

**Call form `mp_tc_xor`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-140)

Source: [tommath.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L450) · [tommath.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L451)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5692dd8af0803e2d"></a>
## `mp_to_radix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `maxlen` | `size_t` | Capacity of the destination representation buffer in bytes. † |
| `written` | `@size_t` | Destination for the number of output bytes or characters written. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_to_radix ( const mp_int * a , char * str , size_t maxlen , size_t * written , int radix ) MP_WUR
```

stores a bignum as a ASCII string in a given radix (2..64)

Stores upto "size - 1" chars and always a NULL byte, puts the number of characters
written, including the '\0', in "written".

**Native result:** `mp_err`.

**Call shape [`mp_to_radix`](../number.lm2#L1911):**

```lm2
number\bigint\libtommath\to_radix(input_a input_str input_maxlen input_written input_radix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_to_radix.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_radix.c&lang=en#line-11)

Source: [bn_mp_to_radix.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_radix.c#L6) · [tommath.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L755)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2cdda95ed214c5bb"></a>
## `mp_to_sbin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `buf` | `@uchar` | Destination for the signed or unsigned binary integer representation. † |
| `maxlen` | `size_t` | Capacity of the destination representation buffer in bytes. † |
| `written` | `@size_t` | Destination for the number of output bytes or characters written. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_to_sbin ( const mp_int * a , unsigned char * buf , size_t maxlen , size_t * written ) MP_WUR
```

store in signed [big endian] format

**Native result:** `mp_err`.

**Call shape [`mp_to_sbin`](../number.lm2#L2315):**

```lm2
number\bigint\libtommath\to_sbin(input_a input_buf input_maxlen input_written)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_to_sbin.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_sbin.c&lang=en#line-7)

Source: [bn_mp_to_sbin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_sbin.c#L6) · [tommath.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L750)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_73221b50acdfd89c"></a>
## `mp_to_signed_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@uchar` | Destination for the signed or unsigned binary integer representation. † |

```c
MP_DEPRECATED ( mp_to_sbin ) mp_err mp_to_signed_bin ( const mp_int * a , unsigned char * b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_sbin ) mp_err`.

**Call form `mp_to_signed_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-328)

Source: [tommath.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L741)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_129283116da75af2"></a>
## `mp_to_signed_bin_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@uchar` | Destination for the signed or unsigned binary integer representation. † |
| `outlen` | `@ulong` | Input/output binary-buffer length: capacity on entry and encoded length on success. † |

```c
MP_DEPRECATED ( mp_to_sbin ) mp_err mp_to_signed_bin_n ( const mp_int * a , unsigned char * b , unsigned long * outlen ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_sbin ) mp_err`.

**Call form `mp_to_signed_bin_n`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-334)

Source: [tommath.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L742)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1bfed8adc91a5f78"></a>
## `mp_to_ubin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `buf` | `@uchar` | Destination for the signed or unsigned binary integer representation. † |
| `maxlen` | `size_t` | Capacity of the destination representation buffer in bytes. † |
| `written` | `@size_t` | Destination for the number of output bytes or characters written. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_to_ubin ( const mp_int * a , unsigned char * buf , size_t maxlen , size_t * written ) MP_WUR
```

store in unsigned [big endian] format

**Native result:** `mp_err`.

**Call shape [`mp_to_ubin`](../number.lm2#L2324):**

```lm2
number\bigint\libtommath\to_ubin(input_a input_buf input_maxlen input_written)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_to_ubin.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_ubin.c&lang=en#line-7)

Source: [bn_mp_to_ubin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_ubin.c#L6) · [tommath.h:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L746)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_dadc010eca5339ea"></a>
## `mp_to_unsigned_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@uchar` | Destination for the signed or unsigned binary integer representation. † |

```c
MP_DEPRECATED ( mp_to_ubin ) mp_err mp_to_unsigned_bin ( const mp_int * a , unsigned char * b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_ubin ) mp_err`.

**Call form `mp_to_unsigned_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-299)

Source: [tommath.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L736)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0ffb1d8448bd98fb"></a>
## `mp_to_unsigned_bin_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@uchar` | Destination for the signed or unsigned binary integer representation. † |
| `outlen` | `@ulong` | Input/output binary-buffer length: capacity on entry and encoded length on success. † |

```c
MP_DEPRECATED ( mp_to_ubin ) mp_err mp_to_unsigned_bin_n ( const mp_int * a , unsigned char * b , unsigned long * outlen ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_ubin ) mp_err`.

**Call form `mp_to_unsigned_bin_n`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-305)

Source: [tommath.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L737)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c63dea798718a2c4"></a>
## `mp_toradix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |

```c
MP_DEPRECATED ( mp_to_radix ) mp_err mp_toradix ( const mp_int * a , char * str , int radix ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_radix ) mp_err`.

**Call form `mp_toradix`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-354)

Source: [tommath.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L753)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cae0ffc1e379c7a2"></a>
## `mp_toradix_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |
| `maxlen` | `int` | Capacity of the destination representation buffer in bytes. † |

```c
MP_DEPRECATED ( mp_to_radix ) mp_err mp_toradix_n ( const mp_int * a , char * str , int radix , int maxlen ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_radix ) mp_err`.

**Call form `mp_toradix_n`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-345)

Source: [tommath.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L754)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_626bb659695a1e30"></a>
## `mp_ubin_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `size_t`.

```c
size_t mp_ubin_size ( const mp_int * a ) MP_WUR
```

get the size for an unsigned equivalent

**Native result:** `size_t`.

**Call shape [`mp_ubin_size`](../number.lm2#L2996):**

```lm2
number\bigint\libtommath\ubin_size(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_ubin_size.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_ubin_size.c&lang=en#line-7)

Source: [bn_mp_ubin_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_ubin_size.c#L6) · [tommath.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L744)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ea42969b9745009f"></a>
## `mp_unpack`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rop` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `count` | `size_t` | Number of packed source words to import. † |
| `order` | `mp_order` | Packed-word significance order: most-significant or least-significant word first. † |
| `size` | `size_t` | Size of one packed external word in bytes. † |
| `endian` | `mp_endian` | Byte order inside each packed external word. † |
| `nails` | `size_t` | Number of unused high bits in each packed external word. † |
| `op` | `const_void_ptr` | Source packed-word representation of the multiprecision integer. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_unpack ( mp_int * rop , size_t count , mp_order order , size_t size , mp_endian endian , size_t nails , const void * op ) MP_WUR
```

unpack binary data

based on gmp's mpz_import.
see http://gmplib.org/manual/Integer-Import-and-Export.html

**Native result:** `mp_err`.

**Call shape [`mp_unpack`](../number.lm2#L2710):**

```lm2
number\bigint\libtommath\unpack(input_rop input_count input_order input_size input_endian input_nails input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_unpack.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_unpack.c&lang=en#line-9)

Source: [bn_mp_unpack.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_unpack.c#L6) · [tommath.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L382) · [tommath.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L383)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_191d70292c07264e"></a>
## `mp_unsigned_bin_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_ubin_size ) int mp_unsigned_bin_size ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_ubin_size ) int`.

**Call form `mp_unsigned_bin_size`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-287)

Source: [tommath.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L734)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2a44efa7e77c9700"></a>
## `mp_xor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@const_mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_xor ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

two complement xor

**Native result:** `mp_err`.

**Call shape [`mp_xor`](../number.lm2#L2095):**

```lm2
number\bigint\libtommath\xor(input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_xor.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_xor.c&lang=en#line-7)

Source: [bn_mp_xor.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_xor.c#L6) · [tommath.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L452)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_16fed40bb227fa14"></a>
## `mp_zero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
void mp_zero ( mp_int * a )
```

set to zero

**Native result:** `void`.

**Call shape [`mp_zero`](../number.lm2#L3093):**

```lm2
number\bigint\libtommath\zero(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [bn_mp_zero.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_zero.c&lang=en#line-7)

Source: [bn_mp_zero.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_zero.c#L6) · [tommath.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L297) · [tommath.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L298)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)
