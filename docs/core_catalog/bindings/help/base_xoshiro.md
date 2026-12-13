# base:xoshiro — method reference

Pinned source version: `author source snapshot 2026-11-25`. License: LicenseRef-Public-Domain-and-Permissive.

<a id="example"></a>
## LMX example · `lmx_rng_next`

Start the xoshiro generator with the four state words `[1, 2, 3, 4]`. Request the first value.

```lm2
FirstDraw:
    @random\xoshiro\lmx_rng: generator
    return: uint64_t
    run:
        return: random\xoshiro\lmx_rng_next(generator)
```

The result is 11520. The call advances the state, so repeating the sequence requires restoring all four words.

[`lmx_rng_next`](#method-capi_7976a554554eb93e)

## Practical examples

- [Repeating random coordinates](#scenario-more_science_repeatable_uniform)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_f2f92e1e72142ad3"></a>
## `c99_gsl_rng_uniform`

Enabled by default in the complete mathematical target. This uses the current permissive implementations selected instead of GPL Cubature.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@lmx_rng` | Generator state containing four 64-bit xoshiro words; seeding initializes it and sampling or jumping advances it. † |

**LMX result type:** `double`.

```c
static inline double c99_gsl_rng_uniform ( lmx_rng * rng )
```

**Native result:** `double`.

**Call shape [`c99_gsl_rng_uniform`](../random.lm2#L3501):**

```lm2
random\xoshiro\c99_gsl_rng_uniform(input_rng)
```

**Implementation in header:** [c99_gsl.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=en#line-34) · [LMX adapter: random.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3493)

Source: [c99_gsl.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=en#line-27) · [LMX adapter: random.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3493) · [c99_gsl.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=en#line-34) · [LMX adapter: random.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3493)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_f2777f54811d33f3"></a>
## `lmx_rng_jump`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@lmx_rng` | Generator state containing four 64-bit xoshiro words; seeding initializes it and sampling or jumping advances it. † |

```c
void lmx_rng_jump ( lmx_rng * rng )
```

**Native result:** `void`.

**Call shape [`lmx_rng_jump`](../random.lm2#L3527):**

```lm2
random\xoshiro\lmx_rng_jump(input_rng)
```

**C implementation:** [scientific_rng.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-61)

Source: [lmx_rng.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-12) · [LMX adapter: random.lm2:3522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3522)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_00e5ef6fcc01711f"></a>
## `lmx_rng_jump_ce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@lmx_rng` | Generator state containing four 64-bit xoshiro words; seeding initializes it and sampling or jumping advances it. † |
| `c` | `uint64_t` | Multiplier of the jump distance: advance by c × 2^e generator steps. † |
| `e` | `uint32_t` | Base-two exponent in the jump distance c × 2^e. † |

```c
void lmx_rng_jump_ce ( lmx_rng * rng , uint64_t c , uint32_t e )
```

**Native result:** `void`.

**Call shape [`lmx_rng_jump_ce`](../random.lm2#L3488):**

```lm2
random\xoshiro\lmx_rng_jump_ce(input_rng input_c input_e)
```

**C implementation:** [scientific_rng.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-164)

Source: [lmx_rng.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-14) · [LMX adapter: random.lm2:3479](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3479)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_6c3cf423212f5210"></a>
## `lmx_rng_jump_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@lmx_rng` | Generator state containing four 64-bit xoshiro words; seeding initializes it and sampling or jumping advances it. † |
| `jump` | `const: @[]uint64_t` | Jump distance as a little-endian 256-bit integer in four 64-bit words, rather than a jump polynomial. † |

```c
void lmx_rng_jump_n ( lmx_rng * rng , const uint64_t jump [ 4 ] )
```

**Native result:** `void`.

**Call shape [`lmx_rng_jump_n`](../random.lm2#L3461):**

```lm2
random\xoshiro\lmx_rng_jump_n(input_rng input_jump)
```

**C implementation:** [scientific_rng.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-176)

Source: [lmx_rng.h:15](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-15) · [LMX adapter: random.lm2:3453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3453) · [scientific_rng.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-176)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_ad1bf3aec6be9f2e"></a>
## `lmx_rng_long_jump`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@lmx_rng` | Generator state containing four 64-bit xoshiro words; seeding initializes it and sampling or jumping advances it. † |

```c
void lmx_rng_long_jump ( lmx_rng * rng )
```

**Native result:** `void`.

**Call shape [`lmx_rng_long_jump`](../random.lm2#L3533):**

```lm2
random\xoshiro\lmx_rng_long_jump(input_rng)
```

**C implementation:** [scientific_rng.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-93)

Source: [lmx_rng.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-13) · [LMX adapter: random.lm2:3522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3522)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_7976a554554eb93e"></a>
## `lmx_rng_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@lmx_rng` | Generator state containing four 64-bit xoshiro words; seeding initializes it and sampling or jumping advances it. † |

**LMX result type:** `uint64_t`.

```c
uint64_t lmx_rng_next ( lmx_rng * rng )
```

**Native result:** `uint64_t`.

**Call shape [`lmx_rng_next`](../random.lm2#L3518):**

```lm2
random\xoshiro\lmx_rng_next(input_rng)
```

**C implementation:** [scientific_rng.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-38)

Source: [lmx_rng.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-11) · [LMX adapter: random.lm2:3512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3512)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_57e95fda36331ea3"></a>
## `lmx_rng_seed`

Seed before first use; SplitMix64 expands any 64-bit seed to a valid state.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@lmx_rng` | Generator state containing four 64-bit xoshiro words; seeding initializes it and sampling or jumping advances it. † |
| `seed` | `uint64_t` | Seed used to initialize the pseudorandom-number state. † |

```c
void lmx_rng_seed ( lmx_rng * rng , uint64_t seed )
```

**Native result:** `void`.

**Call shape [`lmx_rng_seed`](../random.lm2#L3474):**

```lm2
random\xoshiro\lmx_rng_seed(input_rng input_seed)
```

**C implementation:** [scientific_rng.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-228)

Source: [lmx_rng.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-9) · [LMX adapter: random.lm2:3466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3466) · [lmx_rng.h:10](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-10) · [LMX adapter: random.lm2:3466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3466)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_134ad63c085e06c4"></a>
## `lmx_rng_uniform`

Uniform dyadic double in [0, 1), using the high 53 bits.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@lmx_rng` | Generator state containing four 64-bit xoshiro words; seeding initializes it and sampling or jumping advances it. † |

**LMX result type:** `double`.

```c
double lmx_rng_uniform ( lmx_rng * rng )
```

**Native result:** `double`.

**Call shape [`lmx_rng_uniform`](../random.lm2#L3508):**

```lm2
random\xoshiro\lmx_rng_uniform(input_rng)
```

**C implementation:** [scientific_rng.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-232)

Source: [lmx_rng.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-16) · [LMX adapter: random.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3493) · [lmx_rng.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-17) · [LMX adapter: random.lm2:3493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3493)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

<a id="scenario-more_science_repeatable_uniform"></a>
**Repeating random coordinates**

Seed two xoshiro256** generators with 2026. Compare eight uniform coordinates in the half-open interval [0,1).

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/random.lm2"

RepeatableUniform:
    return: int
    run:
        random\xoshiro\lmx_rng: a
        random\xoshiro\lmx_rng: b
        random\lmx_rng_seed(@a 2026)
        random\lmx_rng_seed(@b 2026)
        double: first := 0
        int: i := 0
        while: i < 8
            double: x := random\lmx_rng_uniform(@a)
            double: y := random\lmx_rng_uniform(@b)
            Standard\assert(x = y && x >= 0 && x < 1)
            if: i = 0
                first := x
            i := i + 1
        Standard\assert(first = 0.5737315027932676)
        Standard\puts("8 uniform coordinates reproduced in [0,1)")
        return: 0
```

All eight pairs match and stay within the bounds. The first sample is also checked against 0.5737315027932676; reusing the seed reproduces the whole set.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_repeatable_uniform.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_repeatable_uniform.lm3&lang=en&ref=main#line-1)
