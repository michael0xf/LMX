# Random numbers

Random numbers — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol and xoshiro / xoroshiro libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `random`.

Prepare generator state and an initial value for a reproducible sequence. Each step advances the state; jump operations move it forward by a specified large interval. Cryptographic bytes and Sobol sequences use separate interfaces.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L325) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L442) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Sobol | [Help](../../docs/core_catalog/bindings/base_sobol.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L2897) | Sobol sequence generation and integer helpers under the collection namespace. |
| xoshiro / xoroshiro | [Help](../../docs/core_catalog/bindings/base_xoshiro.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L3121) | Caller-owned pseudorandom state with deterministic stepping and jump operations. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L190) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L225) | Memory, strings, containers, files and system services. |
| PCG | [Help](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L592) | PCG provides reproducible state-based generators and explicit output permutations; deterministic test inputs do not depend on a clock or global seed. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L13) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L147) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L2802) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Calling `lmx_sobol_i4_bit_hi1` through a named signature](../../docs/core_catalog/signatures/examples/usage.lm2#L4)

### A named signature for a scalar call

`highest` is a pointer to the adapter method with the named signature `lmx_sobol_i4_bit_hi1`. For `n = 7`, the highest set bit has one-based position `3`.

```lm2
HighestBitExample:
    return: int
    run:
        @C99Signatures_base_sobol\Facades\lmx_sobol_i4_bit_hi1: highest random\lmx_sobol_i4_bit_hi1
        return: highest(n := 7)
```

## Contents

- [Initial state and seed](#purpose-seed)
- [Value generation](#purpose-generation)
- [Bounded ranges and distributions](#purpose-bounded)
- [Jumps and independent streams](#purpose-jump)
- [Low-discrepancy sequences](#purpose-low-discrepancy)
- [Entropy and secure random bytes](#purpose-entropy)
- [State transformations](#purpose-state)

<a id="purpose-seed"></a>
## Initial state and seed

| Arguments | Meaning and use |
| --- | --- |
| `rng`, `r` | Mutable generator state to initialize before generating a sequence. |
| `initstate`, `seed` | Initial state data; equal seeds and stream parameters reproduce the sequence. |
| `initseq`, `seq` | PCG stream selector for forms supporting separate streams. |

- [`random\srand`](../../docs/core_catalog/bindings/random.lm2#L2822)

  Seeds the pseudo-random number generator.

  **Call shape [`SDL_srand`](../../docs/core_catalog/bindings/random.lm2#L2822):**

  ```lm2
  random\sdl\srand(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4284) · [SDL_stdinc.h:4302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4302)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67a88708949a8190).

- [`random\gb\random_init`](../../docs/core_catalog/bindings/random.lm2#L307)

  Generates from numerous sources to produce a decent pseudo-random seed

  **Call shape [`gb_random_init`](../../docs/core_catalog/bindings/random.lm2#L307):**

  ```lm2
  random\gb\random_init(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2135](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2135) · [gb.h:2136](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2136)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f6763c5bd52734f8).

- [`random\lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L216)

  **Call shape [`lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L216):**

  ```lm2
  random\ea_libc\lmx_ea_srand(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_477788641df03cf1).

- [`random\lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L3142)

  Seed before first use; SplitMix64 expands any 64-bit seed to a valid state.

  **Call shape [`lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L3142):**

  ```lm2
  random\xoshiro\lmx_rng_seed(input_rng input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_rng.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L9) · [lmx_rng.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L10)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_57e95fda36331ea3).

- [`random\pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L1393)

  **Call shape [`pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L1393):**

  ```lm2
  random\pcg_c\pcg32_srandom(input_seed input_seq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2496](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2496)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_5971cc980d84298c).

- [`random\pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1210)

  **Call shape [`pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1210):**

  ```lm2
  random\pcg_c\pcg64_srandom(input_seed input_seq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2502](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2502)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f92079e77ad6691a).

- [`random\pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1538)

  **Call shape [`pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1538):**

  ```lm2
  random\pcg_c\pcg_mcg_128_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:812](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L812)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_485f42077a7dbeab).

- [`random\pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1678)

  **Call shape [`pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1678):**

  ```lm2
  random\pcg_c\pcg_mcg_16_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:710](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L710)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_fb07d877f4d21bae).

- [`random\pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1860)

  **Call shape [`pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1860):**

  ```lm2
  random\pcg_c\pcg_mcg_32_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:743](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L743)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ddf27cf90bccb526).

- [`random\pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2012)

  **Call shape [`pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2012):**

  ```lm2
  random\pcg_c\pcg_mcg_64_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:776](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L776)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a5e7d24f6efa6373).

- [`random\pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2068)

  **Call shape [`pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2068):**

  ```lm2
  random\pcg_c\pcg_mcg_8_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:678](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L678)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a56651c32f65409a).

- [`random\pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1544)

  **Call shape [`pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1544):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:801](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L801)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ee8ebedc76a2be7b).

- [`random\pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1684)

  **Call shape [`pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1684):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:701](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L701)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_75e3764763cf19fa).

- [`random\pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1866)

  **Call shape [`pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1866):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:734](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L734)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6399f7e6ea7875bd).

- [`random\pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2018)

  **Call shape [`pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2018):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:767](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L767)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e769c4bdb43fd285).

- [`random\pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2076)

  Functions to seed the RNG state, one version for each size and each style. Unlike the step functions, regular users can and should call these functions.

  **Call shape [`pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2076):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:665](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L665) · [pcg_variants.h:670](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L670)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_93920cefc66320a8).

- [`random\pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2153)

  **Call shape [`pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2153):**

  ```lm2
  random\pcg_c\pcg_setseq_128_srandom_r(input_rng input_initstate input_initseq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:830](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L830)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4345d1718715cb60).

- [`random\pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2166)

  **Call shape [`pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2166):**

  ```lm2
  random\pcg_c\pcg_setseq_16_srandom_r(input_rng input_initstate input_initseq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:724](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L724)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9666adc5c84cba8f).

- [`random\pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2271)

  **Call shape [`pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2271):**

  ```lm2
  random\pcg_c\pcg_setseq_32_srandom_r(input_rng input_initstate input_initseq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:757](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L757)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f18e28abf138b9db).

- [`random\pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2342)

  **Call shape [`pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2342):**

  ```lm2
  random\pcg_c\pcg_setseq_64_srandom_r(input_rng input_initstate input_initseq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:790](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L790)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_46c6b8f65765acb1).

- [`random\pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2377)

  **Call shape [`pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2377):**

  ```lm2
  random\pcg_c\pcg_setseq_8_srandom_r(input_rng input_initstate input_initseq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:691](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L691)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d93c106b0cf1558c).

- [`random\pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1550)

  **Call shape [`pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1550):**

  ```lm2
  random\pcg_c\pcg_unique_128_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:819](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L819)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7f19bad2b739a529).

- [`random\pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1690)

  **Call shape [`pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1690):**

  ```lm2
  random\pcg_c\pcg_unique_16_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:715](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L715)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_73398861602c3366).

- [`random\pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1872)

  **Call shape [`pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1872):**

  ```lm2
  random\pcg_c\pcg_unique_32_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:748](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L748)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2f9e73c4eb0ba821).

- [`random\pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2024)

  **Call shape [`pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2024):**

  ```lm2
  random\pcg_c\pcg_unique_64_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:781](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L781)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2701047ef2719977).

- [`random\pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2082)

  **Call shape [`pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L2082):**

  ```lm2
  random\pcg_c\pcg_unique_8_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:683](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L683)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_64d9de1ae5a3d874).

<a id="purpose-generation"></a>
## Value generation


<a id="family-random-common"></a>
### Generating numbers and identifiers

| Arguments | Meaning and use |
| --- | --- |
| `state`, `r`, `rng` | Mutable generator state; each call advances its sequence. |
| `n` | In `SDL_rand`/`SDL_rand_r`, exclusive upper bound: result is from 0 to n−1. |
| `uuid`, `buffer`, `uuid_str` | UUID to generate/parse, output text buffer or input UUID string. |

- [`random\rand`](../../docs/core_catalog/bindings/random.lm2#L2812)

  Generate a pseudo-random number less than n for positive n

  **Result:** a random value in the range of [0 .. n-1].

  **Call shape [`SDL_rand`](../../docs/core_catalog/bindings/random.lm2#L2812):**

  ```lm2
  random\sdl\rand(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4304) · [SDL_stdinc.h:4336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4336)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76264f2094f6e424).

- [`random\rand_bits`](../../docs/core_catalog/bindings/random.lm2#L2847)

  Generate 32 pseudo-random bits.

  **Result:** a random value in the range of [0-SDL_MAX_UINT32].

  **Call shape [`SDL_rand_bits`](../../docs/core_catalog/bindings/random.lm2#L2847):**

  ```lm2
  random\sdl\rand_bits()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_stdinc.h:4361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4361) · [SDL_stdinc.h:4382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4382)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d0eed45122ffbd8a).

- [`random\rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L2869)

  Generate 32 pseudo-random bits.

  **Result:** a random value in the range of [0-SDL_MAX_UINT32].

  **Call shape [`SDL_rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L2869):**

  ```lm2
  random\sdl\rand_bits_r(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4446) · [SDL_stdinc.h:4469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4469)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8fb16c0c8b340b66).

- [`random\rand_r`](../../docs/core_catalog/bindings/random.lm2#L2836)

  Generate a pseudo-random number less than n for positive n

  **Result:** a random value in the range of [0 .. n-1].

  **Call shape [`SDL_rand_r`](../../docs/core_catalog/bindings/random.lm2#L2836):**

  ```lm2
  random\sdl\rand_r(input_state input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4384) · [SDL_stdinc.h:4417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4417)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_544f262ba894999e).

- [`random\uuid_format`](../../docs/core_catalog/bindings/random.lm2#L171)

  Format a UUID into a string, following the standard format

  **Call shape [`apr_uuid_format`](../../docs/core_catalog/bindings/random.lm2#L171):**

  ```lm2
  random\apr_util\uuid_format(input_buffer input_uuid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_uuid.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L55) · [apr_uuid.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_fbe994e41d96a8ff).

- [`random\uuid_get`](../../docs/core_catalog/bindings/random.lm2#L181)

  Generate and return a (new) UUID

  **Call shape [`apr_uuid_get`](../../docs/core_catalog/bindings/random.lm2#L181):**

  ```lm2
  random\apr_util\uuid_get(input_uuid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_uuid.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L49) · [apr_uuid.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_87c7ce6e046291dd).

- [`random\uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L158)

  Parse a standard-format string into a UUID

  **Call shape [`apr_uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L158):**

  ```lm2
  random\apr_util\uuid_parse(input_uuid input_uuid_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_uuid.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L64) · [apr_uuid.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_34b97f96923644e7).

- [`random\random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L275)

  **Call shape [`gb_random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L275):**

  ```lm2
  random\gb\random_gen_isize(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2140](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2140)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_bb1d9da401702747).

- [`random\random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L284)

  **Call shape [`gb_random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L284):**

  ```lm2
  random\gb\random_gen_u32(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2137](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2137)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1540cbcf7135fecc).

- [`random\random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L289)

  **Call shape [`gb_random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L289):**

  ```lm2
  random\gb\random_gen_u32_unique(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2138](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2138)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_dabe801b69efbeef).

- [`random\random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L298)

  **Call shape [`gb_random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L298):**

  ```lm2
  random\gb\random_gen_u64(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2139](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2139)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_078870cb0b0e5d2a).

- [`random\lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L207)

  **Call shape [`lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L207):**

  ```lm2
  random\ea_libc\lmx_ea_rand()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [lmx_ea_libc.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_8a0f7e5dfb168d21).

- [`random\lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L198)

  **Call shape [`lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L198):**

  ```lm2
  random\ea_libc\lmx_ea_rand_r(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_ea_libc.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_7f214dd7071225bf).

- [`random\lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L3165)

  **Call shape [`lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L3165):**

  ```lm2
  random\xoshiro\lmx_rng_next(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_rng.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_7976a554554eb93e).

<a id="example-capi_7976a554554eb93e"></a>
#### Call template: `random\lmx_rng_next`

Advance the fixed state [1, 2, 3, 4] once and verify its first output.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @c.lmx_rng: rng
        return: c.uint64_t
        run:
            return: random\lmx_rng_next(rng)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `rng` | A writable lmx_rng whose four uint64_t state words are exactly [1, 2, 3, 4], reset before each example or test. |

Conditions of this example:

- Use an isolated deterministic test state; the call mutates it, so reset it before repeating the expected-value test.

The check expects the native result: `11520`.

[LMX example](../../docs/core_catalog/bindings/base_xoshiro.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/base_xoshiro.help.lm2#L59)

Test execution status: `NOT_RUN`.

<a id="family-pcg-common"></a>
### PCG: shared transformations

There are no arguments: `pcg32_random` and `pcg64_random` return the next 32- or 64-bit value from the shared generator and advance its state.

- [`random\pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L2447)

  **Call shape [`pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L2447):**

  ```lm2
  random\pcg_c\pcg32_random()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [pcg_variants.h:2494](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2494)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6cacf3f78955b313).

- [`random\pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L2455)

  **Call shape [`pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L2455):**

  ```lm2
  random\pcg_c\pcg64_random()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [pcg_variants.h:2500](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2500)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8a8c907238750d0e).

<a id="family-pcg-mcg"></a>
### PCG: multiplicative generator

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L624)

  **Call shape [`pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L624):**

  ```lm2
  random\pcg_c\pcg_mcg_128_rxs_m_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2061](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2061)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_77d9402eeed530c2).

- [`random\pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L629)

  **Call shape [`pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L629):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1472](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1472)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0aa19787a855ab51).

- [`random\pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L634)

  **Call shape [`pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L634):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1161](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1161)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2d7001d0e0bceea0).

- [`random\pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L639)

  **Call shape [`pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L639):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsl_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2225](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2225)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0898f8b101e7f21f).

- [`random\pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L721)

  **Call shape [`pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L721):**

  ```lm2
  random\pcg_c\pcg_mcg_16_rxs_m_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2006](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2006)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4a0d30f716c037cc).

- [`random\pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L726)

  **Call shape [`pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L726):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rr_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1417](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1417)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_abea6e4544cb03d8).

- [`random\pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L731)

  **Call shape [`pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L731):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rs_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1106](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1106)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_533d0776b7e6f1a2).

- [`random\pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L792)

  **Call shape [`pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L792):**

  ```lm2
  random\pcg_c\pcg_mcg_32_rxs_m_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2024](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2024)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0ca0c5a6a34aeb81).

- [`random\pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L797)

  **Call shape [`pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L797):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rr_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1435](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1435)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_277c72e356ecdca0).

- [`random\pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L802)

  **Call shape [`pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L802):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1124](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1124)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8e0a5d2e735bb2ae).

- [`random\pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L874)

  **Call shape [`pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L874):**

  ```lm2
  random\pcg_c\pcg_mcg_64_rxs_m_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2042](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2042)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4eabf1e7d5578f80).

- [`random\pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L879)

  **Call shape [`pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L879):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1453](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1453)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0af115dece32ab23).

- [`random\pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L884)

  **Call shape [`pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L884):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1142](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1142)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c16a08d7e41b3471).

- [`random\pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L889)

  **Call shape [`pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L889):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsl_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2206](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2206)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2848bb94cae716e0).

<a id="family-pcg-single"></a>
### PCG: shared stream parameter

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L644)

  **Call shape [`pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L644):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1831](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1831)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f2900f5154f6f48d).

- [`random\pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L600)

  **Call shape [`pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L600):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1572](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1572)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9e567e940e19edf3).

- [`random\pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L649)

  **Call shape [`pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L649):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1238](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1238)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b6bec9dc7cf062b1).

- [`random\pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L654)

  **Call shape [`pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L654):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:927](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L927)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2fb1a8894ec065ae).

- [`random\pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L659)

  **Call shape [`pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L659):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2102](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2102)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_fde3e0f255b24e15).

- [`random\pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L605)

  **Call shape [`pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L605):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2267](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2267)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_de869eca00a8218c).

- [`random\pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L737)

  Generation functions for RXS M

  **Call shape [`pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L737):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1774](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1774) · [pcg_variants.h:1776](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1776)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_501cd816b56f49a3).

- [`random\pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L707)

  **Call shape [`pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L707):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1514](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1514)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_69c1e0ffad3a33d4).

- [`random\pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L743)

  Generation functions for XSH RR

  **Call shape [`pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L743):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rr_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1181](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1181) · [pcg_variants.h:1183](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1183)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2c3feb7e0607a66a).

- [`random\pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L749)

  Generation functions for XSH RS

  **Call shape [`pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L749):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rs_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:870](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L870) · [pcg_variants.h:872](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L872)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_fd3bdc617da22ae2).

- [`random\pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L807)

  **Call shape [`pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L807):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1794](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1794)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_bde30eabd2d27980).

- [`random\pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L841)

  **Call shape [`pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L841):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1533](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1533)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_71be1db371407af7).

- [`random\pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L812)

  **Call shape [`pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L812):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rr_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1201](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1201)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ecbe551e0259cbd6).

- [`random\pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L817)

  **Call shape [`pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L817):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:890](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L890)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_764b87aac1d83311).

- [`random\pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L894)

  **Call shape [`pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L894):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1812](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1812)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9847527ac1a0e84e).

- [`random\pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L939)

  **Call shape [`pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L939):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1552](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1552)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ea996d9a1817be5d).

- [`random\pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L899)

  **Call shape [`pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L899):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1219](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1219)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a77e639a6f13317a).

- [`random\pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L904)

  **Call shape [`pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L904):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:908](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L908)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0da45422c6fc092c).

- [`random\pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L910)

  Generation functions for XSL RR (only defined for "large" types)

  **Call shape [`pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L910):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2081](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2081) · [pcg_variants.h:2083](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2083)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0f87796dc209ed7c).

- [`random\pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L945)

  Generation functions for XSL RR RR (only defined for "large" types)

  **Call shape [`pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L945):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2245](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2245) · [pcg_variants.h:2247](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2247)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_77a2737c374e2d80).

- [`random\pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L985)

  Generation functions for RXS M XS (no MCG versions because they don't make sense when you want to use the entire state)

  **Call shape [`pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L985):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1492](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1492) · [pcg_variants.h:1496](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1496)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b2c1e9fde94e9d79).

<a id="family-pcg-selected"></a>
### PCG: selected stream

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1029)

  **Call shape [`pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1029):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1985](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1985)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1e3ad047327b06f9).

- [`random\pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1015)

  **Call shape [`pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1015):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_xs_128_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1753](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1753)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d6593826ea017c60).

- [`random\pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1034)

  **Call shape [`pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1034):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1396](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1396)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d9da785e03a8d3d0).

- [`random\pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1039)

  **Call shape [`pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1039):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1085](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1085)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7bb626169480575f).

- [`random\pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1044)

  **Call shape [`pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1044):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2185](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2185)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c7a03c1ec5b081a6).

- [`random\pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1020)

  **Call shape [`pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1020):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2351](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2351)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1ce9daa6b8d090b5).

- [`random\pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1071)

  **Call shape [`pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1071):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1926](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1926)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_db8d67e833c630e5).

- [`random\pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1062)

  **Call shape [`pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1062):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_xs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1692](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1692)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9917aa21848abd92).

- [`random\pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1076)

  **Call shape [`pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1076):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rr_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1335](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1335)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_36c6e3955e48cd84).

- [`random\pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1081)

  **Call shape [`pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1081):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rs_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1024](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1024)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_828aa695ecd56059).

- [`random\pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1099)

  **Call shape [`pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1099):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1945](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1945)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1aae5abebec41f39).

- [`random\pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1118)

  **Call shape [`pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1118):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_xs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1712](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1712)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f8b5b23420d6496a).

- [`random\pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1104)

  **Call shape [`pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1104):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rr_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1355](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1355)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_be263e99412a18e7).

- [`random\pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1109)

  **Call shape [`pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1109):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1044](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1044)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9758ef78d9119c61).

- [`random\pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1136)

  **Call shape [`pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1136):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1964](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1964)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1e892625cefd4c06).

- [`random\pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1160)

  **Call shape [`pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1160):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_xs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1732](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1732)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0f124a7d240347c6).

- [`random\pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1141)

  **Call shape [`pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1141):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1375](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1375)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7f3ece29f5af3379).

- [`random\pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1146)

  **Call shape [`pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1146):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1064](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1064)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_42ab6e6f1c355ff0).

- [`random\pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1151)

  **Call shape [`pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1151):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2164](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2164)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_29ca632a6853e939).

- [`random\pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1165)

  **Call shape [`pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1165):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2330](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2330)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_598626ceda32126a).

- [`random\pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1183)

  **Call shape [`pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1183):**

  ```lm2
  random\pcg_c\pcg_setseq_8_rxs_m_xs_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1672](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1672)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8e1987c97a9fcb15).

<a id="family-pcg-unique"></a>
### PCG: per-instance stream

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L664)

  **Call shape [`pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L664):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1906](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1906)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ace26f722be6be78).

- [`random\pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L610)

  **Call shape [`pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L610):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_xs_128_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1651](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1651)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_687725c376c067dd).

- [`random\pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L669)

  **Call shape [`pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L669):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1314](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1314)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a2a3164ab737df18).

- [`random\pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L674)

  **Call shape [`pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L674):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1003](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1003)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_343d22021f071ed6).

- [`random\pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L679)

  **Call shape [`pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L679):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2142](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2142)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_21f5ebf28e82bc49).

- [`random\pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L615)

  **Call shape [`pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L615):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2308](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2308)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_41b45c27e0f3708b).

- [`random\pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L754)

  **Call shape [`pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L754):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1851](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1851)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0fb0e028e13e6874).

- [`random\pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L712)

  **Call shape [`pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L712):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_xs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1593](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1593)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7fd1b4c759f962f3).

- [`random\pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L759)

  **Call shape [`pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L759):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rr_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1259](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1259)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_41925012425037b2).

- [`random\pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L764)

  **Call shape [`pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L764):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rs_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:948](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L948)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b253331a369dae01).

- [`random\pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L822)

  **Call shape [`pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L822):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1869](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1869)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_5ffe36aabe0f37a9).

- [`random\pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L846)

  **Call shape [`pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L846):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_xs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1612](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1612)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_200e15fa28cc0978).

- [`random\pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L827)

  **Call shape [`pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L827):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rr_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1277](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c754f0c1421617b6).

- [`random\pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L832)

  **Call shape [`pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L832):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:966](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L966)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0003c362653ff32c).

- [`random\pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L915)

  **Call shape [`pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L915):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1887](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1887)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a0e836d96266bb17).

- [`random\pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L950)

  **Call shape [`pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L950):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_xs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1631](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1631)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2ed62443c2af5792).

- [`random\pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L920)

  **Call shape [`pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L920):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1295](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1295)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f6085746025dfd64).

- [`random\pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L925)

  **Call shape [`pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L925):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:984](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_dfb0c29775d6ec81).

- [`random\pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L930)

  **Call shape [`pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L930):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2123](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2123)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_492c61ae407faf76).

- [`random\pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L955)

  **Call shape [`pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L955):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2288](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2288)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3e9c4cccb29354b5).

<a id="purpose-bounded"></a>
## Bounded ranges and distributions

A bounded generator accepts a bound or distribution parameters. Use that interface when the result must follow a specified range.


<a id="family-random-bounded"></a>
### Values in a specified range

| Arguments | Meaning and use |
| --- | --- |
| `r`, `rng`, `state` | Mutable generator state; no-argument forms use shared state. |
| `lower_inc`, `higher_inc` | Lower and upper `gb_random_range_*` bounds. Uniform/SDL_randf forms return a number in [0, 1). |

- [`random\randf`](../../docs/core_catalog/bindings/random.lm2#L2857)

  Generate a uniform pseudo-random floating point number less than 1.0

  **Result:** a random value in the range of [0.0, 1.0).

  **Call shape [`SDL_randf`](../../docs/core_catalog/bindings/random.lm2#L2857):**

  ```lm2
  random\sdl\randf()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [SDL_stdinc.h:4338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4338) · [SDL_stdinc.h:4359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4359)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa146755d939bb57).

- [`random\randf_r`](../../docs/core_catalog/bindings/random.lm2#L2880)

  Generate a uniform pseudo-random floating point number less than 1.0

  **Result:** a random value in the range of [0.0, 1.0).

  **Call shape [`SDL_randf_r`](../../docs/core_catalog/bindings/random.lm2#L2880):**

  ```lm2
  random\sdl\randf_r(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [SDL_stdinc.h:4419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4419) · [SDL_stdinc.h:4444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4444)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7795d9c5525cde1).

- [`random\c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3176)

  Enabled by default in the complete mathematical target. This uses the current permissive implementations selected instead of GPL Cubature.

  **Call shape [`c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3176):**

  ```lm2
  random\xoshiro\c99_gsl_rng_uniform(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [c99_gsl.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L27) · [c99_gsl.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_f2f92e1e72142ad3).

- [`random\random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L237)

  **Call shape [`gb_random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L237):**

  ```lm2
  random\gb\random_range_f64(input_r input_lower_inc input_higher_inc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2143](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2143)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ccf0940d17054247).

- [`random\random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L251)

  **Call shape [`gb_random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L251):**

  ```lm2
  random\gb\random_range_i64(input_r input_lower_inc input_higher_inc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2141](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2141)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_278c8e3b0a9f02d2).

- [`random\random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L265)

  **Call shape [`gb_random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L265):**

  ```lm2
  random\gb\random_range_isize(input_r input_lower_inc input_higher_inc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2142](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2142)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_532176c5187f581a).

- [`random\lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3182)

  Uniform dyadic double in [0, 1), using the high 53 bits.

  **Call shape [`lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3182):**

  ```lm2
  random\xoshiro\lmx_rng_uniform(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_rng.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L16) · [lmx_rng.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_134ad63c085e06c4).

<a id="family-pcg-common-2"></a>
### PCG: shared transformations

**Arguments:** `bound` — Positive upper bound: result lies in [0, bound). Uses the shared PCG state.

- [`random\pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L1321)

  **Call shape [`pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L1321):**

  ```lm2
  random\pcg_c\pcg32_boundedrand(input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2495](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2495)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e504df620dea81e7).

- [`random\pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L1375)

  **Call shape [`pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L1375):**

  ```lm2
  random\pcg_c\pcg64_boundedrand(input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2501](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2501)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ee018d3b2a88ffb2).

<a id="family-pcg-mcg-2"></a>
### PCG: multiplicative generator

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1562)

  **Call shape [`pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1562):**

  ```lm2
  random\pcg_c\pcg_mcg_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2069](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2069)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4e620ae50ec0a2a3).

- [`random\pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1568)

  **Call shape [`pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1568):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1480](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1480)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e011c8c5d78fca7c).

- [`random\pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1574)

  **Call shape [`pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1574):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1169](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1169)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_481a05759909255e).

- [`random\pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1580)

  **Call shape [`pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1580):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2233](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2233)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a09850d8391e1f73).

- [`random\pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1702)

  **Call shape [`pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1702):**

  ```lm2
  random\pcg_c\pcg_mcg_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2013](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2013)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_384b5e895951fe18).

- [`random\pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1708)

  **Call shape [`pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1708):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1424](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1424)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_58a5d7e9a6f8b73b).

- [`random\pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1714)

  **Call shape [`pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1714):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1113](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1113)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1253f0c848c86fef).

- [`random\pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1762)

  **Call shape [`pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1762):**

  ```lm2
  random\pcg_c\pcg_mcg_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2031](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2031)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c2232d81c13ec2d6).

- [`random\pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1768)

  **Call shape [`pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1768):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1442](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1442)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f2a5d2e6d270736a).

- [`random\pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1774)

  **Call shape [`pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1774):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1131](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1131)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_87bc803d70e66f80).

- [`random\pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1884)

  **Call shape [`pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1884):**

  ```lm2
  random\pcg_c\pcg_mcg_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2049](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2049)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_bb976145bbab438d).

- [`random\pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1890)

  **Call shape [`pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1890):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1460](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1460)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_71d47cccf9a07b6f).

- [`random\pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1896)

  **Call shape [`pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1896):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1149](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1149)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f11aa83b64a612f3).

- [`random\pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1902)

  **Call shape [`pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1902):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2213](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2213)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_eff099859e59ff83).

<a id="family-pcg-single-2"></a>
### PCG: shared stream parameter

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1586)

  **Call shape [`pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1586):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1839](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1839)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4b06a58d11c610b5).

- [`random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1488)

  **Call shape [`pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1488):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1581](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1581)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d1e139d4cafa5abb).

- [`random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1592)

  **Call shape [`pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1592):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1247](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1247)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_41828eb97a01a35d).

- [`random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1598)

  **Call shape [`pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1598):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:936](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L936)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9e4a0170375de54b).

- [`random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1604)

  **Call shape [`pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1604):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2111](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2111)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_39f119b0afdb77f5).

- [`random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1494)

  **Call shape [`pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1494):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2276](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2276)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f3ca2055211e8cd1).

- [`random\pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1720)

  **Call shape [`pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1720):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1783](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1783)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_97bfb1fd1d0e92c1).

- [`random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1640)

  **Call shape [`pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1640):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1522](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1522)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_98df24e0a4a0672a).

- [`random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1726)

  **Call shape [`pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1726):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1190](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1190)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4edc5709be983b83).

- [`random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1732)

  **Call shape [`pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1732):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:879](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L879)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_34f7bac947f1ce0b).

- [`random\pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1780)

  **Call shape [`pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1780):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1801](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1801)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_caf983b07d91275e).

- [`random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1822)

  **Call shape [`pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1822):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1541](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1541)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_06cb0d49ee1593be).

- [`random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1786)

  **Call shape [`pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1786):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1208](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1ddc73ea577e45cc).

- [`random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1792)

  **Call shape [`pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1792):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:897](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L897)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3f367bcec7a5febd).

- [`random\pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1908)

  **Call shape [`pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1908):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1819](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1819)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_94c4431a0cbfb22a).

- [`random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1962)

  **Call shape [`pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1962):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1560](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1560)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_976f47f7cd46e142).

- [`random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1914)

  **Call shape [`pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1914):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1226](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1226)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a02c6db75b7a7d7d).

- [`random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1920)

  **Call shape [`pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1920):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:915](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L915)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_cdb85f61eb9afb9b).

- [`random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1926)

  **Call shape [`pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1926):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2090](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2090)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8f02453f3820eabd).

- [`random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1968)

  **Call shape [`pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1968):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2255](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2255)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_90e6cf3d9c7d4335).

- [`random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2036)

  **Call shape [`pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2036):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1503](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1503)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b9573cac2996157a).

<a id="family-pcg-selected-2"></a>
### PCG: selected stream

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2122)

  **Call shape [`pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2122):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1994](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1994)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1074f7f1a48f2ea6).

- [`random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2094)

  **Call shape [`pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2094):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1762](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1762)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_36fe166bf0766b61).

- [`random\pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2128)

  **Call shape [`pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2128):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1405](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1405)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_44af70dac4e90a67).

- [`random\pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2134)

  **Call shape [`pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2134):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1094](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1094)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7310bb1a8058bac8).

- [`random\pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2140)

  **Call shape [`pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2140):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2194](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2194)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c58a2a71bd63f583).

- [`random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2100)

  **Call shape [`pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2100):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2360](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2360)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a7f1ebc8b6bea40a).

- [`random\pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2200)

  **Call shape [`pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2200):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1934](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1934)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0f74905c382ddc8b).

- [`random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2178)

  **Call shape [`pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2178):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1700](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1700)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3cc90009c1248fae).

- [`random\pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2206)

  **Call shape [`pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2206):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1343](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1343)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d8c302c078c50d78).

- [`random\pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2212)

  **Call shape [`pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2212):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1032](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1032)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1115b67dc4f4daf6).

- [`random\pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2224)

  **Call shape [`pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2224):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1953](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1953)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0977ea334dbdc8bf).

- [`random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2248)

  **Call shape [`pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2248):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1720](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1720)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e60e5e0bff393dff).

- [`random\pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2230)

  **Call shape [`pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2230):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1363](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1363)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c5525100d130cb68).

- [`random\pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2236)

  **Call shape [`pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2236):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1052](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1052)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c515d2fbd2c59c89).

- [`random\pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2283)

  **Call shape [`pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2283):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1972](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1972)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_de7fbee6a5ef8cb0).

- [`random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2313)

  **Call shape [`pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2313):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1740](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1740)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7f160badbf351733).

- [`random\pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2289)

  **Call shape [`pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2289):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1383](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1383)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f0d444d7d4a762b2).

- [`random\pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2295)

  **Call shape [`pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2295):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1072](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1072)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9ecd49ff11f185a4).

- [`random\pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2301)

  **Call shape [`pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2301):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2172](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2172)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1187d13081d675ec).

- [`random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2319)

  **Call shape [`pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2319):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2338](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6522081f0390abed).

- [`random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2354)

  **Call shape [`pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L2354):**

  ```lm2
  random\pcg_c\pcg_setseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1680](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1680)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_5afe2d7bd8862f41).

<a id="family-pcg-unique-2"></a>
### PCG: per-instance stream

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1610)

  **Call shape [`pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1610):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1914](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1914)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b3926941df6583a1).

- [`random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1500)

  **Call shape [`pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1500):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1660](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1660)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b1749c95b267bf05).

- [`random\pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1616)

  **Call shape [`pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1616):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1323](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1323)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_48953b1ad160dd24).

- [`random\pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1622)

  **Call shape [`pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1622):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1012](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1012)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_07f0d0750f8328ef).

- [`random\pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1628)

  **Call shape [`pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1628):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2151](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2151)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e125e4e3b8c89c8c).

- [`random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1506)

  **Call shape [`pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1506):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2317](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2317)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4a766cefb7bebd84).

- [`random\pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1738)

  **Call shape [`pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1738):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1858](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1858)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1e5d955c16e22d2a).

- [`random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1646)

  **Call shape [`pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1646):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1601](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1601)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_5aa23bf7b163f1ea).

- [`random\pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1744)

  **Call shape [`pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1744):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1266](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1266)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_606957d4d1bf22b4).

- [`random\pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1750)

  **Call shape [`pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1750):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:955](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L955)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4231db207c6da996).

- [`random\pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1798)

  **Call shape [`pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1798):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1876](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1876)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d305b0cbd0455956).

- [`random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1828)

  **Call shape [`pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1828):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1620](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1620)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_668eda75048321f9).

- [`random\pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1804)

  **Call shape [`pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1804):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1284](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1284)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d41b02514baf51e7).

- [`random\pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1810)

  **Call shape [`pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1810):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:973](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L973)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_81d93aa7abd3d269).

- [`random\pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1932)

  **Call shape [`pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1932):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1894](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1894)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_181149d1bb34a207).

- [`random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1974)

  **Call shape [`pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1974):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1639](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1639)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_bccbdb40d991011f).

- [`random\pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1938)

  **Call shape [`pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1938):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:1302](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1302)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_20bf3fc909614362).

- [`random\pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1944)

  **Call shape [`pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1944):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:991](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L991)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_eab368e6577f7a93).

- [`random\pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1950)

  **Call shape [`pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1950):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2130](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2130)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_daea004da0a17b21).

- [`random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1980)

  **Call shape [`pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1980):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2296](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2296)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_21511586ac55e9c2).

<a id="purpose-jump"></a>
## Jumps and independent streams

| Arguments | Meaning and use |
| --- | --- |
| `rng`, `state` | State advanced along the sequence; xoshiro stores four 64-bit words. |
| `delta` | Number of PCG steps to advance. |
| `cur_mult`, `cur_plus` | Multiplier and increment of the linear state transition. |
| `jump` | xoshiro jump polynomial selecting a distant sequence segment. |

- [`random\lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L3190)

  **Call shape [`lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L3190):**

  ```lm2
  random\xoshiro\lmx_rng_jump(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_rng.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_f2777f54811d33f3).

- [`random\lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L3155)

  **Call shape [`lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L3155):**

  ```lm2
  random\xoshiro\lmx_rng_jump_ce(input_rng input_c input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_rng.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_00e5ef6fcc01711f).

- [`random\lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L3130)

  **Call shape [`lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L3130):**

  ```lm2
  random\xoshiro\lmx_rng_jump_n(input_rng input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_rng.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_6c3cf423212f5210).

- [`random\lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L3195)

  **Call shape [`lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L3195):**

  ```lm2
  random\xoshiro\lmx_rng_long_jump(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_rng.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_ad1bf3aec6be9f2e).

- [`random\pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L1383)

  **Call shape [`pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L1383):**

  ```lm2
  random\pcg_c\pcg32_advance(input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2497](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2497)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a81c2d614052124c).

- [`random\pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1200)

  **Call shape [`pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1200):**

  ```lm2
  random\pcg_c\pcg64_advance(input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2503](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2503)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_74bbb2706c65b166).

- [`random\pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1239)

  **Call shape [`pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1239):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_128(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:400](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6ccb3ebc25abf562).

- [`random\pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L1289)

  Multi-step advance functions (jump-ahead, jump-back)

  **Call shape [`pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L1289):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_16(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg-advance-16.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-16.c#L33) · [pcg_variants.h:392](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_952fea5211ca5731).

- [`random\pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L1346)

  Multi-step advance functions (jump-ahead, jump-back)

  **Call shape [`pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L1346):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_32(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg-advance-32.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-32.c#L33) · [pcg_variants.h:394](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L394)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e000c6683127fa83).

- [`random\pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L1424)

  Multi-step advance functions (jump-ahead, jump-back)

  **Call shape [`pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L1424):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_64(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg-advance-64.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-64.c#L33) · [pcg_variants.h:396](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ca9649cb98eec0d8).

- [`random\pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L1476)

  Multi-step advance functions (jump-ahead, jump-back)

  **Call shape [`pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L1476):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_8(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg-advance-8.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-8.c#L33) · [pcg_variants.h:388](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_99c5fdabb60cd9ad).

- [`random\pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1516)

  **Call shape [`pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1516):**

  ```lm2
  random\pcg_c\pcg_mcg_128_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:625](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L625)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_315539de2b3d6c0e).

- [`random\pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1656)

  **Call shape [`pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1656):**

  ```lm2
  random\pcg_c\pcg_mcg_16_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:473](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8b99675462eb5062).

- [`random\pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1838)

  **Call shape [`pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1838):**

  ```lm2
  random\pcg_c\pcg_mcg_32_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:521](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4ba60886e68d39f8).

- [`random\pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1990)

  **Call shape [`pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1990):**

  ```lm2
  random\pcg_c\pcg_mcg_64_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:569](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_20d8d9d15e88695b).

- [`random\pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2046)

  **Call shape [`pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2046):**

  ```lm2
  random\pcg_c\pcg_mcg_8_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:426](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L426)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_deffe3a4bada7f8c).

- [`random\pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1522)

  **Call shape [`pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1522):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:609](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L609)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d897b771ec04af1f).

- [`random\pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1662)

  **Call shape [`pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1662):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:462](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e53e067c7ea173f5).

- [`random\pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1844)

  **Call shape [`pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1844):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:510](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_bb4ecf84019e8676).

- [`random\pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1996)

  **Call shape [`pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1996):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:558](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L558)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_96fbdbd062a37cb8).

- [`random\pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2052)

  **Call shape [`pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2052):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:415](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_12f80f2164a8f7ef).

- [`random\pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2110)

  **Call shape [`pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2110):**

  ```lm2
  random\pcg_c\pcg_setseq_128_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:657](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L657)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_fb6f0fc357e43c28).

- [`random\pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2188)

  **Call shape [`pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2188):**

  ```lm2
  random\pcg_c\pcg_setseq_16_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:497](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f3b806ff95a1aed8).

- [`random\pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2258)

  **Call shape [`pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2258):**

  ```lm2
  random\pcg_c\pcg_setseq_32_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:545](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L545)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f6815fc60ccf204c).

- [`random\pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2329)

  **Call shape [`pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2329):**

  ```lm2
  random\pcg_c\pcg_setseq_64_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:593](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L593)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_567e0a12ff144f9b).

- [`random\pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2364)

  **Call shape [`pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2364):**

  ```lm2
  random\pcg_c\pcg_setseq_8_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:449](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ba3a420e673fe4d9).

- [`random\pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1528)

  **Call shape [`pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1528):**

  ```lm2
  random\pcg_c\pcg_unique_128_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:641](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_69deb3aedcc47a74).

- [`random\pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1668)

  **Call shape [`pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1668):**

  ```lm2
  random\pcg_c\pcg_unique_16_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:485](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c1e9a8ea276336ee).

- [`random\pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1850)

  **Call shape [`pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1850):**

  ```lm2
  random\pcg_c\pcg_unique_32_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:533](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f540f6cf940007db).

- [`random\pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2002)

  **Call shape [`pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2002):**

  ```lm2
  random\pcg_c\pcg_unique_64_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:581](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_39209439ad62d786).

- [`random\pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2058)

  **Call shape [`pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L2058):**

  ```lm2
  random\pcg_c\pcg_unique_8_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:438](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e2a529dfc44bc698).

<a id="purpose-low-discrepancy"></a>
## Low-discrepancy sequences

A Sobol sequence provides low-discrepancy coverage of a multidimensional region. Dimension and sequence state are explicit; related integer helpers appear alongside it.

| Arguments | Meaning and use |
| --- | --- |
| `dim_num`, `m`, `quasi` | Sequence dimension and output vector with one coordinate per dimension. |
| `seed`, `skip` | Mutable point index or count of initial points to skip. |
| `n`, `table` | Point count and result table of dimension dim×n. |
| `i1`, `i2`, `b`, `c` | Integer arguments to auxiliary bit/arithmetic operations. |

- [`random\lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L2992)

  **LMX example:**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_hi1(1024)
  ```

  Source-grounded example from the component help. Expected result: 11. Execution: NOT_RUN.

  **Call shape [`lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L2992):**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_hi1(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L8) · [sobol_c99.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_e2f2b23ce8df5e52).

- [`random\lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L2997)

  **Call shape [`lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L2997):**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_lo0(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L9) · [sobol_c99.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_4293619bb2990ed0).

- [`random\lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L3066)

  **Call shape [`lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L3066):**

  ```lm2
  random\sobol\lmx_sobol_i4_sobol(input_dim_num input_seed input_quasi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L10)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_21a3a5887bf50a42).

- [`random\lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L2983)

  **Call shape [`lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L2983):**

  ```lm2
  random\sobol\lmx_sobol_i4_sobol_generate(input_m input_n input_skip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_eaecd999e5c8238f).

- [`random\lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L3053)

  **Call shape [`lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L3053):**

  ```lm2
  random\sobol\lmx_sobol_i4_uniform(input_b input_c input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L12) · [sobol_c99.c:13944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L13944)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_1bb9e7eb8ef21eb4).

- [`random\lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L2922)

  **Call shape [`lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L2922):**

  ```lm2
  random\sobol\lmx_sobol_i8_bit_hi1(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_4bf5803722066863).

- [`random\lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L2927)

  **Call shape [`lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L2927):**

  ```lm2
  random\sobol\lmx_sobol_i8_bit_lo0(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_6aec9f78144493d4).

- [`random\lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L2907)

  **Call shape [`lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L2907):**

  ```lm2
  random\sobol\lmx_sobol_i8_max(input_i1 input_i2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_5d89d35b53330372).

- [`random\lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L2913)

  **Call shape [`lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L2913):**

  ```lm2
  random\sobol\lmx_sobol_i8_min(input_i1 input_i2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_c7432dabe4d0b62b).

- [`random\lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L3039)

  **Call shape [`lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L3039):**

  ```lm2
  random\sobol\lmx_sobol_i8_sobol(input_dim_num input_seed input_quasi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_ecc1af41f18c7ad4).

- [`random\lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L2970)

  **Call shape [`lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L2970):**

  ```lm2
  random\sobol\lmx_sobol_i8_sobol_generate(input_m input_n input_skip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_a3d3f56dd0689856).

- [`random\lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L3011)

  **Call shape [`lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L3011):**

  ```lm2
  random\sobol\lmx_sobol_i8_uniform(input_b input_c input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L20) · [sobol_c99.c:27989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L27989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_1fb22e8da2737599).

- [`random\lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L2947)

  **Call shape [`lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L2947):**

  ```lm2
  random\sobol\lmx_sobol_r4_nint(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L22) · [sobol_c99.c:28069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28069)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_ee6516435c4caafb).

- [`random\lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3085)

  **Call shape [`lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3085):**

  ```lm2
  random\sobol\lmx_sobol_r4_uniform_01(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L23) · [sobol_c99.c:28154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_7b372a982e3c3a3b).

- [`random\lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L2937)

  **Call shape [`lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L2937):**

  ```lm2
  random\sobol\lmx_sobol_r8_nint(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L25) · [sobol_c99.c:28225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_9703ea58babe1d68).

- [`random\lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3076)

  **Call shape [`lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3076):**

  ```lm2
  random\sobol\lmx_sobol_r8_uniform_01(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L26) · [sobol_c99.c:28310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28310)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_0de5ce3d6c26ad63).

- [`random\lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L3026)

  **Call shape [`lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L3026):**

  ```lm2
  random\sobol\lmx_sobol_r8mat_write(input_output_filename input_m input_n input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L28) · [sobol_c99.c:28374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_31fbb99a05d7ccf8).

- [`random\lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L2957)

  **Call shape [`lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L2957):**

  ```lm2
  random\sobol\lmx_sobol_tau_sobol(input_dim_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lmx_sobol.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L30) · [sobol_c99.c:28468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28468)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_336debb95638c716).

<a id="example-capi_e2f2b23ce8df5e52"></a>
### Example: `random\lmx_sobol_i4_bit_hi1`

Find the one-based position of the most significant set bit.

```lm2
Examples:
    usage:
        int: n 1024
        return: int
        run:
            return: random\lmx_sobol_i4_bit_hi1(n)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_base_sobol\Examples\usage\run()
```

The check expects the native result: `11`.

[LMX example](../../docs/core_catalog/bindings/base_sobol.help.lm2#L41) · [LMX test](../../docs/core_catalog/bindings/base_sobol.help.lm2#L53)

Test execution status: `NOT_RUN`.

The source checks cover these cases:

| Arguments | Result |
| --- | --- |
| `1024` | `11` |
| `0` | `0` |

<a id="purpose-entropy"></a>
## Entropy and secure random bytes

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `g`, `r` | Entropy-collector or cryptographic-generator state. |
| `buf`, `bytes`, `random`, `data`, `len`, `size` | Output random bytes or supplied entropy data; lengths are measured in bytes. |
| `f_source`, `p_source`, `threshold` | Entropy-source callback, its data and minimum required byte count. |
| `path` | File used to save/update the generator seed. |

- [`random\crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L77)

  Allocate and initialize the SHA-256 context

  **Call shape [`apr_crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L77):**

  ```lm2
  random\apr\crypto_sha256_new(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_random.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L56) · [apr_random.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2138d1aa91721d2c).

- [`random\random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L25)

  Mix the randomness pools.

  **Call shape [`apr_random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L25):**

  ```lm2
  random\apr\random_add_entropy(input_g input_entropy_ input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_random.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L83) · [apr_random.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4a8a1d1159d364bb).

- [`random\random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L100)

  Mix the randomness pools after forking. Call this in the child after forking to mix the randomness pools. Note that its generally a bad idea to fork a process with a real PRNG in it - better to have the PRNG externally and get the randomness from there. However, if you really must do it, then you should supply all your entropy to all the PRNGs - don't worry, they won't produce the same output. Note that apr_proc_fork() calls this for you, so only weird applications need ever call it themselves.

  **Call shape [`apr_random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L100):**

  ```lm2
  random\apr\random_after_fork(input_proc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_random.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L132) · [apr_random.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2a4868e783cf5acd).

- [`random\random_barrier`](../../docs/core_catalog/bindings/random.lm2#L110)

  Ensures that E bits of conditional entropy are mixed into the PRNG before any further randomness is extracted.

  **Call shape [`apr_random_barrier`](../../docs/core_catalog/bindings/random.lm2#L110):**

  ```lm2
  random\apr\random_barrier(input_g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_random.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L111) · [apr_random.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8359bf13a12286fe).

- [`random\random_init`](../../docs/core_catalog/bindings/random.lm2#L66)

  Initialize a PRNG state

  **Call shape [`apr_random_init`](../../docs/core_catalog/bindings/random.lm2#L66):**

  ```lm2
  random\apr\random_init(input_g input_p input_pool_hash input_key_hash input_prng_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_random.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L65) · [apr_random.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9d1d43dd36251ef3).

- [`random\random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L40)

  Generate cryptographically insecure random bytes.

  **Call shape [`apr_random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L40):**

  ```lm2
  random\apr\random_insecure_bytes(input_g input_random input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_random.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L92) · [apr_random.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_943dbc67fa2274c0).

- [`random\random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L120)

  Return APR_SUCCESS if the PRNG has been seeded with enough data, APR_ENOTENOUGHENTROPY otherwise.

  **Call shape [`apr_random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L120):**

  ```lm2
  random\apr\random_insecure_ready(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_random.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L125) · [apr_random.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7097c4b924104409).

- [`random\random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L48)

  Generate cryptographically secure random bytes.

  **Call shape [`apr_random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L48):**

  ```lm2
  random\apr\random_secure_bytes(input_g input_random input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_random.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L102) · [apr_random.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7326c957fecf2a12).

- [`random\random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L126)

  Return APR_SUCCESS if the cryptographic PRNG has been seeded with enough data, APR_ENOTENOUGHENTROPY otherwise.

  **Call shape [`apr_random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L126):**

  ```lm2
  random\apr\random_secure_ready(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_random.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L118) · [apr_random.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_17be0c1ef0ac75b6).

- [`random\random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L87)

  Allocate and initialize (apr_crypto_sha256_new) a new PRNG state.

  **Call shape [`apr_random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L87):**

  ```lm2
  random\apr\random_standard_new(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_random.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L77) · [apr_random.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f4ea98b6c7ecb778).

- [`random\mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L537)

  Adds an entropy source to poll (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** 0 if successful or MBEDTLS_ERR_ENTROPY_MAX_SOURCES

  **Call shape [`mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L537):**

  ```lm2
  random\mbedtls\mbedtls_entropy_add_source(input_ctx input_f_source input_p_source input_threshold input_strong)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entropy.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L144) · [entropy.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d3d17acfdede26c4).

- [`random\mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L565)

  Free the data in the context

  **Upstream usage excerpt:**

  ```c
  cleanup:
      mbedtls_printf("\n");

      fclose(f);
      mbedtls_ctr_drbg_free(&ctr_drbg);
      mbedtls_entropy_free(&entropy);

      mbedtls_exit(exit_code);
  }
  #endif /* MBEDTLS_CTR_DRBG_C && MBEDTLS_ENTROPY_C */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  **Call shape [`mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L565):**

  ```lm2
  random\mbedtls\mbedtls_entropy_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entropy.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L137) · [entropy.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ec8c19fe5c92e88d).

- [`random\mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L476)

  Retrieve entropy from the accumulator (Maximum length: MBEDTLS_ENTROPY_BLOCK_SIZE) (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** 0 if successful, or MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Call shape [`mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L476):**

  ```lm2
  random\mbedtls\mbedtls_entropy_func(input_data input_output input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entropy.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L175) · [entropy.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_97ebd74f82ebc8e2).

- [`random\mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L549)

  Trigger an extra gather poll for the accumulator (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** 0 if successful, or MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Call shape [`mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L549):**

  ```lm2
  random\mbedtls\mbedtls_entropy_gather(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entropy.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/entropy.c#L246) · [entropy.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_50add35ac93435e8).

- [`random\mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L571)

  Initialize the context

  **Upstream usage excerpt:**

  ```c
  if ((f = fopen(argv[1], "wb+")) == NULL) {
      mbedtls_printf("failed to open '%s' for writing.\n", argv[1]);
      mbedtls_exit(exit_code);
  }

  mbedtls_entropy_init(&entropy);
  ret = mbedtls_ctr_drbg_seed(&ctr_drbg,
                              mbedtls_entropy_func,
                              &entropy,
                              (const unsigned char *) "RANDOM_GEN",
                              10);
  if (ret != 0) {
      mbedtls_printf("failed in mbedtls_ctr_drbg_seed: %d\n", ret);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  **Call shape [`mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L571):**

  ```lm2
  random\mbedtls\mbedtls_entropy_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entropy.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L130) · [entropy.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_966a304ceb121f16).

- [`random\mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L452)

  Checkup routine

  **Result:** 0 if successful, or 1 if a test failed

  **Call shape [`mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L452):**

  ```lm2
  random\mbedtls\mbedtls_entropy_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entropy.c:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/entropy.c#L598) · [entropy.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_568c5855cf473421).

- [`random\mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L459)

  Checkup routine

  **Result:** 0 if successful, or 1 if a test failed

  **Call shape [`mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L459):**

  ```lm2
  random\mbedtls\mbedtls_entropy_source_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entropy.c:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/entropy.c#L539) · [entropy.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_579e218801dfb961).

- [`random\mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L515)

  Add data to the accumulator manually (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** 0 if successful

  **Call shape [`mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L515):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_manual(input_ctx input_data input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entropy.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L188) · [entropy.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_089ed8b52c65daa4).

- [`random\mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L556)

  Trigger an update of the seed file in NV by using the current entropy pool.

  **Result:** 0 if successful

  **Call shape [`mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L556):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_nv_seed(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entropy.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L202) · [entropy.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0a373dd05bf750d8).

- [`random\mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L491)

  Read and update a seed file. Seed is added to this instance. No more than MBEDTLS_ENTROPY_MAX_SEED_SIZE bytes are read from the seed file. The rest is ignored.

  **Result:** 0 if successful,
  MBEDTLS_ERR_ENTROPY_FILE_IO_ERROR on file error,
  MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Call shape [`mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L491):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_seed_file(input_ctx input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entropy.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L226) · [entropy.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_12f632056d46028a).

- [`random\mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L499)

  Write a seed file

  **Result:** 0 if successful,
  MBEDTLS_ERR_ENTROPY_FILE_IO_ERROR on file error, or
  MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Call shape [`mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L499):**

  ```lm2
  random\mbedtls\mbedtls_entropy_write_seed_file(input_ctx input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [entropy.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L214) · [entropy.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e23c84f9aa8139a6).

- [`random\randombytes`](../../docs/core_catalog/bindings/random.lm2#L355)

  -- NaCl compatibility interface --

  **Call shape [`randombytes`](../../docs/core_catalog/bindings/random.lm2#L355):**

  ```lm2
  random\libsodium\randombytes(input_buf input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [randombytes.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L62) · [randombytes.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7b510d3d3aada5a0).

- [`random\randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L366)

  **Call shape [`randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L366):**

  ```lm2
  random\libsodium\randombytes_buf(input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [randombytes.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_74b85365313baa3d).

- [`random\randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L379)

  **Call shape [`randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L379):**

  ```lm2
  random\libsodium\randombytes_buf_deterministic(input_buf input_size input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [randombytes.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fc17fa4684b3cc68).

- [`random\randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L404)

  **Call shape [`randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L404):**

  ```lm2
  random\libsodium\randombytes_close()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [randombytes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b7ffeccd4b7a8b99).

- [`random\randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L388)

  **Call shape [`randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L388):**

  ```lm2
  random\libsodium\randombytes_implementation_name()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [randombytes.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cb11e2acdde2aa59).

- [`random\randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L396)

  **Call shape [`randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L396):**

  ```lm2
  random\libsodium\randombytes_random()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [randombytes.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7bc7907883e6a844).

- [`random\randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L412)

  **Call shape [`randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L412):**

  ```lm2
  random\libsodium\randombytes_seedbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [randombytes.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f32bb24173b1fc87).

- [`random\randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L333)

  **Call shape [`randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L333):**

  ```lm2
  random\libsodium\randombytes_set_implementation(input_impl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [randombytes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f6d31744785b325a).

- [`random\randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L419)

  **Call shape [`randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L419):**

  ```lm2
  random\libsodium\randombytes_stir()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [randombytes.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_48a83c6137a1c246).

- [`random\randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L343)

  **Call shape [`randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L343):**

  ```lm2
  random\libsodium\randombytes_uniform(input_upper_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [randombytes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3e4b0ab1000ae1ad).

<a id="purpose-state"></a>
## State transformations

These operations transform a generator's state encoding or output word. A pure output transformation takes a state value and returns a number; separate step operations advance the generator.


<a id="family-pcg-mcg-3"></a>
### PCG: multiplicative generator

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L687)

  **Call shape [`pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L687):**

  ```lm2
  random\pcg_c\pcg_mcg_128_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:618](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L618)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2ea24c83e6ecc7c5).

- [`random\pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L772)

  **Call shape [`pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L772):**

  ```lm2
  random\pcg_c\pcg_mcg_16_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:468](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_cf7c92c6cc9c9138).

- [`random\pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L854)

  **Call shape [`pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L854):**

  ```lm2
  random\pcg_c\pcg_mcg_32_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:516](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d590edc412813fd1).

- [`random\pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L963)

  **Call shape [`pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L963):**

  ```lm2
  random\pcg_c\pcg_mcg_64_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:564](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L564)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_af098140c81eb9d2).

- [`random\pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L993)

  **Call shape [`pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L993):**

  ```lm2
  random\pcg_c\pcg_mcg_8_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:421](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f45dd730f271d06a).

<a id="family-pcg-single-3"></a>
### PCG: shared stream parameter

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L692)

  **Call shape [`pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L692):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:601](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L601)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_271d42e3b592bafb).

- [`random\pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L777)

  **Call shape [`pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L777):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:456](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0560a6c6972facd6).

- [`random\pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L859)

  **Call shape [`pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L859):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:504](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_40441bda36c931a8).

- [`random\pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L968)

  **Call shape [`pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L968):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:552](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9aab5cfec310b5c3).

- [`random\pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L1000)

  Functions to advance the underlying LCG, one version for each size and each style. These functions are considered semi-private. There is rarely a good reason to call them directly.

  **Call shape [`pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L1000):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:404](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L404) · [pcg_variants.h:409](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6f62801bec8a7cc0).

<a id="family-pcg-common-3"></a>
### PCG: shared transformations

| Arguments | Meaning and use |
| --- | --- |
| `state` | Numeric state transformed by the PCG output function; it is passed by value. |
| `value`, `rot` | Bit word and rotation count. |

- [`random\pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1248)

  **Call shape [`pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1248):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_128_64(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:225](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_18c52caf12dae04a).

- [`random\pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L1299)

  RXS M

  **Call shape [`pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L1299):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_16_8(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:206](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L206) · [pcg_variants.h:208](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_91cf6ca547688e22).

- [`random\pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L1355)

  **Call shape [`pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L1355):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_32_16(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:213](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7100709028e7f878).

- [`random\pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L1433)

  **Call shape [`pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L1433):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_64_32(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:218](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c37a96102b2e7d45).

- [`random\pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1219)

  **Call shape [`pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1219):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_128_128(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:196](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_76431fc0c0fa7b9e).

- [`random\pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L1273)

  **Call shape [`pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L1273):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_16_16(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:176](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9ededd30c47967fe).

- [`random\pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L1330)

  **Call shape [`pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L1330):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_32_32(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:182](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_29228789d5154372).

- [`random\pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L1402)

  **Call shape [`pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L1402):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_64_64(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:188](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f3bd9cf6d602ee7f).

- [`random\pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L1460)

  RXS M XS

  **Call shape [`pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L1460):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_8_8(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:168](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L168) · [pcg_variants.h:170](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_cbf4b3b1f4a1a21c).

- [`random\pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1253)

  **Call shape [`pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1253):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_128_64(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:162](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_626247e930ffe1e3).

- [`random\pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L1305)

  XSH RR

  **Call shape [`pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L1305):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_16_8(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:144](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L144) · [pcg_variants.h:146](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8b03f2d50c489aff).

- [`random\pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L1360)

  **Call shape [`pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L1360):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_32_16(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:151](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3db0da1708211245).

- [`random\pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L1438)

  **Call shape [`pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L1438):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_64_32(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:156](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_08b3bd63c21be8b8).

- [`random\pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1258)

  **Call shape [`pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1258):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_128_64(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:138](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_939e7300341cad1b).

- [`random\pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L1311)

  XSH RS

  **Call shape [`pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L1311):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_16_8(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:119](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L119) · [pcg_variants.h:121](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_da6e315c62fef63b).

- [`random\pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L1365)

  **Call shape [`pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L1365):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_32_16(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:126](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_defddfcd18dc2c4f).

- [`random\pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L1443)

  **Call shape [`pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L1443):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_64_32(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:131](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_db76e632941d62d6).

- [`random\pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1263)

  **Call shape [`pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1263):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_128_64(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:243](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e2eb4f9fe839ea5a).

- [`random\pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L1449)

  XSL RR (only defined for >= 64 bits)

  **Call shape [`pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L1449):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_64_32(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:234](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L234) · [pcg_variants.h:236](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_465cc051c3a7faf9).

- [`random\pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1224)

  **Call shape [`pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1224):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_rr_128_128(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:264](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_df650bdff5ac8312).

- [`random\pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L1408)

  XSL RR RR (only defined for >= 64 bits)

  **Call shape [`pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L1408):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_rr_64_64(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:250](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L250) · [pcg_variants.h:252](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_26d668aa85cf7482).

- [`random\pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L2389)

  **Call shape [`pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L2389):**

  ```lm2
  random\pcg_c\pcg_rotr_128(input_value input_rot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:109](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9c57dc7331564dea).

- [`random\pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L2401)

  **Call shape [`pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L2401):**

  ```lm2
  random\pcg_c\pcg_rotr_16(input_value input_rot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:76](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_62d6371796764174).

- [`random\pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L2413)

  **Call shape [`pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L2413):**

  ```lm2
  random\pcg_c\pcg_rotr_32(input_value input_rot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:86](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4f29a9cd2f2ca546).

- [`random\pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L2425)

  **Call shape [`pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L2425):**

  ```lm2
  random\pcg_c\pcg_rotr_64(input_value input_rot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:96](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7249e14e362ba561).

- [`random\pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L2438)

  Rotate helper functions.

  **Call shape [`pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L2438):**

  ```lm2
  random\pcg_c\pcg_rotr_8(input_value input_rot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:58](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L58) · [pcg_variants.h:62](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4f1b77aa4f1093d9).

<a id="example-capi_29228789d5154372"></a>
#### Call template: `random\pcg_output_rxs_m_xs_32_32`

Apply the pinned 32-bit RXS-M-XS output permutation to the fixed state 42.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.uint32_t: state
        return: c.uint32_t
        run:
            return: random\pcg_output_rxs_m_xs_32_32(state)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `state` | `42` — The uint32_t input state for the output permutation; this function does not mutate a generator. |

The check expects the native result: `2522215345`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2#L59)

Test execution status: `NOT_RUN`.

<a id="family-pcg-selected-3"></a>
### PCG: selected stream

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1052)

  **Call shape [`pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1052):**

  ```lm2
  random\pcg_c\pcg_setseq_128_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:650](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L650)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_386edb8b2808683a).

- [`random\pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1089)

  **Call shape [`pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1089):**

  ```lm2
  random\pcg_c\pcg_setseq_16_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:492](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2dbdcb9375b0cf96).

- [`random\pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L1126)

  **Call shape [`pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L1126):**

  ```lm2
  random\pcg_c\pcg_setseq_32_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:540](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3c8105777190659a).

- [`random\pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L1173)

  **Call shape [`pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L1173):**

  ```lm2
  random\pcg_c\pcg_setseq_64_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:588](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e232ab3a1ce16dd6).

- [`random\pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L1191)

  **Call shape [`pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L1191):**

  ```lm2
  random\pcg_c\pcg_setseq_8_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:444](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ef957a575cb0001c).

<a id="family-pcg-unique-3"></a>
### PCG: per-instance stream

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L697)

  **Call shape [`pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L697):**

  ```lm2
  random\pcg_c\pcg_unique_128_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:633](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L633)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c2fffa71ec2e9b86).

- [`random\pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L782)

  **Call shape [`pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L782):**

  ```lm2
  random\pcg_c\pcg_unique_16_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:479](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6a256a82f3f2c9d2).

- [`random\pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L864)

  **Call shape [`pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L864):**

  ```lm2
  random\pcg_c\pcg_unique_32_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:527](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f3043c8df4332114).

- [`random\pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L973)

  **Call shape [`pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L973):**

  ```lm2
  random\pcg_c\pcg_unique_64_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:575](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_231b7725c74f1aaf).

- [`random\pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L1005)

  **Call shape [`pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L1005):**

  ```lm2
  random\pcg_c\pcg_unique_8_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:432](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_582a1125e29160ce).

[All operator groups](../operators.en.md)
