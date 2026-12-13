# base:libtommath — method reference

Pinned source version: `1.3.0`. License: Unlicense.

<a id="example"></a>
## LMX example · `mp_prime_rabin_miller_trials`

Plan a primality test for a 2048-bit number. Ask LibTomMath how many Miller–Rabin rounds it recommends at that size.

```lm2
PrimalityRounds:
    return: int
    run:
        int: bitCount := 2048
        return: number\bigint\libtommath\prime_rabin_miller_trials(bitCount)
```

The result, 6, is a round count. A separate operation performs the primality test.

[`mp_prime_rabin_miller_trials`](#method-capi_b86a2b9115a978ef)

## Practical examples

- [An integer wider than 64 bits](#scenario-more_science_hundred_bit_integer)

## Function examples

[`mp_decr`](#worked-capi_4f3c05bc6a799252) · [`mp_rand_source`](#worked-capi_12ca1caf1f2a83a0) · [`mp_sbin_size`](#worked-capi_64f7b3ffed7be063)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_7bf0305c58d102b4"></a>
## `mp_2expt`

computes a = 2**b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Nonnegative integer exponent; 2expt uses base two and the other variants use the supplied multiprecision base. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_2expt ( mp_int * a , int b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_2expt`](../number.lm2#L2532):**

```lm2
number\bigint\libtommath\op_2expt(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

computes a = 2**b

Simple algorithm which zeroes the int, grows it then just sets one bit
as required.

</details>

**C implementation:** [bn_mp_2expt.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_2expt.c&lang=en#line-11)

Source: [bn_mp_2expt.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_2expt.c&lang=en#line-6) · [tommath.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-417) · [LMX adapter: number.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2516) · [tommath.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-418) · [LMX adapter: number.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2516)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_hundred_bit_integer.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_hundred_bit_integer.lm3&lang=en&ref=main#line-1)


<a id="method-capi_f48f701633b0e71e"></a>
## `mp_abs`

b = |a|

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_abs ( const mp_int * a , mp_int * b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_abs`](../number.lm2#L2324):**

```lm2
number\bigint\libtommath\abs(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

b = |a|

Simple function copies the input and fixes the sign to positive

</details>

**C implementation:** [bn_mp_abs.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_abs.c&lang=en#line-10)

Source: [bn_mp_abs.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_abs.c&lang=en#line-6) · [tommath.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-474) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316) · [tommath.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-475) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_03a2cbfe161da319"></a>
## `mp_add`

c = a + b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_add ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_add`](../number.lm2#L2110):**

```lm2
number\bigint\libtommath\add(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

high level addition (handles signs)

</details>

**C implementation:** [bn_mp_add.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add.c&lang=en#line-7)

Source: [bn_mp_add.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add.c&lang=en#line-6) · [tommath.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-483) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101) · [tommath.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-484) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_6c2c62ecfa3479fe"></a>
## `mp_add_d`

c = a + b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Single-digit addend. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_add_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_add_d`](../number.lm2#L1961):**

```lm2
number\bigint\libtommath\add_d(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

single digit addition

</details>

**C implementation:** [bn_mp_add_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add_d.c&lang=en#line-7)

Source: [bn_mp_add_d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_add_d.c&lang=en#line-6) · [tommath.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-512) · [LMX adapter: number.lm2:1951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1951) · [tommath.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-513) · [LMX adapter: number.lm2:1951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1951)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9255715cc5162f3a"></a>
## `mp_addmod`

d = a + b (mod c)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_addmod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_addmod`](../number.lm2#L2042):**

```lm2
number\bigint\libtommath\addmod(input_a input_b input_c input_d)
```

**C implementation:** [bn_mp_addmod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_addmod.c&lang=en#line-7)

Source: [bn_mp_addmod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_addmod.c&lang=en#line-6) · [tommath.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-529) · [LMX adapter: number.lm2:2032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2032) · [tommath.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-530) · [LMX adapter: number.lm2:2032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2032)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a961e3c61cc8ca81"></a>
## `mp_and`

two complement and

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_and ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_and`](../number.lm2#L2118):**

```lm2
number\bigint\libtommath\and(input_a input_b input_c)
```

**C implementation:** [bn_mp_and.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_and.c&lang=en#line-7)

Source: [bn_mp_and.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_and.c&lang=en#line-6) · [tommath.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-460) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f8d948a89afb2526"></a>
## `mp_clamp`

trim unused digits

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
void mp_clamp ( mp_int * a )
```

**Native result:** `void`.

**Call shape [`mp_clamp`](../number.lm2#L3186):**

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

**C implementation:** [bn_mp_clamp.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clamp.c&lang=en#line-13)

Source: [bn_mp_clamp.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clamp.c&lang=en#line-6) · [tommath.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-369) · [LMX adapter: number.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3181) · [tommath.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-370) · [LMX adapter: number.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3181)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b2d0947fc601d6d9"></a>
## `mp_clear`

free a bignum

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
void mp_clear ( mp_int * a )
```

**Native result:** `void`.

**Call shape [`mp_clear`](../number.lm2#L3192):**

```lm2
number\bigint\libtommath\clear(input_a)
```

<details>
<summary>Details from the library documentation</summary>

clear one (frees)

</details>

**C implementation:** [bn_mp_clear.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear.c&lang=en#line-7)

Source: [bn_mp_clear.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear.c&lang=en#line-6) · [tommath.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-270) · [LMX adapter: number.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3181) · [tommath.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-271) · [LMX adapter: number.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3181)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b740e224d8a03aea"></a>
## `mp_clear_multi`

clear a null terminated series of arguments

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mp` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
void mp_clear_multi ( mp_int * mp , ... ) MP_NULL_TERMINATED
```

**Native result:** `void`.

**Call form `mp_clear_multi`:** variadic arguments require a finite typed specialization

**C implementation:** [bn_mp_clear_multi.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_clear_multi.c&lang=en#line-8)

Source: [tommath.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-276) · [LMX description: base_libtommath.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-72) · [tommath.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-277) · [LMX description: base_libtommath.lmx:72](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-72)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_704cd97626f0a092"></a>
## `mp_cmp`

compare a to b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_ord`.

```c
mp_ord mp_cmp ( const mp_int * a , const mp_int * b ) MP_WUR
```

**Native result:** `mp_ord`.

**Call shape [`mp_cmp`](../number.lm2#L3141):**

```lm2
number\bigint\libtommath\cmp(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

compare two ints (signed)

</details>

**C implementation:** [bn_mp_cmp.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp.c&lang=en#line-7)

Source: [bn_mp_cmp.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp.c&lang=en#line-6) · [tommath.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-477) · [LMX adapter: number.lm2:3134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3134) · [tommath.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-478) · [LMX adapter: number.lm2:3134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3134)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_534f0222676992be"></a>
## `mp_cmp_d`

compare against a single digit

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Single-digit value compared with the multiprecision operand. † |

**LMX result type:** `mp_ord`.

```c
mp_ord mp_cmp_d ( const mp_int * a , mp_digit b ) MP_WUR
```

**Native result:** `mp_ord`.

**Call shape [`mp_cmp_d`](../number.lm2#L1931):**

```lm2
number\bigint\libtommath\cmp_d(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

compare a digit

</details>

**C implementation:** [bn_mp_cmp_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_d.c&lang=en#line-7)

Source: [bn_mp_cmp_d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_d.c&lang=en#line-6) · [tommath.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-509) · [LMX adapter: number.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1923) · [tommath.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-510) · [LMX adapter: number.lm2:1923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1923)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9c6423daf619404a"></a>
## `mp_cmp_mag`

compare |a| to |b|

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_ord`.

```c
mp_ord mp_cmp_mag ( const mp_int * a , const mp_int * b ) MP_WUR
```

**Native result:** `mp_ord`.

**Call shape [`mp_cmp_mag`](../number.lm2#L3148):**

```lm2
number\bigint\libtommath\cmp_mag(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

compare maginitude of two ints (unsigned)

</details>

**C implementation:** [bn_mp_cmp_mag.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_mag.c&lang=en#line-7)

Source: [bn_mp_cmp_mag.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cmp_mag.c&lang=en#line-6) · [tommath.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-480) · [LMX adapter: number.lm2:3134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3134) · [tommath.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-481) · [LMX adapter: number.lm2:3134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3134)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9670897f3a7aa1e7"></a>
## `mp_cnt_lsb`

Counts the number of lsbs which are zero before the first zero bit

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `int`.

```c
int mp_cnt_lsb ( const mp_int * a ) MP_WUR
```

**Native result:** `int`.

**Call shape [`mp_cnt_lsb`](../number.lm2#L3017):**

```lm2
number\bigint\libtommath\cnt_lsb(input_a)
```

**C implementation:** [bn_mp_cnt_lsb.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cnt_lsb.c&lang=en#line-11)

Source: [bn_mp_cnt_lsb.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_cnt_lsb.c&lang=en#line-10) · [tommath.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-420) · [LMX adapter: number.lm2:3011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3011) · [tommath.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-421) · [LMX adapter: number.lm2:3011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3011)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_43aee53d3bdb5673"></a>
## `mp_complement`

b = ~a (bitwise not, two complement)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_complement ( const mp_int * a , mp_int * b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_complement`](../number.lm2#L2331):**

```lm2
number\bigint\libtommath\complement(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

b = ~a

</details>

**C implementation:** [bn_mp_complement.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_complement.c&lang=en#line-7)

Source: [bn_mp_complement.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_complement.c&lang=en#line-6) · [tommath.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-462) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316) · [tommath.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-463) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f505c364daa01929"></a>
## `mp_copy`

copy, b = a

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_copy ( const mp_int * a , mp_int * b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_copy`](../number.lm2#L2338):**

```lm2
number\bigint\libtommath\copy(input_a input_b)
```

**C implementation:** [bn_mp_copy.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_copy.c&lang=en#line-7)

Source: [bn_mp_copy.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_copy.c&lang=en#line-6) · [tommath.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-363) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316) · [tommath.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-364) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4bbad46bb4a08c8e"></a>
## `mp_count_bits`

---> radix conversion <---

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `int`.

```c
int mp_count_bits ( const mp_int * a ) MP_WUR
```

**Native result:** `int`.

**Call shape [`mp_count_bits`](../number.lm2#L3023):**

```lm2
number\bigint\libtommath\count_bits(input_a)
```

<details>
<summary>Details from the library documentation</summary>

returns the number of bits in an int

</details>

**C implementation:** [bn_mp_count_bits.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_count_bits.c&lang=en#line-7)

Source: [bn_mp_count_bits.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_count_bits.c&lang=en#line-6) · [tommath.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-730) · [LMX adapter: number.lm2:3011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3011) · [tommath.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-731) · [LMX adapter: number.lm2:3011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3011)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4f3c05bc6a799252"></a>
## `mp_decr`

Decrement "a" by one like "a--". Changes input!

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_decr ( mp_int * a ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_decr`](../number.lm2#L3159):**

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

**C implementation:** [bn_mp_decr.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_decr.c&lang=en#line-7)

Source: [bn_mp_decr.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_decr.c&lang=en#line-6) · [tommath.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-504) · [LMX adapter: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3153) · [tommath.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-505) · [LMX adapter: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3153)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c19155abc8c40dd9"></a>
## `mp_div`

a/b => cb + d == a

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_div ( const mp_int * a , const mp_int * b , mp_int * c , mp_int * d ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_div`](../number.lm2#L2218):**

```lm2
number\bigint\libtommath\div(input_a input_b input_c input_d)
```

**C implementation — source variants:** [bn_mp_div.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=en#line-9) · [bn_mp_div.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div.c&lang=en#line-86)

Source: [tommath.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-495) · [LMX adapter: number.lm2:2208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2208) · [tommath.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-496) · [LMX adapter: number.lm2:2208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2208)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_64a128886b35665d"></a>
## `mp_div_2`

b = a/2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_div_2 ( const mp_int * a , mp_int * b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_div_2`](../number.lm2#L2345):**

```lm2
number\bigint\libtommath\div_2(input_a input_b)
```

**C implementation:** [bn_mp_div_2.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2.c&lang=en#line-7)

Source: [bn_mp_div_2.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2.c&lang=en#line-6) · [tommath.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-402) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316) · [tommath.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-403) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d587a1e8459aa0f1"></a>
## `mp_div_2d`

c = a / 2**b, implemented as c = a >> b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of binary bit positions to shift or retain for the power-of-two operation. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_div_2d ( const mp_int * a , int b , mp_int * c , mp_int * d ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_div_2d`](../number.lm2#L1918):**

```lm2
number\bigint\libtommath\div_2d(input_a input_b input_c input_d)
```

<details>
<summary>Details from the library documentation</summary>

shift right by a certain bit count (store quotient in c, optional remainder in d)

</details>

**C implementation:** [bn_mp_div_2d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2d.c&lang=en#line-7)

Source: [bn_mp_div_2d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_2d.c&lang=en#line-6) · [tommath.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-399) · [LMX adapter: number.lm2:1907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1907) · [tommath.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-400) · [LMX adapter: number.lm2:1907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1907)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3f7d19478fbf95a1"></a>
## `mp_div_3`

a/3 => 3c + d == a

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_digit` | Destination for the single-digit remainder of the integer division. † |

```c
MP_DEPRECATED ( mp_div_d ) mp_err mp_div_3 ( const mp_int * a , mp_int * c , mp_digit * d ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_div_d ) mp_err`.

**Call form `mp_div_3`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-78)

Source: [tommath.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-405) · [LMX description: base_libtommath.lmx:84](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-84) · [tommath.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-406) · [LMX description: base_libtommath.lmx:84](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-84)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_23b30b0685478908"></a>
## `mp_div_d`

a/b => cb + d == a

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Single-digit divisor. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_digit` | Destination for the single-digit remainder of the integer division. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_div_d ( const mp_int * a , mp_digit b , mp_int * c , mp_digit * d ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_div_d`](../number.lm2#L1994):**

```lm2
number\bigint\libtommath\div_d(input_a input_b input_c input_d)
```

<details>
<summary>Details from the library documentation</summary>

single digit division (based on routine from MPI)

</details>

**C implementation:** [bn_mp_div_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_d.c&lang=en#line-7)

Source: [bn_mp_div_d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_div_d.c&lang=en#line-6) · [tommath.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-521) · [LMX adapter: number.lm2:1982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1982) · [tommath.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-522) · [LMX adapter: number.lm2:1982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1982)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1fcb3bc6774ec982"></a>
## `mp_dr_is_modulus`

returns 1 if a is a valid DR modulus

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_bool`.

```c
mp_bool mp_dr_is_modulus ( const mp_int * a ) MP_WUR
```

**Native result:** `mp_bool`.

**Call shape [`mp_dr_is_modulus`](../number.lm2#L3063):**

```lm2
number\bigint\libtommath\dr_is_modulus(input_a)
```

<details>
<summary>Details from the library documentation</summary>

determines if a number is a valid DR modulus

</details>

**C implementation:** [bn_mp_dr_is_modulus.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_is_modulus.c&lang=en#line-7)

Source: [bn_mp_dr_is_modulus.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_is_modulus.c&lang=en#line-6) · [tommath.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-608) · [LMX adapter: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3057) · [tommath.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-609) · [LMX adapter: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3057)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9978f7ce57f85710"></a>
## `mp_dr_reduce`

reduces a modulo n using the Diminished Radix method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `n` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `k` | `mp_digit` | Previously computed reduction constant for the same modulus. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_dr_reduce ( mp_int * x , const mp_int * n , mp_digit k ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_dr_reduce`](../number.lm2#L2747):**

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

**C implementation:** [bn_mp_dr_reduce.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_reduce.c&lang=en#line-20)

Source: [bn_mp_dr_reduce.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_reduce.c&lang=en#line-6) · [tommath.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-614) · [LMX adapter: number.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2737) · [tommath.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-615) · [LMX adapter: number.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2737)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9ad190ad064b1d0c"></a>
## `mp_dr_setup`

sets the value of "d" required for mp_dr_reduce

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_digit` | Destination for the precomputed modular-reduction constant associated with the supplied modulus. † |

```c
void mp_dr_setup ( const mp_int * a , mp_digit * d )
```

**Native result:** `void`.

**Call shape [`mp_dr_setup`](../number.lm2#L2298):**

```lm2
number\bigint\libtommath\dr_setup(input_a input_d)
```

<details>
<summary>Details from the library documentation</summary>

determines the setup value

</details>

**C implementation:** [bn_mp_dr_setup.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_setup.c&lang=en#line-7)

Source: [bn_mp_dr_setup.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_dr_setup.c&lang=en#line-6) · [tommath.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-611) · [LMX adapter: number.lm2:2290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2290) · [tommath.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-612) · [LMX adapter: number.lm2:2290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2290)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_55f02c9fae6fb6c6"></a>
## `mp_error_to_string`

error code to char* string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `mp_err` | LibTomMath status code whose explanatory string is requested. † |

**LMX result type:** `const: @char`.

```c
const char * mp_error_to_string ( mp_err code ) MP_WUR
```

**Native result:** `const char *`.

**Call shape [`mp_error_to_string`](../number.lm2#L2925):**

```lm2
number\bigint\libtommath\error_to_string(input_code)
```

<details>
<summary>Details from the library documentation</summary>

return a char * string for a given code

</details>

**C implementation:** [bn_mp_error_to_string.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_error_to_string.c&lang=en#line-7)

Source: [bn_mp_error_to_string.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_error_to_string.c&lang=en#line-6) · [tommath.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-263) · [LMX adapter: number.lm2:2919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2919) · [tommath.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-264) · [LMX adapter: number.lm2:2919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2919)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_91fa7c0c1f9a25a4"></a>
## `mp_exch`

exchange two ints

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
void mp_exch ( mp_int * a , mp_int * b )
```

**Native result:** `void`.

**Call shape [`mp_exch`](../number.lm2#L3208):**

```lm2
number\bigint\libtommath\exch(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

swap the elements of two integers, for cases where you can't simply swap the
mp_int pointers around

</details>

**C implementation:** [bn_mp_exch.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exch.c&lang=en#line-9)

Source: [bn_mp_exch.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exch.c&lang=en#line-6) · [tommath.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-279) · [LMX adapter: number.lm2:3202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3202) · [tommath.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-280) · [LMX adapter: number.lm2:3202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3202)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0fc6532b84edda47"></a>
## `mp_export`

export binary data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rop` | `@` | Destination buffer for the packed multiprecision integer representation. † |
| `countp` | `@size_t` | Destination for the number of packed words emitted. † |
| `order` | `int` | Packed-word significance order: most-significant or least-significant word first. † |
| `size` | `size_t` | Size of one packed external word in bytes. † |
| `endian` | `int` | Byte order inside each packed external word. † |
| `nails` | `size_t` | Number of unused high bits in each packed external word. † |
| `op` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_pack ) mp_err mp_export ( void * rop , size_t * countp , int order , size_t size , int endian , size_t nails , const mp_int * op ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_pack ) mp_err`.

**Call form `mp_export`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-367)

Source: [tommath.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-373) · [LMX description: base_libtommath.lmx:91](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-91) · [tommath.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-374) · [LMX description: base_libtommath.lmx:91](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-91)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e51991dbf753d87d"></a>
## `mp_expt_d`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Nonnegative integer exponent; 2expt uses base two and the other variants use the supplied multiprecision base. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Call form `mp_expt_d`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-244)

Source: [tommath.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-560) · [LMX description: base_libtommath.lmx:92](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-92)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_faa180432200c00b"></a>
## `mp_expt_d_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Nonnegative integer exponent; 2expt uses base two and the other variants use the supplied multiprecision base. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `fast` | `int` | Legacy algorithm-selection argument retained for API compatibility; the pinned implementation explicitly ignores it. † |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_d_ex ( const mp_int * a , mp_digit b , mp_int * c , int fast ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Call form `mp_expt_d_ex`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-234)

Source: [tommath.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-561) · [LMX description: base_libtommath.lmx:93](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-93) · [bn_deprecated.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-234) · [bn_deprecated.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-262)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a780d15b3d001aeb"></a>
## `mp_expt_n`

c = a**b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Nonnegative integer exponent; 2expt uses base two and the other variants use the supplied multiprecision base. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_expt_n ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_expt_n`](../number.lm2#L1870):**

```lm2
number\bigint\libtommath\expt_n(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

calculate c = a**b  using a square-multiply algorithm

</details>

**C implementation:** [bn_mp_expt_n.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_expt_n.c&lang=en#line-7)

Source: [bn_mp_expt_n.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_expt_n.c&lang=en#line-6) · [tommath.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-557) · [LMX adapter: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1859) · [tommath.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-558) · [LMX adapter: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1859)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e96d4cc438076720"></a>
## `mp_expt_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `uint32_t` | Nonnegative integer exponent; 2expt uses base two and the other variants use the supplied multiprecision base. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_u32 ( const mp_int * a , uint32_t b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Call form `mp_expt_u32`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-253)

Source: [tommath.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-559) · [LMX description: base_libtommath.lmx:95](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-95)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5d958ebb15a49453"></a>
## `mp_exptmod`

Y = G**X (mod P)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `G` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `X` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `P` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `Y` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_exptmod ( const mp_int * G , const mp_int * X , const mp_int * P , mp_int * Y ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_exptmod`](../number.lm2#L2028):**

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

**C implementation:** [bn_mp_exptmod.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exptmod.c&lang=en#line-11)

Source: [bn_mp_exptmod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exptmod.c&lang=en#line-6) · [tommath.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-635) · [LMX adapter: number.lm2:2018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2018) · [tommath.h:636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-636) · [LMX adapter: number.lm2:2018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2018)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cf3d22fd7e46915b"></a>
## `mp_exteuclid`

produces value such that U1*a + U2*b = U3

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `U1` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `U2` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `U3` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_exteuclid ( const mp_int * a , const mp_int * b , mp_int * U1 , mp_int * U2 , mp_int * U3 ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_exteuclid`](../number.lm2#L2234):**

```lm2
number\bigint\libtommath\exteuclid(input_a input_b input_U1 input_U2 input_U3)
```

<details>
<summary>Details from the library documentation</summary>

Extended euclidean algorithm of (a, b) produces
a*u1 + b*u2 = u3

</details>

**C implementation:** [bn_mp_exteuclid.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exteuclid.c&lang=en#line-9)

Source: [bn_mp_exteuclid.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_exteuclid.c&lang=en#line-6) · [tommath.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-547) · [LMX adapter: number.lm2:2223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2223) · [tommath.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-548) · [LMX adapter: number.lm2:2223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2223)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_608cf2ee02bed00d"></a>
## `mp_fread`

read a bigint from a file stream in ASCII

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

**Native result:** `mp_err`.

**Call shape [`mp_fread`](../number.lm2#L2630):**

```lm2
number\bigint\libtommath\fread(input_a input_radix input_stream)
```

**C implementation:** [bn_mp_fread.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fread.c&lang=en#line-8)

Source: [bn_mp_fread.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fread.c&lang=en#line-7) · [tommath.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-759) · [LMX adapter: number.lm2:2620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2620)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_426a4324c0e76b23"></a>
## `mp_from_sbin`

read signed bin, big endian, first byte is 0==positive or 1==negative

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `buf` | `const: @uchar` | Input bytes encoding the signed or unsigned multiprecision integer. † |
| `size` | `size_t` | Length of the binary input representation in bytes. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_from_sbin ( mp_int * a , const unsigned char * buf , size_t size ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_from_sbin`](../number.lm2#L2460):**

```lm2
number\bigint\libtommath\from_sbin(input_a input_buf input_size)
```

**C implementation:** [bn_mp_from_sbin.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_sbin.c&lang=en#line-7)

Source: [bn_mp_from_sbin.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_sbin.c&lang=en#line-6) · [tommath.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-749) · [LMX adapter: number.lm2:2450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2450)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_09b55f04473abaa4"></a>
## `mp_from_ubin`

reads a unsigned char array, assumes the msb is stored first [big endian]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `buf` | `const: @uchar` | Input bytes encoding the signed or unsigned multiprecision integer. † |
| `size` | `size_t` | Length of the binary input representation in bytes. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_from_ubin ( mp_int * a , const unsigned char * buf , size_t size ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_from_ubin`](../number.lm2#L2468):**

```lm2
number\bigint\libtommath\from_ubin(input_a input_buf input_size)
```

**C implementation:** [bn_mp_from_ubin.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_ubin.c&lang=en#line-7)

Source: [bn_mp_from_ubin.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_from_ubin.c&lang=en#line-6) · [tommath.h:745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-745) · [LMX adapter: number.lm2:2450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2450)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_925a00adad70bbc7"></a>
## `mp_fwrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |
| `stream` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_fwrite ( const mp_int * a , int radix , FILE * stream ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_fwrite`](../number.lm2#L1808):**

```lm2
number\bigint\libtommath\fwrite(input_a input_radix input_stream)
```

**C implementation:** [bn_mp_fwrite.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_fwrite.c&lang=en#line-7)

Source: [tommath.h:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-760) · [LMX adapter: number.lm2:1799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1799)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_957948db98088987"></a>
## `mp_gcd`

c = (a, b)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_gcd ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_gcd`](../number.lm2#L2126):**

```lm2
number\bigint\libtommath\gcd(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

Greatest Common Divisor using the binary method

</details>

**C implementation:** [bn_mp_gcd.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_gcd.c&lang=en#line-7)

Source: [bn_mp_gcd.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_gcd.c&lang=en#line-6) · [tommath.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-544) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101) · [tommath.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-545) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_32cab9aadde67e17"></a>
## `mp_get_bit`

Checks the bit at position b and returns MP_YES if the bit is 1, MP_NO if it is 0 and MP_VAL in case of error

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Zero-based bit position to inspect. † |

```c
MP_DEPRECATED ( s_mp_get_bit ) int mp_get_bit ( const mp_int * a , int b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( s_mp_get_bit ) int`.

**Call form `mp_get_bit`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-7)

Source: [tommath.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-444) · [LMX description: base_libtommath.lmx:103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-103) · [tommath.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-448) · [LMX description: base_libtommath.lmx:103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-103)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_7bb8b38fbbb2da64"></a>
## `mp_get_double`

get and set doubles

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `double`.

```c
double mp_get_double ( const mp_int * a ) MP_WUR
```

**Native result:** `double`.

**Call shape [`mp_get_double`](../number.lm2#L3007):**

```lm2
number\bigint\libtommath\get_double(input_a)
```

**C implementation:** [bn_mp_get_double.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_double.c&lang=en#line-6)

Source: [tommath.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-300) · [LMX adapter: number.lm2:3001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3001) · [tommath.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-301) · [LMX adapter: number.lm2:3001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3001)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e7123a0906c409f3"></a>
## `mp_get_i32`

get integer, set integer and init with integer (int32_t)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `int32_t`.

```c
int32_t mp_get_i32 ( const mp_int * a ) MP_WUR
```

**Native result:** `int32_t`.

**Call shape [`mp_get_i32`](../number.lm2#L3033):**

```lm2
number\bigint\libtommath\get_i32(input_a)
```

**Macro-generated implementation:** [bn_mp_get_i32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i32.c&lang=en#line-6) · [macro body: tommath_private.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302) · [LMX adapter: number.lm2:3027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3027)

Source: [tommath.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-304) · [LMX adapter: number.lm2:3027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3027) · [tommath.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-305) · [LMX adapter: number.lm2:3027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3027)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c9350ec5cc24ef65"></a>
## `mp_get_i64`

get integer, set integer and init with integer (int64_t)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `int64_t`.

```c
int64_t mp_get_i64 ( const mp_int * a ) MP_WUR
```

**Native result:** `int64_t`.

**Call shape [`mp_get_i64`](../number.lm2#L3043):**

```lm2
number\bigint\libtommath\get_i64(input_a)
```

**Macro-generated implementation:** [bn_mp_get_i64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_i64.c&lang=en#line-6) · [macro body: tommath_private.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302) · [LMX adapter: number.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3037)

Source: [tommath.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-314) · [LMX adapter: number.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3037) · [tommath.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-315) · [LMX adapter: number.lm2:3037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3037)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_08da9e5ced56110e"></a>
## `mp_get_int`

get integer, set integer and init with integer (deprecated)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_get_mag_u32 / mp_get_u32 ) unsigned long mp_get_int ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_mag_u32 / mp_get_u32 ) unsigned long`.

**Call form `mp_get_int`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-179)

Source: [tommath.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-354) · [LMX description: base_libtommath.lmx:107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-107) · [tommath.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-355) · [LMX description: base_libtommath.lmx:107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-107)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_067256a088606b31"></a>
## `mp_get_l`

get integer, set integer (long)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `long`.

```c
long mp_get_l ( const mp_int * a ) MP_WUR
```

**Native result:** `long`.

**Call shape [`mp_get_l`](../number.lm2#L3053):**

```lm2
number\bigint\libtommath\get_l(input_a)
```

**Macro-generated implementation:** [bn_mp_get_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_l.c&lang=en#line-6) · [macro body: tommath_private.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302) · [LMX adapter: number.lm2:3047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3047)

Source: [tommath.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-330) · [LMX adapter: number.lm2:3047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3047) · [tommath.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-331) · [LMX adapter: number.lm2:3047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3047)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_98c2e1e97bce49da"></a>
## `mp_get_ll`

get integer, set integer (long long)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_get_i64 ) long long mp_get_ll ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_i64 ) long long`.

**Call form `mp_get_ll`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Macro-generated implementation:** [bn_deprecated.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-197) · [macro body: tommath_private.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-302) · [LMX description: base_libtommath.lmx:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-109)

Source: [tommath.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-340) · [LMX description: base_libtommath.lmx:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-109) · [tommath.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-341) · [LMX description: base_libtommath.lmx:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-109)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e22a4119a07b9d1e"></a>
## `mp_get_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_get_mag_ul / mp_get_ul ) unsigned long mp_get_long ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_mag_ul / mp_get_ul ) unsigned long`.

**Call form `mp_get_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-185)

Source: [tommath.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-356) · [LMX description: base_libtommath.lmx:110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-110)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d8e24dc8034caa63"></a>
## `mp_get_long_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_get_mag_u64 / mp_get_u64 ) unsigned long long mp_get_long_long ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_mag_u64 / mp_get_u64 ) unsigned long long`.

**Call form `mp_get_long_long`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-191)

Source: [tommath.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-357) · [LMX description: base_libtommath.lmx:111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-111)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2981800eef7812b1"></a>
## `mp_get_mag_u32`

get magnitude

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `uint32_t`.

```c
uint32_t mp_get_mag_u32 ( const mp_int * a ) MP_WUR
```

**Native result:** `uint32_t`.

**Call shape [`mp_get_mag_u32`](../number.lm2#L3112):**

```lm2
number\bigint\libtommath\get_mag_u32(input_a)
```

**Macro-generated implementation:** [bn_mp_get_mag_u32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u32.c&lang=en#line-6) · [macro body: tommath_private.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289) · [LMX adapter: number.lm2:3106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3106)

Source: [tommath.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-324) · [LMX adapter: number.lm2:3106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3106) · [tommath.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-325) · [LMX adapter: number.lm2:3106](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3106)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_7f39d6886f66be56"></a>
## `mp_get_mag_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `uint64_t`.

```c
uint64_t mp_get_mag_u64 ( const mp_int * a ) MP_WUR
```

**Native result:** `uint64_t`.

**Call shape [`mp_get_mag_u64`](../number.lm2#L3121):**

```lm2
number\bigint\libtommath\get_mag_u64(input_a)
```

**Macro-generated implementation:** [bn_mp_get_mag_u64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_u64.c&lang=en#line-6) · [macro body: tommath_private.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289) · [LMX adapter: number.lm2:3116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3116)

Source: [tommath.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-326) · [LMX adapter: number.lm2:3116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3116)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1c72f443e540b268"></a>
## `mp_get_mag_ul`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `ulong`.

```c
unsigned long mp_get_mag_ul ( const mp_int * a ) MP_WUR
```

**Native result:** `unsigned long`.

**Call shape [`mp_get_mag_ul`](../number.lm2#L3130):**

```lm2
number\bigint\libtommath\get_mag_ul(input_a)
```

**Macro-generated implementation:** [bn_mp_get_mag_ul.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_get_mag_ul.c&lang=en#line-6) · [macro body: tommath_private.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289) · [LMX adapter: number.lm2:3125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3125)

Source: [tommath.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-327) · [LMX adapter: number.lm2:3125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3125)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_80db944468b6045c"></a>
## `mp_get_mag_ull`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_get_mag_u64 ) unsigned long long mp_get_mag_ull ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_mag_u64 ) unsigned long long`.

**Call form `mp_get_mag_ull`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Macro-generated implementation:** [bn_deprecated.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-200) · [macro body: tommath_private.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-289) · [LMX description: base_libtommath.lmx:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-115)

Source: [tommath.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-328) · [LMX description: base_libtommath.lmx:115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-115)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_07adb676375e08b3"></a>
## `mp_grow`

grow an int to a given size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `size` | `int` | Requested capacity in internal mp_digit limbs. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_grow ( mp_int * a , int size ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_grow`](../number.lm2#L2505):**

```lm2
number\bigint\libtommath\grow(input_a input_size)
```

<details>
<summary>Details from the library documentation</summary>

grow as required

</details>

**C implementation:** [bn_mp_grow.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_grow.c&lang=en#line-7)

Source: [bn_mp_grow.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_grow.c&lang=en#line-6) · [tommath.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-285) · [LMX adapter: number.lm2:2497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2497) · [tommath.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-286) · [LMX adapter: number.lm2:2497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2497)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c6f34384de7490a4"></a>
## `mp_import`

import binary data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rop` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `count` | `size_t` | Number of packed source words to import. † |
| `order` | `int` | Packed-word significance order: most-significant or least-significant word first. † |
| `size` | `size_t` | Size of one packed external word in bytes. † |
| `endian` | `int` | Byte order inside each packed external word. † |
| `nails` | `size_t` | Number of unused high bits in each packed external word. † |
| `op` | `const: @` | Source packed-word representation of the multiprecision integer. † |

```c
MP_DEPRECATED ( mp_unpack ) mp_err mp_import ( mp_int * rop , size_t count , int order , size_t size , int endian , size_t nails , const void * op ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_unpack ) mp_err`.

**Call form `mp_import`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-360)

Source: [tommath.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-377) · [LMX description: base_libtommath.lmx:121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-121) · [tommath.h:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-378) · [LMX description: base_libtommath.lmx:121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-121)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1f7658d910c8c9ee"></a>
## `mp_incr`

Increment "a" by one like "a++". Changes input!

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_incr ( mp_int * a ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_incr`](../number.lm2#L3165):**

```lm2
number\bigint\libtommath\incr(input_a)
```

**C implementation:** [bn_mp_incr.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_incr.c&lang=en#line-7)

Source: [bn_mp_incr.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_incr.c&lang=en#line-6) · [tommath.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-501) · [LMX adapter: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3153) · [tommath.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-502) · [LMX adapter: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3153)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cb2a6d9bbfc3fddf"></a>
## `mp_init`

init a bignum

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init ( mp_int * a ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_init`](../number.lm2#L3171):**

```lm2
number\bigint\libtommath\init(input_a)
```

<details>
<summary>Details from the library documentation</summary>

init a new mp_int

</details>

**C implementation:** [bn_mp_init.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init.c&lang=en#line-7)

Source: [bn_mp_init.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init.c&lang=en#line-6) · [tommath.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-267) · [LMX adapter: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3153) · [tommath.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-268) · [LMX adapter: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3153)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_53d36f2f4c60e9fb"></a>
## `mp_init_copy`

inits and copies, a = b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init_copy ( mp_int * a , const mp_int * b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_init_copy`](../number.lm2#L2689):**

```lm2
number\bigint\libtommath\init_copy(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

creates "a" then copies b into it

</details>

**C implementation:** [bn_mp_init_copy.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_copy.c&lang=en#line-7)

Source: [bn_mp_init_copy.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_copy.c&lang=en#line-6) · [tommath.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-366) · [LMX adapter: number.lm2:2681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2681) · [tommath.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-367) · [LMX adapter: number.lm2:2681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2681)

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

**Call shape [`mp_init_i32`](../number.lm2#L2555):**

```lm2
number\bigint\libtommath\init_i32(input_a input_b)
```

**Macro-generated implementation:** [bn_mp_init_i32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i32.c&lang=en#line-6) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX adapter: number.lm2:2548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2548)

Source: [tommath.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-307) · [LMX adapter: number.lm2:2548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2548)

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

**Call shape [`mp_init_i64`](../number.lm2#L2577):**

```lm2
number\bigint\libtommath\init_i64(input_a input_b)
```

**Macro-generated implementation:** [bn_mp_init_i64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_i64.c&lang=en#line-6) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX adapter: number.lm2:2570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2570)

Source: [tommath.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-317) · [LMX adapter: number.lm2:2570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2570)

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

**Call shape [`mp_init_l`](../number.lm2#L2642):**

```lm2
number\bigint\libtommath\init_l(input_a input_b)
```

**Macro-generated implementation:** [bn_mp_init_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_l.c&lang=en#line-6) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX adapter: number.lm2:2635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2635)

Source: [tommath.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-333) · [LMX adapter: number.lm2:2635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2635)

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

**Macro-generated implementation:** [bn_deprecated.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-203) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX description: base_libtommath.lmx:128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-128)

Source: [tommath.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-343) · [LMX description: base_libtommath.lmx:128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-128)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d55bf0188cd67d83"></a>
## `mp_init_multi`

init a null terminated series of arguments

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

**Native result:** `mp_err`.

**Call form `mp_init_multi`:** variadic arguments require a finite typed specialization

**C implementation:** [bn_mp_init_multi.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_multi.c&lang=en#line-8)

Source: [tommath.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-273) · [LMX description: base_libtommath.lmx:129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-129) · [tommath.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-274) · [LMX description: base_libtommath.lmx:129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-129)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3db1938bde4a60f0"></a>
## `mp_init_set`

initialize and set a digit

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Native numeric value assigned to the multiprecision integer. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init_set ( mp_int * a , mp_digit b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_init_set`](../number.lm2#L2665):**

```lm2
number\bigint\libtommath\init_set(input_a input_b)
```

**C implementation:** [bn_mp_init_set.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_set.c&lang=en#line-7)

Source: [bn_mp_init_set.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_set.c&lang=en#line-6) · [tommath.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-352) · [LMX adapter: number.lm2:2657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2657)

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

Source: [tommath.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-361) · [LMX description: base_libtommath.lmx:131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-131)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e5ca473c67c58de4"></a>
## `mp_init_size`

init to a given number of digits

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `size` | `int` | Requested capacity in internal mp_digit limbs. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_init_size ( mp_int * a , int size ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_init_size`](../number.lm2#L2512):**

```lm2
number\bigint\libtommath\init_size(input_a input_size)
```

<details>
<summary>Details from the library documentation</summary>

init an mp_init for a given size

</details>

**C implementation:** [bn_mp_init_size.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_size.c&lang=en#line-7)

Source: [bn_mp_init_size.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_size.c&lang=en#line-6) · [tommath.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-288) · [LMX adapter: number.lm2:2497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2497) · [tommath.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-289) · [LMX adapter: number.lm2:2497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2497)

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

**Call shape [`mp_init_u32`](../number.lm2#L2809):**

```lm2
number\bigint\libtommath\init_u32(input_a input_b)
```

**Macro-generated implementation:** [bn_mp_init_u32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u32.c&lang=en#line-6) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX adapter: number.lm2:2802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2802)

Source: [tommath.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-312) · [LMX adapter: number.lm2:2802](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2802)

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

**Call shape [`mp_init_u64`](../number.lm2#L2832):**

```lm2
number\bigint\libtommath\init_u64(input_a input_b)
```

**Macro-generated implementation:** [bn_mp_init_u64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_u64.c&lang=en#line-6) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX adapter: number.lm2:2825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2825)

Source: [tommath.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-322) · [LMX adapter: number.lm2:2825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2825)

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

**Call shape [`mp_init_ul`](../number.lm2#L2855):**

```lm2
number\bigint\libtommath\init_ul(input_a input_b)
```

**Macro-generated implementation:** [bn_mp_init_ul.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_init_ul.c&lang=en#line-6) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX adapter: number.lm2:2848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2848)

Source: [tommath.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-338) · [LMX adapter: number.lm2:2848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2848)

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

**Macro-generated implementation:** [bn_deprecated.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-209) · [macro body: tommath_private.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-278) · [LMX description: base_libtommath.lmx:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-136)

Source: [tommath.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-348) · [LMX description: base_libtommath.lmx:136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-136)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2c63e5d25bbf9a8d"></a>
## `mp_invmod`

c = 1/a (mod b)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_invmod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_invmod`](../number.lm2#L2134):**

```lm2
number\bigint\libtommath\invmod(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

hac 14.61, pp608

</details>

**C implementation:** [bn_mp_invmod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_invmod.c&lang=en#line-7)

Source: [bn_mp_invmod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_invmod.c&lang=en#line-6) · [tommath.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-541) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101) · [tommath.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-542) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular multiplicative inverse](https://en.wikipedia.org/wiki/Modular_multiplicative_inverse) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3cb3a209ffa2e9ec"></a>
## `mp_is_square`

is number a square?

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `ret` | `@mp_bool` | Destination indicating whether the input integer is a perfect square. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_is_square ( const mp_int * arg , mp_bool * ret ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_is_square`](../number.lm2#L2272):**

```lm2
number\bigint\libtommath\is_square(input_arg input_ret)
```

<details>
<summary>Details from the library documentation</summary>

Store non-zero to ret if arg is square, and zero if not

</details>

**C implementation:** [bn_mp_is_square.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_is_square.c&lang=en#line-29)

Source: [bn_mp_is_square.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_is_square.c&lang=en#line-28) · [tommath.h:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-578) · [LMX adapter: number.lm2:2264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2264) · [tommath.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-579) · [LMX adapter: number.lm2:2264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2264)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_61830b6d38b9039d"></a>
## `mp_iseven`

---> Basic Manipulations <---

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_bool`.

```c
mp_bool mp_iseven ( const mp_int * a ) MP_WUR
```

**Native result:** `mp_bool`.

**Call shape [`mp_iseven`](../number.lm2#L3069):**

```lm2
number\bigint\libtommath\iseven(input_a)
```

**C implementation:** [bn_mp_iseven.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_iseven.c&lang=en#line-6)

Source: [tommath.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-291) · [LMX adapter: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3057) · [tommath.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-293) · [LMX adapter: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3057)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d7e4ae3a77aee60e"></a>
## `mp_isodd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_bool`.

```c
mp_bool mp_isodd ( const mp_int * a ) MP_WUR
```

**Native result:** `mp_bool`.

**Call shape [`mp_isodd`](../number.lm2#L3074):**

```lm2
number\bigint\libtommath\isodd(input_a)
```

**C implementation:** [bn_mp_isodd.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_isodd.c&lang=en#line-6)

Source: [tommath.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-294) · [LMX adapter: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3057)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_07e0ef36e514c2ef"></a>
## `mp_jacobi`

computes the jacobi c = (a | n) (or Legendre if b is prime)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `n` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@int` | Destination for the Jacobi or Kronecker symbol, an integer in {-1,0,1}. † |

```c
MP_DEPRECATED ( mp_kronecker ) mp_err mp_jacobi ( const mp_int * a , const mp_int * n , int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_kronecker ) mp_err`.

**Call form `mp_jacobi`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-16)

Source: [tommath.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-581) · [LMX description: base_libtommath.lmx:143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-143) · [tommath.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-582) · [LMX description: base_libtommath.lmx:143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-143)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_fad1032de6d70a03"></a>
## `mp_kronecker`

computes the Kronecker symbol c = (a | p) (like jacobi() but with {a,p} in Z

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `p` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@int` | Destination for the Jacobi or Kronecker symbol, an integer in {-1,0,1}. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_kronecker ( const mp_int * a , const mp_int * p , int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_kronecker`](../number.lm2#L2074):**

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

**C implementation:** [bn_mp_kronecker.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_kronecker.c&lang=en#line-20)

Source: [bn_mp_kronecker.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_kronecker.c&lang=en#line-7) · [tommath.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-584) · [LMX adapter: number.lm2:2065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2065) · [tommath.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-585) · [LMX adapter: number.lm2:2065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2065)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_fb359c2124716241"></a>
## `mp_lcm`

c = [a, b] or (a*b)/(a, b)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_lcm ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_lcm`](../number.lm2#L2142):**

```lm2
number\bigint\libtommath\lcm(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

computes least common multiple as |a*b|/(a, b)

</details>

**C implementation:** [bn_mp_lcm.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lcm.c&lang=en#line-7)

Source: [bn_mp_lcm.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lcm.c&lang=en#line-6) · [tommath.h:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-550) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101) · [tommath.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-551) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Least common multiple](https://en.wikipedia.org/wiki/Least_common_multiple) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d5b4081c9fd2e24d"></a>
## `mp_log_n`

Integer logarithm to integer base

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `base` | `int` | Integer logarithm base. † |
| `c` | `@int` | Destination for the integer logarithm of the multiprecision operand. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_log_n ( const mp_int * a , int base , int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_log_n`](../number.lm2#L1823):**

```lm2
number\bigint\libtommath\log_n(input_a input_base input_c)
```

**C implementation:** [bn_mp_log_n.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_log_n.c&lang=en#line-6)

Source: [tommath.h:553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-553) · [LMX adapter: number.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1813) · [tommath.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-554) · [LMX adapter: number.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1813)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_77d4ecf2485fd4db"></a>
## `mp_log_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `base` | `uint32_t` | Integer logarithm base. † |
| `c` | `@uint32_t` | Destination for the integer logarithm of the multiprecision operand. † |

```c
MP_DEPRECATED ( mp_log_n ) mp_err mp_log_u32 ( const mp_int * a , uint32_t base , uint32_t * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_log_n ) mp_err`.

**Call form `mp_log_u32`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-221)

Source: [tommath.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-555) · [LMX description: base_libtommath.lmx:147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-147)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b09432b6bd8cbebd"></a>
## `mp_lshd`

left shift by "b" digits

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of whole internal mp_digit limbs to shift. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_lshd ( mp_int * a , int b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_lshd`](../number.lm2#L2524):**

```lm2
number\bigint\libtommath\lshd(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

shift left a certain amount of digits

</details>

**C implementation:** [bn_mp_lshd.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lshd.c&lang=en#line-7)

Source: [bn_mp_lshd.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_lshd.c&lang=en#line-6) · [tommath.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-396) · [LMX adapter: number.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2516) · [tommath.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-397) · [LMX adapter: number.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2516)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3eefdf9ddf1279f9"></a>
## `mp_mod`

c = a mod b, 0 <= c < b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_mod`](../number.lm2#L2150):**

```lm2
number\bigint\libtommath\mod(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

c = a mod b, 0 <= c < b if b > 0, b < c <= 0 if b < 0

</details>

**C implementation:** [bn_mp_mod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod.c&lang=en#line-7)

Source: [bn_mp_mod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod.c&lang=en#line-6) · [tommath.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-498) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101) · [tommath.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-499) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9134862c7215b2b2"></a>
## `mp_mod_2d`

c = a mod 2**b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of binary bit positions to shift or retain for the power-of-two operation. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mod_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_mod_2d`](../number.lm2#L1878):**

```lm2
number\bigint\libtommath\mod_2d(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

calc a value mod 2**b

</details>

**C implementation:** [bn_mp_mod_2d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_2d.c&lang=en#line-7)

Source: [bn_mp_mod_2d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_2d.c&lang=en#line-6) · [tommath.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-414) · [LMX adapter: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1859) · [tommath.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-415) · [LMX adapter: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1859)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_244c199681f044b3"></a>
## `mp_mod_d`

c = a mod b, 0 <= c < b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Single-digit modulus. † |
| `c` | `@mp_digit` | Destination for the single-digit remainder of the integer division. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mod_d ( const mp_int * a , mp_digit b , mp_digit * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_mod_d`](../number.lm2#L1946):**

```lm2
number\bigint\libtommath\mod_d(input_a input_b input_c)
```

**C implementation:** [bn_mp_mod_d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mod_d.c&lang=en#line-6)

Source: [tommath.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-524) · [LMX adapter: number.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1936) · [tommath.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-525) · [LMX adapter: number.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1936)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_266cc35cff4714bc"></a>
## `mp_montgomery_calc_normalization`

computes a = B**n mod b without division or multiplication useful for normalizing numbers in a Montgomery system.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_montgomery_calc_normalization ( mp_int * a , const mp_int * b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_montgomery_calc_normalization`](../number.lm2#L2697):**

```lm2
number\bigint\libtommath\montgomery_calc_normalization(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

shifts with subtractions when the result is greater than b.

The method is slightly modified to shift B unconditionally upto just under
the leading bit of b.  This saves alot of multiple precision shifting.

</details>

**C implementation:** [bn_mp_montgomery_calc_normalization.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_calc_normalization.c&lang=en#line-12)

Source: [bn_mp_montgomery_calc_normalization.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_calc_normalization.c&lang=en#line-6) · [tommath.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-600) · [LMX adapter: number.lm2:2681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2681) · [tommath.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-603) · [LMX adapter: number.lm2:2681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2681)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b5f6805170af69c2"></a>
## `mp_montgomery_reduce`

computes x/R == x (mod N) via Montgomery Reduction

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `n` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `rho` | `mp_digit` | Previously computed reduction constant for the same modulus. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_montgomery_reduce ( mp_int * x , const mp_int * n , mp_digit rho ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_montgomery_reduce`](../number.lm2#L2733):**

```lm2
number\bigint\libtommath\montgomery_reduce(input_x input_n input_rho)
```

<details>
<summary>Details from the library documentation</summary>

computes xR**-1 == x (mod N) via Montgomery Reduction

</details>

**C implementation:** [bn_mp_montgomery_reduce.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_reduce.c&lang=en#line-7)

Source: [bn_mp_montgomery_reduce.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_reduce.c&lang=en#line-6) · [tommath.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-605) · [LMX adapter: number.lm2:2723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2723) · [tommath.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-606) · [LMX adapter: number.lm2:2723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2723)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_049ed31fad62616e"></a>
## `mp_montgomery_setup`

setups the montgomery reduction

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `rho` | `@mp_digit` | Destination for the precomputed modular-reduction constant associated with the supplied modulus. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_montgomery_setup ( const mp_int * n , mp_digit * rho ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_montgomery_setup`](../number.lm2#L2311):**

```lm2
number\bigint\libtommath\montgomery_setup(input_n input_rho)
```

<details>
<summary>Details from the library documentation</summary>

setups the montgomery reduction stuff

</details>

**C implementation:** [bn_mp_montgomery_setup.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_setup.c&lang=en#line-7)

Source: [bn_mp_montgomery_setup.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_montgomery_setup.c&lang=en#line-6) · [tommath.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-597) · [LMX adapter: number.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2302) · [tommath.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-598) · [LMX adapter: number.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2302)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_36b2e2a232e5145c"></a>
## `mp_mul`

c = a * b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mul ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_mul`](../number.lm2#L2158):**

```lm2
number\bigint\libtommath\mul(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

high level multiplication (handles sign)

</details>

**C implementation:** [bn_mp_mul.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul.c&lang=en#line-7)

Source: [bn_mp_mul.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul.c&lang=en#line-6) · [tommath.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-489) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101) · [tommath.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-490) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_486af8a475fa80f7"></a>
## `mp_mul_2`

b = a*2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mul_2 ( const mp_int * a , mp_int * b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_mul_2`](../number.lm2#L2352):**

```lm2
number\bigint\libtommath\mul_2(input_a input_b)
```

**C implementation:** [bn_mp_mul_2.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2.c&lang=en#line-7)

Source: [bn_mp_mul_2.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2.c&lang=en#line-6) · [tommath.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-411) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316) · [tommath.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-412) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_20dda597d58ddc90"></a>
## `mp_mul_2d`

c = a * 2**b, implemented as c = a << b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of binary bit positions to shift or retain for the power-of-two operation. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mul_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_mul_2d`](../number.lm2#L1886):**

```lm2
number\bigint\libtommath\mul_2d(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

shift left by a certain bit count

</details>

**C implementation:** [bn_mp_mul_2d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2d.c&lang=en#line-7)

Source: [bn_mp_mul_2d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_2d.c&lang=en#line-6) · [tommath.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-408) · [LMX adapter: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1859) · [tommath.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-409) · [LMX adapter: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1859)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_e80714d0610555ea"></a>
## `mp_mul_d`

c = a * b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Single-digit multiplier. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mul_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_mul_d`](../number.lm2#L1969):**

```lm2
number\bigint\libtommath\mul_d(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

multiply by a digit

</details>

**C implementation:** [bn_mp_mul_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_d.c&lang=en#line-7)

Source: [bn_mp_mul_d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mul_d.c&lang=en#line-6) · [tommath.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-518) · [LMX adapter: number.lm2:1951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1951) · [tommath.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-519) · [LMX adapter: number.lm2:1951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1951)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b3cc9f9592b75f54"></a>
## `mp_mulmod`

d = a * b (mod c)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_mulmod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_mulmod`](../number.lm2#L2051):**

```lm2
number\bigint\libtommath\mulmod(input_a input_b input_c input_d)
```

**C implementation:** [bn_mp_mulmod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mulmod.c&lang=en#line-7)

Source: [bn_mp_mulmod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_mulmod.c&lang=en#line-6) · [tommath.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-535) · [LMX adapter: number.lm2:2032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2032) · [tommath.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-536) · [LMX adapter: number.lm2:2032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2032)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d91ded948cc87e45"></a>
## `mp_n_root`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Positive degree of the integer root to compute. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_n_root ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Call form `mp_n_root`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-272)

Source: [tommath.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-569) · [LMX description: base_libtommath.lmx:161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-161)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c0e5e0c8808e062d"></a>
## `mp_n_root_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Positive degree of the integer root to compute. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `fast` | `int` | Legacy algorithm-selection argument retained for API compatibility; the pinned implementation explicitly ignores it. † |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_n_root_ex ( const mp_int * a , mp_digit b , mp_int * c , int fast ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Call form `mp_n_root_ex`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-262)

Source: [tommath.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-570) · [LMX description: base_libtommath.lmx:162](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-162) · [bn_deprecated.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-234) · [bn_deprecated.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-262)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_500cb103e5b222ac"></a>
## `mp_neg`

b = -a

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_neg ( const mp_int * a , mp_int * b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_neg`](../number.lm2#L2359):**

```lm2
number\bigint\libtommath\neg(input_a input_b)
```

**C implementation:** [bn_mp_neg.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_neg.c&lang=en#line-7)

Source: [bn_mp_neg.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_neg.c&lang=en#line-6) · [tommath.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-471) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316) · [tommath.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-472) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3681e4c001570eff"></a>
## `mp_or`

two complement or

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_or ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_or`](../number.lm2#L2166):**

```lm2
number\bigint\libtommath\or(input_a input_b input_c)
```

**C implementation:** [bn_mp_or.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_or.c&lang=en#line-7)

Source: [bn_mp_or.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_or.c&lang=en#line-6) · [tommath.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-456) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c27f9d4f1a89b30f"></a>
## `mp_pack`

based on gmp's mpz_export. see http://gmplib.org/manual/Integer-Import-and-Export.html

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
| `op` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_pack ( void * rop , size_t maxcount , size_t * written , mp_order order , size_t size , mp_endian endian , size_t nails , const mp_int * op ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_pack`](../number.lm2#L1794):**

```lm2
number\bigint\libtommath\pack(input_rop input_maxcount input_written input_order input_size input_endian input_nails input_op)
```

**C implementation:** [bn_mp_pack.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack.c&lang=en#line-9)

Source: [bn_mp_pack.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack.c&lang=en#line-6) · [tommath.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-388) · [LMX adapter: number.lm2:1774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1774)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_83901ec919793590"></a>
## `mp_pack_count`

pack binary data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `nails` | `size_t` | Number of unused high bits in each packed external word. † |
| `size` | `size_t` | Size of one packed external word in bytes. † |

**LMX result type:** `size_t`.

```c
size_t mp_pack_count ( const mp_int * a , size_t nails , size_t size ) MP_WUR
```

**Native result:** `size_t`.

**Call shape [`mp_pack_count`](../number.lm2#L2430):**

```lm2
number\bigint\libtommath\pack_count(input_a input_nails input_size)
```

**C implementation:** [bn_mp_pack_count.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_pack_count.c&lang=en#line-6)

Source: [tommath.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-386) · [LMX adapter: number.lm2:2421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2421) · [tommath.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-387) · [LMX adapter: number.lm2:2421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2421)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c0a71bb2daac7a72"></a>
## `mp_prime_fermat`

performs one Fermat test of "a" using base "b". Sets result to 0 if composite or 1 if probable prime

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `result` | `@mp_bool` | Destination for the probable-primality test outcome. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_prime_fermat ( const mp_int * a , const mp_int * b , mp_bool * result ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_prime_fermat`](../number.lm2#L2088):**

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

**C implementation:** [bn_mp_prime_fermat.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_fermat.c&lang=en#line-14)

Source: [bn_mp_prime_fermat.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_fermat.c&lang=en#line-6) · [tommath.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-654) · [LMX adapter: number.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2079) · [tommath.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-657) · [LMX adapter: number.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2079)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_78856e9a69c32405"></a>
## `mp_prime_frobenius_underwood`

performs one Frobenius test of "a" as described by Paul Underwood. Sets result to 0 if composite or 1 if probable prime

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `N` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `result` | `@mp_bool` | Destination for the probable-primality test outcome. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_prime_frobenius_underwood ( const mp_int * N , mp_bool * result ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_prime_frobenius_underwood`](../number.lm2#L2248):**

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

**C implementation:** [bn_mp_prime_frobenius_underwood.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_frobenius_underwood.c&lang=en#line-26)

Source: [bn_mp_prime_frobenius_underwood.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_frobenius_underwood.c&lang=en#line-13) · [tommath.h:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-674) · [LMX adapter: number.lm2:2239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2239) · [tommath.h:677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-677) · [LMX adapter: number.lm2:2239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2239)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3643562065c28013"></a>
## `mp_prime_is_divisible`

result=1 if a is divisible by one of the first PRIME_SIZE primes

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `result` | `@mp_bool` | Destination indicating whether a small trial prime divides the candidate. † |

```c
MP_DEPRECATED ( mp_prime_is_prime ) mp_err mp_prime_is_divisible ( const mp_int * a , mp_bool * result ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_prime_is_prime ) mp_err`.

**Call form `mp_prime_is_divisible`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-215)

Source: [tommath.h:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-651) · [LMX description: base_libtommath.lmx:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-169) · [tommath.h:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-652) · [LMX description: base_libtommath.lmx:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-169)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_641289b3554a64c4"></a>
## `mp_prime_is_prime`

performs t random rounds of Miller-Rabin on "a" additional to bases 2 and 3. Also performs an initial sieve of trial division. Determines if "a" is prime with probability of error no more than (1/4)**t. Both a strong Lucas-Selfridge to complete the BPSW test and a separate Frobenius test are available at compile time. With t<0 a deterministic test is run for primes up to 318665857834031151167461. With t<13 (abs(t)-13) additional tests with sequential small primes are run starting at 43. Is Fips 186.4 compliant if called with t as computed by mp_prime_rabin_miller_trials();

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `t` | `int` | Requested count/control of probabilistic primality-test rounds. † |
| `result` | `@mp_bool` | Destination for the probable-primality test outcome. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_prime_is_prime ( const mp_int * a , int t , mp_bool * result ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_prime_is_prime`](../number.lm2#L1854):**

```lm2
number\bigint\libtommath\prime_is_prime(input_a input_t input_result)
```

<details>
<summary>Details from the library documentation</summary>

Sets result to 1 if probably prime, 0 otherwise

</details>

**C implementation:** [bn_mp_prime_is_prime.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_is_prime.c&lang=en#line-17)

Source: [tommath.h:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-679) · [LMX adapter: number.lm2:1842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1842) · [tommath.h:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-693) · [LMX adapter: number.lm2:1842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1842)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_016e56216d0bc901"></a>
## `mp_prime_miller_rabin`

performs one Miller-Rabin test of "a" using base "b". Sets result to 0 if composite or 1 if probable prime

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `result` | `@mp_bool` | Destination for the probable-primality test outcome. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_prime_miller_rabin ( const mp_int * a , const mp_int * b , mp_bool * result ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_prime_miller_rabin`](../number.lm2#L2096):**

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

**C implementation:** [bn_mp_prime_miller_rabin.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_miller_rabin.c&lang=en#line-13)

Source: [bn_mp_prime_miller_rabin.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_miller_rabin.c&lang=en#line-6) · [tommath.h:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-659) · [LMX adapter: number.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2079) · [tommath.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-662) · [LMX adapter: number.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2079)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1b4d6b38da939111"></a>
## `mp_prime_next_prime`

finds the next prime after the number "a" using "t" trials of Miller-Rabin.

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

**Native result:** `mp_err`.

**Call shape [`mp_prime_next_prime`](../number.lm2#L2601):**

```lm2
number\bigint\libtommath\prime_next_prime(input_a input_t input_bbs_style)
```

<details>
<summary>Details from the library documentation</summary>

bbs_style = 1 means the prime must be congruent to 3 mod 4

</details>

**C implementation:** [bn_mp_prime_next_prime.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_next_prime.c&lang=en#line-11)

Source: [bn_mp_prime_next_prime.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_next_prime.c&lang=en#line-6) · [tommath.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-695) · [LMX adapter: number.lm2:2592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2592) · [tommath.h:700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-700) · [LMX adapter: number.lm2:2592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2592)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_b86a2b9115a978ef"></a>
## `mp_prime_rabin_miller_trials`

This gives [for a given bit size] the number of trials required such that Miller-Rabin gives a prob of failure lower than 2^-96

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `int` | Candidate prime size in bits. † |

**LMX result type:** `int`.

```c
int mp_prime_rabin_miller_trials ( int size ) MP_WUR
```

**Native result:** `int`.

**LMX example:**

```lm2
number\bigint\libtommath\prime_rabin_miller_trials(2048)
```

Expected result — `6`.

**Call shape [`mp_prime_rabin_miller_trials`](../number.lm2#L1769):**

```lm2
number\bigint\libtommath\prime_rabin_miller_trials(input_size)
```

<details>
<summary>Details from the library documentation</summary>

returns # of RM trials required for a given bit size

</details>

**C implementation:** [bn_mp_prime_rabin_miller_trials.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rabin_miller_trials.c&lang=en#line-32)

Source: [bn_mp_prime_rabin_miller_trials.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rabin_miller_trials.c&lang=en#line-31) · [tommath.h:664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-664) · [LMX adapter: number.lm2:1762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1762) · [tommath.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-667) · [LMX adapter: number.lm2:1762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1762)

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

**Call shape [`mp_prime_rand`](../number.lm2#L2615):**

```lm2
number\bigint\libtommath\prime_rand(input_a input_t input_size input_flags)
```

**C implementation:** [bn_mp_prime_rand.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_rand.c&lang=en#line-139)

Source: [tommath.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-728) · [LMX adapter: number.lm2:2606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2606)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0363f1f66d54e477"></a>
## `mp_prime_random_ex`

makes a truly random prime of a given size (bits),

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

**Native result:** `MP_DEPRECATED ( mp_prime_rand ) mp_err`.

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

**C implementation:** [bn_deprecated.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-28)

Source: [tommath.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-713) · [LMX description: base_libtommath.lmx:176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-176) · [tommath.h:726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-726) · [LMX description: base_libtommath.lmx:176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-176)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_97f5ed29ae1080d9"></a>
## `mp_prime_strong_lucas_selfridge`

performs one strong Lucas-Selfridge test of "a". Sets result to 0 if composite or 1 if probable prime

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `result` | `@mp_bool` | Destination for the probable-primality test outcome. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_prime_strong_lucas_selfridge ( const mp_int * a , mp_bool * result ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_prime_strong_lucas_selfridge`](../number.lm2#L2260):**

```lm2
number\bigint\libtommath\prime_strong_lucas_selfridge(input_a input_result)
```

**C implementation:** [bn_mp_prime_strong_lucas_selfridge.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_prime_strong_lucas_selfridge.c&lang=en#line-57)

Source: [tommath.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-669) · [LMX adapter: number.lm2:2252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2252) · [tommath.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-672) · [LMX adapter: number.lm2:2252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2252)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ec510dbc03221436"></a>
## `mp_radix_size`

returns size of ASCII representation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |
| `size` | `@int` | Destination for the required string-buffer size for the selected radix. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_radix_size ( const mp_int * a , int radix , int * size ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_radix_size`](../number.lm2#L1837):**

```lm2
number\bigint\libtommath\radix_size(input_a input_radix input_size)
```

**C implementation:** [bn_mp_radix_size.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_radix_size.c&lang=en#line-7)

Source: [bn_mp_radix_size.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_radix_size.c&lang=en#line-6) · [tommath.h:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-756) · [LMX adapter: number.lm2:1827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1827)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3214e93c519f4119"></a>
## `mp_rand`

makes a pseudo-random mp_int of a given size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `digits` | `int` | Number of internal mp_digit limbs in the generated random integer. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_rand ( mp_int * a , int digits ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_rand`](../number.lm2#L2493):**

```lm2
number\bigint\libtommath\rand(input_a input_digits)
```

**C implementation:** [bn_mp_rand.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=en#line-13)

Source: [tommath.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-425) · [LMX adapter: number.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2485) · [tommath.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-426) · [LMX adapter: number.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2485)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5b82b6295ee2ce15"></a>
## `mp_rand_digit`

makes a pseudo-random small int of a given size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@mp_digit` | Destination for one random internal mp_digit limb. † |

```c
MP_DEPRECATED ( mp_rand ) mp_err mp_rand_digit ( mp_digit * r ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_rand ) mp_err`.

**Call form `mp_rand_digit`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-34)

Source: [tommath.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-427) · [LMX description: base_libtommath.lmx:180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-180) · [tommath.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-428) · [LMX description: base_libtommath.lmx:180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-180)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_12ca1caf1f2a83a0"></a>
## `mp_rand_source`

use custom random data source instead of source provided the platform

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `source` | `mp_rand_source_source_callback` | Callback that supplies random bytes for arbitrary-precision integer generation. † |

```c
void mp_rand_source ( mp_err ( * source ) ( void * out , size_t size ) )
```

**Native result:** `void`.

**Call shape [`mp_rand_source`](../number.lm2#L2984):**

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

**C implementation:** [bn_mp_rand.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rand.c&lang=en#line-8)

Source: [tommath.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-429) · [LMX adapter: number.lm2:2978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2978) · [tommath.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-430) · [LMX adapter: number.lm2:2978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2978)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1d401281a99d3c40"></a>
## `mp_read_radix`

read a string [ASCII] in a given radix

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_read_radix ( mp_int * a , const char * str , int radix ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_read_radix`](../number.lm2#L2445):**

```lm2
number\bigint\libtommath\read_radix(input_a input_str input_radix)
```

**C implementation:** [bn_mp_read_radix.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_read_radix.c&lang=en#line-9)

Source: [bn_mp_read_radix.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_read_radix.c&lang=en#line-8) · [tommath.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-752) · [LMX adapter: number.lm2:2435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2435)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a9c9a7811d664895"></a>
## `mp_read_signed_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @uchar` | Input bytes encoding the signed or unsigned multiprecision integer. † |
| `c` | `int` | Length of the binary input representation in bytes. † |

```c
MP_DEPRECATED ( mp_from_sbin ) mp_err mp_read_signed_bin ( mp_int * a , const unsigned char * b , int c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_from_sbin ) mp_err`.

**Call form `mp_read_signed_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-322)

Source: [tommath.h:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-740) · [LMX description: base_libtommath.lmx:186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-186)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a9efc5ed0670483a"></a>
## `mp_read_unsigned_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @uchar` | Input bytes encoding the signed or unsigned multiprecision integer. † |
| `c` | `int` | Length of the binary input representation in bytes. † |

```c
MP_DEPRECATED ( mp_from_ubin ) mp_err mp_read_unsigned_bin ( mp_int * a , const unsigned char * b , int c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_from_ubin ) mp_err`.

**Call form `mp_read_unsigned_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-293)

Source: [tommath.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-735) · [LMX description: base_libtommath.lmx:187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-187)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5e685ac402914bfd"></a>
## `mp_reduce`

Barrett Reduction, computes a (mod b) with a precomputed value c

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `m` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `mu` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_reduce ( mp_int * x , const mp_int * m , const mp_int * mu ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_reduce`](../number.lm2#L2774):**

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

**C implementation:** [bn_mp_reduce.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce.c&lang=en#line-10)

Source: [bn_mp_reduce.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce.c&lang=en#line-6) · [tommath.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-590) · [LMX adapter: number.lm2:2765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2765) · [tommath.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-595) · [LMX adapter: number.lm2:2765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2765)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_d8f07865e7540aba"></a>
## `mp_reduce_2k`

reduces a modulo b where b is of the form 2**p - k [0 <= a]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `n` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `mp_digit` | Previously computed reduction constant for the same modulus. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_reduce_2k ( mp_int * a , const mp_int * n , mp_digit d ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_reduce_2k`](../number.lm2#L2719):**

```lm2
number\bigint\libtommath\reduce_2k(input_a input_n input_d)
```

<details>
<summary>Details from the library documentation</summary>

reduces a modulo n where n is of the form 2**p - d

</details>

**C implementation:** [bn_mp_reduce_2k.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k.c&lang=en#line-7)

Source: [bn_mp_reduce_2k.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k.c&lang=en#line-6) · [tommath.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-623) · [LMX adapter: number.lm2:2709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2709) · [tommath.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-624) · [LMX adapter: number.lm2:2709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2709)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a7c481b0834a2316"></a>
## `mp_reduce_2k_l`

reduces a modulo b where b is of the form 2**p - k [0 <= a]

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `n` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_reduce_2k_l ( mp_int * a , const mp_int * n , const mp_int * d ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_reduce_2k_l`](../number.lm2#L2761):**

```lm2
number\bigint\libtommath\reduce_2k_l(input_a input_n input_d)
```

<details>
<summary>Details from the library documentation</summary>

reduces a modulo n where n is of the form 2**p - d
This differs from reduce_2k since "d" can be larger
than a single digit.

</details>

**C implementation:** [bn_mp_reduce_2k_l.c:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_l.c&lang=en#line-10)

Source: [bn_mp_reduce_2k_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_l.c&lang=en#line-6) · [tommath.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-632) · [LMX adapter: number.lm2:2752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2752) · [tommath.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-633) · [LMX adapter: number.lm2:2752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2752)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_6feb6fffda545ecc"></a>
## `mp_reduce_2k_setup`

determines k value for 2k reduction

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_digit` | Destination for the precomputed modular-reduction constant associated with the supplied modulus. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_reduce_2k_setup ( const mp_int * a , mp_digit * d ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_reduce_2k_setup`](../number.lm2#L2286):**

```lm2
number\bigint\libtommath\reduce_2k_setup(input_a input_d)
```

<details>
<summary>Details from the library documentation</summary>

determines the setup value

</details>

**C implementation:** [bn_mp_reduce_2k_setup.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup.c&lang=en#line-7)

Source: [bn_mp_reduce_2k_setup.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup.c&lang=en#line-6) · [tommath.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-620) · [LMX adapter: number.lm2:2277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2277) · [tommath.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-621) · [LMX adapter: number.lm2:2277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2277)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2870094ed61a8b14"></a>
## `mp_reduce_2k_setup_l`

determines k value for 2k reduction

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_reduce_2k_setup_l ( const mp_int * a , mp_int * d ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_reduce_2k_setup_l`](../number.lm2#L2378):**

```lm2
number\bigint\libtommath\reduce_2k_setup_l(input_a input_d)
```

<details>
<summary>Details from the library documentation</summary>

determines the setup value

</details>

**C implementation:** [bn_mp_reduce_2k_setup_l.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup_l.c&lang=en#line-7)

Source: [bn_mp_reduce_2k_setup_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_2k_setup_l.c&lang=en#line-6) · [tommath.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-629) · [LMX adapter: number.lm2:2370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2370) · [tommath.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-630) · [LMX adapter: number.lm2:2370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2370)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f6114f046903487d"></a>
## `mp_reduce_is_2k`

returns true if a can be reduced with mp_reduce_2k

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_bool`.

```c
mp_bool mp_reduce_is_2k ( const mp_int * a ) MP_WUR
```

**Native result:** `mp_bool`.

**Call shape [`mp_reduce_is_2k`](../number.lm2#L3080):**

```lm2
number\bigint\libtommath\reduce_is_2k(input_a)
```

<details>
<summary>Details from the library documentation</summary>

determines if mp_reduce_2k can be used

</details>

**C implementation:** [bn_mp_reduce_is_2k.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k.c&lang=en#line-7)

Source: [bn_mp_reduce_is_2k.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k.c&lang=en#line-6) · [tommath.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-617) · [LMX adapter: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3057) · [tommath.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-618) · [LMX adapter: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3057)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ddf698368aa81c27"></a>
## `mp_reduce_is_2k_l`

returns true if a can be reduced with mp_reduce_2k_l

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_bool`.

```c
mp_bool mp_reduce_is_2k_l ( const mp_int * a ) MP_WUR
```

**Native result:** `mp_bool`.

**Call shape [`mp_reduce_is_2k_l`](../number.lm2#L3086):**

```lm2
number\bigint\libtommath\reduce_is_2k_l(input_a)
```

<details>
<summary>Details from the library documentation</summary>

determines if reduce_2k_l can be used

</details>

**C implementation:** [bn_mp_reduce_is_2k_l.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k_l.c&lang=en#line-7)

Source: [bn_mp_reduce_is_2k_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_is_2k_l.c&lang=en#line-6) · [tommath.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-626) · [LMX adapter: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3057) · [tommath.h:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-627) · [LMX adapter: number.lm2:3057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3057)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cb1c0ff43043e897"></a>
## `mp_reduce_setup`

used to setup the Barrett reduction for a given modulus b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_reduce_setup ( mp_int * a , const mp_int * b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_reduce_setup`](../number.lm2#L2704):**

```lm2
number\bigint\libtommath\reduce_setup(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

pre-calculate the value required for Barrett reduction
For a given modulus "b" it calulates the value required in "a"

</details>

**C implementation:** [bn_mp_reduce_setup.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_setup.c&lang=en#line-9)

Source: [bn_mp_reduce_setup.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_reduce_setup.c&lang=en#line-6) · [tommath.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-587) · [LMX adapter: number.lm2:2681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2681) · [tommath.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-588) · [LMX adapter: number.lm2:2681](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2681)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_30716cd3a5c41069"></a>
## `mp_root_n`

finds one of the b'th root of a, such that |c|**b <= |a|

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Positive degree of the integer root to compute. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_root_n ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_root_n`](../number.lm2#L1894):**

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

**C implementation:** [bn_mp_root_n.c:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_root_n.c&lang=en#line-15)

Source: [bn_mp_root_n.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_root_n.c&lang=en#line-6) · [tommath.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-563) · [LMX adapter: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1859) · [tommath.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-567) · [LMX adapter: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1859)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0b572148d32896ad"></a>
## `mp_root_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `uint32_t` | Positive degree of the integer root to compute. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_root_u32 ( const mp_int * a , uint32_t b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Call form `mp_root_u32`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-281)

Source: [tommath.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-568) · [LMX description: base_libtommath.lmx:197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-197)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ec89ea52dda71902"></a>
## `mp_rshd`

right shift by "b" digits

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of whole internal mp_digit limbs to shift. † |

```c
void mp_rshd ( mp_int * a , int b )
```

**Native result:** `void`.

**Call shape [`mp_rshd`](../number.lm2#L2543):**

```lm2
number\bigint\libtommath\rshd(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

shift right a certain amount of digits

</details>

**C implementation:** [bn_mp_rshd.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rshd.c&lang=en#line-7)

Source: [bn_mp_rshd.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_rshd.c&lang=en#line-6) · [tommath.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-393) · [LMX adapter: number.lm2:2536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2536) · [tommath.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-394) · [LMX adapter: number.lm2:2536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2536)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_64f7b3ffed7be063"></a>
## `mp_sbin_size`

get the size for an signed equivalent

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `size_t`.

```c
size_t mp_sbin_size ( const mp_int * a ) MP_WUR
```

**Native result:** `size_t`.

**Call shape [`mp_sbin_size`](../number.lm2#L3096):**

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

**C implementation:** [bn_mp_sbin_size.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sbin_size.c&lang=en#line-7)

Source: [bn_mp_sbin_size.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sbin_size.c&lang=en#line-6) · [tommath.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-748) · [LMX adapter: number.lm2:3090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3090)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_23260085fb192654"></a>
## `mp_set`

set to single unsigned digit, up to MP_DIGIT_MAX

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Native numeric value assigned to the multiprecision integer. † |

```c
void mp_set ( mp_int * a , mp_digit b )
```

**Native result:** `void`.

**Call shape [`mp_set`](../number.lm2#L2676):**

```lm2
number\bigint\libtommath\set(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

set to a digit

</details>

**C implementation:** [bn_mp_set.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set.c&lang=en#line-7)

Source: [bn_mp_set.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set.c&lang=en#line-6) · [tommath.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-350) · [LMX adapter: number.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2669) · [tommath.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-351) · [LMX adapter: number.lm2:2669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2669)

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

**Call shape [`mp_set_double`](../number.lm2#L2480):**

```lm2
number\bigint\libtommath\set_double(input_a input_b)
```

**C implementation:** [bn_mp_set_double.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_double.c&lang=en#line-7)

Source: [tommath.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-302) · [LMX adapter: number.lm2:2473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2473)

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

**Call shape [`mp_set_i32`](../number.lm2#L2565):**

```lm2
number\bigint\libtommath\set_i32(input_a input_b)
```

**Macro-generated implementation:** [bn_mp_set_i32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i32.c&lang=en#line-6) · [macro body: tommath_private.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271) · [LMX adapter: number.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2559)

Source: [tommath.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-306) · [LMX adapter: number.lm2:2559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2559)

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

**Call shape [`mp_set_i64`](../number.lm2#L2587):**

```lm2
number\bigint\libtommath\set_i64(input_a input_b)
```

**Macro-generated implementation:** [bn_mp_set_i64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_i64.c&lang=en#line-6) · [macro body: tommath_private.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271) · [LMX adapter: number.lm2:2581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2581)

Source: [tommath.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-316) · [LMX adapter: number.lm2:2581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2581)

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

Source: [tommath.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-358) · [LMX description: base_libtommath.lmx:204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-204)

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

**Call shape [`mp_set_l`](../number.lm2#L2652):**

```lm2
number\bigint\libtommath\set_l(input_a input_b)
```

**Macro-generated implementation:** [bn_mp_set_l.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_l.c&lang=en#line-6) · [macro body: tommath_private.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271) · [LMX adapter: number.lm2:2646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2646)

Source: [tommath.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-332) · [LMX adapter: number.lm2:2646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2646)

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

**Macro-generated implementation:** [bn_deprecated.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-206) · [macro body: tommath_private.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-271) · [LMX description: base_libtommath.lmx:206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-206)

Source: [tommath.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-342) · [LMX description: base_libtommath.lmx:206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-206)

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

Source: [tommath.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-359) · [LMX description: base_libtommath.lmx:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-207)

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

Source: [tommath.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-360) · [LMX description: base_libtommath.lmx:208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-208)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_29c46e11ec87e5ad"></a>
## `mp_set_u32`

get integer, set integer and init with integer, behaves like two complement for negative numbers (uint32_t)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `uint32_t` | Native numeric value assigned to the multiprecision integer. † |

```c
void mp_set_u32 ( mp_int * a , uint32_t b )
```

**Native result:** `void`.

**Call shape [`mp_set_u32`](../number.lm2#L2820):**

```lm2
number\bigint\libtommath\set_u32(input_a input_b)
```

**Macro-generated implementation:** [bn_mp_set_u32.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u32.c&lang=en#line-6) · [macro body: tommath_private.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257) · [LMX adapter: number.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2813)

Source: [tommath.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-309) · [LMX adapter: number.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2813) · [tommath.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-311) · [LMX adapter: number.lm2:2813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2813)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1cb43a1015d00d1c"></a>
## `mp_set_u64`

get integer, set integer and init with integer, behaves like two complement for negative numbers (uint64_t)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `uint64_t` | Native numeric value assigned to the multiprecision integer. † |

```c
void mp_set_u64 ( mp_int * a , uint64_t b )
```

**Native result:** `void`.

**Call shape [`mp_set_u64`](../number.lm2#L2843):**

```lm2
number\bigint\libtommath\set_u64(input_a input_b)
```

**Macro-generated implementation:** [bn_mp_set_u64.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_u64.c&lang=en#line-6) · [macro body: tommath_private.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257) · [LMX adapter: number.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2836)

Source: [tommath.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-319) · [LMX adapter: number.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2836) · [tommath.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-321) · [LMX adapter: number.lm2:2836](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2836)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_a775c3d9381ff682"></a>
## `mp_set_ul`

get integer, set integer (unsigned long)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `ulong` | Native numeric value assigned to the multiprecision integer. † |

```c
void mp_set_ul ( mp_int * a , unsigned long b )
```

**Native result:** `void`.

**Call shape [`mp_set_ul`](../number.lm2#L2866):**

```lm2
number\bigint\libtommath\set_ul(input_a input_b)
```

**Macro-generated implementation:** [bn_mp_set_ul.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_set_ul.c&lang=en#line-6) · [macro body: tommath_private.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257) · [LMX adapter: number.lm2:2859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2859)

Source: [tommath.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-335) · [LMX adapter: number.lm2:2859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2859) · [tommath.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-337) · [LMX adapter: number.lm2:2859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2859)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_65d0c1ad7749ee64"></a>
## `mp_set_ull`

get integer, set integer (unsigned long long)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `ulonglong` | Native numeric value assigned to the multiprecision integer. † |

```c
MP_DEPRECATED ( mp_set_u64 ) void mp_set_ull ( mp_int * a , unsigned long long b )
```

**Native result:** `MP_DEPRECATED ( mp_set_u64 ) void`.

**Call form `mp_set_ull`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Macro-generated implementation:** [bn_deprecated.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-212) · [macro body: tommath_private.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath_private.h&lang=en#line-257) · [LMX description: base_libtommath.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-212)

Source: [tommath.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-345) · [LMX description: base_libtommath.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-212) · [tommath.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-347) · [LMX description: base_libtommath.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-212)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_f818a2efc282cd70"></a>
## `mp_shrink`

shrink ram required for a bignum

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_shrink ( mp_int * a ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_shrink`](../number.lm2#L3177):**

```lm2
number\bigint\libtommath\shrink(input_a)
```

<details>
<summary>Details from the library documentation</summary>

shrink a bignum

</details>

**C implementation:** [bn_mp_shrink.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_shrink.c&lang=en#line-7)

Source: [bn_mp_shrink.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_shrink.c&lang=en#line-6) · [tommath.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-282) · [LMX adapter: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3153) · [tommath.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-283) · [LMX adapter: number.lm2:3153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3153)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4947d9db285bfb16"></a>
## `mp_signed_bin_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_sbin_size ) int mp_signed_bin_size ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_sbin_size ) int`.

**Call form `mp_signed_bin_size`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-316)

Source: [tommath.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-739) · [LMX description: base_libtommath.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-214)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ef0347ba0b973f26"></a>
## `mp_signed_rsh`

shift right by a certain bit count with sign extension

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of binary bit positions to shift or retain for the power-of-two operation. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_signed_rsh ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_signed_rsh`](../number.lm2#L1902):**

```lm2
number\bigint\libtommath\signed_rsh(input_a input_b input_c)
```

**C implementation:** [bn_mp_signed_rsh.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_signed_rsh.c&lang=en#line-7)

Source: [bn_mp_signed_rsh.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_signed_rsh.c&lang=en#line-6) · [tommath.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-467) · [LMX adapter: number.lm2:1859](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1859)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_29d19bbe125cfcf4"></a>
## `mp_sqr`

b = a*a

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_sqr ( const mp_int * a , mp_int * b ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_sqr`](../number.lm2#L2366):**

```lm2
number\bigint\libtommath\sqr(input_a input_b)
```

<details>
<summary>Details from the library documentation</summary>

computes b = a*a

</details>

**C implementation:** [bn_mp_sqr.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqr.c&lang=en#line-7)

Source: [bn_mp_sqr.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqr.c&lang=en#line-6) · [tommath.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-492) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316) · [tommath.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-493) · [LMX adapter: number.lm2:2316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2316)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0f563d79693cd2c7"></a>
## `mp_sqrmod`

c = a * a (mod b)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_sqrmod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_sqrmod`](../number.lm2#L2174):**

```lm2
number\bigint\libtommath\sqrmod(input_a input_b input_c)
```

**C implementation:** [bn_mp_sqrmod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrmod.c&lang=en#line-7)

Source: [bn_mp_sqrmod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrmod.c&lang=en#line-6) · [tommath.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-538) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101) · [tommath.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-539) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_3961f3d228006c26"></a>
## `mp_sqrt`

special sqrt algo

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `ret` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_sqrt ( const mp_int * arg , mp_int * ret ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_sqrt`](../number.lm2#L2390):**

```lm2
number\bigint\libtommath\sqrt(input_arg input_ret)
```

<details>
<summary>Details from the library documentation</summary>

this function is less generic than mp_n_root, simpler and faster

</details>

**C implementation:** [bn_mp_sqrt.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrt.c&lang=en#line-7)

Source: [bn_mp_sqrt.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrt.c&lang=en#line-6) · [tommath.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-572) · [LMX adapter: number.lm2:2382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2382) · [tommath.h:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-573) · [LMX adapter: number.lm2:2382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2382)

**Further reading:** [DevDocs: sqrt (related C operation)](https://devdocs.io/c/numeric/math/sqrt) · [Wikipedia: Nth root](https://en.wikipedia.org/wiki/Nth_root) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_20dde80af74fdca1"></a>
## `mp_sqrtmod_prime`

special sqrt (mod prime)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `prime` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `ret` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_sqrtmod_prime ( const mp_int * n , const mp_int * prime , mp_int * ret ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_sqrtmod_prime`](../number.lm2#L2203):**

```lm2
number\bigint\libtommath\sqrtmod_prime(input_n input_prime input_ret)
```

<details>
<summary>Details from the library documentation</summary>

Tonelli-Shanks algorithm
https://en.wikipedia.org/wiki/Tonelli%E2%80%93Shanks_algorithm
https://gmplib.org/list-archives/gmp-discuss/2013-April/005300.html

</details>

**C implementation:** [bn_mp_sqrtmod_prime.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrtmod_prime.c&lang=en#line-12)

Source: [bn_mp_sqrtmod_prime.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sqrtmod_prime.c&lang=en#line-6) · [tommath.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-575) · [LMX adapter: number.lm2:2194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2194) · [tommath.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-576) · [LMX adapter: number.lm2:2194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2194)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Primality test](https://en.wikipedia.org/wiki/Primality_test) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_bd98e352b1f932dd"></a>
## `mp_sub`

c = a - b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_sub ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_sub`](../number.lm2#L2182):**

```lm2
number\bigint\libtommath\sub(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

high level subtraction (handles signs)

</details>

**C implementation:** [bn_mp_sub.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub.c&lang=en#line-7)

Source: [bn_mp_sub.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub.c&lang=en#line-6) · [tommath.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-486) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101) · [tommath.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-487) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_7d7b4366cdb86145"></a>
## `mp_sub_d`

c = a - b

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `mp_digit` | Single-digit subtrahend. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_sub_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_sub_d`](../number.lm2#L1977):**

```lm2
number\bigint\libtommath\sub_d(input_a input_b input_c)
```

<details>
<summary>Details from the library documentation</summary>

single digit subtraction

</details>

**C implementation:** [bn_mp_sub_d.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub_d.c&lang=en#line-7)

Source: [bn_mp_sub_d.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_sub_d.c&lang=en#line-6) · [tommath.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-515) · [LMX adapter: number.lm2:1951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1951) · [tommath.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-516) · [LMX adapter: number.lm2:1951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1951)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_4840fb75a07decef"></a>
## `mp_submod`

d = a - b (mod c)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `d` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_submod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_submod`](../number.lm2#L2060):**

```lm2
number\bigint\libtommath\submod(input_a input_b input_c input_d)
```

**C implementation:** [bn_mp_submod.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_submod.c&lang=en#line-7)

Source: [bn_mp_submod.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_submod.c&lang=en#line-6) · [tommath.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-532) · [LMX adapter: number.lm2:2032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2032) · [tommath.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-533) · [LMX adapter: number.lm2:2032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2032)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2b330026a0a322c8"></a>
## `mp_tc_and`

c = a AND b (two complement)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_and ) mp_err mp_tc_and ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_and ) mp_err`.

**Call form `mp_tc_and`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-128)

Source: [tommath.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-458) · [LMX description: base_libtommath.lmx:223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-223) · [tommath.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-459) · [LMX description: base_libtommath.lmx:223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-223)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_29a3ec7f5530c3d9"></a>
## `mp_tc_div_2d`

right shift with sign extension

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `int` | Number of binary bit positions to shift or retain for the power-of-two operation. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_signed_rsh ) mp_err mp_tc_div_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_signed_rsh ) mp_err`.

**Call form `mp_tc_div_2d`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-146)

Source: [tommath.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-465) · [LMX description: base_libtommath.lmx:224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-224) · [tommath.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-466) · [LMX description: base_libtommath.lmx:224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-224)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_9b41d7077a18fb99"></a>
## `mp_tc_or`

c = a OR b (two complement)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_or ) mp_err mp_tc_or ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_or ) mp_err`.

**Call form `mp_tc_or`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-134)

Source: [tommath.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-454) · [LMX description: base_libtommath.lmx:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-225) · [tommath.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-455) · [LMX description: base_libtommath.lmx:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-225)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_daec448a93946ab0"></a>
## `mp_tc_xor`

c = a XOR b (two complement)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_xor ) mp_err mp_tc_xor ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_xor ) mp_err`.

**Call form `mp_tc_xor`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-140)

Source: [tommath.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-450) · [LMX description: base_libtommath.lmx:226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-226) · [tommath.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-451) · [LMX description: base_libtommath.lmx:226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-226)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_5692dd8af0803e2d"></a>
## `mp_to_radix`

stores a bignum as a ASCII string in a given radix (2..64)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `maxlen` | `size_t` | Capacity of the destination representation buffer in bytes. † |
| `written` | `@size_t` | Destination for the number of output bytes or characters written. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_to_radix ( const mp_int * a , char * str , size_t maxlen , size_t * written , int radix ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_to_radix`](../number.lm2#L2013):**

```lm2
number\bigint\libtommath\to_radix(input_a input_str input_maxlen input_written input_radix)
```

<details>
<summary>Details from the library documentation</summary>

Stores upto "size - 1" chars and always a NULL byte, puts the number of characters
written, including the '\0', in "written".

</details>

**C implementation:** [bn_mp_to_radix.c:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_radix.c&lang=en#line-11)

Source: [bn_mp_to_radix.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_radix.c&lang=en#line-6) · [tommath.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-755) · [LMX adapter: number.lm2:1999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-1999)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2cdda95ed214c5bb"></a>
## `mp_to_sbin`

store in signed [big endian] format

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `buf` | `@uchar` | Destination for the signed or unsigned binary integer representation. † |
| `maxlen` | `size_t` | Capacity of the destination representation buffer in bytes. † |
| `written` | `@size_t` | Destination for the number of output bytes or characters written. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_to_sbin ( const mp_int * a , unsigned char * buf , size_t maxlen , size_t * written ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_to_sbin`](../number.lm2#L2407):**

```lm2
number\bigint\libtommath\to_sbin(input_a input_buf input_maxlen input_written)
```

**C implementation:** [bn_mp_to_sbin.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_sbin.c&lang=en#line-7)

Source: [bn_mp_to_sbin.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_sbin.c&lang=en#line-6) · [tommath.h:750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-750) · [LMX adapter: number.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2395)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_73221b50acdfd89c"></a>
## `mp_to_signed_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@uchar` | Destination for the signed or unsigned binary integer representation. † |

```c
MP_DEPRECATED ( mp_to_sbin ) mp_err mp_to_signed_bin ( const mp_int * a , unsigned char * b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_sbin ) mp_err`.

**Call form `mp_to_signed_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-328)

Source: [tommath.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-741) · [LMX description: base_libtommath.lmx:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-233)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_129283116da75af2"></a>
## `mp_to_signed_bin_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@uchar` | Destination for the signed or unsigned binary integer representation. † |
| `outlen` | `@ulong` | Input/output binary-buffer length: capacity on entry and encoded length on success. † |

```c
MP_DEPRECATED ( mp_to_sbin ) mp_err mp_to_signed_bin_n ( const mp_int * a , unsigned char * b , unsigned long * outlen ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_sbin ) mp_err`.

**Call form `mp_to_signed_bin_n`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-334)

Source: [tommath.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-742) · [LMX description: base_libtommath.lmx:234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-234)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_1bfed8adc91a5f78"></a>
## `mp_to_ubin`

store in unsigned [big endian] format

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `buf` | `@uchar` | Destination for the signed or unsigned binary integer representation. † |
| `maxlen` | `size_t` | Capacity of the destination representation buffer in bytes. † |
| `written` | `@size_t` | Destination for the number of output bytes or characters written. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_to_ubin ( const mp_int * a , unsigned char * buf , size_t maxlen , size_t * written ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_to_ubin`](../number.lm2#L2416):**

```lm2
number\bigint\libtommath\to_ubin(input_a input_buf input_maxlen input_written)
```

**C implementation:** [bn_mp_to_ubin.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_ubin.c&lang=en#line-7)

Source: [bn_mp_to_ubin.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_to_ubin.c&lang=en#line-6) · [tommath.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-746) · [LMX adapter: number.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2395)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_dadc010eca5339ea"></a>
## `mp_to_unsigned_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@uchar` | Destination for the signed or unsigned binary integer representation. † |

```c
MP_DEPRECATED ( mp_to_ubin ) mp_err mp_to_unsigned_bin ( const mp_int * a , unsigned char * b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_ubin ) mp_err`.

**Call form `mp_to_unsigned_bin`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-299)

Source: [tommath.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-736) · [LMX description: base_libtommath.lmx:236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-236)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_0ffb1d8448bd98fb"></a>
## `mp_to_unsigned_bin_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `@uchar` | Destination for the signed or unsigned binary integer representation. † |
| `outlen` | `@ulong` | Input/output binary-buffer length: capacity on entry and encoded length on success. † |

```c
MP_DEPRECATED ( mp_to_ubin ) mp_err mp_to_unsigned_bin_n ( const mp_int * a , unsigned char * b , unsigned long * outlen ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_ubin ) mp_err`.

**Call form `mp_to_unsigned_bin_n`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-305)

Source: [tommath.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-737) · [LMX description: base_libtommath.lmx:237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-237)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_c63dea798718a2c4"></a>
## `mp_toradix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |

```c
MP_DEPRECATED ( mp_to_radix ) mp_err mp_toradix ( const mp_int * a , char * str , int radix ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_radix ) mp_err`.

**Call form `mp_toradix`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-354)

Source: [tommath.h:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-753) · [LMX description: base_libtommath.lmx:243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-243)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_cae0ffc1e379c7a2"></a>
## `mp_toradix_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `radix` | `int` | Numeral-system base used for numeric conversion. † |
| `maxlen` | `int` | Capacity of the destination representation buffer in bytes. † |

```c
MP_DEPRECATED ( mp_to_radix ) mp_err mp_toradix_n ( const mp_int * a , char * str , int radix , int maxlen ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_radix ) mp_err`.

**Call form `mp_toradix_n`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-345)

Source: [tommath.h:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-754) · [LMX description: base_libtommath.lmx:244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-244)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_626bb659695a1e30"></a>
## `mp_ubin_size`

get the size for an unsigned equivalent

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `size_t`.

```c
size_t mp_ubin_size ( const mp_int * a ) MP_WUR
```

**Native result:** `size_t`.

**Call shape [`mp_ubin_size`](../number.lm2#L3102):**

```lm2
number\bigint\libtommath\ubin_size(input_a)
```

**C implementation:** [bn_mp_ubin_size.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_ubin_size.c&lang=en#line-7)

Source: [bn_mp_ubin_size.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_ubin_size.c&lang=en#line-6) · [tommath.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-744) · [LMX adapter: number.lm2:3090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3090)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_ea42969b9745009f"></a>
## `mp_unpack`

unpack binary data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rop` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `count` | `size_t` | Number of packed source words to import. † |
| `order` | `mp_order` | Packed-word significance order: most-significant or least-significant word first. † |
| `size` | `size_t` | Size of one packed external word in bytes. † |
| `endian` | `mp_endian` | Byte order inside each packed external word. † |
| `nails` | `size_t` | Number of unused high bits in each packed external word. † |
| `op` | `const: @` | Source packed-word representation of the multiprecision integer. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_unpack ( mp_int * rop , size_t count , mp_order order , size_t size , mp_endian endian , size_t nails , const void * op ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_unpack`](../number.lm2#L2797):**

```lm2
number\bigint\libtommath\unpack(input_rop input_count input_order input_size input_endian input_nails input_op)
```

<details>
<summary>Details from the library documentation</summary>

based on gmp's mpz_import.
see http://gmplib.org/manual/Integer-Import-and-Export.html

</details>

**C implementation:** [bn_mp_unpack.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_unpack.c&lang=en#line-9)

Source: [bn_mp_unpack.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_unpack.c&lang=en#line-6) · [tommath.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-382) · [LMX adapter: number.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2779) · [tommath.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-383) · [LMX adapter: number.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2779)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_191d70292c07264e"></a>
## `mp_unsigned_bin_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
MP_DEPRECATED ( mp_ubin_size ) int mp_unsigned_bin_size ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_ubin_size ) int`.

**Call form `mp_unsigned_bin_size`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [bn_deprecated.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_deprecated.c&lang=en#line-287)

Source: [tommath.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-734) · [LMX description: base_libtommath.lmx:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_libtommath.lmx&lang=en#line-248)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_2a44efa7e77c9700"></a>
## `mp_xor`

two complement xor

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `b` | `const: @mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |
| `c` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

**LMX result type:** `mp_err`.

```c
mp_err mp_xor ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

**Native result:** `mp_err`.

**Call shape [`mp_xor`](../number.lm2#L2190):**

```lm2
number\bigint\libtommath\xor(input_a input_b input_c)
```

**C implementation:** [bn_mp_xor.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_xor.c&lang=en#line-7)

Source: [bn_mp_xor.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_xor.c&lang=en#line-6) · [tommath.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-452) · [LMX adapter: number.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-2101)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Bitwise operation](https://en.wikipedia.org/wiki/Bitwise_operation) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)


<a id="method-capi_16fed40bb227fa14"></a>
## `mp_zero`

set to zero

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@mp_int` | Arbitrary-precision integer, represented by its sign and stored digits. † |

```c
void mp_zero ( mp_int * a )
```

**Native result:** `void`.

**Call shape [`mp_zero`](../number.lm2#L3198):**

```lm2
number\bigint\libtommath\zero(input_a)
```

**C implementation:** [bn_mp_zero.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_zero.c&lang=en#line-7)

Source: [bn_mp_zero.c:6](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Fbn_mp_zero.c&lang=en#line-6) · [tommath.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-297) · [LMX adapter: number.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3181) · [tommath.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtommath%2Ftommath.h&lang=en#line-298) · [LMX adapter: number.lm2:3181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3181)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Arbitrary-precision arithmetic](https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic) · [Repository: libtommath](https://github.com/libtom/libtommath)
