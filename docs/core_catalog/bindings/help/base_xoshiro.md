# base:xoshiro — method reference

Pinned source version: `author source snapshot 2026-11-25`. License: LicenseRef-Public-Domain-and-Permissive.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_f2f92e1e72142ad3"></a>
## `c99_gsl_rng_uniform`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rng` | `lmx_rng *` | Parameter of the source C declaration. |

```c
static inline double c99_gsl_rng_uniform ( lmx_rng * rng )
```

Enabled by default in the complete mathematical target. This uses the current permissive implementations selected instead of GPL Cubature.

**Native result:** `double`.

**Call shape:**

```lm2
random\xoshiro\c99_gsl_rng_uniform(rng := input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [c99_gsl.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L27) · [c99_gsl.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L34)


<a id="method-capi_f2777f54811d33f3"></a>
## `lmx_rng_jump`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rng` | `lmx_rng *` | Parameter of the source C declaration. |

```c
void lmx_rng_jump ( lmx_rng * rng )
```

**Native result:** `void`.

**Call shape:**

```lm2
random\xoshiro\lmx_rng_jump(rng := input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_rng.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L12)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_00e5ef6fcc01711f"></a>
## `lmx_rng_jump_ce`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rng` | `lmx_rng *` | Parameter of the source C declaration. |
| `c` | `uint64_t` | Parameter of the source C declaration. |
| `e` | `uint32_t` | Parameter of the source C declaration. |

```c
void lmx_rng_jump_ce ( lmx_rng * rng , uint64_t c , uint32_t e )
```

**Native result:** `void`.

**Call shape:**

```lm2
random\xoshiro\lmx_rng_jump_ce(rng := input_rng; c := input_c; e := input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_rng.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L14)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c3cf423212f5210"></a>
## `lmx_rng_jump_n`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rng` | `lmx_rng *` | Parameter of the source C declaration. |
| `jump` | `const uint64_t [ 4 ]` | Parameter of the source C declaration. |

```c
void lmx_rng_jump_n ( lmx_rng * rng , const uint64_t jump [ 4 ] )
```

**Native result:** `void`.

**Call shape:**

```lm2
random\xoshiro\lmx_rng_jump_n(rng := input_rng; jump := input_jump)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_rng.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L15)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ad1bf3aec6be9f2e"></a>
## `lmx_rng_long_jump`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rng` | `lmx_rng *` | Parameter of the source C declaration. |

```c
void lmx_rng_long_jump ( lmx_rng * rng )
```

**Native result:** `void`.

**Call shape:**

```lm2
random\xoshiro\lmx_rng_long_jump(rng := input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_rng.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L13)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7976a554554eb93e"></a>
## `lmx_rng_next`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rng` | `lmx_rng *` | Parameter of the source C declaration. |

```c
uint64_t lmx_rng_next ( lmx_rng * rng )
```

**Native result:** `uint64_t`.

**Call shape:**

```lm2
random\xoshiro\lmx_rng_next(rng := input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_rng.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L11)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_57e95fda36331ea3"></a>
## `lmx_rng_seed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rng` | `lmx_rng *` | Parameter of the source C declaration. |
| `seed` | `uint64_t` | Parameter of the source C declaration. |

```c
void lmx_rng_seed ( lmx_rng * rng , uint64_t seed )
```

Seed before first use; SplitMix64 expands any 64-bit seed to a valid state.

**Native result:** `void`.

**Call shape:**

```lm2
random\xoshiro\lmx_rng_seed(rng := input_rng; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_rng.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L9) · [lmx_rng.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L10)


<a id="method-capi_134ad63c085e06c4"></a>
## `lmx_rng_uniform`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rng` | `lmx_rng *` | Parameter of the source C declaration. |

```c
double lmx_rng_uniform ( lmx_rng * rng )
```

Uniform dyadic double in [0, 1), using the high 53 bits.

**Native result:** `double`.

**Call shape:**

```lm2
random\xoshiro\lmx_rng_uniform(rng := input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [lmx_rng.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L16) · [lmx_rng.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L17)
