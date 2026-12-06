# base:libtommath — method reference

Pinned source version: `1.3.0`. License: Unlicense.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_7bf0305c58d102b4"></a>
## `mp_2expt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |

```c
mp_err mp_2expt ( mp_int * a , int b ) MP_WUR
```

computes a = 2**b

computes a = 2**b

Simple algorithm which zeroes the int, grows it then just sets one bit
as required.

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\op_2expt(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_2expt.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_2expt.c#L6) · [tommath.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L417) · [tommath.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L418)


<a id="method-capi_f48f701633b0e71e"></a>
## `mp_abs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_abs ( const mp_int * a , mp_int * b ) MP_WUR
```

b = |a|

b = |a|

Simple function copies the input and fixes the sign to positive

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\abs(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_abs.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_abs.c#L6) · [tommath.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L474) · [tommath.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L475)


<a id="method-capi_03a2cbfe161da319"></a>
## `mp_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_add ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a + b

high level addition (handles signs)

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\add(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_add.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_add.c#L6) · [tommath.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L483) · [tommath.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L484)


<a id="method-capi_6c2c62ecfa3479fe"></a>
## `mp_add_d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_digit` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_add_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

c = a + b

single digit addition

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\add_d(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_add_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_add_d.c#L6) · [tommath.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L512) · [tommath.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L513)


<a id="method-capi_9255715cc5162f3a"></a>
## `mp_addmod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `const mp_int *` | Parameter of the source C declaration. |
| `d` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_addmod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

d = a + b (mod c)

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\addmod(a := input_a; b := input_b; c := input_c; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_addmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_addmod.c#L6) · [tommath.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L529) · [tommath.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L530)


<a id="method-capi_a961e3c61cc8ca81"></a>
## `mp_and`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_and ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

two complement and

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\and(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_and.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_and.c#L6) · [tommath.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L460)


<a id="method-capi_f8d948a89afb2526"></a>
## `mp_clamp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
number\bigint\libtommath\clamp(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_clamp.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_clamp.c#L6) · [tommath.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L369) · [tommath.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L370)


<a id="method-capi_b2d0947fc601d6d9"></a>
## `mp_clear`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |

```c
void mp_clear ( mp_int * a )
```

free a bignum

clear one (frees)

**Native result:** `void`.

**Call shape:**

```lm2
number\bigint\libtommath\clear(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_clear.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_clear.c#L6) · [tommath.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L270) · [tommath.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L271)


<a id="method-capi_b740e224d8a03aea"></a>
## `mp_clear_multi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mp` | `mp_int *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
void mp_clear_multi ( mp_int * mp , ... ) MP_NULL_TERMINATED
```

clear a null terminated series of arguments

**Native result:** `void`.

**Call form:** variadic arguments require a finite typed specialization

Source: [tommath.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L276) · [tommath.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L277)


<a id="method-capi_704cd97626f0a092"></a>
## `mp_cmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |

```c
mp_ord mp_cmp ( const mp_int * a , const mp_int * b ) MP_WUR
```

compare a to b

compare two ints (signed)

**Native result:** `mp_ord`.

**Call shape:**

```lm2
number\bigint\libtommath\cmp(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_cmp.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp.c#L6) · [tommath.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L477) · [tommath.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L478)


<a id="method-capi_534f0222676992be"></a>
## `mp_cmp_d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_digit` | Parameter of the source C declaration. |

```c
mp_ord mp_cmp_d ( const mp_int * a , mp_digit b ) MP_WUR
```

compare against a single digit

compare a digit

**Native result:** `mp_ord`.

**Call shape:**

```lm2
number\bigint\libtommath\cmp_d(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_cmp_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp_d.c#L6) · [tommath.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L509) · [tommath.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L510)


<a id="method-capi_9c6423daf619404a"></a>
## `mp_cmp_mag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |

```c
mp_ord mp_cmp_mag ( const mp_int * a , const mp_int * b ) MP_WUR
```

compare |a| to |b|

compare maginitude of two ints (unsigned)

**Native result:** `mp_ord`.

**Call shape:**

```lm2
number\bigint\libtommath\cmp_mag(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_cmp_mag.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp_mag.c#L6) · [tommath.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L480) · [tommath.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L481)


<a id="method-capi_9670897f3a7aa1e7"></a>
## `mp_cnt_lsb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
int mp_cnt_lsb ( const mp_int * a ) MP_WUR
```

Counts the number of lsbs which are zero before the first zero bit

**Native result:** `int`.

**Call shape:**

```lm2
number\bigint\libtommath\cnt_lsb(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_cnt_lsb.c:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cnt_lsb.c#L10) · [tommath.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L420) · [tommath.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L421)


<a id="method-capi_43aee53d3bdb5673"></a>
## `mp_complement`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_complement ( const mp_int * a , mp_int * b ) MP_WUR
```

b = ~a (bitwise not, two complement)

b = ~a

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\complement(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_complement.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_complement.c#L6) · [tommath.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L462) · [tommath.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L463)


<a id="method-capi_f505c364daa01929"></a>
## `mp_copy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_copy ( const mp_int * a , mp_int * b ) MP_WUR
```

copy, b = a

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\copy(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_copy.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_copy.c#L6) · [tommath.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L363) · [tommath.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L364)


<a id="method-capi_4bbad46bb4a08c8e"></a>
## `mp_count_bits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
int mp_count_bits ( const mp_int * a ) MP_WUR
```

---> radix conversion <---

returns the number of bits in an int

**Native result:** `int`.

**Call shape:**

```lm2
number\bigint\libtommath\count_bits(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_count_bits.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_count_bits.c#L6) · [tommath.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L730) · [tommath.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L731)


<a id="method-capi_4f3c05bc6a799252"></a>
## `mp_decr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_decr ( mp_int * a ) MP_WUR
```

Decrement "a" by one like "a--". Changes input!

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\decr(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_decr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_decr.c#L6) · [tommath.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L504) · [tommath.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L505)


<a id="method-capi_c19155abc8c40dd9"></a>
## `mp_div`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |
| `d` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_div ( const mp_int * a , const mp_int * b , mp_int * c , mp_int * d ) MP_WUR
```

a/b => cb + d == a

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\div(a := input_a; b := input_b; c := input_c; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L495) · [tommath.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L496)


<a id="method-capi_64a128886b35665d"></a>
## `mp_div_2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_div_2 ( const mp_int * a , mp_int * b ) MP_WUR
```

b = a/2

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\div_2(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_div_2.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_2.c#L6) · [tommath.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L402) · [tommath.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L403)


<a id="method-capi_d587a1e8459aa0f1"></a>
## `mp_div_2d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |
| `d` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_div_2d ( const mp_int * a , int b , mp_int * c , mp_int * d ) MP_WUR
```

c = a / 2**b, implemented as c = a >> b

shift right by a certain bit count (store quotient in c, optional remainder in d)

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\div_2d(a := input_a; b := input_b; c := input_c; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_div_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_2d.c#L6) · [tommath.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L399) · [tommath.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L400)


<a id="method-capi_3f7d19478fbf95a1"></a>
## `mp_div_3`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |
| `d` | `mp_digit *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_div_d ) mp_err mp_div_3 ( const mp_int * a , mp_int * c , mp_digit * d ) MP_WUR
```

a/3 => 3c + d == a

**Native result:** `MP_DEPRECATED ( mp_div_d ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L405) · [tommath.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L406)


<a id="method-capi_23b30b0685478908"></a>
## `mp_div_d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_digit` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |
| `d` | `mp_digit *` | Parameter of the source C declaration. |

```c
mp_err mp_div_d ( const mp_int * a , mp_digit b , mp_int * c , mp_digit * d ) MP_WUR
```

a/b => cb + d == a

single digit division (based on routine from MPI)

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\div_d(a := input_a; b := input_b; c := input_c; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_div_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_d.c#L6) · [tommath.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L521) · [tommath.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L522)


<a id="method-capi_1fcb3bc6774ec982"></a>
## `mp_dr_is_modulus`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
mp_bool mp_dr_is_modulus ( const mp_int * a ) MP_WUR
```

returns 1 if a is a valid DR modulus

determines if a number is a valid DR modulus

**Native result:** `mp_bool`.

**Call shape:**

```lm2
number\bigint\libtommath\dr_is_modulus(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_dr_is_modulus.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_is_modulus.c#L6) · [tommath.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L608) · [tommath.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L609)


<a id="method-capi_9978f7ce57f85710"></a>
## `mp_dr_reduce`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `mp_int *` | Parameter of the source C declaration. |
| `n` | `const mp_int *` | Parameter of the source C declaration. |
| `k` | `mp_digit` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
number\bigint\libtommath\dr_reduce(x := input_x; n := input_n; k := input_k)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_dr_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_reduce.c#L6) · [tommath.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L614) · [tommath.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L615)


<a id="method-capi_9ad190ad064b1d0c"></a>
## `mp_dr_setup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `d` | `mp_digit *` | Parameter of the source C declaration. |

```c
void mp_dr_setup ( const mp_int * a , mp_digit * d )
```

sets the value of "d" required for mp_dr_reduce

determines the setup value

**Native result:** `void`.

**Call shape:**

```lm2
number\bigint\libtommath\dr_setup(a := input_a; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_dr_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_setup.c#L6) · [tommath.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L611) · [tommath.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L612)


<a id="method-capi_55f02c9fae6fb6c6"></a>
## `mp_error_to_string`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `code` | `mp_err` | Parameter of the source C declaration. |

```c
const char * mp_error_to_string ( mp_err code ) MP_WUR
```

error code to char* string

return a char * string for a given code

**Native result:** `const char *`.

**Call shape:**

```lm2
number\bigint\libtommath\error_to_string(code := input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_error_to_string.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_error_to_string.c#L6) · [tommath.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L263) · [tommath.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L264)


<a id="method-capi_91fa7c0c1f9a25a4"></a>
## `mp_exch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_int *` | Parameter of the source C declaration. |

```c
void mp_exch ( mp_int * a , mp_int * b )
```

exchange two ints

swap the elements of two integers, for cases where you can't simply swap the
mp_int pointers around

**Native result:** `void`.

**Call shape:**

```lm2
number\bigint\libtommath\exch(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_exch.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exch.c#L6) · [tommath.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L279) · [tommath.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L280)


<a id="method-capi_0fc6532b84edda47"></a>
## `mp_export`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rop` | `void *` | Parameter of the source C declaration. |
| `countp` | `size_t *` | Parameter of the source C declaration. |
| `order` | `int` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `endian` | `int` | Parameter of the source C declaration. |
| `nails` | `size_t` | Parameter of the source C declaration. |
| `op` | `const mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_pack ) mp_err mp_export ( void * rop , size_t * countp , int order , size_t size , int endian , size_t nails , const mp_int * op ) MP_WUR
```

export binary data

**Native result:** `MP_DEPRECATED ( mp_pack ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L373) · [tommath.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L374)


<a id="method-capi_e51991dbf753d87d"></a>
## `mp_expt_d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_digit` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L560)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_faa180432200c00b"></a>
## `mp_expt_d_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_digit` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |
| `fast` | `int` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_d_ex ( const mp_int * a , mp_digit b , mp_int * c , int fast ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L561)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a780d15b3d001aeb"></a>
## `mp_expt_n`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_expt_n ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

c = a**b

calculate c = a**b  using a square-multiply algorithm

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\expt_n(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_expt_n.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_expt_n.c#L6) · [tommath.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L557) · [tommath.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L558)


<a id="method-capi_e96d4cc438076720"></a>
## `mp_expt_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `uint32_t` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_u32 ( const mp_int * a , uint32_t b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L559)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d958ebb15a49453"></a>
## `mp_exptmod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `G` | `const mp_int *` | Parameter of the source C declaration. |
| `X` | `const mp_int *` | Parameter of the source C declaration. |
| `P` | `const mp_int *` | Parameter of the source C declaration. |
| `Y` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_exptmod ( const mp_int * G , const mp_int * X , const mp_int * P , mp_int * Y ) MP_WUR
```

Y = G**X (mod P)

this is a shell function that calls either the normal or Montgomery
exptmod functions.  Originally the call to the montgomery code was
embedded in the normal function but that wasted alot of stack space
for nothing (since 99% of the time the Montgomery code would be called)

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\exptmod(G := input_G; X := input_X; P := input_P; Y := input_Y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_exptmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exptmod.c#L6) · [tommath.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L635) · [tommath.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L636)


<a id="method-capi_cf3d22fd7e46915b"></a>
## `mp_exteuclid`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `U1` | `mp_int *` | Parameter of the source C declaration. |
| `U2` | `mp_int *` | Parameter of the source C declaration. |
| `U3` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_exteuclid ( const mp_int * a , const mp_int * b , mp_int * U1 , mp_int * U2 , mp_int * U3 ) MP_WUR
```

produces value such that U1*a + U2*b = U3

Extended euclidean algorithm of (a, b) produces
a*u1 + b*u2 = u3

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\exteuclid(a := input_a; b := input_b; U1 := input_U1; U2 := input_U2; U3 := input_U3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_exteuclid.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exteuclid.c#L6) · [tommath.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L547) · [tommath.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L548)


<a id="method-capi_608cf2ee02bed00d"></a>
## `mp_fread`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `radix` | `int` | Parameter of the source C declaration. |
| `stream` | `FILE *` | Parameter of the source C declaration. |

```c
mp_err mp_fread ( mp_int * a , int radix , FILE * stream ) MP_WUR
```

read a bigint from a file stream in ASCII

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\fread(a := input_a; radix := input_radix; stream := input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_fread.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_fread.c#L7) · [tommath.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L759)


<a id="method-capi_426a4324c0e76b23"></a>
## `mp_from_sbin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `buf` | `const unsigned char *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
mp_err mp_from_sbin ( mp_int * a , const unsigned char * buf , size_t size ) MP_WUR
```

read signed bin, big endian, first byte is 0==positive or 1==negative

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\from_sbin(a := input_a; buf := input_buf; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_from_sbin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_from_sbin.c#L6) · [tommath.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L749)


<a id="method-capi_09b55f04473abaa4"></a>
## `mp_from_ubin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `buf` | `const unsigned char *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
mp_err mp_from_ubin ( mp_int * a , const unsigned char * buf , size_t size ) MP_WUR
```

reads a unsigned char array, assumes the msb is stored first [big endian]

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\from_ubin(a := input_a; buf := input_buf; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_from_ubin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_from_ubin.c#L6) · [tommath.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L745)


<a id="method-capi_925a00adad70bbc7"></a>
## `mp_fwrite`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `radix` | `int` | Parameter of the source C declaration. |
| `stream` | `FILE *` | Parameter of the source C declaration. |

```c
mp_err mp_fwrite ( const mp_int * a , int radix , FILE * stream ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\fwrite(a := input_a; radix := input_radix; stream := input_stream)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L760)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_957948db98088987"></a>
## `mp_gcd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_gcd ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = (a, b)

Greatest Common Divisor using the binary method

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\gcd(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_gcd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_gcd.c#L6) · [tommath.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L544) · [tommath.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L545)


<a id="method-capi_32cab9aadde67e17"></a>
## `mp_get_bit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( s_mp_get_bit ) int mp_get_bit ( const mp_int * a , int b ) MP_WUR
```

Checks the bit at position b and returns MP_YES if the bit is 1, MP_NO if it is 0 and MP_VAL in case of error

**Native result:** `MP_DEPRECATED ( s_mp_get_bit ) int`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L444) · [tommath.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L448)


<a id="method-capi_7bb8b38fbbb2da64"></a>
## `mp_get_double`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
double mp_get_double ( const mp_int * a ) MP_WUR
```

get and set doubles

**Native result:** `double`.

**Call shape:**

```lm2
number\bigint\libtommath\get_double(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L300) · [tommath.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L301)


<a id="method-capi_e7123a0906c409f3"></a>
## `mp_get_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
int32_t mp_get_i32 ( const mp_int * a ) MP_WUR
```

get integer, set integer and init with integer (int32_t)

**Native result:** `int32_t`.

**Call shape:**

```lm2
number\bigint\libtommath\get_i32(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L304) · [tommath.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L305)


<a id="method-capi_c9350ec5cc24ef65"></a>
## `mp_get_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
int64_t mp_get_i64 ( const mp_int * a ) MP_WUR
```

get integer, set integer and init with integer (int64_t)

**Native result:** `int64_t`.

**Call shape:**

```lm2
number\bigint\libtommath\get_i64(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L314) · [tommath.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L315)


<a id="method-capi_08da9e5ced56110e"></a>
## `mp_get_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_get_mag_u32 / mp_get_u32 ) unsigned long mp_get_int ( const mp_int * a ) MP_WUR
```

get integer, set integer and init with integer (deprecated)

**Native result:** `MP_DEPRECATED ( mp_get_mag_u32 / mp_get_u32 ) unsigned long`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L354) · [tommath.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L355)


<a id="method-capi_067256a088606b31"></a>
## `mp_get_l`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
long mp_get_l ( const mp_int * a ) MP_WUR
```

get integer, set integer (long)

**Native result:** `long`.

**Call shape:**

```lm2
number\bigint\libtommath\get_l(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L330) · [tommath.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L331)


<a id="method-capi_98c2e1e97bce49da"></a>
## `mp_get_ll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_get_i64 ) long long mp_get_ll ( const mp_int * a ) MP_WUR
```

get integer, set integer (long long)

**Native result:** `MP_DEPRECATED ( mp_get_i64 ) long long`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L340) · [tommath.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L341)


<a id="method-capi_e22a4119a07b9d1e"></a>
## `mp_get_long`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_get_mag_ul / mp_get_ul ) unsigned long mp_get_long ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_mag_ul / mp_get_ul ) unsigned long`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L356)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d8e24dc8034caa63"></a>
## `mp_get_long_long`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_get_mag_u64 / mp_get_u64 ) unsigned long long mp_get_long_long ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_mag_u64 / mp_get_u64 ) unsigned long long`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L357)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2981800eef7812b1"></a>
## `mp_get_mag_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
uint32_t mp_get_mag_u32 ( const mp_int * a ) MP_WUR
```

get magnitude

**Native result:** `uint32_t`.

**Call shape:**

```lm2
number\bigint\libtommath\get_mag_u32(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L324) · [tommath.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L325)


<a id="method-capi_7f39d6886f66be56"></a>
## `mp_get_mag_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
uint64_t mp_get_mag_u64 ( const mp_int * a ) MP_WUR
```

**Native result:** `uint64_t`.

**Call shape:**

```lm2
number\bigint\libtommath\get_mag_u64(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L326)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c72f443e540b268"></a>
## `mp_get_mag_ul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
unsigned long mp_get_mag_ul ( const mp_int * a ) MP_WUR
```

**Native result:** `unsigned long`.

**Call shape:**

```lm2
number\bigint\libtommath\get_mag_ul(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L327)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_80db944468b6045c"></a>
## `mp_get_mag_ull`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_get_mag_u64 ) unsigned long long mp_get_mag_ull ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_mag_u64 ) unsigned long long`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L328)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07adb676375e08b3"></a>
## `mp_grow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |

```c
mp_err mp_grow ( mp_int * a , int size ) MP_WUR
```

grow an int to a given size

grow as required

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\grow(a := input_a; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_grow.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_grow.c#L6) · [tommath.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L285) · [tommath.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L286)


<a id="method-capi_c6f34384de7490a4"></a>
## `mp_import`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rop` | `mp_int *` | Parameter of the source C declaration. |
| `count` | `size_t` | Parameter of the source C declaration. |
| `order` | `int` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `endian` | `int` | Parameter of the source C declaration. |
| `nails` | `size_t` | Parameter of the source C declaration. |
| `op` | `const void *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_unpack ) mp_err mp_import ( mp_int * rop , size_t count , int order , size_t size , int endian , size_t nails , const void * op ) MP_WUR
```

import binary data

**Native result:** `MP_DEPRECATED ( mp_unpack ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L377) · [tommath.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L378)


<a id="method-capi_1f7658d910c8c9ee"></a>
## `mp_incr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_incr ( mp_int * a ) MP_WUR
```

Increment "a" by one like "a++". Changes input!

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\incr(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_incr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_incr.c#L6) · [tommath.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L501) · [tommath.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L502)


<a id="method-capi_cb2a6d9bbfc3fddf"></a>
## `mp_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_init ( mp_int * a ) MP_WUR
```

init a bignum

init a new mp_int

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\init(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_init.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init.c#L6) · [tommath.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L267) · [tommath.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L268)


<a id="method-capi_53d36f2f4c60e9fb"></a>
## `mp_init_copy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_init_copy ( mp_int * a , const mp_int * b ) MP_WUR
```

inits and copies, a = b

creates "a" then copies b into it

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\init_copy(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_init_copy.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_copy.c#L6) · [tommath.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L366) · [tommath.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L367)


<a id="method-capi_8a5a7cf8d76bf5f0"></a>
## `mp_init_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `int32_t` | Parameter of the source C declaration. |

```c
mp_err mp_init_i32 ( mp_int * a , int32_t b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\init_i32(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L307)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_91a9cbdd4e4e1854"></a>
## `mp_init_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `int64_t` | Parameter of the source C declaration. |

```c
mp_err mp_init_i64 ( mp_int * a , int64_t b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\init_i64(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L317)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dc50ad3b4609725e"></a>
## `mp_init_l`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `long` | Parameter of the source C declaration. |

```c
mp_err mp_init_l ( mp_int * a , long b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\init_l(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L333)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_599af3be7720a827"></a>
## `mp_init_ll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `long long` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_init_i64 ) mp_err mp_init_ll ( mp_int * a , long long b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_init_i64 ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L343)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d55bf0188cd67d83"></a>
## `mp_init_multi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mp` | `mp_int *` | Parameter of the source C declaration. |
| `varargs` | `...` | Parameter of the source C declaration. |

Additional arguments are variadic; a concrete native specialization is required.

```c
mp_err mp_init_multi ( mp_int * mp , ... ) MP_NULL_TERMINATED MP_WUR
```

init a null terminated series of arguments

**Native result:** `mp_err`.

**Call form:** variadic arguments require a finite typed specialization

Source: [tommath.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L273) · [tommath.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L274)


<a id="method-capi_3db1938bde4a60f0"></a>
## `mp_init_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_digit` | Parameter of the source C declaration. |

```c
mp_err mp_init_set ( mp_int * a , mp_digit b ) MP_WUR
```

initialize and set a digit

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\init_set(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_init_set.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_set.c#L6) · [tommath.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L352)


<a id="method-capi_31a7332a96b2a366"></a>
## `mp_init_set_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `unsigned long` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_init_ul ) mp_err mp_init_set_int ( mp_int * a , unsigned long b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_init_ul ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L361)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e5ca473c67c58de4"></a>
## `mp_init_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |

```c
mp_err mp_init_size ( mp_int * a , int size ) MP_WUR
```

init to a given number of digits

init an mp_init for a given size

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\init_size(a := input_a; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_init_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_size.c#L6) · [tommath.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L288) · [tommath.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L289)


<a id="method-capi_f47b19ba33c66943"></a>
## `mp_init_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `uint32_t` | Parameter of the source C declaration. |

```c
mp_err mp_init_u32 ( mp_int * a , uint32_t b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\init_u32(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L312)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63dfcf291fca99f5"></a>
## `mp_init_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `uint64_t` | Parameter of the source C declaration. |

```c
mp_err mp_init_u64 ( mp_int * a , uint64_t b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\init_u64(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L322)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dfffac776edb1703"></a>
## `mp_init_ul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `unsigned long` | Parameter of the source C declaration. |

```c
mp_err mp_init_ul ( mp_int * a , unsigned long b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\init_ul(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L338)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c355d766de326d31"></a>
## `mp_init_ull`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `unsigned long long` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_init_u64 ) mp_err mp_init_ull ( mp_int * a , unsigned long long b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_init_u64 ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L348)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2c63e5d25bbf9a8d"></a>
## `mp_invmod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_invmod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = 1/a (mod b)

hac 14.61, pp608

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\invmod(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_invmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_invmod.c#L6) · [tommath.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L541) · [tommath.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L542)


<a id="method-capi_3cb3a209ffa2e9ec"></a>
## `mp_is_square`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg` | `const mp_int *` | Parameter of the source C declaration. |
| `ret` | `mp_bool *` | Parameter of the source C declaration. |

```c
mp_err mp_is_square ( const mp_int * arg , mp_bool * ret ) MP_WUR
```

is number a square?

Store non-zero to ret if arg is square, and zero if not

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\is_square(arg := input_arg; ret := input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_is_square.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_is_square.c#L28) · [tommath.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L578) · [tommath.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L579)


<a id="method-capi_61830b6d38b9039d"></a>
## `mp_iseven`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
mp_bool mp_iseven ( const mp_int * a ) MP_WUR
```

---> Basic Manipulations <---

**Native result:** `mp_bool`.

**Call shape:**

```lm2
number\bigint\libtommath\iseven(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L291) · [tommath.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L293)


<a id="method-capi_d7e4ae3a77aee60e"></a>
## `mp_isodd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
mp_bool mp_isodd ( const mp_int * a ) MP_WUR
```

**Native result:** `mp_bool`.

**Call shape:**

```lm2
number\bigint\libtommath\isodd(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L294)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07e0ef36e514c2ef"></a>
## `mp_jacobi`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `n` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_kronecker ) mp_err mp_jacobi ( const mp_int * a , const mp_int * n , int * c ) MP_WUR
```

computes the jacobi c = (a | n) (or Legendre if b is prime)

**Native result:** `MP_DEPRECATED ( mp_kronecker ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L581) · [tommath.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L582)


<a id="method-capi_fad1032de6d70a03"></a>
## `mp_kronecker`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `p` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `int *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
number\bigint\libtommath\kronecker(a := input_a; p := input_p; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_kronecker.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_kronecker.c#L7) · [tommath.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L584) · [tommath.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L585)


<a id="method-capi_fb359c2124716241"></a>
## `mp_lcm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_lcm ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = [a, b] or (a*b)/(a, b)

computes least common multiple as |a*b|/(a, b)

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\lcm(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_lcm.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_lcm.c#L6) · [tommath.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L550) · [tommath.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L551)


<a id="method-capi_d5b4081c9fd2e24d"></a>
## `mp_log_n`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `base` | `int` | Parameter of the source C declaration. |
| `c` | `int *` | Parameter of the source C declaration. |

```c
mp_err mp_log_n ( const mp_int * a , int base , int * c ) MP_WUR
```

Integer logarithm to integer base

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\log_n(a := input_a; base := input_base; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L553) · [tommath.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L554)


<a id="method-capi_77d4ecf2485fd4db"></a>
## `mp_log_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `base` | `uint32_t` | Parameter of the source C declaration. |
| `c` | `uint32_t *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_log_n ) mp_err mp_log_u32 ( const mp_int * a , uint32_t base , uint32_t * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_log_n ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L555)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b09432b6bd8cbebd"></a>
## `mp_lshd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |

```c
mp_err mp_lshd ( mp_int * a , int b ) MP_WUR
```

left shift by "b" digits

shift left a certain amount of digits

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\lshd(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_lshd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_lshd.c#L6) · [tommath.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L396) · [tommath.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L397)


<a id="method-capi_3eefdf9ddf1279f9"></a>
## `mp_mod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_mod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a mod b, 0 <= c < b

c = a mod b, 0 <= c < b if b > 0, b < c <= 0 if b < 0

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\mod(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_mod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mod.c#L6) · [tommath.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L498) · [tommath.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L499)


<a id="method-capi_9134862c7215b2b2"></a>
## `mp_mod_2d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_mod_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

c = a mod 2**b

calc a value mod 2**b

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\mod_2d(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_mod_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mod_2d.c#L6) · [tommath.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L414) · [tommath.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L415)


<a id="method-capi_244c199681f044b3"></a>
## `mp_mod_d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_digit` | Parameter of the source C declaration. |
| `c` | `mp_digit *` | Parameter of the source C declaration. |

```c
mp_err mp_mod_d ( const mp_int * a , mp_digit b , mp_digit * c ) MP_WUR
```

c = a mod b, 0 <= c < b

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\mod_d(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L524) · [tommath.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L525)


<a id="method-capi_266cc35cff4714bc"></a>
## `mp_montgomery_calc_normalization`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_montgomery_calc_normalization ( mp_int * a , const mp_int * b ) MP_WUR
```

computes a = B**n mod b without division or multiplication useful for normalizing numbers in a Montgomery system.

shifts with subtractions when the result is greater than b.

The method is slightly modified to shift B unconditionally upto just under
the leading bit of b.  This saves alot of multiple precision shifting.

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\montgomery_calc_normalization(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_montgomery_calc_normalization.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_calc_normalization.c#L6) · [tommath.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L600) · [tommath.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L603)


<a id="method-capi_b5f6805170af69c2"></a>
## `mp_montgomery_reduce`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `mp_int *` | Parameter of the source C declaration. |
| `n` | `const mp_int *` | Parameter of the source C declaration. |
| `rho` | `mp_digit` | Parameter of the source C declaration. |

```c
mp_err mp_montgomery_reduce ( mp_int * x , const mp_int * n , mp_digit rho ) MP_WUR
```

computes x/R == x (mod N) via Montgomery Reduction

computes xR**-1 == x (mod N) via Montgomery Reduction

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\montgomery_reduce(x := input_x; n := input_n; rho := input_rho)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_montgomery_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_reduce.c#L6) · [tommath.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L605) · [tommath.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L606)


<a id="method-capi_049ed31fad62616e"></a>
## `mp_montgomery_setup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `const mp_int *` | Parameter of the source C declaration. |
| `rho` | `mp_digit *` | Parameter of the source C declaration. |

```c
mp_err mp_montgomery_setup ( const mp_int * n , mp_digit * rho ) MP_WUR
```

setups the montgomery reduction

setups the montgomery reduction stuff

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\montgomery_setup(n := input_n; rho := input_rho)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_montgomery_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_setup.c#L6) · [tommath.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L597) · [tommath.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L598)


<a id="method-capi_36b2e2a232e5145c"></a>
## `mp_mul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_mul ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a * b

high level multiplication (handles sign)

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\mul(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_mul.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul.c#L6) · [tommath.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L489) · [tommath.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L490)


<a id="method-capi_486af8a475fa80f7"></a>
## `mp_mul_2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_mul_2 ( const mp_int * a , mp_int * b ) MP_WUR
```

b = a*2

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\mul_2(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_mul_2.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_2.c#L6) · [tommath.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L411) · [tommath.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L412)


<a id="method-capi_20dda597d58ddc90"></a>
## `mp_mul_2d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_mul_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

c = a * 2**b, implemented as c = a << b

shift left by a certain bit count

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\mul_2d(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_mul_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_2d.c#L6) · [tommath.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L408) · [tommath.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L409)


<a id="method-capi_e80714d0610555ea"></a>
## `mp_mul_d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_digit` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_mul_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

c = a * b

multiply by a digit

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\mul_d(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_mul_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_d.c#L6) · [tommath.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L518) · [tommath.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L519)


<a id="method-capi_b3cc9f9592b75f54"></a>
## `mp_mulmod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `const mp_int *` | Parameter of the source C declaration. |
| `d` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_mulmod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

d = a * b (mod c)

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\mulmod(a := input_a; b := input_b; c := input_c; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_mulmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mulmod.c#L6) · [tommath.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L535) · [tommath.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L536)


<a id="method-capi_d91ded948cc87e45"></a>
## `mp_n_root`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_digit` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_n_root ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L569)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c0e5e0c8808e062d"></a>
## `mp_n_root_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_digit` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |
| `fast` | `int` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_n_root_ex ( const mp_int * a , mp_digit b , mp_int * c , int fast ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L570)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_500cb103e5b222ac"></a>
## `mp_neg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_neg ( const mp_int * a , mp_int * b ) MP_WUR
```

b = -a

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\neg(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_neg.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_neg.c#L6) · [tommath.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L471) · [tommath.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L472)


<a id="method-capi_3681e4c001570eff"></a>
## `mp_or`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_or ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

two complement or

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\or(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_or.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_or.c#L6) · [tommath.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L456)


<a id="method-capi_c27f9d4f1a89b30f"></a>
## `mp_pack`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rop` | `void *` | Parameter of the source C declaration. |
| `maxcount` | `size_t` | Parameter of the source C declaration. |
| `written` | `size_t *` | Parameter of the source C declaration. |
| `order` | `mp_order` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `endian` | `mp_endian` | Parameter of the source C declaration. |
| `nails` | `size_t` | Parameter of the source C declaration. |
| `op` | `const mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_pack ( void * rop , size_t maxcount , size_t * written , mp_order order , size_t size , mp_endian endian , size_t nails , const mp_int * op ) MP_WUR
```

based on gmp's mpz_export. see http://gmplib.org/manual/Integer-Import-and-Export.html

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\pack(rop := input_rop; maxcount := input_maxcount; written := input_written; order := input_order; size := input_size; endian := input_endian; nails := input_nails; op := input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_pack.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_pack.c#L6) · [tommath.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L388)


<a id="method-capi_83901ec919793590"></a>
## `mp_pack_count`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `nails` | `size_t` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
size_t mp_pack_count ( const mp_int * a , size_t nails , size_t size ) MP_WUR
```

pack binary data

**Native result:** `size_t`.

**Call shape:**

```lm2
number\bigint\libtommath\pack_count(a := input_a; nails := input_nails; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L386) · [tommath.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L387)


<a id="method-capi_c0a71bb2daac7a72"></a>
## `mp_prime_fermat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `result` | `mp_bool *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
number\bigint\libtommath\prime_fermat(a := input_a; b := input_b; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_prime_fermat.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_fermat.c#L6) · [tommath.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L654) · [tommath.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L657)


<a id="method-capi_78856e9a69c32405"></a>
## `mp_prime_frobenius_underwood`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `N` | `const mp_int *` | Parameter of the source C declaration. |
| `result` | `mp_bool *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
number\bigint\libtommath\prime_frobenius_underwood(N := input_N; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_prime_frobenius_underwood.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_frobenius_underwood.c#L13) · [tommath.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L674) · [tommath.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L677)


<a id="method-capi_3643562065c28013"></a>
## `mp_prime_is_divisible`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `result` | `mp_bool *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_prime_is_prime ) mp_err mp_prime_is_divisible ( const mp_int * a , mp_bool * result ) MP_WUR
```

result=1 if a is divisible by one of the first PRIME_SIZE primes

**Native result:** `MP_DEPRECATED ( mp_prime_is_prime ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L651) · [tommath.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L652)


<a id="method-capi_641289b3554a64c4"></a>
## `mp_prime_is_prime`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `t` | `int` | Parameter of the source C declaration. |
| `result` | `mp_bool *` | Parameter of the source C declaration. |

```c
mp_err mp_prime_is_prime ( const mp_int * a , int t , mp_bool * result ) MP_WUR
```

performs t random rounds of Miller-Rabin on "a" additional to bases 2 and 3. Also performs an initial sieve of trial division. Determines if "a" is prime with probability of error no more than (1/4)**t. Both a strong Lucas-Selfridge to complete the BPSW test and a separate Frobenius test are available at compile time. With t<0 a deterministic test is run for primes up to 318665857834031151167461. With t<13 (abs(t)-13) additional tests with sequential small primes are run starting at 43. Is Fips 186.4 compliant if called with t as computed by mp_prime_rabin_miller_trials();

Sets result to 1 if probably prime, 0 otherwise

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\prime_is_prime(a := input_a; t := input_t; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L679) · [tommath.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L693)


<a id="method-capi_016e56216d0bc901"></a>
## `mp_prime_miller_rabin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `result` | `mp_bool *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
number\bigint\libtommath\prime_miller_rabin(a := input_a; b := input_b; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_prime_miller_rabin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_miller_rabin.c#L6) · [tommath.h:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L659) · [tommath.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L662)


<a id="method-capi_1b4d6b38da939111"></a>
## `mp_prime_next_prime`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `t` | `int` | Parameter of the source C declaration. |
| `bbs_style` | `int` | Parameter of the source C declaration. |

```c
mp_err mp_prime_next_prime ( mp_int * a , int t , int bbs_style ) MP_WUR
```

finds the next prime after the number "a" using "t" trials of Miller-Rabin.

bbs_style = 1 means the prime must be congruent to 3 mod 4

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\prime_next_prime(a := input_a; t := input_t; bbs_style := input_bbs_style)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_prime_next_prime.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_next_prime.c#L6) · [tommath.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L695) · [tommath.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L700)


<a id="method-capi_b86a2b9115a978ef"></a>
## `mp_prime_rabin_miller_trials`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `size` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
number\bigint\libtommath\prime_rabin_miller_trials(size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_prime_rabin_miller_trials.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_rabin_miller_trials.c#L31) · [tommath.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L664) · [tommath.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L667)


<a id="method-capi_0946b56af6bba175"></a>
## `mp_prime_rand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `t` | `int` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
mp_err mp_prime_rand ( mp_int * a , int t , int size , int flags ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\prime_rand(a := input_a; t := input_t; size := input_size; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L728)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0363f1f66d54e477"></a>
## `mp_prime_random_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `t` | `int` | Parameter of the source C declaration. |
| `size` | `int` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |
| `cb` | `private_mp_prime_callback` | Parameter of the source C declaration. |
| `dat` | `void *` | Parameter of the source C declaration. |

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

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L713) · [tommath.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L726)


<a id="method-capi_97f5ed29ae1080d9"></a>
## `mp_prime_strong_lucas_selfridge`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `result` | `mp_bool *` | Parameter of the source C declaration. |

```c
mp_err mp_prime_strong_lucas_selfridge ( const mp_int * a , mp_bool * result ) MP_WUR
```

performs one strong Lucas-Selfridge test of "a". Sets result to 0 if composite or 1 if probable prime

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\prime_strong_lucas_selfridge(a := input_a; result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L669) · [tommath.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L672)


<a id="method-capi_ec510dbc03221436"></a>
## `mp_radix_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `radix` | `int` | Parameter of the source C declaration. |
| `size` | `int *` | Parameter of the source C declaration. |

```c
mp_err mp_radix_size ( const mp_int * a , int radix , int * size ) MP_WUR
```

returns size of ASCII representation

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\radix_size(a := input_a; radix := input_radix; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_radix_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_radix_size.c#L6) · [tommath.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L756)


<a id="method-capi_3214e93c519f4119"></a>
## `mp_rand`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `digits` | `int` | Parameter of the source C declaration. |

```c
mp_err mp_rand ( mp_int * a , int digits ) MP_WUR
```

makes a pseudo-random mp_int of a given size

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\rand(a := input_a; digits := input_digits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L425) · [tommath.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L426)


<a id="method-capi_5b82b6295ee2ce15"></a>
## `mp_rand_digit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `r` | `mp_digit *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_rand ) mp_err mp_rand_digit ( mp_digit * r ) MP_WUR
```

makes a pseudo-random small int of a given size

**Native result:** `MP_DEPRECATED ( mp_rand ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L427) · [tommath.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L428)


<a id="method-capi_12ca1caf1f2a83a0"></a>
## `mp_rand_source`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `source` | `mp_err ( * ) ( void * out , size_t size )` | Parameter of the source C declaration. |

```c
void mp_rand_source ( mp_err ( * source ) ( void * out , size_t size ) )
```

use custom random data source instead of source provided the platform

**Native result:** `void`.

**Call shape:**

```lm2
number\bigint\libtommath\rand_source(source := input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L429) · [tommath.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L430)


<a id="method-capi_1d401281a99d3c40"></a>
## `mp_read_radix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `str` | `const char *` | Parameter of the source C declaration. |
| `radix` | `int` | Parameter of the source C declaration. |

```c
mp_err mp_read_radix ( mp_int * a , const char * str , int radix ) MP_WUR
```

read a string [ASCII] in a given radix

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\read_radix(a := input_a; str := input_str; radix := input_radix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_read_radix.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_read_radix.c#L8) · [tommath.h:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L752)


<a id="method-capi_a9c9a7811d664895"></a>
## `mp_read_signed_bin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `const unsigned char *` | Parameter of the source C declaration. |
| `c` | `int` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_from_sbin ) mp_err mp_read_signed_bin ( mp_int * a , const unsigned char * b , int c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_from_sbin ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L740)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a9efc5ed0670483a"></a>
## `mp_read_unsigned_bin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `const unsigned char *` | Parameter of the source C declaration. |
| `c` | `int` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_from_ubin ) mp_err mp_read_unsigned_bin ( mp_int * a , const unsigned char * b , int c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_from_ubin ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L735)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5e685ac402914bfd"></a>
## `mp_reduce`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `mp_int *` | Parameter of the source C declaration. |
| `m` | `const mp_int *` | Parameter of the source C declaration. |
| `mu` | `const mp_int *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
number\bigint\libtommath\reduce(x := input_x; m := input_m; mu := input_mu)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce.c#L6) · [tommath.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L590) · [tommath.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L595)


<a id="method-capi_d8f07865e7540aba"></a>
## `mp_reduce_2k`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `n` | `const mp_int *` | Parameter of the source C declaration. |
| `d` | `mp_digit` | Parameter of the source C declaration. |

```c
mp_err mp_reduce_2k ( mp_int * a , const mp_int * n , mp_digit d ) MP_WUR
```

reduces a modulo b where b is of the form 2**p - k [0 <= a]

reduces a modulo n where n is of the form 2**p - d

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\reduce_2k(a := input_a; n := input_n; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_reduce_2k.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k.c#L6) · [tommath.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L623) · [tommath.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L624)


<a id="method-capi_a7c481b0834a2316"></a>
## `mp_reduce_2k_l`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `n` | `const mp_int *` | Parameter of the source C declaration. |
| `d` | `const mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_reduce_2k_l ( mp_int * a , const mp_int * n , const mp_int * d ) MP_WUR
```

reduces a modulo b where b is of the form 2**p - k [0 <= a]

reduces a modulo n where n is of the form 2**p - d
This differs from reduce_2k since "d" can be larger
than a single digit.

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\reduce_2k_l(a := input_a; n := input_n; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_reduce_2k_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_l.c#L6) · [tommath.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L632) · [tommath.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L633)


<a id="method-capi_6feb6fffda545ecc"></a>
## `mp_reduce_2k_setup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `d` | `mp_digit *` | Parameter of the source C declaration. |

```c
mp_err mp_reduce_2k_setup ( const mp_int * a , mp_digit * d ) MP_WUR
```

determines k value for 2k reduction

determines the setup value

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\reduce_2k_setup(a := input_a; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_reduce_2k_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_setup.c#L6) · [tommath.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L620) · [tommath.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L621)


<a id="method-capi_2870094ed61a8b14"></a>
## `mp_reduce_2k_setup_l`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `d` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_reduce_2k_setup_l ( const mp_int * a , mp_int * d ) MP_WUR
```

determines k value for 2k reduction

determines the setup value

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\reduce_2k_setup_l(a := input_a; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_reduce_2k_setup_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_setup_l.c#L6) · [tommath.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L629) · [tommath.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L630)


<a id="method-capi_f6114f046903487d"></a>
## `mp_reduce_is_2k`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
mp_bool mp_reduce_is_2k ( const mp_int * a ) MP_WUR
```

returns true if a can be reduced with mp_reduce_2k

determines if mp_reduce_2k can be used

**Native result:** `mp_bool`.

**Call shape:**

```lm2
number\bigint\libtommath\reduce_is_2k(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_reduce_is_2k.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_is_2k.c#L6) · [tommath.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L617) · [tommath.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L618)


<a id="method-capi_ddf698368aa81c27"></a>
## `mp_reduce_is_2k_l`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
mp_bool mp_reduce_is_2k_l ( const mp_int * a ) MP_WUR
```

returns true if a can be reduced with mp_reduce_2k_l

determines if reduce_2k_l can be used

**Native result:** `mp_bool`.

**Call shape:**

```lm2
number\bigint\libtommath\reduce_is_2k_l(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_reduce_is_2k_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_is_2k_l.c#L6) · [tommath.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L626) · [tommath.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L627)


<a id="method-capi_cb1c0ff43043e897"></a>
## `mp_reduce_setup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_reduce_setup ( mp_int * a , const mp_int * b ) MP_WUR
```

used to setup the Barrett reduction for a given modulus b

pre-calculate the value required for Barrett reduction
For a given modulus "b" it calulates the value required in "a"

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\reduce_setup(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_reduce_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_setup.c#L6) · [tommath.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L587) · [tommath.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L588)


<a id="method-capi_30716cd3a5c41069"></a>
## `mp_root_n`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
number\bigint\libtommath\root_n(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_root_n.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_root_n.c#L6) · [tommath.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L563) · [tommath.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L567)


<a id="method-capi_0b572148d32896ad"></a>
## `mp_root_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `uint32_t` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_root_u32 ( const mp_int * a , uint32_t b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L568)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ec89ea52dda71902"></a>
## `mp_rshd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |

```c
void mp_rshd ( mp_int * a , int b )
```

right shift by "b" digits

shift right a certain amount of digits

**Native result:** `void`.

**Call shape:**

```lm2
number\bigint\libtommath\rshd(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_rshd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_rshd.c#L6) · [tommath.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L393) · [tommath.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L394)


<a id="method-capi_64f7b3ffed7be063"></a>
## `mp_sbin_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
size_t mp_sbin_size ( const mp_int * a ) MP_WUR
```

get the size for an signed equivalent

**Native result:** `size_t`.

**Call shape:**

```lm2
number\bigint\libtommath\sbin_size(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_sbin_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sbin_size.c#L6) · [tommath.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L748)


<a id="method-capi_23260085fb192654"></a>
## `mp_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_digit` | Parameter of the source C declaration. |

```c
void mp_set ( mp_int * a , mp_digit b )
```

set to single unsigned digit, up to MP_DIGIT_MAX

set to a digit

**Native result:** `void`.

**Call shape:**

```lm2
number\bigint\libtommath\set(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_set.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_set.c#L6) · [tommath.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L350) · [tommath.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L351)


<a id="method-capi_d97b97682247eeac"></a>
## `mp_set_double`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `double` | Parameter of the source C declaration. |

```c
mp_err mp_set_double ( mp_int * a , double b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\set_double(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L302)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ba41119b5e7d809f"></a>
## `mp_set_i32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `int32_t` | Parameter of the source C declaration. |

```c
void mp_set_i32 ( mp_int * a , int32_t b )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\bigint\libtommath\set_i32(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L306)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_72d23b83bfefec63"></a>
## `mp_set_i64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `int64_t` | Parameter of the source C declaration. |

```c
void mp_set_i64 ( mp_int * a , int64_t b )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\bigint\libtommath\set_i64(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L316)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5144b5e315e767c4"></a>
## `mp_set_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `unsigned long` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_set_ul ) mp_err mp_set_int ( mp_int * a , unsigned long b )
```

**Native result:** `MP_DEPRECATED ( mp_set_ul ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L358)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c4b5eaab6bdf421"></a>
## `mp_set_l`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `long` | Parameter of the source C declaration. |

```c
void mp_set_l ( mp_int * a , long b )
```

**Native result:** `void`.

**Call shape:**

```lm2
number\bigint\libtommath\set_l(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L332)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fca3e4b3bec760a3"></a>
## `mp_set_ll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `long long` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_set_i64 ) void mp_set_ll ( mp_int * a , long long b )
```

**Native result:** `MP_DEPRECATED ( mp_set_i64 ) void`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L342)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe203695bb62caa7"></a>
## `mp_set_long`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `unsigned long` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_set_ul ) mp_err mp_set_long ( mp_int * a , unsigned long b )
```

**Native result:** `MP_DEPRECATED ( mp_set_ul ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L359)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cfef607d4d87abd1"></a>
## `mp_set_long_long`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `unsigned long long` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_set_ull ) mp_err mp_set_long_long ( mp_int * a , unsigned long long b )
```

**Native result:** `MP_DEPRECATED ( mp_set_ull ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L360)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_29c46e11ec87e5ad"></a>
## `mp_set_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `uint32_t` | Parameter of the source C declaration. |

```c
void mp_set_u32 ( mp_int * a , uint32_t b )
```

get integer, set integer and init with integer, behaves like two complement for negative numbers (uint32_t)

**Native result:** `void`.

**Call shape:**

```lm2
number\bigint\libtommath\set_u32(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L309) · [tommath.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L311)


<a id="method-capi_1cb43a1015d00d1c"></a>
## `mp_set_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `uint64_t` | Parameter of the source C declaration. |

```c
void mp_set_u64 ( mp_int * a , uint64_t b )
```

get integer, set integer and init with integer, behaves like two complement for negative numbers (uint64_t)

**Native result:** `void`.

**Call shape:**

```lm2
number\bigint\libtommath\set_u64(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L319) · [tommath.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L321)


<a id="method-capi_a775c3d9381ff682"></a>
## `mp_set_ul`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `unsigned long` | Parameter of the source C declaration. |

```c
void mp_set_ul ( mp_int * a , unsigned long b )
```

get integer, set integer (unsigned long)

**Native result:** `void`.

**Call shape:**

```lm2
number\bigint\libtommath\set_ul(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tommath.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L335) · [tommath.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L337)


<a id="method-capi_65d0c1ad7749ee64"></a>
## `mp_set_ull`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |
| `b` | `unsigned long long` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_set_u64 ) void mp_set_ull ( mp_int * a , unsigned long long b )
```

get integer, set integer (unsigned long long)

**Native result:** `MP_DEPRECATED ( mp_set_u64 ) void`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L345) · [tommath.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L347)


<a id="method-capi_f818a2efc282cd70"></a>
## `mp_shrink`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_shrink ( mp_int * a ) MP_WUR
```

shrink ram required for a bignum

shrink a bignum

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\shrink(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_shrink.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_shrink.c#L6) · [tommath.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L282) · [tommath.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L283)


<a id="method-capi_4947d9db285bfb16"></a>
## `mp_signed_bin_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_sbin_size ) int mp_signed_bin_size ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_sbin_size ) int`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L739)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ef0347ba0b973f26"></a>
## `mp_signed_rsh`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_signed_rsh ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

shift right by a certain bit count with sign extension

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\signed_rsh(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_signed_rsh.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_signed_rsh.c#L6) · [tommath.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L467)


<a id="method-capi_29d19bbe125cfcf4"></a>
## `mp_sqr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_sqr ( const mp_int * a , mp_int * b ) MP_WUR
```

b = a*a

computes b = a*a

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\sqr(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_sqr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqr.c#L6) · [tommath.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L492) · [tommath.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L493)


<a id="method-capi_0f563d79693cd2c7"></a>
## `mp_sqrmod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_sqrmod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a * a (mod b)

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\sqrmod(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_sqrmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrmod.c#L6) · [tommath.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L538) · [tommath.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L539)


<a id="method-capi_3961f3d228006c26"></a>
## `mp_sqrt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `arg` | `const mp_int *` | Parameter of the source C declaration. |
| `ret` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_sqrt ( const mp_int * arg , mp_int * ret ) MP_WUR
```

special sqrt algo

this function is less generic than mp_n_root, simpler and faster

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\sqrt(arg := input_arg; ret := input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_sqrt.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrt.c#L6) · [tommath.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L572) · [tommath.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L573)


<a id="method-capi_20dde80af74fdca1"></a>
## `mp_sqrtmod_prime`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `n` | `const mp_int *` | Parameter of the source C declaration. |
| `prime` | `const mp_int *` | Parameter of the source C declaration. |
| `ret` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_sqrtmod_prime ( const mp_int * n , const mp_int * prime , mp_int * ret ) MP_WUR
```

special sqrt (mod prime)

Tonelli-Shanks algorithm
https://en.wikipedia.org/wiki/Tonelli%E2%80%93Shanks_algorithm
https://gmplib.org/list-archives/gmp-discuss/2013-April/005300.html

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\sqrtmod_prime(n := input_n; prime := input_prime; ret := input_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_sqrtmod_prime.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrtmod_prime.c#L6) · [tommath.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L575) · [tommath.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L576)


<a id="method-capi_bd98e352b1f932dd"></a>
## `mp_sub`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_sub ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a - b

high level subtraction (handles signs)

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\sub(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_sub.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sub.c#L6) · [tommath.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L486) · [tommath.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L487)


<a id="method-capi_7d7b4366cdb86145"></a>
## `mp_sub_d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `mp_digit` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_sub_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

c = a - b

single digit subtraction

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\sub_d(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_sub_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sub_d.c#L6) · [tommath.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L515) · [tommath.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L516)


<a id="method-capi_4840fb75a07decef"></a>
## `mp_submod`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `const mp_int *` | Parameter of the source C declaration. |
| `d` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_submod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

d = a - b (mod c)

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\submod(a := input_a; b := input_b; c := input_c; d := input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_submod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_submod.c#L6) · [tommath.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L532) · [tommath.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L533)


<a id="method-capi_2b330026a0a322c8"></a>
## `mp_tc_and`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_and ) mp_err mp_tc_and ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a AND b (two complement)

**Native result:** `MP_DEPRECATED ( mp_and ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L458) · [tommath.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L459)


<a id="method-capi_29a3ec7f5530c3d9"></a>
## `mp_tc_div_2d`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `int` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_signed_rsh ) mp_err mp_tc_div_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

right shift with sign extension

**Native result:** `MP_DEPRECATED ( mp_signed_rsh ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L465) · [tommath.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L466)


<a id="method-capi_9b41d7077a18fb99"></a>
## `mp_tc_or`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_or ) mp_err mp_tc_or ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a OR b (two complement)

**Native result:** `MP_DEPRECATED ( mp_or ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L454) · [tommath.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L455)


<a id="method-capi_daec448a93946ab0"></a>
## `mp_tc_xor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_xor ) mp_err mp_tc_xor ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a XOR b (two complement)

**Native result:** `MP_DEPRECATED ( mp_xor ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L450) · [tommath.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L451)


<a id="method-capi_5692dd8af0803e2d"></a>
## `mp_to_radix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `str` | `char *` | Parameter of the source C declaration. |
| `maxlen` | `size_t` | Parameter of the source C declaration. |
| `written` | `size_t *` | Parameter of the source C declaration. |
| `radix` | `int` | Parameter of the source C declaration. |

```c
mp_err mp_to_radix ( const mp_int * a , char * str , size_t maxlen , size_t * written , int radix ) MP_WUR
```

stores a bignum as a ASCII string in a given radix (2..64)

Stores upto "size - 1" chars and always a NULL byte, puts the number of characters
written, including the '\0', in "written".

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\to_radix(a := input_a; str := input_str; maxlen := input_maxlen; written := input_written; radix := input_radix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_to_radix.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_radix.c#L6) · [tommath.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L755)


<a id="method-capi_2cdda95ed214c5bb"></a>
## `mp_to_sbin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `buf` | `unsigned char *` | Parameter of the source C declaration. |
| `maxlen` | `size_t` | Parameter of the source C declaration. |
| `written` | `size_t *` | Parameter of the source C declaration. |

```c
mp_err mp_to_sbin ( const mp_int * a , unsigned char * buf , size_t maxlen , size_t * written ) MP_WUR
```

store in signed [big endian] format

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\to_sbin(a := input_a; buf := input_buf; maxlen := input_maxlen; written := input_written)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_to_sbin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_sbin.c#L6) · [tommath.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L750)


<a id="method-capi_73221b50acdfd89c"></a>
## `mp_to_signed_bin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `unsigned char *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_to_sbin ) mp_err mp_to_signed_bin ( const mp_int * a , unsigned char * b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_sbin ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L741)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_129283116da75af2"></a>
## `mp_to_signed_bin_n`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `unsigned char *` | Parameter of the source C declaration. |
| `outlen` | `unsigned long *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_to_sbin ) mp_err mp_to_signed_bin_n ( const mp_int * a , unsigned char * b , unsigned long * outlen ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_sbin ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L742)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1bfed8adc91a5f78"></a>
## `mp_to_ubin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `buf` | `unsigned char *` | Parameter of the source C declaration. |
| `maxlen` | `size_t` | Parameter of the source C declaration. |
| `written` | `size_t *` | Parameter of the source C declaration. |

```c
mp_err mp_to_ubin ( const mp_int * a , unsigned char * buf , size_t maxlen , size_t * written ) MP_WUR
```

store in unsigned [big endian] format

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\to_ubin(a := input_a; buf := input_buf; maxlen := input_maxlen; written := input_written)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_to_ubin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_ubin.c#L6) · [tommath.h:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L746)


<a id="method-capi_dadc010eca5339ea"></a>
## `mp_to_unsigned_bin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `unsigned char *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_to_ubin ) mp_err mp_to_unsigned_bin ( const mp_int * a , unsigned char * b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_ubin ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L736)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ffb1d8448bd98fb"></a>
## `mp_to_unsigned_bin_n`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `unsigned char *` | Parameter of the source C declaration. |
| `outlen` | `unsigned long *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_to_ubin ) mp_err mp_to_unsigned_bin_n ( const mp_int * a , unsigned char * b , unsigned long * outlen ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_ubin ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L737)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c63dea798718a2c4"></a>
## `mp_toradix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `str` | `char *` | Parameter of the source C declaration. |
| `radix` | `int` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_to_radix ) mp_err mp_toradix ( const mp_int * a , char * str , int radix ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_radix ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L753)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cae0ffc1e379c7a2"></a>
## `mp_toradix_n`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `str` | `char *` | Parameter of the source C declaration. |
| `radix` | `int` | Parameter of the source C declaration. |
| `maxlen` | `int` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_to_radix ) mp_err mp_toradix_n ( const mp_int * a , char * str , int radix , int maxlen ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_radix ) mp_err`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L754)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_626bb659695a1e30"></a>
## `mp_ubin_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
size_t mp_ubin_size ( const mp_int * a ) MP_WUR
```

get the size for an unsigned equivalent

**Native result:** `size_t`.

**Call shape:**

```lm2
number\bigint\libtommath\ubin_size(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_ubin_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_ubin_size.c#L6) · [tommath.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L744)


<a id="method-capi_ea42969b9745009f"></a>
## `mp_unpack`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rop` | `mp_int *` | Parameter of the source C declaration. |
| `count` | `size_t` | Parameter of the source C declaration. |
| `order` | `mp_order` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `endian` | `mp_endian` | Parameter of the source C declaration. |
| `nails` | `size_t` | Parameter of the source C declaration. |
| `op` | `const void *` | Parameter of the source C declaration. |

```c
mp_err mp_unpack ( mp_int * rop , size_t count , mp_order order , size_t size , mp_endian endian , size_t nails , const void * op ) MP_WUR
```

unpack binary data

based on gmp's mpz_import.
see http://gmplib.org/manual/Integer-Import-and-Export.html

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\unpack(rop := input_rop; count := input_count; order := input_order; size := input_size; endian := input_endian; nails := input_nails; op := input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_unpack.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_unpack.c#L6) · [tommath.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L382) · [tommath.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L383)


<a id="method-capi_191d70292c07264e"></a>
## `mp_unsigned_bin_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |

```c
MP_DEPRECATED ( mp_ubin_size ) int mp_unsigned_bin_size ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_ubin_size ) int`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [tommath.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L734)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2a44efa7e77c9700"></a>
## `mp_xor`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `const mp_int *` | Parameter of the source C declaration. |
| `b` | `const mp_int *` | Parameter of the source C declaration. |
| `c` | `mp_int *` | Parameter of the source C declaration. |

```c
mp_err mp_xor ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

two complement xor

**Native result:** `mp_err`.

**Call shape:**

```lm2
number\bigint\libtommath\xor(a := input_a; b := input_b; c := input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_xor.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_xor.c#L6) · [tommath.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L452)


<a id="method-capi_16fed40bb227fa14"></a>
## `mp_zero`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `mp_int *` | Parameter of the source C declaration. |

```c
void mp_zero ( mp_int * a )
```

set to zero

**Native result:** `void`.

**Call shape:**

```lm2
number\bigint\libtommath\zero(a := input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [bn_mp_zero.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_zero.c#L6) · [tommath.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L297) · [tommath.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L298)
