# base:xoshiro — method reference

Pinned source version: `author source snapshot 2026-11-25`. License: LicenseRef-Public-Domain-and-Permissive.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_f2f92e1e72142ad3"></a>
## `c99_gsl_rng_uniform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@lmx_rng` | Generator state containing four 64-bit xoshiro words; seeding initializes it and sampling or jumping advances it. † |

**LMX result type:** `double`.

```c
static inline double c99_gsl_rng_uniform ( lmx_rng * rng )
```

Enabled by default in the complete mathematical target. This uses the current permissive implementations selected instead of GPL Cubature.

**Native result:** `double`.

**Call shape [`c99_gsl_rng_uniform`](../random.lm2#L3510):**

```lm2
random\xoshiro\c99_gsl_rng_uniform(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [c99_gsl.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=en#line-34)

Source: [c99_gsl.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L27) · [c99_gsl.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L34)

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

**Call shape [`lmx_rng_jump`](../random.lm2#L3533):**

```lm2
random\xoshiro\lmx_rng_jump(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [scientific_rng.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-61)

Source: [lmx_rng.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L12)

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

**Call shape [`lmx_rng_jump_ce`](../random.lm2#L3498):**

```lm2
random\xoshiro\lmx_rng_jump_ce(input_rng input_c input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [scientific_rng.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-164)

Source: [lmx_rng.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L14)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_6c3cf423212f5210"></a>
## `lmx_rng_jump_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@lmx_rng` | Generator state containing four 64-bit xoshiro words; seeding initializes it and sampling or jumping advances it. † |
| `jump` | `const_uint64_t_array_4_parameter` | Jump distance as a little-endian 256-bit integer in four 64-bit words, rather than a jump polynomial. † |

```c
void lmx_rng_jump_n ( lmx_rng * rng , const uint64_t jump [ 4 ] )
```

**Native result:** `void`.

**Call shape [`lmx_rng_jump_n`](../random.lm2#L3473):**

```lm2
random\xoshiro\lmx_rng_jump_n(input_rng input_jump)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [scientific_rng.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-176)

Source: [lmx_rng.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L15) · [scientific_rng.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/scientific_rng.c#L176)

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

**Call shape [`lmx_rng_long_jump`](../random.lm2#L3538):**

```lm2
random\xoshiro\lmx_rng_long_jump(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [scientific_rng.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-93)

Source: [lmx_rng.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L13)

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

**Call shape [`lmx_rng_next`](../random.lm2#L3525):**

```lm2
random\xoshiro\lmx_rng_next(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [scientific_rng.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-38)

Source: [lmx_rng.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L11)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_57e95fda36331ea3"></a>
## `lmx_rng_seed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@lmx_rng` | Generator state containing four 64-bit xoshiro words; seeding initializes it and sampling or jumping advances it. † |
| `seed` | `uint64_t` | Seed used to initialize the pseudorandom-number state. † |

```c
void lmx_rng_seed ( lmx_rng * rng , uint64_t seed )
```

Seed before first use; SplitMix64 expands any 64-bit seed to a valid state.

**Native result:** `void`.

**Call shape [`lmx_rng_seed`](../random.lm2#L3485):**

```lm2
random\xoshiro\lmx_rng_seed(input_rng input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [scientific_rng.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-228)

Source: [lmx_rng.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L9) · [lmx_rng.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L10)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)


<a id="method-capi_134ad63c085e06c4"></a>
## `lmx_rng_uniform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@lmx_rng` | Generator state containing four 64-bit xoshiro words; seeding initializes it and sampling or jumping advances it. † |

**LMX result type:** `double`.

```c
double lmx_rng_uniform ( lmx_rng * rng )
```

Uniform dyadic double in [0, 1), using the high 53 bits.

**Native result:** `double`.

**Call shape [`lmx_rng_uniform`](../random.lm2#L3516):**

```lm2
random\xoshiro\lmx_rng_uniform(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [scientific_rng.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-232)

Source: [lmx_rng.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L16) · [lmx_rng.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L17)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)
