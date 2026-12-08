# numeric_extra:pcg-c — method reference

Pinned source version: `snapshot 83252d9c23df`. License: Apache-2.0 OR MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_a81c2d614052124c"></a>
## `pcg32_advance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `delta` | `uint64_t` | Number of generator steps by which to advance the PCG state. † |

```c
extern void pcg32_advance ( uint64_t delta )
```

**Native result:** `void`.

**Call shape [`pcg32_advance`](../random.lm2#L2662):**

```lm2
random\pcg_c\pcg32_advance(input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pcg-global-32.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-50)

Source: [pcg_variants.h:2497](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2497)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg32_advance](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2497)


<a id="method-capi_e504df620dea81e7"></a>
## `pcg32_boundedrand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t pcg32_boundedrand ( uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg32_boundedrand`](../random.lm2#L2600):**

```lm2
random\pcg_c\pcg32_boundedrand(input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pcg-global-32.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-40)

Source: [pcg_variants.h:2495](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2495)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg32_boundedrand](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2495)


<a id="method-capi_6cacf3f78955b313"></a>
## `pcg32_random`

### Arguments

No arguments.

**LMX result type:** `uint32_t`.

```c
extern uint32_t pcg32_random ( void )
```

**Native result:** `uint32_t`.

**Call shape [`pcg32_random`](../random.lm2#L1751):**

```lm2
random\pcg_c\pcg32_random()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [pcg-global-32.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-35)

Source: [pcg_variants.h:2494](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2494)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg32_random](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2494)


<a id="method-capi_5971cc980d84298c"></a>
## `pcg32_srandom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `uint64_t` | Seed used to initialize the pseudorandom-number state. † |
| `seq` | `uint64_t` | Sequence selector that chooses the PCG random stream independently of the initial state seed. † |

```c
extern void pcg32_srandom ( uint64_t seed , uint64_t seq )
```

**Native result:** `void`.

**Call shape [`pcg32_srandom`](../random.lm2#L2672):**

```lm2
random\pcg_c\pcg32_srandom(input_seed input_seq)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pcg-global-32.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-45)

Source: [pcg_variants.h:2496](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2496)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg32_srandom](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2496)


<a id="method-capi_74bbb2706c65b166"></a>
## `pcg64_advance`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `delta` | `pcg128_t` | Number of generator steps by which to advance the PCG state. † |

```c
extern void pcg64_advance ( pcg128_t delta )
```

**Native result:** `void`.

**Call shape [`pcg64_advance`](../random.lm2#L1778):**

```lm2
random\pcg_c\pcg64_advance(input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pcg_variants.h:2503](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2503)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg64_advance](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2503)


<a id="method-capi_ee018d3b2a88ffb2"></a>
## `pcg64_boundedrand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t pcg64_boundedrand ( uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg64_boundedrand`](../random.lm2#L2654):**

```lm2
random\pcg_c\pcg64_boundedrand(input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pcg_variants.h:2501](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2501)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg64_boundedrand](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2501)


<a id="method-capi_8a8c907238750d0e"></a>
## `pcg64_random`

### Arguments

No arguments.

**LMX result type:** `uint64_t`.

```c
extern uint64_t pcg64_random ( void )
```

**Native result:** `uint64_t`.

**Call shape [`pcg64_random`](../random.lm2#L1759):**

```lm2
random\pcg_c\pcg64_random()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [pcg_variants.h:2500](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2500)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg64_random](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2500)


<a id="method-capi_f92079e77ad6691a"></a>
## `pcg64_srandom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `seed` | `pcg128_t` | Seed used to initialize the pseudorandom-number state. † |
| `seq` | `pcg128_t` | Sequence selector that chooses the PCG random stream independently of the initial state seed. † |

```c
extern void pcg64_srandom ( pcg128_t seed , pcg128_t seq )
```

**Native result:** `void`.

**Call shape [`pcg64_srandom`](../random.lm2#L1788):**

```lm2
random\pcg_c\pcg64_srandom(input_seed input_seq)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pcg_variants.h:2502](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2502)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg64_srandom](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2502)


<a id="method-capi_6ccb3ebc25abf562"></a>
## `pcg_advance_lcg_128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |
| `delta` | `pcg128_t` | Number of generator steps by which to advance the PCG state. † |
| `cur_mult` | `pcg128_t` | Current multiplier of the generator-state recurrence. † |
| `cur_plus` | `pcg128_t` | Current additive term of the generator-state recurrence. † |

**LMX result type:** `pcg128_t`.

```c
extern pcg128_t pcg_advance_lcg_128 ( pcg128_t state , pcg128_t delta , pcg128_t cur_mult , pcg128_t cur_plus )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_advance_lcg_128`](../random.lm2#L1817):**

```lm2
random\pcg_c\pcg_advance_lcg_128(input_state input_delta input_cur_mult input_cur_plus)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pcg_variants.h:400](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L400)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_advance_lcg_128](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L400)


<a id="method-capi_952fea5211ca5731"></a>
## `pcg_advance_lcg_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint16_t` | PCG state value being transformed by the output or stepping function. † |
| `delta` | `uint16_t` | Number of generator steps by which to advance the PCG state. † |
| `cur_mult` | `uint16_t` | Current multiplier of the generator-state recurrence. † |
| `cur_plus` | `uint16_t` | Current additive term of the generator-state recurrence. † |

**LMX result type:** `uint16_t`.

```c
extern uint16_t pcg_advance_lcg_16 ( uint16_t state , uint16_t delta , uint16_t cur_mult , uint16_t cur_plus )
```

Multi-step advance functions (jump-ahead, jump-back)

The method used here is based on Brown, "Random Number Generation
with Arbitrary Stride,", Transactions of the American Nuclear
Society (Nov. 1994).  The algorithm is very similar to fast
exponentiation.

Even though delta is an unsigned integer, we can pass a
signed integer to go backwards, it just goes "the long way round".

**Native result:** `uint16_t`.

**Call shape [`pcg_advance_lcg_16`](../random.lm2#L2568):**

```lm2
random\pcg_c\pcg_advance_lcg_16(input_state input_delta input_cur_mult input_cur_plus)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pcg-advance-16.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=en#line-44)

Source: [pcg-advance-16.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-16.c#L33) · [pcg_variants.h:392](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L392)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_advance_lcg_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L392)


<a id="method-capi_e000c6683127fa83"></a>
## `pcg_advance_lcg_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint32_t` | PCG state value being transformed by the output or stepping function. † |
| `delta` | `uint32_t` | Number of generator steps by which to advance the PCG state. † |
| `cur_mult` | `uint32_t` | Current multiplier of the generator-state recurrence. † |
| `cur_plus` | `uint32_t` | Current additive term of the generator-state recurrence. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t pcg_advance_lcg_32 ( uint32_t state , uint32_t delta , uint32_t cur_mult , uint32_t cur_plus )
```

Multi-step advance functions (jump-ahead, jump-back)

The method used here is based on Brown, "Random Number Generation
with Arbitrary Stride,", Transactions of the American Nuclear
Society (Nov. 1994).  The algorithm is very similar to fast
exponentiation.

Even though delta is an unsigned integer, we can pass a
signed integer to go backwards, it just goes "the long way round".

**Native result:** `uint32_t`.

**Call shape [`pcg_advance_lcg_32`](../random.lm2#L2625):**

```lm2
random\pcg_c\pcg_advance_lcg_32(input_state input_delta input_cur_mult input_cur_plus)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pcg-advance-32.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=en#line-44)

Source: [pcg-advance-32.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-32.c#L33) · [pcg_variants.h:394](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L394)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_advance_lcg_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L394)


<a id="method-capi_ca9649cb98eec0d8"></a>
## `pcg_advance_lcg_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |
| `delta` | `uint64_t` | Number of generator steps by which to advance the PCG state. † |
| `cur_mult` | `uint64_t` | Current multiplier of the generator-state recurrence. † |
| `cur_plus` | `uint64_t` | Current additive term of the generator-state recurrence. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t pcg_advance_lcg_64 ( uint64_t state , uint64_t delta , uint64_t cur_mult , uint64_t cur_plus )
```

Multi-step advance functions (jump-ahead, jump-back)

The method used here is based on Brown, "Random Number Generation
with Arbitrary Stride,", Transactions of the American Nuclear
Society (Nov. 1994).  The algorithm is very similar to fast
exponentiation.

Even though delta is an unsigned integer, we can pass a
signed integer to go backwards, it just goes "the long way round".

**Native result:** `uint64_t`.

**Call shape [`pcg_advance_lcg_64`](../random.lm2#L2703):**

```lm2
random\pcg_c\pcg_advance_lcg_64(input_state input_delta input_cur_mult input_cur_plus)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pcg-advance-64.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=en#line-44)

Source: [pcg-advance-64.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-64.c#L33) · [pcg_variants.h:396](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L396)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_advance_lcg_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L396)


<a id="method-capi_99c5fdabb60cd9ad"></a>
## `pcg_advance_lcg_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint8_t` | PCG state value being transformed by the output or stepping function. † |
| `delta` | `uint8_t` | Number of generator steps by which to advance the PCG state. † |
| `cur_mult` | `uint8_t` | Current multiplier of the generator-state recurrence. † |
| `cur_plus` | `uint8_t` | Current additive term of the generator-state recurrence. † |

**LMX result type:** `uint8_t`.

```c
extern uint8_t pcg_advance_lcg_8 ( uint8_t state , uint8_t delta , uint8_t cur_mult , uint8_t cur_plus )
```

Multi-step advance functions (jump-ahead, jump-back)

Multi-step advance functions (jump-ahead, jump-back)

The method used here is based on Brown, "Random Number Generation
with Arbitrary Stride,", Transactions of the American Nuclear
Society (Nov. 1994).  The algorithm is very similar to fast
exponentiation.

Even though delta is an unsigned integer, we can pass a
signed integer to go backwards, it just goes "the long way round".

**Native result:** `uint8_t`.

**Call shape [`pcg_advance_lcg_8`](../random.lm2#L2755):**

```lm2
random\pcg_c\pcg_advance_lcg_8(input_state input_delta input_cur_mult input_cur_plus)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [pcg-advance-8.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=en#line-44)

Source: [pcg-advance-8.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-8.c#L33) · [pcg_variants.h:388](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L388) · [pcg_variants.h:390](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L390)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_advance_lcg_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L390)


<a id="method-capi_315539de2b3d6c0e"></a>
## `pcg_mcg_128_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `pcg128_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_mcg_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_128_advance_r`](../random.lm2#L832):**

```lm2
random\pcg_c\pcg_mcg_128_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-625)

Source: [pcg_variants.h:625](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L625)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L625)


<a id="method-capi_4e620ae50ec0a2a3"></a>
## `pcg_mcg_128_rxs_m_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_rxs_m_64_boundedrand_r`](../random.lm2#L878):**

```lm2
random\pcg_c\pcg_mcg_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2069)

Source: [pcg_variants.h:2069](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2069)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_rxs_m_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2069)


<a id="method-capi_77d9402eeed530c2"></a>
## `pcg_mcg_128_rxs_m_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_rxs_m_64_random_r`](../random.lm2#L1875):**

```lm2
random\pcg_c\pcg_mcg_128_rxs_m_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2061)

Source: [pcg_variants.h:2061](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2061)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_rxs_m_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2061)


<a id="method-capi_485f42077a7dbeab"></a>
## `pcg_mcg_128_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `pcg128_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_mcg_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_128_srandom_r`](../random.lm2#L854):**

```lm2
random\pcg_c\pcg_mcg_128_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-812)

Source: [pcg_variants.h:812](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L812)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L812)


<a id="method-capi_2ea24c83e6ecc7c5"></a>
## `pcg_mcg_128_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_mcg_128_step_r ( struct pcg_state_128 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_128_step_r`](../random.lm2#L1938):**

```lm2
random\pcg_c\pcg_mcg_128_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-618)

Source: [pcg_variants.h:618](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L618)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L618)


<a id="method-capi_e011c8c5d78fca7c"></a>
## `pcg_mcg_128_xsh_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_xsh_rr_64_boundedrand_r`](../random.lm2#L884):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1480)

Source: [pcg_variants.h:1480](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1480)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_xsh_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1480)


<a id="method-capi_0aa19787a855ab51"></a>
## `pcg_mcg_128_xsh_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_xsh_rr_64_random_r`](../random.lm2#L1880):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rr_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1472)

Source: [pcg_variants.h:1472](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1472)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_xsh_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1472)


<a id="method-capi_481a05759909255e"></a>
## `pcg_mcg_128_xsh_rs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_xsh_rs_64_boundedrand_r`](../random.lm2#L890):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1169)

Source: [pcg_variants.h:1169](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1169)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_xsh_rs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1169)


<a id="method-capi_2d7001d0e0bceea0"></a>
## `pcg_mcg_128_xsh_rs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_xsh_rs_64_random_r`](../random.lm2#L1885):**

```lm2
random\pcg_c\pcg_mcg_128_xsh_rs_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1161)

Source: [pcg_variants.h:1161](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1161)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_xsh_rs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1161)


<a id="method-capi_a09850d8391e1f73"></a>
## `pcg_mcg_128_xsl_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_xsl_rr_64_boundedrand_r`](../random.lm2#L896):**

```lm2
random\pcg_c\pcg_mcg_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2233)

Source: [pcg_variants.h:2233](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2233)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_xsl_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2233)


<a id="method-capi_0898f8b101e7f21f"></a>
## `pcg_mcg_128_xsl_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_mcg_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_mcg_128_xsl_rr_64_random_r`](../random.lm2#L1890):**

```lm2
random\pcg_c\pcg_mcg_128_xsl_rr_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2225)

Source: [pcg_variants.h:2225](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2225)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_xsl_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2225)


<a id="method-capi_8b99675462eb5062"></a>
## `pcg_mcg_16_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint16_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_mcg_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_16_advance_r`](../random.lm2#L972):**

```lm2
random\pcg_c\pcg_mcg_16_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-473)

Source: [pcg_variants.h:473](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L473)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L473)


<a id="method-capi_384b5e895951fe18"></a>
## `pcg_mcg_16_rxs_m_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_mcg_16_rxs_m_8_boundedrand_r`](../random.lm2#L1018):**

```lm2
random\pcg_c\pcg_mcg_16_rxs_m_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2013)

Source: [pcg_variants.h:2013](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2013)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_rxs_m_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2013)


<a id="method-capi_4a0d30f716c037cc"></a>
## `pcg_mcg_16_rxs_m_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_mcg_16_rxs_m_8_random_r`](../random.lm2#L1972):**

```lm2
random\pcg_c\pcg_mcg_16_rxs_m_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2006)

Source: [pcg_variants.h:2006](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2006)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_rxs_m_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2006)


<a id="method-capi_fb07d877f4d21bae"></a>
## `pcg_mcg_16_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint16_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_mcg_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_16_srandom_r`](../random.lm2#L994):**

```lm2
random\pcg_c\pcg_mcg_16_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-710)

Source: [pcg_variants.h:710](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L710)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L710)


<a id="method-capi_cf7c92c6cc9c9138"></a>
## `pcg_mcg_16_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_mcg_16_step_r ( struct pcg_state_16 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_16_step_r`](../random.lm2#L2023):**

```lm2
random\pcg_c\pcg_mcg_16_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-468)

Source: [pcg_variants.h:468](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L468)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L468)


<a id="method-capi_58a5d7e9a6f8b73b"></a>
## `pcg_mcg_16_xsh_rr_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_mcg_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1024):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1424)

Source: [pcg_variants.h:1424](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1424)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_xsh_rr_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1424)


<a id="method-capi_abea6e4544cb03d8"></a>
## `pcg_mcg_16_xsh_rr_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_mcg_16_xsh_rr_8_random_r`](../random.lm2#L1977):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rr_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1417)

Source: [pcg_variants.h:1417](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1417)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_xsh_rr_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1417)


<a id="method-capi_1253f0c848c86fef"></a>
## `pcg_mcg_16_xsh_rs_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_mcg_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1030):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1113)

Source: [pcg_variants.h:1113](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1113)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_xsh_rs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1113)


<a id="method-capi_533d0776b7e6f1a2"></a>
## `pcg_mcg_16_xsh_rs_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_mcg_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_mcg_16_xsh_rs_8_random_r`](../random.lm2#L1982):**

```lm2
random\pcg_c\pcg_mcg_16_xsh_rs_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1106)

Source: [pcg_variants.h:1106](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1106)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_xsh_rs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1106)


<a id="method-capi_4ba60886e68d39f8"></a>
## `pcg_mcg_32_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint32_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_mcg_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_32_advance_r`](../random.lm2#L1154):**

```lm2
random\pcg_c\pcg_mcg_32_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-521)

Source: [pcg_variants.h:521](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L521)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L521)


<a id="method-capi_c2232d81c13ec2d6"></a>
## `pcg_mcg_32_rxs_m_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_mcg_32_rxs_m_16_boundedrand_r`](../random.lm2#L1078):**

```lm2
random\pcg_c\pcg_mcg_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2031)

Source: [pcg_variants.h:2031](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2031)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_rxs_m_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2031)


<a id="method-capi_0ca0c5a6a34aeb81"></a>
## `pcg_mcg_32_rxs_m_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_mcg_32_rxs_m_16_random_r`](../random.lm2#L2043):**

```lm2
random\pcg_c\pcg_mcg_32_rxs_m_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2024)

Source: [pcg_variants.h:2024](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2024)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_rxs_m_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2024)


<a id="method-capi_ddf27cf90bccb526"></a>
## `pcg_mcg_32_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint32_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_mcg_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_32_srandom_r`](../random.lm2#L1176):**

```lm2
random\pcg_c\pcg_mcg_32_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-743)

Source: [pcg_variants.h:743](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L743)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L743)


<a id="method-capi_d590edc412813fd1"></a>
## `pcg_mcg_32_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_mcg_32_step_r ( struct pcg_state_32 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_32_step_r`](../random.lm2#L2105):**

```lm2
random\pcg_c\pcg_mcg_32_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-516)

Source: [pcg_variants.h:516](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L516)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L516)


<a id="method-capi_f2a5d2e6d270736a"></a>
## `pcg_mcg_32_xsh_rr_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_mcg_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1084):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1442)

Source: [pcg_variants.h:1442](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1442)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_xsh_rr_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1442)


<a id="method-capi_277c72e356ecdca0"></a>
## `pcg_mcg_32_xsh_rr_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_mcg_32_xsh_rr_16_random_r`](../random.lm2#L2048):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rr_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1435)

Source: [pcg_variants.h:1435](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1435)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_xsh_rr_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1435)


<a id="method-capi_87bc803d70e66f80"></a>
## `pcg_mcg_32_xsh_rs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_mcg_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1090):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1131)

Source: [pcg_variants.h:1131](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1131)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_xsh_rs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1131)


<a id="method-capi_8e0a5d2e735bb2ae"></a>
## `pcg_mcg_32_xsh_rs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_mcg_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_mcg_32_xsh_rs_16_random_r`](../random.lm2#L2053):**

```lm2
random\pcg_c\pcg_mcg_32_xsh_rs_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1124)

Source: [pcg_variants.h:1124](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1124)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_xsh_rs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1124)


<a id="method-capi_20d8d9d15e88695b"></a>
## `pcg_mcg_64_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint64_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_mcg_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_64_advance_r`](../random.lm2#L1306):**

```lm2
random\pcg_c\pcg_mcg_64_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-569)

Source: [pcg_variants.h:569](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L569)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L569)


<a id="method-capi_bb976145bbab438d"></a>
## `pcg_mcg_64_rxs_m_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_rxs_m_32_boundedrand_r`](../random.lm2#L1200):**

```lm2
random\pcg_c\pcg_mcg_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2049)

Source: [pcg_variants.h:2049](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2049)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_rxs_m_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2049)


<a id="method-capi_4eabf1e7d5578f80"></a>
## `pcg_mcg_64_rxs_m_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_rxs_m_32_random_r`](../random.lm2#L2125):**

```lm2
random\pcg_c\pcg_mcg_64_rxs_m_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2042)

Source: [pcg_variants.h:2042](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2042)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_rxs_m_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2042)


<a id="method-capi_a5e7d24f6efa6373"></a>
## `pcg_mcg_64_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint64_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_mcg_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_64_srandom_r`](../random.lm2#L1328):**

```lm2
random\pcg_c\pcg_mcg_64_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-776)

Source: [pcg_variants.h:776](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L776)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L776)


<a id="method-capi_af098140c81eb9d2"></a>
## `pcg_mcg_64_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_mcg_64_step_r ( struct pcg_state_64 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_64_step_r`](../random.lm2#L2214):**

```lm2
random\pcg_c\pcg_mcg_64_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-564)

Source: [pcg_variants.h:564](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L564)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L564)


<a id="method-capi_71d47cccf9a07b6f"></a>
## `pcg_mcg_64_xsh_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1206):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1460)

Source: [pcg_variants.h:1460](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1460)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_xsh_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1460)


<a id="method-capi_0af115dece32ab23"></a>
## `pcg_mcg_64_xsh_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_xsh_rr_32_random_r`](../random.lm2#L2130):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rr_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1453)

Source: [pcg_variants.h:1453](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1453)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_xsh_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1453)


<a id="method-capi_f11aa83b64a612f3"></a>
## `pcg_mcg_64_xsh_rs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1212):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1149)

Source: [pcg_variants.h:1149](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1149)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_xsh_rs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1149)


<a id="method-capi_c16a08d7e41b3471"></a>
## `pcg_mcg_64_xsh_rs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_xsh_rs_32_random_r`](../random.lm2#L2135):**

```lm2
random\pcg_c\pcg_mcg_64_xsh_rs_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1142)

Source: [pcg_variants.h:1142](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1142)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_xsh_rs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1142)


<a id="method-capi_eff099859e59ff83"></a>
## `pcg_mcg_64_xsl_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1218):**

```lm2
random\pcg_c\pcg_mcg_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2213)

Source: [pcg_variants.h:2213](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2213)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_xsl_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2213)


<a id="method-capi_2848bb94cae716e0"></a>
## `pcg_mcg_64_xsl_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_mcg_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_mcg_64_xsl_rr_32_random_r`](../random.lm2#L2140):**

```lm2
random\pcg_c\pcg_mcg_64_xsl_rr_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2206)

Source: [pcg_variants.h:2206](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2206)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_xsl_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2206)


<a id="method-capi_deffe3a4bada7f8c"></a>
## `pcg_mcg_8_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint8_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_mcg_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_8_advance_r`](../random.lm2#L1362):**

```lm2
random\pcg_c\pcg_mcg_8_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-426)

Source: [pcg_variants.h:426](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L426)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_8_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L426)


<a id="method-capi_a56651c32f65409a"></a>
## `pcg_mcg_8_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint8_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_mcg_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_8_srandom_r`](../random.lm2#L1384):**

```lm2
random\pcg_c\pcg_mcg_8_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-678)

Source: [pcg_variants.h:678](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L678)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_8_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L678)


<a id="method-capi_f45dd730f271d06a"></a>
## `pcg_mcg_8_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_mcg_8_step_r ( struct pcg_state_8 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_mcg_8_step_r`](../random.lm2#L2244):**

```lm2
random\pcg_c\pcg_mcg_8_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-421)

Source: [pcg_variants.h:421](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L421)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_8_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L421)


<a id="method-capi_d897b771ec04af1f"></a>
## `pcg_oneseq_128_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `pcg128_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_oneseq_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_128_advance_r`](../random.lm2#L838):**

```lm2
random\pcg_c\pcg_oneseq_128_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-609)

Source: [pcg_variants.h:609](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L609)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L609)


<a id="method-capi_4b06a58d11c610b5"></a>
## `pcg_oneseq_128_rxs_m_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_rxs_m_64_boundedrand_r`](../random.lm2#L902):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1839)

Source: [pcg_variants.h:1839](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1839)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_rxs_m_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1839)


<a id="method-capi_f2900f5154f6f48d"></a>
## `pcg_oneseq_128_rxs_m_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_rxs_m_64_random_r`](../random.lm2#L1895):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1831)

Source: [pcg_variants.h:1831](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1831)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_rxs_m_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1831)


<a id="method-capi_d1e139d4cafa5abb"></a>
## `pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `pcg128_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_oneseq_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L804):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1581)

Source: [pcg_variants.h:1581](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1581)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_rxs_m_xs_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1581)


<a id="method-capi_9e567e940e19edf3"></a>
## `pcg_oneseq_128_rxs_m_xs_128_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_oneseq_128_rxs_m_xs_128_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_oneseq_128_rxs_m_xs_128_random_r`](../random.lm2#L1851):**

```lm2
random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1572)

Source: [pcg_variants.h:1572](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1572)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_rxs_m_xs_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1572)


<a id="method-capi_ee8ebedc76a2be7b"></a>
## `pcg_oneseq_128_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `pcg128_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_oneseq_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_128_srandom_r`](../random.lm2#L860):**

```lm2
random\pcg_c\pcg_oneseq_128_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-801)

Source: [pcg_variants.h:801](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L801)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L801)


<a id="method-capi_271d42e3b592bafb"></a>
## `pcg_oneseq_128_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_oneseq_128_step_r ( struct pcg_state_128 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_128_step_r`](../random.lm2#L1943):**

```lm2
random\pcg_c\pcg_oneseq_128_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-601)

Source: [pcg_variants.h:601](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L601)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L601)


<a id="method-capi_41828eb97a01a35d"></a>
## `pcg_oneseq_128_xsh_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../random.lm2#L908):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1247)

Source: [pcg_variants.h:1247](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1247)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsh_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1247)


<a id="method-capi_b6bec9dc7cf062b1"></a>
## `pcg_oneseq_128_xsh_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_xsh_rr_64_random_r`](../random.lm2#L1900):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rr_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1238)

Source: [pcg_variants.h:1238](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1238)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsh_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1238)


<a id="method-capi_9e4a0170375de54b"></a>
## `pcg_oneseq_128_xsh_rs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../random.lm2#L914):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-936)

Source: [pcg_variants.h:936](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L936)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsh_rs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L936)


<a id="method-capi_2fb1a8894ec065ae"></a>
## `pcg_oneseq_128_xsh_rs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_xsh_rs_64_random_r`](../random.lm2#L1905):**

```lm2
random\pcg_c\pcg_oneseq_128_xsh_rs_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-927)

Source: [pcg_variants.h:927](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L927)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsh_rs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L927)


<a id="method-capi_39f119b0afdb77f5"></a>
## `pcg_oneseq_128_xsl_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../random.lm2#L920):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2111)

Source: [pcg_variants.h:2111](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2111)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsl_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2111)


<a id="method-capi_fde3e0f255b24e15"></a>
## `pcg_oneseq_128_xsl_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_128_xsl_rr_64_random_r`](../random.lm2#L1910):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2102)

Source: [pcg_variants.h:2102](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2102)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsl_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2102)


<a id="method-capi_f3ca2055211e8cd1"></a>
## `pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `pcg128_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L810):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2276)

Source: [pcg_variants.h:2276](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2276)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2276)


<a id="method-capi_de869eca00a8218c"></a>
## `pcg_oneseq_128_xsl_rr_rr_128_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_oneseq_128_xsl_rr_rr_128_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_oneseq_128_xsl_rr_rr_128_random_r`](../random.lm2#L1856):**

```lm2
random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2267)

Source: [pcg_variants.h:2267](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2267)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsl_rr_rr_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2267)


<a id="method-capi_e53e067c7ea173f5"></a>
## `pcg_oneseq_16_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint16_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_oneseq_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_16_advance_r`](../random.lm2#L978):**

```lm2
random\pcg_c\pcg_oneseq_16_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-462)

Source: [pcg_variants.h:462](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L462)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L462)


<a id="method-capi_97bfb1fd1d0e92c1"></a>
## `pcg_oneseq_16_rxs_m_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_16_rxs_m_8_boundedrand_r`](../random.lm2#L1036):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1783)

Source: [pcg_variants.h:1783](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1783)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_rxs_m_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1783)


<a id="method-capi_501cd816b56f49a3"></a>
## `pcg_oneseq_16_rxs_m_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )
```

Generation functions for RXS M

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_16_rxs_m_8_random_r`](../random.lm2#L1988):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1776)

Source: [pcg_variants.h:1774](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1774) · [pcg_variants.h:1776](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1776)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_rxs_m_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1776)


<a id="method-capi_98df24e0a4a0672a"></a>
## `pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_16 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L956):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1522)

Source: [pcg_variants.h:1522](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1522)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_rxs_m_xs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1522)


<a id="method-capi_69c1e0ffad3a33d4"></a>
## `pcg_oneseq_16_rxs_m_xs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_16_rxs_m_xs_16_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_16_rxs_m_xs_16_random_r`](../random.lm2#L1958):**

```lm2
random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1514)

Source: [pcg_variants.h:1514](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1514)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_rxs_m_xs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1514)


<a id="method-capi_75e3764763cf19fa"></a>
## `pcg_oneseq_16_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint16_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_oneseq_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_16_srandom_r`](../random.lm2#L1000):**

```lm2
random\pcg_c\pcg_oneseq_16_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-701)

Source: [pcg_variants.h:701](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L701)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L701)


<a id="method-capi_0560a6c6972facd6"></a>
## `pcg_oneseq_16_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_oneseq_16_step_r ( struct pcg_state_16 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_16_step_r`](../random.lm2#L2028):**

```lm2
random\pcg_c\pcg_oneseq_16_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-456)

Source: [pcg_variants.h:456](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L456)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L456)


<a id="method-capi_4edc5709be983b83"></a>
## `pcg_oneseq_16_xsh_rr_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1042):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1190)

Source: [pcg_variants.h:1190](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1190)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_xsh_rr_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1190)


<a id="method-capi_2c3feb7e0607a66a"></a>
## `pcg_oneseq_16_xsh_rr_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )
```

Generation functions for XSH RR

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_16_xsh_rr_8_random_r`](../random.lm2#L1994):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rr_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1183)

Source: [pcg_variants.h:1181](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1181) · [pcg_variants.h:1183](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1183)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_xsh_rr_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1183)


<a id="method-capi_34f7bac947f1ce0b"></a>
## `pcg_oneseq_16_xsh_rs_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1048):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-879)

Source: [pcg_variants.h:879](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L879)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_xsh_rs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L879)


<a id="method-capi_fd3bdc617da22ae2"></a>
## `pcg_oneseq_16_xsh_rs_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )
```

Generation functions for XSH RS

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_16_xsh_rs_8_random_r`](../random.lm2#L2000):**

```lm2
random\pcg_c\pcg_oneseq_16_xsh_rs_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-872)

Source: [pcg_variants.h:870](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L870) · [pcg_variants.h:872](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L872)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_xsh_rs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L872)


<a id="method-capi_bb4ecf84019e8676"></a>
## `pcg_oneseq_32_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint32_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_oneseq_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_32_advance_r`](../random.lm2#L1160):**

```lm2
random\pcg_c\pcg_oneseq_32_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-510)

Source: [pcg_variants.h:510](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L510)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L510)


<a id="method-capi_caf983b07d91275e"></a>
## `pcg_oneseq_32_rxs_m_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_32_rxs_m_16_boundedrand_r`](../random.lm2#L1096):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1801)

Source: [pcg_variants.h:1801](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1801)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_rxs_m_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1801)


<a id="method-capi_bde30eabd2d27980"></a>
## `pcg_oneseq_32_rxs_m_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_32_rxs_m_16_random_r`](../random.lm2#L2058):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1794)

Source: [pcg_variants.h:1794](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1794)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_rxs_m_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1794)


<a id="method-capi_06cb0d49ee1593be"></a>
## `pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_32 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1138):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1541)

Source: [pcg_variants.h:1541](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1541)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_rxs_m_xs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1541)


<a id="method-capi_71be1db371407af7"></a>
## `pcg_oneseq_32_rxs_m_xs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_32_rxs_m_xs_32_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_32_rxs_m_xs_32_random_r`](../random.lm2#L2092):**

```lm2
random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1533)

Source: [pcg_variants.h:1533](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1533)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_rxs_m_xs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1533)


<a id="method-capi_6399f7e6ea7875bd"></a>
## `pcg_oneseq_32_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint32_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_oneseq_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_32_srandom_r`](../random.lm2#L1182):**

```lm2
random\pcg_c\pcg_oneseq_32_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-734)

Source: [pcg_variants.h:734](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L734)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L734)


<a id="method-capi_40441bda36c931a8"></a>
## `pcg_oneseq_32_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_oneseq_32_step_r ( struct pcg_state_32 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_32_step_r`](../random.lm2#L2110):**

```lm2
random\pcg_c\pcg_oneseq_32_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-504)

Source: [pcg_variants.h:504](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L504)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L504)


<a id="method-capi_1ddc73ea577e45cc"></a>
## `pcg_oneseq_32_xsh_rr_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1102):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1208)

Source: [pcg_variants.h:1208](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_xsh_rr_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1208)


<a id="method-capi_ecbe551e0259cbd6"></a>
## `pcg_oneseq_32_xsh_rr_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_32_xsh_rr_16_random_r`](../random.lm2#L2063):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rr_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1201)

Source: [pcg_variants.h:1201](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1201)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_xsh_rr_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1201)


<a id="method-capi_3f367bcec7a5febd"></a>
## `pcg_oneseq_32_xsh_rs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1108):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-897)

Source: [pcg_variants.h:897](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L897)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_xsh_rs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L897)


<a id="method-capi_764b87aac1d83311"></a>
## `pcg_oneseq_32_xsh_rs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_oneseq_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_oneseq_32_xsh_rs_16_random_r`](../random.lm2#L2068):**

```lm2
random\pcg_c\pcg_oneseq_32_xsh_rs_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-890)

Source: [pcg_variants.h:890](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L890)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_xsh_rs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L890)


<a id="method-capi_96fbdbd062a37cb8"></a>
## `pcg_oneseq_64_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint64_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_oneseq_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_64_advance_r`](../random.lm2#L1312):**

```lm2
random\pcg_c\pcg_oneseq_64_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-558)

Source: [pcg_variants.h:558](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L558)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L558)


<a id="method-capi_94c4431a0cbfb22a"></a>
## `pcg_oneseq_64_rxs_m_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_rxs_m_32_boundedrand_r`](../random.lm2#L1224):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1819)

Source: [pcg_variants.h:1819](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1819)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_rxs_m_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1819)


<a id="method-capi_9847527ac1a0e84e"></a>
## `pcg_oneseq_64_rxs_m_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_rxs_m_32_random_r`](../random.lm2#L2145):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1812)

Source: [pcg_variants.h:1812](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1812)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_rxs_m_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1812)


<a id="method-capi_976f47f7cd46e142"></a>
## `pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1278):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1560)

Source: [pcg_variants.h:1560](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1560)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_rxs_m_xs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1560)


<a id="method-capi_ea996d9a1817be5d"></a>
## `pcg_oneseq_64_rxs_m_xs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_64_rxs_m_xs_64_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_64_rxs_m_xs_64_random_r`](../random.lm2#L2190):**

```lm2
random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1552)

Source: [pcg_variants.h:1552](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1552)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_rxs_m_xs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1552)


<a id="method-capi_e769c4bdb43fd285"></a>
## `pcg_oneseq_64_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint64_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_oneseq_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_64_srandom_r`](../random.lm2#L1334):**

```lm2
random\pcg_c\pcg_oneseq_64_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-767)

Source: [pcg_variants.h:767](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L767)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L767)


<a id="method-capi_9aab5cfec310b5c3"></a>
## `pcg_oneseq_64_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_oneseq_64_step_r ( struct pcg_state_64 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_64_step_r`](../random.lm2#L2219):**

```lm2
random\pcg_c\pcg_oneseq_64_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-552)

Source: [pcg_variants.h:552](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L552)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L552)


<a id="method-capi_a02c6db75b7a7d7d"></a>
## `pcg_oneseq_64_xsh_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1230):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1226)

Source: [pcg_variants.h:1226](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1226)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsh_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1226)


<a id="method-capi_a77e639a6f13317a"></a>
## `pcg_oneseq_64_xsh_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_xsh_rr_32_random_r`](../random.lm2#L2150):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rr_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1219)

Source: [pcg_variants.h:1219](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1219)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsh_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1219)


<a id="method-capi_cdb85f61eb9afb9b"></a>
## `pcg_oneseq_64_xsh_rs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1236):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-915)

Source: [pcg_variants.h:915](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L915)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsh_rs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L915)


<a id="method-capi_0da45422c6fc092c"></a>
## `pcg_oneseq_64_xsh_rs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_xsh_rs_32_random_r`](../random.lm2#L2155):**

```lm2
random\pcg_c\pcg_oneseq_64_xsh_rs_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-908)

Source: [pcg_variants.h:908](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L908)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsh_rs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L908)


<a id="method-capi_8f02453f3820eabd"></a>
## `pcg_oneseq_64_xsl_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1242):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2090)

Source: [pcg_variants.h:2090](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2090)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsl_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2090)


<a id="method-capi_0f87796dc209ed7c"></a>
## `pcg_oneseq_64_xsl_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_oneseq_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )
```

Generation functions for XSL RR (only defined for "large" types)

**Native result:** `uint32_t`.

**Call shape [`pcg_oneseq_64_xsl_rr_32_random_r`](../random.lm2#L2161):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2083)

Source: [pcg_variants.h:2081](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2081) · [pcg_variants.h:2083](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2083)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsl_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2083)


<a id="method-capi_90e6cf3d9c7d4335"></a>
## `pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1284):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2255)

Source: [pcg_variants.h:2255](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2255)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2255)


<a id="method-capi_77a2737c374e2d80"></a>
## `pcg_oneseq_64_xsl_rr_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_oneseq_64_xsl_rr_rr_64_random_r ( struct pcg_state_64 * rng )
```

Generation functions for XSL RR RR (only defined for "large" types)

**Native result:** `uint64_t`.

**Call shape [`pcg_oneseq_64_xsl_rr_rr_64_random_r`](../random.lm2#L2196):**

```lm2
random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2247)

Source: [pcg_variants.h:2245](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2245) · [pcg_variants.h:2247](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2247)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsl_rr_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2247)


<a id="method-capi_12f80f2164a8f7ef"></a>
## `pcg_oneseq_8_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint8_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_oneseq_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_oneseq_8_advance_r`](../random.lm2#L1368):**

```lm2
random\pcg_c\pcg_oneseq_8_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-415)

Source: [pcg_variants.h:415](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L415)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_8_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L415)


<a id="method-capi_b9573cac2996157a"></a>
## `pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_8_rxs_m_xs_8_boundedrand_r ( struct pcg_state_8 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../random.lm2#L1352):**

```lm2
random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1503)

Source: [pcg_variants.h:1503](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1503)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_8_rxs_m_xs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1503)


<a id="method-capi_b2c1e9fde94e9d79"></a>
## `pcg_oneseq_8_rxs_m_xs_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_oneseq_8_rxs_m_xs_8_random_r ( struct pcg_state_8 * rng )
```

Generation functions for RXS M XS (no MCG versions because they don't make sense when you want to use the entire state)

**Native result:** `uint8_t`.

**Call shape [`pcg_oneseq_8_rxs_m_xs_8_random_r`](../random.lm2#L2236):**

```lm2
random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1496)

Source: [pcg_variants.h:1492](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1492) · [pcg_variants.h:1496](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1496)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_8_rxs_m_xs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1496)


<a id="method-capi_93920cefc66320a8"></a>
## `pcg_oneseq_8_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint8_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_oneseq_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )
```

Functions to seed the RNG state, one version for each size and each style. Unlike the step functions, regular users can and should call these functions.

**Native result:** `void`.

**Call shape [`pcg_oneseq_8_srandom_r`](../random.lm2#L1392):**

```lm2
random\pcg_c\pcg_oneseq_8_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-670)

Source: [pcg_variants.h:665](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L665) · [pcg_variants.h:670](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L670)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_8_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L670)


<a id="method-capi_6f62801bec8a7cc0"></a>
## `pcg_oneseq_8_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_oneseq_8_step_r ( struct pcg_state_8 * rng )
```

Functions to advance the underlying LCG, one version for each size and each style. These functions are considered semi-private. There is rarely a good reason to call them directly.

**Native result:** `void`.

**Call shape [`pcg_oneseq_8_step_r`](../random.lm2#L2251):**

```lm2
random\pcg_c\pcg_oneseq_8_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-409)

Source: [pcg_variants.h:404](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L404) · [pcg_variants.h:409](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L409)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_8_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L409)


<a id="method-capi_18c52caf12dae04a"></a>
## `pcg_output_rxs_m_128_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_output_rxs_m_128_64 ( pcg128_t state )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_output_rxs_m_128_64`](../random.lm2#L1826):**

```lm2
random\pcg_c\pcg_output_rxs_m_128_64(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-225)

Source: [pcg_variants.h:225](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L225)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_128_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L225)


<a id="method-capi_91cf6ca547688e22"></a>
## `pcg_output_rxs_m_16_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint16_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_output_rxs_m_16_8 ( uint16_t state )
```

RXS M

**Native result:** `uint8_t`.

**Call shape [`pcg_output_rxs_m_16_8`](../random.lm2#L2578):**

```lm2
random\pcg_c\pcg_output_rxs_m_16_8(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-208)

Source: [pcg_variants.h:206](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L206) · [pcg_variants.h:208](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L208)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_16_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L208)


<a id="method-capi_7100709028e7f878"></a>
## `pcg_output_rxs_m_32_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint32_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_output_rxs_m_32_16 ( uint32_t state )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_output_rxs_m_32_16`](../random.lm2#L2634):**

```lm2
random\pcg_c\pcg_output_rxs_m_32_16(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-213)

Source: [pcg_variants.h:213](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L213)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_32_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L213)


<a id="method-capi_c37a96102b2e7d45"></a>
## `pcg_output_rxs_m_64_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_output_rxs_m_64_32 ( uint64_t state )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_output_rxs_m_64_32`](../random.lm2#L2712):**

```lm2
random\pcg_c\pcg_output_rxs_m_64_32(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-218)

Source: [pcg_variants.h:218](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L218)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_64_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L218)


<a id="method-capi_76431fc0c0fa7b9e"></a>
## `pcg_output_rxs_m_xs_128_128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_output_rxs_m_xs_128_128 ( pcg128_t state )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_output_rxs_m_xs_128_128`](../random.lm2#L1797):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_128_128(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-196)

Source: [pcg_variants.h:196](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L196)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_xs_128_128](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L196)


<a id="method-capi_9ededd30c47967fe"></a>
## `pcg_output_rxs_m_xs_16_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint16_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_output_rxs_m_xs_16_16 ( uint16_t state )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_output_rxs_m_xs_16_16`](../random.lm2#L2552):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_16_16(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-176)

Source: [pcg_variants.h:176](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L176)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_xs_16_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L176)


<a id="method-capi_29228789d5154372"></a>
## `pcg_output_rxs_m_xs_32_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint32_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_output_rxs_m_xs_32_32 ( uint32_t state )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_output_rxs_m_xs_32_32`](../random.lm2#L2609):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_32_32(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-182)

Source: [pcg_variants.h:182](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L182)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_xs_32_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L182)


<a id="method-capi_f3bd9cf6d602ee7f"></a>
## `pcg_output_rxs_m_xs_64_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_output_rxs_m_xs_64_64 ( uint64_t state )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_output_rxs_m_xs_64_64`](../random.lm2#L2681):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_64_64(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-188)

Source: [pcg_variants.h:188](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L188)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_xs_64_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L188)


<a id="method-capi_cbf4b3b1f4a1a21c"></a>
## `pcg_output_rxs_m_xs_8_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint8_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_output_rxs_m_xs_8_8 ( uint8_t state )
```

RXS M XS

**Native result:** `uint8_t`.

**Call shape [`pcg_output_rxs_m_xs_8_8`](../random.lm2#L2739):**

```lm2
random\pcg_c\pcg_output_rxs_m_xs_8_8(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-170)

Source: [pcg_variants.h:168](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L168) · [pcg_variants.h:170](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L170)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_xs_8_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L170)


<a id="method-capi_626247e930ffe1e3"></a>
## `pcg_output_xsh_rr_128_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_output_xsh_rr_128_64 ( pcg128_t state )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_output_xsh_rr_128_64`](../random.lm2#L1831):**

```lm2
random\pcg_c\pcg_output_xsh_rr_128_64(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-162)

Source: [pcg_variants.h:162](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L162)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rr_128_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L162)


<a id="method-capi_8b03f2d50c489aff"></a>
## `pcg_output_xsh_rr_16_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint16_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_output_xsh_rr_16_8 ( uint16_t state )
```

XSH RR

**Native result:** `uint8_t`.

**Call shape [`pcg_output_xsh_rr_16_8`](../random.lm2#L2584):**

```lm2
random\pcg_c\pcg_output_xsh_rr_16_8(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-146)

Source: [pcg_variants.h:144](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L144) · [pcg_variants.h:146](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L146)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rr_16_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L146)


<a id="method-capi_3db0da1708211245"></a>
## `pcg_output_xsh_rr_32_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint32_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_output_xsh_rr_32_16 ( uint32_t state )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_output_xsh_rr_32_16`](../random.lm2#L2639):**

```lm2
random\pcg_c\pcg_output_xsh_rr_32_16(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-151)

Source: [pcg_variants.h:151](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L151)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rr_32_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L151)


<a id="method-capi_08b3bd63c21be8b8"></a>
## `pcg_output_xsh_rr_64_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_output_xsh_rr_64_32 ( uint64_t state )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_output_xsh_rr_64_32`](../random.lm2#L2717):**

```lm2
random\pcg_c\pcg_output_xsh_rr_64_32(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-156)

Source: [pcg_variants.h:156](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L156)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rr_64_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L156)


<a id="method-capi_939e7300341cad1b"></a>
## `pcg_output_xsh_rs_128_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_output_xsh_rs_128_64 ( pcg128_t state )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_output_xsh_rs_128_64`](../random.lm2#L1836):**

```lm2
random\pcg_c\pcg_output_xsh_rs_128_64(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-138)

Source: [pcg_variants.h:138](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L138)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rs_128_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L138)


<a id="method-capi_da6e315c62fef63b"></a>
## `pcg_output_xsh_rs_16_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint16_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_output_xsh_rs_16_8 ( uint16_t state )
```

XSH RS

**Native result:** `uint8_t`.

**Call shape [`pcg_output_xsh_rs_16_8`](../random.lm2#L2590):**

```lm2
random\pcg_c\pcg_output_xsh_rs_16_8(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-121)

Source: [pcg_variants.h:119](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L119) · [pcg_variants.h:121](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L121)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rs_16_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L121)


<a id="method-capi_defddfcd18dc2c4f"></a>
## `pcg_output_xsh_rs_32_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint32_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_output_xsh_rs_32_16 ( uint32_t state )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_output_xsh_rs_32_16`](../random.lm2#L2644):**

```lm2
random\pcg_c\pcg_output_xsh_rs_32_16(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-126)

Source: [pcg_variants.h:126](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L126)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rs_32_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L126)


<a id="method-capi_db76e632941d62d6"></a>
## `pcg_output_xsh_rs_64_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_output_xsh_rs_64_32 ( uint64_t state )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_output_xsh_rs_64_32`](../random.lm2#L2722):**

```lm2
random\pcg_c\pcg_output_xsh_rs_64_32(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-131)

Source: [pcg_variants.h:131](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L131)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rs_64_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L131)


<a id="method-capi_e2eb4f9fe839ea5a"></a>
## `pcg_output_xsl_rr_128_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_output_xsl_rr_128_64 ( pcg128_t state )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_output_xsl_rr_128_64`](../random.lm2#L1841):**

```lm2
random\pcg_c\pcg_output_xsl_rr_128_64(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-243)

Source: [pcg_variants.h:243](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L243)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsl_rr_128_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L243)


<a id="method-capi_465cc051c3a7faf9"></a>
## `pcg_output_xsl_rr_64_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_output_xsl_rr_64_32 ( uint64_t state )
```

XSL RR (only defined for >= 64 bits)

**Native result:** `uint32_t`.

**Call shape [`pcg_output_xsl_rr_64_32`](../random.lm2#L2728):**

```lm2
random\pcg_c\pcg_output_xsl_rr_64_32(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-236)

Source: [pcg_variants.h:234](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L234) · [pcg_variants.h:236](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L236)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsl_rr_64_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L236)


<a id="method-capi_df650bdff5ac8312"></a>
## `pcg_output_xsl_rr_rr_128_128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `pcg128_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_output_xsl_rr_rr_128_128 ( pcg128_t state )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_output_xsl_rr_rr_128_128`](../random.lm2#L1802):**

```lm2
random\pcg_c\pcg_output_xsl_rr_rr_128_128(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-264)

Source: [pcg_variants.h:264](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L264)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsl_rr_rr_128_128](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L264)


<a id="method-capi_26d668aa85cf7482"></a>
## `pcg_output_xsl_rr_rr_64_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `uint64_t` | PCG state value being transformed by the output or stepping function. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_output_xsl_rr_rr_64_64 ( uint64_t state )
```

XSL RR RR (only defined for >= 64 bits)

**Native result:** `uint64_t`.

**Call shape [`pcg_output_xsl_rr_rr_64_64`](../random.lm2#L2687):**

```lm2
random\pcg_c\pcg_output_xsl_rr_rr_64_64(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-252)

Source: [pcg_variants.h:250](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L250) · [pcg_variants.h:252](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L252)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsl_rr_rr_64_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L252)


<a id="method-capi_9c57dc7331564dea"></a>
## `pcg_rotr_128`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `pcg128_t` | Unsigned word whose bits are rotated to the right. † |
| `rot` | `uint` | Bit-rotation count used by the PCG output permutation. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_rotr_128 ( pcg128_t value , unsigned int rot )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_rotr_128`](../random.lm2#L792):**

```lm2
random\pcg_c\pcg_rotr_128(input_value input_rot)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-109)

Source: [pcg_variants.h:109](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L109)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_rotr_128](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L109)


<a id="method-capi_62d6371796764174"></a>
## `pcg_rotr_16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint16_t` | Unsigned word whose bits are rotated to the right. † |
| `rot` | `uint` | Bit-rotation count used by the PCG output permutation. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_rotr_16 ( uint16_t value , unsigned int rot )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_rotr_16`](../random.lm2#L1705):**

```lm2
random\pcg_c\pcg_rotr_16(input_value input_rot)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-76)

Source: [pcg_variants.h:76](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L76)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_rotr_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L76)


<a id="method-capi_4f29a9cd2f2ca546"></a>
## `pcg_rotr_32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint32_t` | Unsigned word whose bits are rotated to the right. † |
| `rot` | `uint` | Bit-rotation count used by the PCG output permutation. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_rotr_32 ( uint32_t value , unsigned int rot )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_rotr_32`](../random.lm2#L1717):**

```lm2
random\pcg_c\pcg_rotr_32(input_value input_rot)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-86)

Source: [pcg_variants.h:86](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L86)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_rotr_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L86)


<a id="method-capi_7249e14e362ba561"></a>
## `pcg_rotr_64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint64_t` | Unsigned word whose bits are rotated to the right. † |
| `rot` | `uint` | Bit-rotation count used by the PCG output permutation. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_rotr_64 ( uint64_t value , unsigned int rot )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_rotr_64`](../random.lm2#L1729):**

```lm2
random\pcg_c\pcg_rotr_64(input_value input_rot)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-96)

Source: [pcg_variants.h:96](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L96)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_rotr_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L96)


<a id="method-capi_4f1b77aa4f1093d9"></a>
## `pcg_rotr_8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `uint8_t` | Unsigned word whose bits are rotated to the right. † |
| `rot` | `uint` | Bit-rotation count used by the PCG output permutation. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_rotr_8 ( uint8_t value , unsigned int rot )
```

Rotate helper functions.

**Native result:** `uint8_t`.

**Call shape [`pcg_rotr_8`](../random.lm2#L1742):**

```lm2
random\pcg_c\pcg_rotr_8(input_value input_rot)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-62)

Source: [pcg_variants.h:58](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L58) · [pcg_variants.h:62](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L62)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_rotr_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L62)


<a id="method-capi_fb6f0fc357e43c28"></a>
## `pcg_setseq_128_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `pcg128_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_setseq_128_advance_r ( struct pcg_state_setseq_128 * rng , pcg128_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_128_advance_r`](../random.lm2#L1426):**

```lm2
random\pcg_c\pcg_setseq_128_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-657)

Source: [pcg_variants.h:657](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L657)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L657)


<a id="method-capi_1074f7f1a48f2ea6"></a>
## `pcg_setseq_128_rxs_m_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_rxs_m_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_rxs_m_64_boundedrand_r`](../random.lm2#L1451):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1994)

Source: [pcg_variants.h:1994](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1994)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_rxs_m_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1994)


<a id="method-capi_1e3ad047327b06f9"></a>
## `pcg_setseq_128_rxs_m_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_rxs_m_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_rxs_m_64_random_r`](../random.lm2#L2280):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1985)

Source: [pcg_variants.h:1985](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1985)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_rxs_m_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1985)


<a id="method-capi_36fe166bf0766b61"></a>
## `pcg_setseq_128_rxs_m_xs_128_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `pcg128_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_setseq_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_setseq_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L1410):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1762)

Source: [pcg_variants.h:1762](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1762)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_rxs_m_xs_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1762)


<a id="method-capi_d6593826ea017c60"></a>
## `pcg_setseq_128_rxs_m_xs_128_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_setseq_128_rxs_m_xs_128_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_setseq_128_rxs_m_xs_128_random_r`](../random.lm2#L2266):**

```lm2
random\pcg_c\pcg_setseq_128_rxs_m_xs_128_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1753)

Source: [pcg_variants.h:1753](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1753)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_rxs_m_xs_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1753)


<a id="method-capi_4345d1718715cb60"></a>
## `pcg_setseq_128_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `pcg128_t` | Initial state seed for the PCG generator. † |
| `initseq` | `pcg128_t` | Initial sequence selector for the PCG generator. † |

```c
inline void pcg_setseq_128_srandom_r ( struct pcg_state_setseq_128 * rng , pcg128_t initstate , pcg128_t initseq )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_128_srandom_r`](../random.lm2#L1439):**

```lm2
random\pcg_c\pcg_setseq_128_srandom_r(input_rng input_initstate input_initseq)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-830)

Source: [pcg_variants.h:830](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L830)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L830)


<a id="method-capi_386edb8b2808683a"></a>
## `pcg_setseq_128_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_setseq_128_step_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_128_step_r`](../random.lm2#L2303):**

```lm2
random\pcg_c\pcg_setseq_128_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-650)

Source: [pcg_variants.h:650](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L650)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L650)


<a id="method-capi_44af70dac4e90a67"></a>
## `pcg_setseq_128_xsh_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsh_rr_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_xsh_rr_64_boundedrand_r`](../random.lm2#L1457):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1405)

Source: [pcg_variants.h:1405](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1405)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsh_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1405)


<a id="method-capi_d9da785e03a8d3d0"></a>
## `pcg_setseq_128_xsh_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsh_rr_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_xsh_rr_64_random_r`](../random.lm2#L2285):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rr_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1396)

Source: [pcg_variants.h:1396](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1396)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsh_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1396)


<a id="method-capi_7310bb1a8058bac8"></a>
## `pcg_setseq_128_xsh_rs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsh_rs_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_xsh_rs_64_boundedrand_r`](../random.lm2#L1463):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1094)

Source: [pcg_variants.h:1094](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1094)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsh_rs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1094)


<a id="method-capi_7bb626169480575f"></a>
## `pcg_setseq_128_xsh_rs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsh_rs_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_xsh_rs_64_random_r`](../random.lm2#L2290):**

```lm2
random\pcg_c\pcg_setseq_128_xsh_rs_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1085)

Source: [pcg_variants.h:1085](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1085)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsh_rs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1085)


<a id="method-capi_c58a2a71bd63f583"></a>
## `pcg_setseq_128_xsl_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsl_rr_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_xsl_rr_64_boundedrand_r`](../random.lm2#L1469):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2194)

Source: [pcg_variants.h:2194](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2194)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsl_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2194)


<a id="method-capi_c7a03c1ec5b081a6"></a>
## `pcg_setseq_128_xsl_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_128_xsl_rr_64_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_128_xsl_rr_64_random_r`](../random.lm2#L2295):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2185)

Source: [pcg_variants.h:2185](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2185)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsl_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2185)


<a id="method-capi_a7f1ebc8b6bea40a"></a>
## `pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `pcg128_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_setseq_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_setseq_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L1416):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2360)

Source: [pcg_variants.h:2360](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2360)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsl_rr_rr_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2360)


<a id="method-capi_1ce9daa6b8d090b5"></a>
## `pcg_setseq_128_xsl_rr_rr_128_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_setseq_128_xsl_rr_rr_128_random_r ( struct pcg_state_setseq_128 * rng )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_setseq_128_xsl_rr_rr_128_random_r`](../random.lm2#L2271):**

```lm2
random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2351)

Source: [pcg_variants.h:2351](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2351)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsl_rr_rr_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2351)


<a id="method-capi_f3b806ff95a1aed8"></a>
## `pcg_setseq_16_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint16_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_setseq_16_advance_r ( struct pcg_state_setseq_16 * rng , uint16_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_16_advance_r`](../random.lm2#L1491):**

```lm2
random\pcg_c\pcg_setseq_16_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-497)

Source: [pcg_variants.h:497](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L497)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L497)


<a id="method-capi_0f74905c382ddc8b"></a>
## `pcg_setseq_16_rxs_m_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_rxs_m_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_16_rxs_m_8_boundedrand_r`](../random.lm2#L1516):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1934)

Source: [pcg_variants.h:1934](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1934)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_rxs_m_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1934)


<a id="method-capi_db8d67e833c630e5"></a>
## `pcg_setseq_16_rxs_m_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_rxs_m_8_random_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_16_rxs_m_8_random_r`](../random.lm2#L2322):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1926)

Source: [pcg_variants.h:1926](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1926)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_rxs_m_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1926)


<a id="method-capi_3cc90009c1248fae"></a>
## `pcg_setseq_16_rxs_m_xs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L1481):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1700)

Source: [pcg_variants.h:1700](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1700)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_rxs_m_xs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1700)


<a id="method-capi_9917aa21848abd92"></a>
## `pcg_setseq_16_rxs_m_xs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_16_rxs_m_xs_16_random_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_16_rxs_m_xs_16_random_r`](../random.lm2#L2313):**

```lm2
random\pcg_c\pcg_setseq_16_rxs_m_xs_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1692)

Source: [pcg_variants.h:1692](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1692)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_rxs_m_xs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1692)


<a id="method-capi_9666adc5c84cba8f"></a>
## `pcg_setseq_16_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint16_t` | Initial state seed for the PCG generator. † |
| `initseq` | `uint16_t` | Initial sequence selector for the PCG generator. † |

```c
inline void pcg_setseq_16_srandom_r ( struct pcg_state_setseq_16 * rng , uint16_t initstate , uint16_t initseq )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_16_srandom_r`](../random.lm2#L1504):**

```lm2
random\pcg_c\pcg_setseq_16_srandom_r(input_rng input_initstate input_initseq)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-724)

Source: [pcg_variants.h:724](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L724)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L724)


<a id="method-capi_2dbdcb9375b0cf96"></a>
## `pcg_setseq_16_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_setseq_16_step_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_16_step_r`](../random.lm2#L2340):**

```lm2
random\pcg_c\pcg_setseq_16_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-492)

Source: [pcg_variants.h:492](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L492)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L492)


<a id="method-capi_d8c302c078c50d78"></a>
## `pcg_setseq_16_xsh_rr_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_xsh_rr_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1522):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1343)

Source: [pcg_variants.h:1343](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1343)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_xsh_rr_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1343)


<a id="method-capi_36c6e3955e48cd84"></a>
## `pcg_setseq_16_xsh_rr_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_xsh_rr_8_random_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_16_xsh_rr_8_random_r`](../random.lm2#L2327):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rr_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1335)

Source: [pcg_variants.h:1335](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1335)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_xsh_rr_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1335)


<a id="method-capi_1115b67dc4f4daf6"></a>
## `pcg_setseq_16_xsh_rs_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_xsh_rs_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1528):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1032)

Source: [pcg_variants.h:1032](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1032)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_xsh_rs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1032)


<a id="method-capi_828aa695ecd56059"></a>
## `pcg_setseq_16_xsh_rs_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_16_xsh_rs_8_random_r ( struct pcg_state_setseq_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_16_xsh_rs_8_random_r`](../random.lm2#L2332):**

```lm2
random\pcg_c\pcg_setseq_16_xsh_rs_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1024)

Source: [pcg_variants.h:1024](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1024)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_xsh_rs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1024)


<a id="method-capi_f6815fc60ccf204c"></a>
## `pcg_setseq_32_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint32_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_setseq_32_advance_r ( struct pcg_state_setseq_32 * rng , uint32_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_32_advance_r`](../random.lm2#L1574):**

```lm2
random\pcg_c\pcg_setseq_32_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-545)

Source: [pcg_variants.h:545](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L545)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L545)


<a id="method-capi_0977ea334dbdc8bf"></a>
## `pcg_setseq_32_rxs_m_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_rxs_m_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_32_rxs_m_16_boundedrand_r`](../random.lm2#L1540):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1953)

Source: [pcg_variants.h:1953](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1953)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_rxs_m_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1953)


<a id="method-capi_1aae5abebec41f39"></a>
## `pcg_setseq_32_rxs_m_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_rxs_m_16_random_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_32_rxs_m_16_random_r`](../random.lm2#L2350):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1945)

Source: [pcg_variants.h:1945](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1945)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_rxs_m_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1945)


<a id="method-capi_e60e5e0bff393dff"></a>
## `pcg_setseq_32_rxs_m_xs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1564):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1720)

Source: [pcg_variants.h:1720](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1720)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_rxs_m_xs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1720)


<a id="method-capi_f8b5b23420d6496a"></a>
## `pcg_setseq_32_rxs_m_xs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_32_rxs_m_xs_32_random_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_32_rxs_m_xs_32_random_r`](../random.lm2#L2369):**

```lm2
random\pcg_c\pcg_setseq_32_rxs_m_xs_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1712)

Source: [pcg_variants.h:1712](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1712)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_rxs_m_xs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1712)


<a id="method-capi_f18e28abf138b9db"></a>
## `pcg_setseq_32_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint32_t` | Initial state seed for the PCG generator. † |
| `initseq` | `uint32_t` | Initial sequence selector for the PCG generator. † |

```c
inline void pcg_setseq_32_srandom_r ( struct pcg_state_setseq_32 * rng , uint32_t initstate , uint32_t initseq )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_32_srandom_r`](../random.lm2#L1587):**

```lm2
random\pcg_c\pcg_setseq_32_srandom_r(input_rng input_initstate input_initseq)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-757)

Source: [pcg_variants.h:757](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L757)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L757)


<a id="method-capi_3c8105777190659a"></a>
## `pcg_setseq_32_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_setseq_32_step_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_32_step_r`](../random.lm2#L2377):**

```lm2
random\pcg_c\pcg_setseq_32_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-540)

Source: [pcg_variants.h:540](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L540)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L540)


<a id="method-capi_c5525100d130cb68"></a>
## `pcg_setseq_32_xsh_rr_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_xsh_rr_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1546):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1363)

Source: [pcg_variants.h:1363](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1363)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_xsh_rr_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1363)


<a id="method-capi_be263e99412a18e7"></a>
## `pcg_setseq_32_xsh_rr_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_xsh_rr_16_random_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_32_xsh_rr_16_random_r`](../random.lm2#L2355):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rr_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1355)

Source: [pcg_variants.h:1355](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1355)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_xsh_rr_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1355)


<a id="method-capi_c515d2fbd2c59c89"></a>
## `pcg_setseq_32_xsh_rs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_xsh_rs_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1552):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1052)

Source: [pcg_variants.h:1052](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1052)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_xsh_rs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1052)


<a id="method-capi_9758ef78d9119c61"></a>
## `pcg_setseq_32_xsh_rs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_setseq_32_xsh_rs_16_random_r ( struct pcg_state_setseq_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_setseq_32_xsh_rs_16_random_r`](../random.lm2#L2360):**

```lm2
random\pcg_c\pcg_setseq_32_xsh_rs_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1044)

Source: [pcg_variants.h:1044](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1044)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_xsh_rs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1044)


<a id="method-capi_567e0a12ff144f9b"></a>
## `pcg_setseq_64_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint64_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_setseq_64_advance_r ( struct pcg_state_setseq_64 * rng , uint64_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_64_advance_r`](../random.lm2#L1645):**

```lm2
random\pcg_c\pcg_setseq_64_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-593)

Source: [pcg_variants.h:593](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L593)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L593)


<a id="method-capi_de7fbee6a5ef8cb0"></a>
## `pcg_setseq_64_rxs_m_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_rxs_m_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_rxs_m_32_boundedrand_r`](../random.lm2#L1599):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1972)

Source: [pcg_variants.h:1972](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1972)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_rxs_m_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1972)


<a id="method-capi_1e892625cefd4c06"></a>
## `pcg_setseq_64_rxs_m_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_rxs_m_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_rxs_m_32_random_r`](../random.lm2#L2387):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1964)

Source: [pcg_variants.h:1964](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1964)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_rxs_m_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1964)


<a id="method-capi_7f160badbf351733"></a>
## `pcg_setseq_64_rxs_m_xs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1629):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1740)

Source: [pcg_variants.h:1740](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1740)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_rxs_m_xs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1740)


<a id="method-capi_0f124a7d240347c6"></a>
## `pcg_setseq_64_rxs_m_xs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_64_rxs_m_xs_64_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_64_rxs_m_xs_64_random_r`](../random.lm2#L2411):**

```lm2
random\pcg_c\pcg_setseq_64_rxs_m_xs_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1732)

Source: [pcg_variants.h:1732](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1732)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_rxs_m_xs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1732)


<a id="method-capi_46c6b8f65765acb1"></a>
## `pcg_setseq_64_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint64_t` | Initial state seed for the PCG generator. † |
| `initseq` | `uint64_t` | Initial sequence selector for the PCG generator. † |

```c
inline void pcg_setseq_64_srandom_r ( struct pcg_state_setseq_64 * rng , uint64_t initstate , uint64_t initseq )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_64_srandom_r`](../random.lm2#L1658):**

```lm2
random\pcg_c\pcg_setseq_64_srandom_r(input_rng input_initstate input_initseq)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-790)

Source: [pcg_variants.h:790](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L790)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L790)


<a id="method-capi_e232ab3a1ce16dd6"></a>
## `pcg_setseq_64_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_setseq_64_step_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_64_step_r`](../random.lm2#L2424):**

```lm2
random\pcg_c\pcg_setseq_64_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-588)

Source: [pcg_variants.h:588](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L588)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L588)


<a id="method-capi_f0d444d7d4a762b2"></a>
## `pcg_setseq_64_xsh_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsh_rr_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1605):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1383)

Source: [pcg_variants.h:1383](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1383)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsh_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1383)


<a id="method-capi_7f3ece29f5af3379"></a>
## `pcg_setseq_64_xsh_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsh_rr_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_xsh_rr_32_random_r`](../random.lm2#L2392):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rr_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1375)

Source: [pcg_variants.h:1375](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1375)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsh_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1375)


<a id="method-capi_9ecd49ff11f185a4"></a>
## `pcg_setseq_64_xsh_rs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsh_rs_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1611):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1072)

Source: [pcg_variants.h:1072](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1072)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsh_rs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1072)


<a id="method-capi_42ab6e6f1c355ff0"></a>
## `pcg_setseq_64_xsh_rs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsh_rs_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_xsh_rs_32_random_r`](../random.lm2#L2397):**

```lm2
random\pcg_c\pcg_setseq_64_xsh_rs_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1064)

Source: [pcg_variants.h:1064](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1064)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsh_rs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1064)


<a id="method-capi_1187d13081d675ec"></a>
## `pcg_setseq_64_xsl_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsl_rr_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1617):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2172)

Source: [pcg_variants.h:2172](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2172)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsl_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2172)


<a id="method-capi_29ca632a6853e939"></a>
## `pcg_setseq_64_xsl_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_setseq_64_xsl_rr_32_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_setseq_64_xsl_rr_32_random_r`](../random.lm2#L2402):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2164)

Source: [pcg_variants.h:2164](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2164)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsl_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2164)


<a id="method-capi_6522081f0390abed"></a>
## `pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1635):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2338)

Source: [pcg_variants.h:2338](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2338)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsl_rr_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2338)


<a id="method-capi_598626ceda32126a"></a>
## `pcg_setseq_64_xsl_rr_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_setseq_64_xsl_rr_rr_64_random_r ( struct pcg_state_setseq_64 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_setseq_64_xsl_rr_rr_64_random_r`](../random.lm2#L2416):**

```lm2
random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2330)

Source: [pcg_variants.h:2330](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2330)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsl_rr_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2330)


<a id="method-capi_ba3a420e673fe4d9"></a>
## `pcg_setseq_8_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint8_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_setseq_8_advance_r ( struct pcg_state_setseq_8 * rng , uint8_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_8_advance_r`](../random.lm2#L1680):**

```lm2
random\pcg_c\pcg_setseq_8_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-449)

Source: [pcg_variants.h:449](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L449)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_8_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L449)


<a id="method-capi_5afe2d7bd8862f41"></a>
## `pcg_setseq_8_rxs_m_xs_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_8_rxs_m_xs_8_boundedrand_r ( struct pcg_state_setseq_8 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../random.lm2#L1670):**

```lm2
random\pcg_c\pcg_setseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1680)

Source: [pcg_variants.h:1680](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1680)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_8_rxs_m_xs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1680)


<a id="method-capi_8e1987c97a9fcb15"></a>
## `pcg_setseq_8_rxs_m_xs_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_setseq_8_rxs_m_xs_8_random_r ( struct pcg_state_setseq_8 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_setseq_8_rxs_m_xs_8_random_r`](../random.lm2#L2434):**

```lm2
random\pcg_c\pcg_setseq_8_rxs_m_xs_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1672)

Source: [pcg_variants.h:1672](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1672)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_8_rxs_m_xs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1672)


<a id="method-capi_d93c106b0cf1558c"></a>
## `pcg_setseq_8_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint8_t` | Initial state seed for the PCG generator. † |
| `initseq` | `uint8_t` | Initial sequence selector for the PCG generator. † |

```c
inline void pcg_setseq_8_srandom_r ( struct pcg_state_setseq_8 * rng , uint8_t initstate , uint8_t initseq )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_8_srandom_r`](../random.lm2#L1693):**

```lm2
random\pcg_c\pcg_setseq_8_srandom_r(input_rng input_initstate input_initseq)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-691)

Source: [pcg_variants.h:691](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L691)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_8_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L691)


<a id="method-capi_ef957a575cb0001c"></a>
## `pcg_setseq_8_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_setseq_8` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_setseq_8_step_r ( struct pcg_state_setseq_8 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_setseq_8_step_r`](../random.lm2#L2442):**

```lm2
random\pcg_c\pcg_setseq_8_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-444)

Source: [pcg_variants.h:444](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L444)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_8_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L444)


<a id="method-capi_69deb3aedcc47a74"></a>
## `pcg_unique_128_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `pcg128_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_unique_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_unique_128_advance_r`](../random.lm2#L844):**

```lm2
random\pcg_c\pcg_unique_128_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-641)

Source: [pcg_variants.h:641](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L641)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L641)


<a id="method-capi_b3926941df6583a1"></a>
## `pcg_unique_128_rxs_m_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_rxs_m_64_boundedrand_r`](../random.lm2#L926):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1914)

Source: [pcg_variants.h:1914](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1914)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_rxs_m_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1914)


<a id="method-capi_ace26f722be6be78"></a>
## `pcg_unique_128_rxs_m_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_rxs_m_64_random_r`](../random.lm2#L1915):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1906)

Source: [pcg_variants.h:1906](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1906)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_rxs_m_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1906)


<a id="method-capi_b1749c95b267bf05"></a>
## `pcg_unique_128_rxs_m_xs_128_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `pcg128_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_unique_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../random.lm2#L816):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1660)

Source: [pcg_variants.h:1660](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1660)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_rxs_m_xs_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1660)


<a id="method-capi_687725c376c067dd"></a>
## `pcg_unique_128_rxs_m_xs_128_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_unique_128_rxs_m_xs_128_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_unique_128_rxs_m_xs_128_random_r`](../random.lm2#L1861):**

```lm2
random\pcg_c\pcg_unique_128_rxs_m_xs_128_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1651)

Source: [pcg_variants.h:1651](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1651)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_rxs_m_xs_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1651)


<a id="method-capi_7f19bad2b739a529"></a>
## `pcg_unique_128_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `pcg128_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_unique_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_unique_128_srandom_r`](../random.lm2#L866):**

```lm2
random\pcg_c\pcg_unique_128_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-819)

Source: [pcg_variants.h:819](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L819)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L819)


<a id="method-capi_c2fffa71ec2e9b86"></a>
## `pcg_unique_128_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_unique_128_step_r ( struct pcg_state_128 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_unique_128_step_r`](../random.lm2#L1948):**

```lm2
random\pcg_c\pcg_unique_128_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-633)

Source: [pcg_variants.h:633](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L633)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L633)


<a id="method-capi_48953b1ad160dd24"></a>
## `pcg_unique_128_xsh_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_xsh_rr_64_boundedrand_r`](../random.lm2#L932):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1323)

Source: [pcg_variants.h:1323](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1323)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsh_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1323)


<a id="method-capi_a2a3164ab737df18"></a>
## `pcg_unique_128_xsh_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_xsh_rr_64_random_r`](../random.lm2#L1920):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rr_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1314)

Source: [pcg_variants.h:1314](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1314)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsh_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1314)


<a id="method-capi_07f0d0750f8328ef"></a>
## `pcg_unique_128_xsh_rs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_xsh_rs_64_boundedrand_r`](../random.lm2#L938):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1012)

Source: [pcg_variants.h:1012](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1012)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsh_rs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1012)


<a id="method-capi_343d22021f071ed6"></a>
## `pcg_unique_128_xsh_rs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_xsh_rs_64_random_r`](../random.lm2#L1925):**

```lm2
random\pcg_c\pcg_unique_128_xsh_rs_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1003)

Source: [pcg_variants.h:1003](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1003)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsh_rs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1003)


<a id="method-capi_e125e4e3b8c89c8c"></a>
## `pcg_unique_128_xsl_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_xsl_rr_64_boundedrand_r`](../random.lm2#L944):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2151)

Source: [pcg_variants.h:2151](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2151)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsl_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2151)


<a id="method-capi_21f5ebf28e82bc49"></a>
## `pcg_unique_128_xsl_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_128_xsl_rr_64_random_r`](../random.lm2#L1930):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2142)

Source: [pcg_variants.h:2142](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2142)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsl_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2142)


<a id="method-capi_4a766cefb7bebd84"></a>
## `pcg_unique_128_xsl_rr_rr_128_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `pcg128_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_unique_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../random.lm2#L822):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2317)

Source: [pcg_variants.h:2317](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2317)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsl_rr_rr_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2317)


<a id="method-capi_41b45c27e0f3708b"></a>
## `pcg_unique_128_xsl_rr_rr_128_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_128` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `pcg128_t`.

```c
inline pcg128_t pcg_unique_128_xsl_rr_rr_128_random_r ( struct pcg_state_128 * rng )
```

**Native result:** `pcg128_t`.

**Call shape [`pcg_unique_128_xsl_rr_rr_128_random_r`](../random.lm2#L1866):**

```lm2
random\pcg_c\pcg_unique_128_xsl_rr_rr_128_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2308)

Source: [pcg_variants.h:2308](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2308)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsl_rr_rr_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2308)


<a id="method-capi_c1e9a8ea276336ee"></a>
## `pcg_unique_16_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint16_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_unique_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_unique_16_advance_r`](../random.lm2#L984):**

```lm2
random\pcg_c\pcg_unique_16_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-485)

Source: [pcg_variants.h:485](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L485)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L485)


<a id="method-capi_1e5d955c16e22d2a"></a>
## `pcg_unique_16_rxs_m_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_unique_16_rxs_m_8_boundedrand_r`](../random.lm2#L1054):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1858)

Source: [pcg_variants.h:1858](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1858)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_rxs_m_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1858)


<a id="method-capi_0fb0e028e13e6874"></a>
## `pcg_unique_16_rxs_m_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_unique_16_rxs_m_8_random_r`](../random.lm2#L2005):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1851)

Source: [pcg_variants.h:1851](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1851)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_rxs_m_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1851)


<a id="method-capi_5aa23bf7b163f1ea"></a>
## `pcg_unique_16_rxs_m_xs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_16 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../random.lm2#L962):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1601)

Source: [pcg_variants.h:1601](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1601)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_rxs_m_xs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1601)


<a id="method-capi_7fd1b4c759f962f3"></a>
## `pcg_unique_16_rxs_m_xs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_16_rxs_m_xs_16_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_16_rxs_m_xs_16_random_r`](../random.lm2#L1963):**

```lm2
random\pcg_c\pcg_unique_16_rxs_m_xs_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1593)

Source: [pcg_variants.h:1593](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1593)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_rxs_m_xs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1593)


<a id="method-capi_73398861602c3366"></a>
## `pcg_unique_16_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint16_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_unique_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_unique_16_srandom_r`](../random.lm2#L1006):**

```lm2
random\pcg_c\pcg_unique_16_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-715)

Source: [pcg_variants.h:715](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L715)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L715)


<a id="method-capi_6a256a82f3f2c9d2"></a>
## `pcg_unique_16_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_unique_16_step_r ( struct pcg_state_16 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_unique_16_step_r`](../random.lm2#L2033):**

```lm2
random\pcg_c\pcg_unique_16_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-479)

Source: [pcg_variants.h:479](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L479)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L479)


<a id="method-capi_606957d4d1bf22b4"></a>
## `pcg_unique_16_xsh_rr_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_unique_16_xsh_rr_8_boundedrand_r`](../random.lm2#L1060):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1266)

Source: [pcg_variants.h:1266](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1266)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_xsh_rr_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1266)


<a id="method-capi_41925012425037b2"></a>
## `pcg_unique_16_xsh_rr_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_unique_16_xsh_rr_8_random_r`](../random.lm2#L2010):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rr_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1259)

Source: [pcg_variants.h:1259](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1259)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_xsh_rr_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1259)


<a id="method-capi_4231db207c6da996"></a>
## `pcg_unique_16_xsh_rs_8_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint8_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_unique_16_xsh_rs_8_boundedrand_r`](../random.lm2#L1066):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-955)

Source: [pcg_variants.h:955](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L955)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_xsh_rs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L955)


<a id="method-capi_b253331a369dae01"></a>
## `pcg_unique_16_xsh_rs_8_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_16` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint8_t`.

```c
inline uint8_t pcg_unique_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )
```

**Native result:** `uint8_t`.

**Call shape [`pcg_unique_16_xsh_rs_8_random_r`](../random.lm2#L2015):**

```lm2
random\pcg_c\pcg_unique_16_xsh_rs_8_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-948)

Source: [pcg_variants.h:948](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L948)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_xsh_rs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L948)


<a id="method-capi_f540f6cf940007db"></a>
## `pcg_unique_32_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint32_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_unique_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_unique_32_advance_r`](../random.lm2#L1166):**

```lm2
random\pcg_c\pcg_unique_32_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-533)

Source: [pcg_variants.h:533](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L533)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L533)


<a id="method-capi_d305b0cbd0455956"></a>
## `pcg_unique_32_rxs_m_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_32_rxs_m_16_boundedrand_r`](../random.lm2#L1114):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1876)

Source: [pcg_variants.h:1876](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1876)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_rxs_m_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1876)


<a id="method-capi_5ffe36aabe0f37a9"></a>
## `pcg_unique_32_rxs_m_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_32_rxs_m_16_random_r`](../random.lm2#L2073):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1869)

Source: [pcg_variants.h:1869](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1869)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_rxs_m_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1869)


<a id="method-capi_668eda75048321f9"></a>
## `pcg_unique_32_rxs_m_xs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_32 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../random.lm2#L1144):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1620)

Source: [pcg_variants.h:1620](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1620)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_rxs_m_xs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1620)


<a id="method-capi_200e15fa28cc0978"></a>
## `pcg_unique_32_rxs_m_xs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_32_rxs_m_xs_32_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_32_rxs_m_xs_32_random_r`](../random.lm2#L2097):**

```lm2
random\pcg_c\pcg_unique_32_rxs_m_xs_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1612)

Source: [pcg_variants.h:1612](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1612)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_rxs_m_xs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1612)


<a id="method-capi_2f9e73c4eb0ba821"></a>
## `pcg_unique_32_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint32_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_unique_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_unique_32_srandom_r`](../random.lm2#L1188):**

```lm2
random\pcg_c\pcg_unique_32_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-748)

Source: [pcg_variants.h:748](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L748)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L748)


<a id="method-capi_f3043c8df4332114"></a>
## `pcg_unique_32_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_unique_32_step_r ( struct pcg_state_32 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_unique_32_step_r`](../random.lm2#L2115):**

```lm2
random\pcg_c\pcg_unique_32_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-527)

Source: [pcg_variants.h:527](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L527)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L527)


<a id="method-capi_d41b02514baf51e7"></a>
## `pcg_unique_32_xsh_rr_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_32_xsh_rr_16_boundedrand_r`](../random.lm2#L1120):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1284)

Source: [pcg_variants.h:1284](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1284)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_xsh_rr_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1284)


<a id="method-capi_c754f0c1421617b6"></a>
## `pcg_unique_32_xsh_rr_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_32_xsh_rr_16_random_r`](../random.lm2#L2078):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rr_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1277)

Source: [pcg_variants.h:1277](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1277)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_xsh_rr_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1277)


<a id="method-capi_81d93aa7abd3d269"></a>
## `pcg_unique_32_xsh_rs_16_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint16_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_32_xsh_rs_16_boundedrand_r`](../random.lm2#L1126):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-973)

Source: [pcg_variants.h:973](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L973)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_xsh_rs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L973)


<a id="method-capi_0003c362653ff32c"></a>
## `pcg_unique_32_xsh_rs_16_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_32` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint16_t`.

```c
inline uint16_t pcg_unique_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )
```

**Native result:** `uint16_t`.

**Call shape [`pcg_unique_32_xsh_rs_16_random_r`](../random.lm2#L2083):**

```lm2
random\pcg_c\pcg_unique_32_xsh_rs_16_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-966)

Source: [pcg_variants.h:966](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L966)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_xsh_rs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L966)


<a id="method-capi_39209439ad62d786"></a>
## `pcg_unique_64_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint64_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_unique_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_unique_64_advance_r`](../random.lm2#L1318):**

```lm2
random\pcg_c\pcg_unique_64_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-581)

Source: [pcg_variants.h:581](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L581)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L581)


<a id="method-capi_181149d1bb34a207"></a>
## `pcg_unique_64_rxs_m_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_rxs_m_32_boundedrand_r`](../random.lm2#L1248):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1894)

Source: [pcg_variants.h:1894](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1894)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_rxs_m_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1894)


<a id="method-capi_a0e836d96266bb17"></a>
## `pcg_unique_64_rxs_m_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_rxs_m_32_random_r`](../random.lm2#L2166):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1887)

Source: [pcg_variants.h:1887](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1887)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_rxs_m_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1887)


<a id="method-capi_bccbdb40d991011f"></a>
## `pcg_unique_64_rxs_m_xs_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../random.lm2#L1290):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1639)

Source: [pcg_variants.h:1639](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1639)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_rxs_m_xs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1639)


<a id="method-capi_2ed62443c2af5792"></a>
## `pcg_unique_64_rxs_m_xs_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_64_rxs_m_xs_64_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_64_rxs_m_xs_64_random_r`](../random.lm2#L2201):**

```lm2
random\pcg_c\pcg_unique_64_rxs_m_xs_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1631)

Source: [pcg_variants.h:1631](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1631)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_rxs_m_xs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1631)


<a id="method-capi_2701047ef2719977"></a>
## `pcg_unique_64_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint64_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_unique_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_unique_64_srandom_r`](../random.lm2#L1340):**

```lm2
random\pcg_c\pcg_unique_64_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-781)

Source: [pcg_variants.h:781](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L781)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L781)


<a id="method-capi_231b7725c74f1aaf"></a>
## `pcg_unique_64_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_unique_64_step_r ( struct pcg_state_64 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_unique_64_step_r`](../random.lm2#L2224):**

```lm2
random\pcg_c\pcg_unique_64_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-575)

Source: [pcg_variants.h:575](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L575)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L575)


<a id="method-capi_20bf3fc909614362"></a>
## `pcg_unique_64_xsh_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_xsh_rr_32_boundedrand_r`](../random.lm2#L1254):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1302)

Source: [pcg_variants.h:1302](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1302)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsh_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1302)


<a id="method-capi_f6085746025dfd64"></a>
## `pcg_unique_64_xsh_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_xsh_rr_32_random_r`](../random.lm2#L2171):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rr_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1295)

Source: [pcg_variants.h:1295](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1295)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsh_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1295)


<a id="method-capi_eab368e6577f7a93"></a>
## `pcg_unique_64_xsh_rs_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_xsh_rs_32_boundedrand_r`](../random.lm2#L1260):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-991)

Source: [pcg_variants.h:991](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L991)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsh_rs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L991)


<a id="method-capi_dfb0c29775d6ec81"></a>
## `pcg_unique_64_xsh_rs_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_xsh_rs_32_random_r`](../random.lm2#L2176):**

```lm2
random\pcg_c\pcg_unique_64_xsh_rs_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-984)

Source: [pcg_variants.h:984](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L984)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsh_rs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L984)


<a id="method-capi_daea004da0a17b21"></a>
## `pcg_unique_64_xsl_rr_32_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint32_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_xsl_rr_32_boundedrand_r`](../random.lm2#L1266):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2130)

Source: [pcg_variants.h:2130](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2130)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsl_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2130)


<a id="method-capi_492c61ae407faf76"></a>
## `pcg_unique_64_xsl_rr_32_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint32_t`.

```c
inline uint32_t pcg_unique_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint32_t`.

**Call shape [`pcg_unique_64_xsl_rr_32_random_r`](../random.lm2#L2181):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_32_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2123)

Source: [pcg_variants.h:2123](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2123)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsl_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2123)


<a id="method-capi_21511586ac55e9c2"></a>
## `pcg_unique_64_xsl_rr_rr_64_boundedrand_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |
| `bound` | `uint64_t` | Upper bound for the bounded pseudorandom result. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../random.lm2#L1296):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2296)

Source: [pcg_variants.h:2296](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2296)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsl_rr_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2296)


<a id="method-capi_3e9c4cccb29354b5"></a>
## `pcg_unique_64_xsl_rr_rr_64_random_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_64` | State of the selected PCG pseudorandom-number generator. † |

**LMX result type:** `uint64_t`.

```c
inline uint64_t pcg_unique_64_xsl_rr_rr_64_random_r ( struct pcg_state_64 * rng )
```

**Native result:** `uint64_t`.

**Call shape [`pcg_unique_64_xsl_rr_rr_64_random_r`](../random.lm2#L2206):**

```lm2
random\pcg_c\pcg_unique_64_xsl_rr_rr_64_random_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2288)

Source: [pcg_variants.h:2288](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2288)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsl_rr_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2288)


<a id="method-capi_e2a529dfc44bc698"></a>
## `pcg_unique_8_advance_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `delta` | `uint8_t` | Number of generator steps by which to advance the PCG state. † |

```c
inline void pcg_unique_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )
```

**Native result:** `void`.

**Call shape [`pcg_unique_8_advance_r`](../random.lm2#L1374):**

```lm2
random\pcg_c\pcg_unique_8_advance_r(input_rng input_delta)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-438)

Source: [pcg_variants.h:438](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L438)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_8_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L438)


<a id="method-capi_64d9de1ae5a3d874"></a>
## `pcg_unique_8_srandom_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |
| `initstate` | `uint8_t` | Initial state seed for the PCG generator. † |

```c
inline void pcg_unique_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )
```

**Native result:** `void`.

**Call shape [`pcg_unique_8_srandom_r`](../random.lm2#L1398):**

```lm2
random\pcg_c\pcg_unique_8_srandom_r(input_rng input_initstate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-683)

Source: [pcg_variants.h:683](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L683)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_8_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L683)


<a id="method-capi_582a1125e29160ce"></a>
## `pcg_unique_8_step_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rng` | `@struct_pcg_state_8` | State of the selected PCG pseudorandom-number generator. † |

```c
inline void pcg_unique_8_step_r ( struct pcg_state_8 * rng )
```

**Native result:** `void`.

**Call shape [`pcg_unique_8_step_r`](../random.lm2#L2256):**

```lm2
random\pcg_c\pcg_unique_8_step_r(input_rng)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [pcg_variants.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-432)

Source: [pcg_variants.h:432](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L432)

**Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_8_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L432)
