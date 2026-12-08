# Random numbers

Random numbers — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol and xoshiro / xoroshiro libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `random`.

Prepare generator state and an initial value for a reproducible sequence. Each step advances the state; jump operations move it forward by a specified large interval. Cryptographic bytes and Sobol sequences use separate interfaces.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L475) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L612) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Sobol | [Help](../../docs/core_catalog/bindings/base_sobol.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L3227) | Sobol sequence generation and integer helpers under the collection namespace. |
| xoshiro / xoroshiro | [Help](../../docs/core_catalog/bindings/base_xoshiro.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L3454) | Caller-owned pseudorandom state with deterministic stepping and jump operations. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L280) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L315) | Memory, strings, containers, files and system services. |
| PCG | [Help](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L782) | PCG provides reproducible state-based generators and explicit output permutations; deterministic test inputs do not depend on a clock or global seed. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L13) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L207) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L3102) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`random\srand`](../../docs/core_catalog/bindings/random.lm2#L3152)

  Seeds the pseudo-random number generator.

  **Call shape [`SDL_srand`](../../docs/core_catalog/bindings/random.lm2#L3152):**

  ```lm2
  random\sdl\srand(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_random.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-28)

  Source: [SDL_stdinc.h:4284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4284) · [SDL_stdinc.h:4302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4302)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67a88708949a8190).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_srand](https://wiki.libsdl.org/SDL3/SDL_srand) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\gb\random_init`](../../docs/core_catalog/bindings/random.lm2#L437)

  Generates from numerous sources to produce a decent pseudo-random seed

  **Call shape [`gb_random_init`](../../docs/core_catalog/bindings/random.lm2#L437):**

  ```lm2
  random\gb\random_init(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:8851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8851)

  Source: [gb.h:2135](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2135) · [gb.h:2136](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2136)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f6763c5bd52734f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2136)

- [`random\lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L306)

  **Call shape [`lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L306):**

  ```lm2
  random\ea_libc\lmx_ea_srand(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rand.c:90 (srand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=en#line-90)

  Source: [lmx_ea_libc.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_477788641df03cf1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`random\lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L3485)

  Seed before first use; SplitMix64 expands any 64-bit seed to a valid state.

  **Call shape [`lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L3485):**

  ```lm2
  random\xoshiro\lmx_rng_seed(input_rng input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scientific_rng.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-228)

  Source: [lmx_rng.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L9) · [lmx_rng.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L10)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_57e95fda36331ea3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

- [`random\pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L2672)

  **Call shape [`pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L2672):**

  ```lm2
  random\pcg_c\pcg32_srandom(input_seed input_seq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcg-global-32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-45)

  Source: [pcg_variants.h:2496](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2496)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_5971cc980d84298c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg32_srandom](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2496)

- [`random\pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1788)

  **Call shape [`pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1788):**

  ```lm2
  random\pcg_c\pcg64_srandom(input_seed input_seq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2502](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2502)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f92079e77ad6691a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg64_srandom](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2502)

- [`random\pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L854)

  **Call shape [`pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L854):**

  ```lm2
  random\pcg_c\pcg_mcg_128_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-812)

  Source: [pcg_variants.h:812](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L812)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_485f42077a7dbeab).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L812)

- [`random\pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L994)

  **Call shape [`pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L994):**

  ```lm2
  random\pcg_c\pcg_mcg_16_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-710)

  Source: [pcg_variants.h:710](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L710)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_fb07d877f4d21bae).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L710)

- [`random\pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1176)

  **Call shape [`pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1176):**

  ```lm2
  random\pcg_c\pcg_mcg_32_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-743)

  Source: [pcg_variants.h:743](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L743)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ddf27cf90bccb526).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L743)

- [`random\pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1328)

  **Call shape [`pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1328):**

  ```lm2
  random\pcg_c\pcg_mcg_64_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-776)

  Source: [pcg_variants.h:776](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L776)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a5e7d24f6efa6373).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L776)

- [`random\pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1384)

  **Call shape [`pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1384):**

  ```lm2
  random\pcg_c\pcg_mcg_8_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-678)

  Source: [pcg_variants.h:678](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L678)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a56651c32f65409a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_8_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L678)

- [`random\pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L860)

  **Call shape [`pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L860):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-801)

  Source: [pcg_variants.h:801](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L801)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ee8ebedc76a2be7b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L801)

- [`random\pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1000)

  **Call shape [`pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1000):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-701)

  Source: [pcg_variants.h:701](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L701)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_75e3764763cf19fa).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L701)

- [`random\pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1182)

  **Call shape [`pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1182):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-734)

  Source: [pcg_variants.h:734](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L734)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6399f7e6ea7875bd).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L734)

- [`random\pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1334)

  **Call shape [`pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1334):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-767)

  Source: [pcg_variants.h:767](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L767)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e769c4bdb43fd285).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L767)

- [`random\pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1392)

  Functions to seed the RNG state, one version for each size and each style. Unlike the step functions, regular users can and should call these functions.

  **Call shape [`pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1392):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-670)

  Source: [pcg_variants.h:665](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L665) · [pcg_variants.h:670](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L670)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_93920cefc66320a8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_8_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L670)

- [`random\pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1439)

  **Call shape [`pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1439):**

  ```lm2
  random\pcg_c\pcg_setseq_128_srandom_r(input_rng input_initstate input_initseq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-830)

  Source: [pcg_variants.h:830](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L830)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4345d1718715cb60).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L830)

- [`random\pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1504)

  **Call shape [`pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1504):**

  ```lm2
  random\pcg_c\pcg_setseq_16_srandom_r(input_rng input_initstate input_initseq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-724)

  Source: [pcg_variants.h:724](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L724)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9666adc5c84cba8f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L724)

- [`random\pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1587)

  **Call shape [`pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1587):**

  ```lm2
  random\pcg_c\pcg_setseq_32_srandom_r(input_rng input_initstate input_initseq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-757)

  Source: [pcg_variants.h:757](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L757)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f18e28abf138b9db).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L757)

- [`random\pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1658)

  **Call shape [`pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1658):**

  ```lm2
  random\pcg_c\pcg_setseq_64_srandom_r(input_rng input_initstate input_initseq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-790)

  Source: [pcg_variants.h:790](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L790)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_46c6b8f65765acb1).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L790)

- [`random\pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1693)

  **Call shape [`pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1693):**

  ```lm2
  random\pcg_c\pcg_setseq_8_srandom_r(input_rng input_initstate input_initseq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-691)

  Source: [pcg_variants.h:691](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L691)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d93c106b0cf1558c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_8_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L691)

- [`random\pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L866)

  **Call shape [`pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L866):**

  ```lm2
  random\pcg_c\pcg_unique_128_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-819)

  Source: [pcg_variants.h:819](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L819)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7f19bad2b739a529).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L819)

- [`random\pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1006)

  **Call shape [`pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1006):**

  ```lm2
  random\pcg_c\pcg_unique_16_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-715)

  Source: [pcg_variants.h:715](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L715)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_73398861602c3366).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L715)

- [`random\pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1188)

  **Call shape [`pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1188):**

  ```lm2
  random\pcg_c\pcg_unique_32_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-748)

  Source: [pcg_variants.h:748](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L748)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2f9e73c4eb0ba821).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L748)

- [`random\pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1340)

  **Call shape [`pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1340):**

  ```lm2
  random\pcg_c\pcg_unique_64_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-781)

  Source: [pcg_variants.h:781](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L781)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2701047ef2719977).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L781)

- [`random\pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1398)

  **Call shape [`pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1398):**

  ```lm2
  random\pcg_c\pcg_unique_8_srandom_r(input_rng input_initstate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-683)

  Source: [pcg_variants.h:683](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L683)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_64d9de1ae5a3d874).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_8_srandom_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L683)

<a id="purpose-generation"></a>
## Value generation


<a id="family-random-common"></a>
### Generating numbers and identifiers

| Arguments | Meaning and use |
| --- | --- |
| `state`, `r`, `rng` | Mutable generator state; each call advances its sequence. |
| `n` | In `SDL_rand`/`SDL_rand_r`, exclusive upper bound: result is from 0 to n−1. |
| `uuid`, `buffer`, `uuid_str` | UUID to generate/parse, output text buffer or input UUID string. |

- [`random\rand`](../../docs/core_catalog/bindings/random.lm2#L3122)

  Generate a pseudo-random number less than n for positive n

  **Result:** a random value in the range of [0 .. n-1].

  **Call shape [`SDL_rand`](../../docs/core_catalog/bindings/random.lm2#L3122):**

  ```lm2
  random\sdl\rand(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_random.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-37)

  Source: [SDL_stdinc.h:4304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4304) · [SDL_stdinc.h:4336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4336)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76264f2094f6e424).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_rand](https://wiki.libsdl.org/SDL3/SDL_rand) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\rand_bits`](../../docs/core_catalog/bindings/random.lm2#L3177)

  Generate 32 pseudo-random bits.

  **Result:** a random value in the range of [0-SDL_MAX_UINT32].

  **Call shape [`SDL_rand_bits`](../../docs/core_catalog/bindings/random.lm2#L3177):**

  ```lm2
  random\sdl\rand_bits()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_random.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-55)

  Source: [SDL_stdinc.h:4361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4361) · [SDL_stdinc.h:4382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4382)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d0eed45122ffbd8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_rand_bits](https://wiki.libsdl.org/SDL3/SDL_rand_bits) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L3199)

  Generate 32 pseudo-random bits.

  **Result:** a random value in the range of [0-SDL_MAX_UINT32].

  **Call shape [`SDL_rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L3199):**

  ```lm2
  random\sdl\rand_bits_r(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_random.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-64)

  Source: [SDL_stdinc.h:4446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4446) · [SDL_stdinc.h:4469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4469)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8fb16c0c8b340b66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_rand_bits_r](https://wiki.libsdl.org/SDL3/SDL_rand_bits_r) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\rand_r`](../../docs/core_catalog/bindings/random.lm2#L3166)

  Generate a pseudo-random number less than n for positive n

  **Result:** a random value in the range of [0 .. n-1].

  **Call shape [`SDL_rand_r`](../../docs/core_catalog/bindings/random.lm2#L3166):**

  ```lm2
  random\sdl\rand_r(input_state input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_random.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-91)

  Source: [SDL_stdinc.h:4384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4384) · [SDL_stdinc.h:4417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4417)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_544f262ba894999e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_rand_r](https://wiki.libsdl.org/SDL3/SDL_rand_r) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\uuid_format`](../../docs/core_catalog/bindings/random.lm2#L261)

  Format a UUID into a string, following the standard format

  **Call shape [`apr_uuid_format`](../../docs/core_catalog/bindings/random.lm2#L261):**

  ```lm2
  random\apr_util\uuid_format(input_buffer input_uuid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [uuid.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=en#line-25)

  Source: [apr_uuid.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L55) · [apr_uuid.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_fbe994e41d96a8ff).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`random\uuid_get`](../../docs/core_catalog/bindings/random.lm2#L271)

  Generate and return a (new) UUID

  **Call shape [`apr_uuid_get`](../../docs/core_catalog/bindings/random.lm2#L271):**

  ```lm2
  random\apr_util\uuid_get(input_uuid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [getuuid.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fgetuuid.c&lang=en#line-175)

  Source: [apr_uuid.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L49) · [apr_uuid.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_87c7ce6e046291dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`random\uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L248)

  Parse a standard-format string into a UUID

  **Call shape [`apr_uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L248):**

  ```lm2
  random\apr_util\uuid_parse(input_uuid input_uuid_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [uuid.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=en#line-94)

  Source: [apr_uuid.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L64) · [apr_uuid.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_34b97f96923644e7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`random\random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L405)

  **Call shape [`gb_random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L405):**

  ```lm2
  random\gb\random_gen_isize(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:8906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8906)

  Source: [gb.h:2140](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2140)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_bb1d9da401702747).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_gen_isize](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2140)

- [`random\random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L414)

  **Call shape [`gb_random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L414):**

  ```lm2
  random\gb\random_gen_u32(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:8875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8875)

  Source: [gb.h:2137](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2137)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1540cbcf7135fecc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_gen_u32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2137)

- [`random\random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L419)

  **Call shape [`gb_random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L419):**

  ```lm2
  random\gb\random_gen_u32_unique(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:8890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8890)

  Source: [gb.h:2138](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2138)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_dabe801b69efbeef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_gen_u32_unique](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2138)

- [`random\random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L428)

  **Call shape [`gb_random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L428):**

  ```lm2
  random\gb\random_gen_u64(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:8901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8901)

  Source: [gb.h:2139](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2139)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_078870cb0b0e5d2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_gen_u64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2139)

- [`random\lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L287)

  **Call shape [`lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L287):**

  ```lm2
  random\ea_libc\lmx_ea_rand()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [rand.c:85 (rand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=en#line-85)

  Source: [lmx_ea_libc.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_8a0f7e5dfb168d21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`random\lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L297)

  **Call shape [`lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L297):**

  ```lm2
  random\ea_libc\lmx_ea_rand_r(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [rand.c:76 (rand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=en#line-76)

  Source: [lmx_ea_libc.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_7f214dd7071225bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`random\lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L3525)

  **Call shape [`lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L3525):**

  ```lm2
  random\xoshiro\lmx_rng_next(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scientific_rng.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-38)

  Source: [lmx_rng.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_7976a554554eb93e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

<a id="example-capi_7976a554554eb93e"></a>
#### Call template: `random\lmx_rng_next`

Advance the fixed state [1, 2, 3, 4] once and verify its first output.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @random\xoshiro\lmx_rng: rng
        return: uint64_t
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

[LMX example](../../docs/core_catalog/bindings/base_xoshiro.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/base_xoshiro.help.lm2#L60)

Test execution status: `NOT_RUN`.

<a id="family-pcg-common"></a>
### PCG: shared transformations

There are no arguments: `pcg32_random` and `pcg64_random` return the next 32- or 64-bit value from the shared generator and advance its state.

- [`random\pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L1751)

  **Call shape [`pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L1751):**

  ```lm2
  random\pcg_c\pcg32_random()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [pcg-global-32.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-35)

  Source: [pcg_variants.h:2494](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2494)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6cacf3f78955b313).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg32_random](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2494)

- [`random\pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L1759)

  **Call shape [`pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L1759):**

  ```lm2
  random\pcg_c\pcg64_random()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [pcg_variants.h:2500](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2500)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8a8c907238750d0e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg64_random](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2500)

<a id="family-pcg-mcg"></a>
### PCG: multiplicative generator

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1875)

  **Call shape [`pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1875):**

  ```lm2
  random\pcg_c\pcg_mcg_128_rxs_m_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2061)

  Source: [pcg_variants.h:2061](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2061)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_77d9402eeed530c2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_rxs_m_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2061)

- [`random\pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1880)

  **Call shape [`pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1880):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1472)

  Source: [pcg_variants.h:1472](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1472)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0aa19787a855ab51).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_xsh_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1472)

- [`random\pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1885)

  **Call shape [`pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1885):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1161)

  Source: [pcg_variants.h:1161](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1161)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2d7001d0e0bceea0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_xsh_rs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1161)

- [`random\pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1890)

  **Call shape [`pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1890):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsl_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2225)

  Source: [pcg_variants.h:2225](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2225)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0898f8b101e7f21f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_xsl_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2225)

- [`random\pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1972)

  **Call shape [`pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1972):**

  ```lm2
  random\pcg_c\pcg_mcg_16_rxs_m_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2006)

  Source: [pcg_variants.h:2006](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2006)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4a0d30f716c037cc).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_rxs_m_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2006)

- [`random\pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1977)

  **Call shape [`pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1977):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rr_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1417)

  Source: [pcg_variants.h:1417](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1417)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_abea6e4544cb03d8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_xsh_rr_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1417)

- [`random\pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1982)

  **Call shape [`pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1982):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rs_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1106)

  Source: [pcg_variants.h:1106](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1106)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_533d0776b7e6f1a2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_xsh_rs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1106)

- [`random\pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2043)

  **Call shape [`pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2043):**

  ```lm2
  random\pcg_c\pcg_mcg_32_rxs_m_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2024)

  Source: [pcg_variants.h:2024](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2024)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0ca0c5a6a34aeb81).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_rxs_m_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2024)

- [`random\pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2048)

  **Call shape [`pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2048):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rr_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1435)

  Source: [pcg_variants.h:1435](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1435)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_277c72e356ecdca0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_xsh_rr_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1435)

- [`random\pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2053)

  **Call shape [`pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2053):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1124)

  Source: [pcg_variants.h:1124](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1124)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8e0a5d2e735bb2ae).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_xsh_rs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1124)

- [`random\pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2125)

  **Call shape [`pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2125):**

  ```lm2
  random\pcg_c\pcg_mcg_64_rxs_m_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2042)

  Source: [pcg_variants.h:2042](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2042)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4eabf1e7d5578f80).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_rxs_m_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2042)

- [`random\pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2130)

  **Call shape [`pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2130):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1453)

  Source: [pcg_variants.h:1453](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1453)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0af115dece32ab23).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_xsh_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1453)

- [`random\pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2135)

  **Call shape [`pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2135):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1142)

  Source: [pcg_variants.h:1142](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1142)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c16a08d7e41b3471).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_xsh_rs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1142)

- [`random\pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2140)

  **Call shape [`pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2140):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsl_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2206)

  Source: [pcg_variants.h:2206](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2206)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2848bb94cae716e0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_xsl_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2206)

<a id="family-pcg-single"></a>
### PCG: shared stream parameter

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1895)

  **Call shape [`pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1895):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1831)

  Source: [pcg_variants.h:1831](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1831)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f2900f5154f6f48d).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_rxs_m_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1831)

- [`random\pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1851)

  **Call shape [`pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1851):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1572)

  Source: [pcg_variants.h:1572](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1572)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9e567e940e19edf3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_rxs_m_xs_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1572)

- [`random\pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1900)

  **Call shape [`pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1900):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1238)

  Source: [pcg_variants.h:1238](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1238)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b6bec9dc7cf062b1).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsh_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1238)

- [`random\pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1905)

  **Call shape [`pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1905):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-927)

  Source: [pcg_variants.h:927](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L927)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2fb1a8894ec065ae).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsh_rs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L927)

- [`random\pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1910)

  **Call shape [`pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1910):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2102)

  Source: [pcg_variants.h:2102](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2102)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_fde3e0f255b24e15).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsl_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2102)

- [`random\pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1856)

  **Call shape [`pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1856):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2267)

  Source: [pcg_variants.h:2267](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2267)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_de869eca00a8218c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsl_rr_rr_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2267)

- [`random\pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1988)

  Generation functions for RXS M

  **Call shape [`pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1988):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1776)

  Source: [pcg_variants.h:1774](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1774) · [pcg_variants.h:1776](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1776)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_501cd816b56f49a3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_rxs_m_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1776)

- [`random\pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1958)

  **Call shape [`pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1958):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1514)

  Source: [pcg_variants.h:1514](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1514)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_69c1e0ffad3a33d4).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_rxs_m_xs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1514)

- [`random\pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1994)

  Generation functions for XSH RR

  **Call shape [`pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1994):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rr_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1183)

  Source: [pcg_variants.h:1181](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1181) · [pcg_variants.h:1183](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1183)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2c3feb7e0607a66a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_xsh_rr_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1183)

- [`random\pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2000)

  Generation functions for XSH RS

  **Call shape [`pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2000):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rs_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-872)

  Source: [pcg_variants.h:870](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L870) · [pcg_variants.h:872](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L872)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_fd3bdc617da22ae2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_xsh_rs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L872)

- [`random\pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2058)

  **Call shape [`pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2058):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1794)

  Source: [pcg_variants.h:1794](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1794)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_bde30eabd2d27980).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_rxs_m_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1794)

- [`random\pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2092)

  **Call shape [`pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2092):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1533)

  Source: [pcg_variants.h:1533](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1533)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_71be1db371407af7).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_rxs_m_xs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1533)

- [`random\pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2063)

  **Call shape [`pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2063):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rr_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1201)

  Source: [pcg_variants.h:1201](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1201)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ecbe551e0259cbd6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_xsh_rr_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1201)

- [`random\pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2068)

  **Call shape [`pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2068):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-890)

  Source: [pcg_variants.h:890](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L890)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_764b87aac1d83311).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_xsh_rs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L890)

- [`random\pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2145)

  **Call shape [`pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2145):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1812)

  Source: [pcg_variants.h:1812](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1812)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9847527ac1a0e84e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_rxs_m_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1812)

- [`random\pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2190)

  **Call shape [`pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2190):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1552)

  Source: [pcg_variants.h:1552](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1552)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ea996d9a1817be5d).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_rxs_m_xs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1552)

- [`random\pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2150)

  **Call shape [`pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2150):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1219)

  Source: [pcg_variants.h:1219](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1219)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a77e639a6f13317a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsh_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1219)

- [`random\pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2155)

  **Call shape [`pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2155):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-908)

  Source: [pcg_variants.h:908](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L908)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0da45422c6fc092c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsh_rs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L908)

- [`random\pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2161)

  Generation functions for XSL RR (only defined for "large" types)

  **Call shape [`pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2161):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2083)

  Source: [pcg_variants.h:2081](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2081) · [pcg_variants.h:2083](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2083)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0f87796dc209ed7c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsl_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2083)

- [`random\pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2196)

  Generation functions for XSL RR RR (only defined for "large" types)

  **Call shape [`pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2196):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2247)

  Source: [pcg_variants.h:2245](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2245) · [pcg_variants.h:2247](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2247)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_77a2737c374e2d80).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsl_rr_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2247)

- [`random\pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2236)

  Generation functions for RXS M XS (no MCG versions because they don't make sense when you want to use the entire state)

  **Call shape [`pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2236):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1496)

  Source: [pcg_variants.h:1492](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1492) · [pcg_variants.h:1496](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1496)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b2c1e9fde94e9d79).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_8_rxs_m_xs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1496)

<a id="family-pcg-selected"></a>
### PCG: selected stream

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2280)

  **Call shape [`pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2280):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1985)

  Source: [pcg_variants.h:1985](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1985)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1e3ad047327b06f9).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_rxs_m_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1985)

- [`random\pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2266)

  **Call shape [`pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2266):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_xs_128_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1753)

  Source: [pcg_variants.h:1753](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1753)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d6593826ea017c60).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_rxs_m_xs_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1753)

- [`random\pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2285)

  **Call shape [`pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2285):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1396)

  Source: [pcg_variants.h:1396](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1396)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d9da785e03a8d3d0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsh_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1396)

- [`random\pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2290)

  **Call shape [`pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2290):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1085)

  Source: [pcg_variants.h:1085](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1085)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7bb626169480575f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsh_rs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1085)

- [`random\pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2295)

  **Call shape [`pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2295):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2185)

  Source: [pcg_variants.h:2185](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2185)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c7a03c1ec5b081a6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsl_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2185)

- [`random\pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2271)

  **Call shape [`pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2271):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2351)

  Source: [pcg_variants.h:2351](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2351)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1ce9daa6b8d090b5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsl_rr_rr_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2351)

- [`random\pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2322)

  **Call shape [`pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2322):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1926)

  Source: [pcg_variants.h:1926](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1926)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_db8d67e833c630e5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_rxs_m_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1926)

- [`random\pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2313)

  **Call shape [`pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2313):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_xs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1692)

  Source: [pcg_variants.h:1692](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1692)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9917aa21848abd92).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_rxs_m_xs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1692)

- [`random\pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2327)

  **Call shape [`pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2327):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rr_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1335)

  Source: [pcg_variants.h:1335](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1335)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_36c6e3955e48cd84).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_xsh_rr_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1335)

- [`random\pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2332)

  **Call shape [`pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2332):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rs_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1024)

  Source: [pcg_variants.h:1024](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1024)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_828aa695ecd56059).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_xsh_rs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1024)

- [`random\pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2350)

  **Call shape [`pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2350):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1945)

  Source: [pcg_variants.h:1945](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1945)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1aae5abebec41f39).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_rxs_m_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1945)

- [`random\pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2369)

  **Call shape [`pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2369):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_xs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1712)

  Source: [pcg_variants.h:1712](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1712)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f8b5b23420d6496a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_rxs_m_xs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1712)

- [`random\pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2355)

  **Call shape [`pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2355):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rr_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1355)

  Source: [pcg_variants.h:1355](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1355)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_be263e99412a18e7).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_xsh_rr_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1355)

- [`random\pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2360)

  **Call shape [`pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2360):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1044)

  Source: [pcg_variants.h:1044](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1044)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9758ef78d9119c61).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_xsh_rs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1044)

- [`random\pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2387)

  **Call shape [`pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2387):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1964)

  Source: [pcg_variants.h:1964](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1964)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1e892625cefd4c06).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_rxs_m_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1964)

- [`random\pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2411)

  **Call shape [`pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2411):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_xs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1732)

  Source: [pcg_variants.h:1732](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1732)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0f124a7d240347c6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_rxs_m_xs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1732)

- [`random\pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2392)

  **Call shape [`pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2392):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1375)

  Source: [pcg_variants.h:1375](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1375)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7f3ece29f5af3379).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsh_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1375)

- [`random\pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2397)

  **Call shape [`pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2397):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1064)

  Source: [pcg_variants.h:1064](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1064)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_42ab6e6f1c355ff0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsh_rs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1064)

- [`random\pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2402)

  **Call shape [`pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2402):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2164)

  Source: [pcg_variants.h:2164](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2164)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_29ca632a6853e939).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsl_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2164)

- [`random\pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2416)

  **Call shape [`pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2416):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2330)

  Source: [pcg_variants.h:2330](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2330)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_598626ceda32126a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsl_rr_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2330)

- [`random\pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2434)

  **Call shape [`pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2434):**

  ```lm2
  random\pcg_c\pcg_setseq_8_rxs_m_xs_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1672)

  Source: [pcg_variants.h:1672](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1672)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8e1987c97a9fcb15).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_8_rxs_m_xs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1672)

<a id="family-pcg-unique"></a>
### PCG: per-instance stream

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1915)

  **Call shape [`pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1915):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1906)

  Source: [pcg_variants.h:1906](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1906)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ace26f722be6be78).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_rxs_m_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1906)

- [`random\pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1861)

  **Call shape [`pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1861):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_xs_128_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1651)

  Source: [pcg_variants.h:1651](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1651)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_687725c376c067dd).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_rxs_m_xs_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1651)

- [`random\pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1920)

  **Call shape [`pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1920):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1314)

  Source: [pcg_variants.h:1314](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1314)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a2a3164ab737df18).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsh_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1314)

- [`random\pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1925)

  **Call shape [`pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1925):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1003)

  Source: [pcg_variants.h:1003](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1003)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_343d22021f071ed6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsh_rs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1003)

- [`random\pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1930)

  **Call shape [`pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1930):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2142)

  Source: [pcg_variants.h:2142](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2142)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_21f5ebf28e82bc49).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsl_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2142)

- [`random\pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1866)

  **Call shape [`pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1866):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2308)

  Source: [pcg_variants.h:2308](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2308)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_41b45c27e0f3708b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsl_rr_rr_128_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2308)

- [`random\pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2005)

  **Call shape [`pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2005):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1851)

  Source: [pcg_variants.h:1851](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1851)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0fb0e028e13e6874).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_rxs_m_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1851)

- [`random\pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1963)

  **Call shape [`pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1963):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_xs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1593)

  Source: [pcg_variants.h:1593](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1593)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7fd1b4c759f962f3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_rxs_m_xs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1593)

- [`random\pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2010)

  **Call shape [`pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2010):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rr_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1259)

  Source: [pcg_variants.h:1259](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1259)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_41925012425037b2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_xsh_rr_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1259)

- [`random\pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2015)

  **Call shape [`pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2015):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rs_8_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-948)

  Source: [pcg_variants.h:948](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L948)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b253331a369dae01).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_xsh_rs_8_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L948)

- [`random\pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2073)

  **Call shape [`pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2073):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1869)

  Source: [pcg_variants.h:1869](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1869)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_5ffe36aabe0f37a9).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_rxs_m_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1869)

- [`random\pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2097)

  **Call shape [`pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2097):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_xs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1612)

  Source: [pcg_variants.h:1612](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1612)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_200e15fa28cc0978).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_rxs_m_xs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1612)

- [`random\pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2078)

  **Call shape [`pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2078):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rr_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1277)

  Source: [pcg_variants.h:1277](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1277)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c754f0c1421617b6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_xsh_rr_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1277)

- [`random\pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2083)

  **Call shape [`pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2083):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rs_16_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-966)

  Source: [pcg_variants.h:966](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L966)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0003c362653ff32c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_xsh_rs_16_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L966)

- [`random\pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2166)

  **Call shape [`pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2166):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1887)

  Source: [pcg_variants.h:1887](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1887)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a0e836d96266bb17).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_rxs_m_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1887)

- [`random\pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2201)

  **Call shape [`pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2201):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_xs_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1631)

  Source: [pcg_variants.h:1631](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1631)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2ed62443c2af5792).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_rxs_m_xs_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1631)

- [`random\pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2171)

  **Call shape [`pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2171):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1295)

  Source: [pcg_variants.h:1295](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1295)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f6085746025dfd64).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsh_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1295)

- [`random\pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2176)

  **Call shape [`pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2176):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rs_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-984)

  Source: [pcg_variants.h:984](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_dfb0c29775d6ec81).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsh_rs_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L984)

- [`random\pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2181)

  **Call shape [`pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2181):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_32_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2123)

  Source: [pcg_variants.h:2123](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2123)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_492c61ae407faf76).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsl_rr_32_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2123)

- [`random\pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2206)

  **Call shape [`pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2206):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2288)

  Source: [pcg_variants.h:2288](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2288)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3e9c4cccb29354b5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsl_rr_rr_64_random_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2288)

<a id="purpose-bounded"></a>
## Bounded ranges and distributions

A bounded generator accepts a bound or distribution parameters. Use that interface when the result must follow a specified range.


<a id="family-random-bounded"></a>
### Values in a specified range

| Arguments | Meaning and use |
| --- | --- |
| `r`, `rng`, `state` | Mutable generator state; no-argument forms use shared state. |
| `lower_inc`, `higher_inc` | Lower and upper `gb_random_range_*` bounds. Uniform/SDL_randf forms return a number in [0, 1). |

- [`random\randf`](../../docs/core_catalog/bindings/random.lm2#L3187)

  Generate a uniform pseudo-random floating point number less than 1.0

  **Result:** a random value in the range of [0.0, 1.0).

  **Call shape [`SDL_randf`](../../docs/core_catalog/bindings/random.lm2#L3187):**

  ```lm2
  random\sdl\randf()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_random.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-46)

  Source: [SDL_stdinc.h:4338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4338) · [SDL_stdinc.h:4359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4359)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa146755d939bb57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_randf](https://wiki.libsdl.org/SDL3/SDL_randf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\randf_r`](../../docs/core_catalog/bindings/random.lm2#L3210)

  Generate a uniform pseudo-random floating point number less than 1.0

  **Result:** a random value in the range of [0.0, 1.0).

  **Call shape [`SDL_randf_r`](../../docs/core_catalog/bindings/random.lm2#L3210):**

  ```lm2
  random\sdl\randf_r(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_random.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-110)

  Source: [SDL_stdinc.h:4419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4419) · [SDL_stdinc.h:4444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4444)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7795d9c5525cde1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_randf_r](https://wiki.libsdl.org/SDL3/SDL_randf_r) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3510)

  Enabled by default in the complete mathematical target. This uses the current permissive implementations selected instead of GPL Cubature.

  **Call shape [`c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3510):**

  ```lm2
  random\xoshiro\c99_gsl_rng_uniform(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [c99_gsl.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=en#line-34)

  Source: [c99_gsl.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L27) · [c99_gsl.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_gsl.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_f2f92e1e72142ad3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

- [`random\random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L367)

  **Call shape [`gb_random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L367):**

  ```lm2
  random\gb\random_range_f64(input_r input_lower_inc input_higher_inc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:8959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8959)

  Source: [gb.h:2143](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2143)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ccf0940d17054247).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_range_f64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2143)

- [`random\random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L381)

  **Call shape [`gb_random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L381):**

  ```lm2
  random\gb\random_range_i64(input_r input_lower_inc input_higher_inc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:8914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8914)

  Source: [gb.h:2141](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2141)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_278c8e3b0a9f02d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_range_i64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2141)

- [`random\random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L395)

  **Call shape [`gb_random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L395):**

  ```lm2
  random\gb\random_range_isize(input_r input_lower_inc input_higher_inc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:8923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8923)

  Source: [gb.h:2142](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2142)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_532176c5187f581a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_range_isize](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2142)

- [`random\lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3516)

  Uniform dyadic double in [0, 1), using the high 53 bits.

  **Call shape [`lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3516):**

  ```lm2
  random\xoshiro\lmx_rng_uniform(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scientific_rng.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-232)

  Source: [lmx_rng.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L16) · [lmx_rng.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_134ad63c085e06c4).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

<a id="family-pcg-common-2"></a>
### PCG: shared transformations

**Arguments:** `bound` — Positive upper bound: result lies in [0, bound). Uses the shared PCG state.

- [`random\pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2600)

  **Call shape [`pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2600):**

  ```lm2
  random\pcg_c\pcg32_boundedrand(input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcg-global-32.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-40)

  Source: [pcg_variants.h:2495](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2495)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e504df620dea81e7).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg32_boundedrand](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2495)

- [`random\pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2654)

  **Call shape [`pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2654):**

  ```lm2
  random\pcg_c\pcg64_boundedrand(input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2501](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2501)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ee018d3b2a88ffb2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg64_boundedrand](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2501)

<a id="family-pcg-mcg-2"></a>
### PCG: multiplicative generator

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L878)

  **Call shape [`pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L878):**

  ```lm2
  random\pcg_c\pcg_mcg_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2069)

  Source: [pcg_variants.h:2069](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2069)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4e620ae50ec0a2a3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_rxs_m_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2069)

- [`random\pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L884)

  **Call shape [`pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L884):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1480)

  Source: [pcg_variants.h:1480](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1480)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e011c8c5d78fca7c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_xsh_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1480)

- [`random\pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L890)

  **Call shape [`pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L890):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1169)

  Source: [pcg_variants.h:1169](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1169)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_481a05759909255e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_xsh_rs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1169)

- [`random\pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L896)

  **Call shape [`pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L896):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2233)

  Source: [pcg_variants.h:2233](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2233)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a09850d8391e1f73).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_xsl_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2233)

- [`random\pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1018)

  **Call shape [`pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1018):**

  ```lm2
  random\pcg_c\pcg_mcg_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2013)

  Source: [pcg_variants.h:2013](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2013)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_384b5e895951fe18).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_rxs_m_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2013)

- [`random\pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1024)

  **Call shape [`pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1024):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1424)

  Source: [pcg_variants.h:1424](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1424)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_58a5d7e9a6f8b73b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_xsh_rr_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1424)

- [`random\pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1030)

  **Call shape [`pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1030):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1113)

  Source: [pcg_variants.h:1113](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1113)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1253f0c848c86fef).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_xsh_rs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1113)

- [`random\pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1078)

  **Call shape [`pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1078):**

  ```lm2
  random\pcg_c\pcg_mcg_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2031)

  Source: [pcg_variants.h:2031](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2031)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c2232d81c13ec2d6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_rxs_m_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2031)

- [`random\pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1084)

  **Call shape [`pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1084):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1442)

  Source: [pcg_variants.h:1442](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1442)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f2a5d2e6d270736a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_xsh_rr_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1442)

- [`random\pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1090)

  **Call shape [`pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1090):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1131)

  Source: [pcg_variants.h:1131](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1131)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_87bc803d70e66f80).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_xsh_rs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1131)

- [`random\pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1200)

  **Call shape [`pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1200):**

  ```lm2
  random\pcg_c\pcg_mcg_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2049)

  Source: [pcg_variants.h:2049](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2049)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_bb976145bbab438d).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_rxs_m_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2049)

- [`random\pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1206)

  **Call shape [`pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1206):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1460)

  Source: [pcg_variants.h:1460](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1460)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_71d47cccf9a07b6f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_xsh_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1460)

- [`random\pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1212)

  **Call shape [`pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1212):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1149)

  Source: [pcg_variants.h:1149](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1149)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f11aa83b64a612f3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_xsh_rs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1149)

- [`random\pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1218)

  **Call shape [`pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1218):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2213)

  Source: [pcg_variants.h:2213](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2213)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_eff099859e59ff83).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_xsl_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2213)

<a id="family-pcg-single-2"></a>
### PCG: shared stream parameter

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L902)

  **Call shape [`pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L902):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1839)

  Source: [pcg_variants.h:1839](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1839)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4b06a58d11c610b5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_rxs_m_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1839)

- [`random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L804)

  **Call shape [`pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L804):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1581)

  Source: [pcg_variants.h:1581](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1581)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d1e139d4cafa5abb).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_rxs_m_xs_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1581)

- [`random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L908)

  **Call shape [`pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L908):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1247)

  Source: [pcg_variants.h:1247](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1247)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_41828eb97a01a35d).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsh_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1247)

- [`random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L914)

  **Call shape [`pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L914):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-936)

  Source: [pcg_variants.h:936](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L936)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9e4a0170375de54b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsh_rs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L936)

- [`random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L920)

  **Call shape [`pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L920):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2111)

  Source: [pcg_variants.h:2111](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2111)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_39f119b0afdb77f5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsl_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2111)

- [`random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L810)

  **Call shape [`pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L810):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2276)

  Source: [pcg_variants.h:2276](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2276)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f3ca2055211e8cd1).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2276)

- [`random\pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1036)

  **Call shape [`pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1036):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1783)

  Source: [pcg_variants.h:1783](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1783)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_97bfb1fd1d0e92c1).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_rxs_m_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1783)

- [`random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L956)

  **Call shape [`pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L956):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1522)

  Source: [pcg_variants.h:1522](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1522)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_98df24e0a4a0672a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_rxs_m_xs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1522)

- [`random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1042)

  **Call shape [`pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1042):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1190)

  Source: [pcg_variants.h:1190](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1190)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4edc5709be983b83).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_xsh_rr_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1190)

- [`random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1048)

  **Call shape [`pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1048):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-879)

  Source: [pcg_variants.h:879](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L879)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_34f7bac947f1ce0b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_xsh_rs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L879)

- [`random\pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1096)

  **Call shape [`pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1096):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1801)

  Source: [pcg_variants.h:1801](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1801)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_caf983b07d91275e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_rxs_m_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1801)

- [`random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1138)

  **Call shape [`pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1138):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1541)

  Source: [pcg_variants.h:1541](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1541)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_06cb0d49ee1593be).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_rxs_m_xs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1541)

- [`random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1102)

  **Call shape [`pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1102):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1208)

  Source: [pcg_variants.h:1208](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1ddc73ea577e45cc).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_xsh_rr_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1208)

- [`random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1108)

  **Call shape [`pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1108):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-897)

  Source: [pcg_variants.h:897](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L897)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3f367bcec7a5febd).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_xsh_rs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L897)

- [`random\pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1224)

  **Call shape [`pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1224):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1819)

  Source: [pcg_variants.h:1819](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1819)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_94c4431a0cbfb22a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_rxs_m_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1819)

- [`random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1278)

  **Call shape [`pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1278):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1560)

  Source: [pcg_variants.h:1560](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1560)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_976f47f7cd46e142).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_rxs_m_xs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1560)

- [`random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1230)

  **Call shape [`pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1230):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1226)

  Source: [pcg_variants.h:1226](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1226)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a02c6db75b7a7d7d).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsh_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1226)

- [`random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1236)

  **Call shape [`pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1236):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-915)

  Source: [pcg_variants.h:915](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L915)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_cdb85f61eb9afb9b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsh_rs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L915)

- [`random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1242)

  **Call shape [`pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1242):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2090)

  Source: [pcg_variants.h:2090](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2090)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8f02453f3820eabd).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsl_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2090)

- [`random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1284)

  **Call shape [`pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1284):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2255)

  Source: [pcg_variants.h:2255](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2255)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_90e6cf3d9c7d4335).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2255)

- [`random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1352)

  **Call shape [`pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1352):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1503)

  Source: [pcg_variants.h:1503](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1503)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b9573cac2996157a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_8_rxs_m_xs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1503)

<a id="family-pcg-selected-2"></a>
### PCG: selected stream

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1451)

  **Call shape [`pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1451):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1994)

  Source: [pcg_variants.h:1994](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1994)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1074f7f1a48f2ea6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_rxs_m_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1994)

- [`random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1410)

  **Call shape [`pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1410):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1762)

  Source: [pcg_variants.h:1762](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1762)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_36fe166bf0766b61).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_rxs_m_xs_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1762)

- [`random\pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1457)

  **Call shape [`pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1457):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1405)

  Source: [pcg_variants.h:1405](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1405)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_44af70dac4e90a67).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsh_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1405)

- [`random\pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1463)

  **Call shape [`pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1463):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1094)

  Source: [pcg_variants.h:1094](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1094)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7310bb1a8058bac8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsh_rs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1094)

- [`random\pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1469)

  **Call shape [`pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1469):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2194)

  Source: [pcg_variants.h:2194](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2194)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c58a2a71bd63f583).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsl_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2194)

- [`random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1416)

  **Call shape [`pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1416):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2360)

  Source: [pcg_variants.h:2360](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2360)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a7f1ebc8b6bea40a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_xsl_rr_rr_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2360)

- [`random\pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1516)

  **Call shape [`pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1516):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1934)

  Source: [pcg_variants.h:1934](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1934)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0f74905c382ddc8b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_rxs_m_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1934)

- [`random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1481)

  **Call shape [`pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1481):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1700)

  Source: [pcg_variants.h:1700](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1700)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3cc90009c1248fae).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_rxs_m_xs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1700)

- [`random\pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1522)

  **Call shape [`pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1522):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1343)

  Source: [pcg_variants.h:1343](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1343)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d8c302c078c50d78).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_xsh_rr_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1343)

- [`random\pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1528)

  **Call shape [`pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1528):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1032)

  Source: [pcg_variants.h:1032](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1032)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1115b67dc4f4daf6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_xsh_rs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1032)

- [`random\pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1540)

  **Call shape [`pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1540):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1953)

  Source: [pcg_variants.h:1953](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1953)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0977ea334dbdc8bf).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_rxs_m_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1953)

- [`random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1564)

  **Call shape [`pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1564):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1720)

  Source: [pcg_variants.h:1720](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1720)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e60e5e0bff393dff).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_rxs_m_xs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1720)

- [`random\pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1546)

  **Call shape [`pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1546):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1363)

  Source: [pcg_variants.h:1363](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1363)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c5525100d130cb68).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_xsh_rr_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1363)

- [`random\pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1552)

  **Call shape [`pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1552):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1052)

  Source: [pcg_variants.h:1052](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1052)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c515d2fbd2c59c89).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_xsh_rs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1052)

- [`random\pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1599)

  **Call shape [`pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1599):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1972)

  Source: [pcg_variants.h:1972](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1972)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_de7fbee6a5ef8cb0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_rxs_m_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1972)

- [`random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1629)

  **Call shape [`pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1629):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1740)

  Source: [pcg_variants.h:1740](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1740)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7f160badbf351733).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_rxs_m_xs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1740)

- [`random\pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1605)

  **Call shape [`pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1605):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1383)

  Source: [pcg_variants.h:1383](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1383)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f0d444d7d4a762b2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsh_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1383)

- [`random\pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1611)

  **Call shape [`pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1611):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1072)

  Source: [pcg_variants.h:1072](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1072)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9ecd49ff11f185a4).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsh_rs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1072)

- [`random\pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1617)

  **Call shape [`pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1617):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2172)

  Source: [pcg_variants.h:2172](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2172)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1187d13081d675ec).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsl_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2172)

- [`random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1635)

  **Call shape [`pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1635):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2338)

  Source: [pcg_variants.h:2338](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2338)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6522081f0390abed).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_xsl_rr_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2338)

- [`random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1670)

  **Call shape [`pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1670):**

  ```lm2
  random\pcg_c\pcg_setseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1680)

  Source: [pcg_variants.h:1680](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1680)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_5afe2d7bd8862f41).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_8_rxs_m_xs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1680)

<a id="family-pcg-unique-2"></a>
### PCG: per-instance stream

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L926)

  **Call shape [`pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L926):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1914)

  Source: [pcg_variants.h:1914](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1914)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b3926941df6583a1).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_rxs_m_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1914)

- [`random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L816)

  **Call shape [`pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L816):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1660)

  Source: [pcg_variants.h:1660](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1660)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b1749c95b267bf05).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_rxs_m_xs_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1660)

- [`random\pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L932)

  **Call shape [`pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L932):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1323)

  Source: [pcg_variants.h:1323](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1323)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_48953b1ad160dd24).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsh_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1323)

- [`random\pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L938)

  **Call shape [`pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L938):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1012)

  Source: [pcg_variants.h:1012](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1012)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_07f0d0750f8328ef).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsh_rs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1012)

- [`random\pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L944)

  **Call shape [`pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L944):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2151)

  Source: [pcg_variants.h:2151](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2151)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e125e4e3b8c89c8c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsl_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2151)

- [`random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L822)

  **Call shape [`pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L822):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2317)

  Source: [pcg_variants.h:2317](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2317)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4a766cefb7bebd84).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_xsl_rr_rr_128_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2317)

- [`random\pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1054)

  **Call shape [`pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1054):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1858)

  Source: [pcg_variants.h:1858](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1858)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1e5d955c16e22d2a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_rxs_m_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1858)

- [`random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L962)

  **Call shape [`pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L962):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1601)

  Source: [pcg_variants.h:1601](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1601)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_5aa23bf7b163f1ea).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_rxs_m_xs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1601)

- [`random\pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1060)

  **Call shape [`pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1060):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1266)

  Source: [pcg_variants.h:1266](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1266)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_606957d4d1bf22b4).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_xsh_rr_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1266)

- [`random\pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1066)

  **Call shape [`pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1066):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-955)

  Source: [pcg_variants.h:955](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L955)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4231db207c6da996).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_xsh_rs_8_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L955)

- [`random\pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1114)

  **Call shape [`pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1114):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1876)

  Source: [pcg_variants.h:1876](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1876)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d305b0cbd0455956).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_rxs_m_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1876)

- [`random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1144)

  **Call shape [`pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1144):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1620)

  Source: [pcg_variants.h:1620](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1620)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_668eda75048321f9).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_rxs_m_xs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1620)

- [`random\pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1120)

  **Call shape [`pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1120):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1284)

  Source: [pcg_variants.h:1284](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1284)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d41b02514baf51e7).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_xsh_rr_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1284)

- [`random\pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1126)

  **Call shape [`pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1126):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-973)

  Source: [pcg_variants.h:973](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L973)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_81d93aa7abd3d269).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_xsh_rs_16_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L973)

- [`random\pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1248)

  **Call shape [`pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1248):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1894)

  Source: [pcg_variants.h:1894](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1894)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_181149d1bb34a207).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_rxs_m_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1894)

- [`random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1290)

  **Call shape [`pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1290):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1639)

  Source: [pcg_variants.h:1639](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1639)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_bccbdb40d991011f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_rxs_m_xs_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1639)

- [`random\pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1254)

  **Call shape [`pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1254):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1302)

  Source: [pcg_variants.h:1302](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1302)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_20bf3fc909614362).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsh_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L1302)

- [`random\pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1260)

  **Call shape [`pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1260):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-991)

  Source: [pcg_variants.h:991](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L991)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_eab368e6577f7a93).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsh_rs_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L991)

- [`random\pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1266)

  **Call shape [`pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1266):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2130)

  Source: [pcg_variants.h:2130](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2130)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_daea004da0a17b21).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsl_rr_32_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2130)

- [`random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1296)

  **Call shape [`pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1296):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2296)

  Source: [pcg_variants.h:2296](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2296)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_21511586ac55e9c2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_xsl_rr_rr_64_boundedrand_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2296)

<a id="purpose-jump"></a>
## Jumps and independent streams

| Arguments | Meaning and use |
| --- | --- |
| `rng`, `state` | State advanced along the sequence; xoshiro stores four 64-bit words. |
| `delta` | Number of PCG steps to advance. |
| `cur_mult`, `cur_plus` | Multiplier and increment of the linear state transition. |
| `jump` | xoshiro jump polynomial selecting a distant sequence segment. |

- [`random\lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L3533)

  **Call shape [`lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L3533):**

  ```lm2
  random\xoshiro\lmx_rng_jump(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scientific_rng.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-61)

  Source: [lmx_rng.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_f2777f54811d33f3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

- [`random\lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L3498)

  **Call shape [`lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L3498):**

  ```lm2
  random\xoshiro\lmx_rng_jump_ce(input_rng input_c input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scientific_rng.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-164)

  Source: [lmx_rng.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_00e5ef6fcc01711f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

- [`random\lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L3473)

  **Call shape [`lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L3473):**

  ```lm2
  random\xoshiro\lmx_rng_jump_n(input_rng input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scientific_rng.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-176)

  Source: [lmx_rng.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L15) · [scientific_rng.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/scientific_rng.c#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_6c3cf423212f5210).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

- [`random\lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L3538)

  **Call shape [`lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L3538):**

  ```lm2
  random\xoshiro\lmx_rng_long_jump(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [scientific_rng.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-93)

  Source: [lmx_rng.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_rng.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_ad1bf3aec6be9f2e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

- [`random\pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L2662)

  **Call shape [`pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L2662):**

  ```lm2
  random\pcg_c\pcg32_advance(input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcg-global-32.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-50)

  Source: [pcg_variants.h:2497](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2497)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a81c2d614052124c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg32_advance](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2497)

- [`random\pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1778)

  **Call shape [`pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1778):**

  ```lm2
  random\pcg_c\pcg64_advance(input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:2503](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2503)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_74bbb2706c65b166).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg64_advance](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L2503)

- [`random\pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1817)

  **Call shape [`pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1817):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_128(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pcg_variants.h:400](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6ccb3ebc25abf562).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_advance_lcg_128](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L400)

- [`random\pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L2568)

  Multi-step advance functions (jump-ahead, jump-back)

  **Call shape [`pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L2568):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_16(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcg-advance-16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=en#line-44)

  Source: [pcg-advance-16.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-16.c#L33) · [pcg_variants.h:392](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L392)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_952fea5211ca5731).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_advance_lcg_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L392)

- [`random\pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L2625)

  Multi-step advance functions (jump-ahead, jump-back)

  **Call shape [`pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L2625):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_32(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcg-advance-32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=en#line-44)

  Source: [pcg-advance-32.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-32.c#L33) · [pcg_variants.h:394](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L394)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e000c6683127fa83).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_advance_lcg_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L394)

- [`random\pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L2703)

  Multi-step advance functions (jump-ahead, jump-back)

  **Call shape [`pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L2703):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_64(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcg-advance-64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=en#line-44)

  Source: [pcg-advance-64.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-64.c#L33) · [pcg_variants.h:396](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L396)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ca9649cb98eec0d8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_advance_lcg_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L396)

- [`random\pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L2755)

  Multi-step advance functions (jump-ahead, jump-back)

  **Call shape [`pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L2755):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_8(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pcg-advance-8.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=en#line-44)

  Source: [pcg-advance-8.c:33](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/src/pcg-advance-8.c#L33) · [pcg_variants.h:388](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L388)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_99c5fdabb60cd9ad).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_advance_lcg_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L390)

- [`random\pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L832)

  **Call shape [`pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L832):**

  ```lm2
  random\pcg_c\pcg_mcg_128_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-625)

  Source: [pcg_variants.h:625](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L625)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_315539de2b3d6c0e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L625)

- [`random\pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L972)

  **Call shape [`pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L972):**

  ```lm2
  random\pcg_c\pcg_mcg_16_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-473)

  Source: [pcg_variants.h:473](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8b99675462eb5062).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L473)

- [`random\pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1154)

  **Call shape [`pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1154):**

  ```lm2
  random\pcg_c\pcg_mcg_32_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-521)

  Source: [pcg_variants.h:521](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4ba60886e68d39f8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L521)

- [`random\pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1306)

  **Call shape [`pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1306):**

  ```lm2
  random\pcg_c\pcg_mcg_64_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-569)

  Source: [pcg_variants.h:569](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_20d8d9d15e88695b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L569)

- [`random\pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1362)

  **Call shape [`pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1362):**

  ```lm2
  random\pcg_c\pcg_mcg_8_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-426)

  Source: [pcg_variants.h:426](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L426)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_deffe3a4bada7f8c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_8_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L426)

- [`random\pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L838)

  **Call shape [`pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L838):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-609)

  Source: [pcg_variants.h:609](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L609)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d897b771ec04af1f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L609)

- [`random\pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L978)

  **Call shape [`pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L978):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-462)

  Source: [pcg_variants.h:462](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e53e067c7ea173f5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L462)

- [`random\pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1160)

  **Call shape [`pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1160):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-510)

  Source: [pcg_variants.h:510](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_bb4ecf84019e8676).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L510)

- [`random\pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1312)

  **Call shape [`pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1312):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-558)

  Source: [pcg_variants.h:558](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L558)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_96fbdbd062a37cb8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L558)

- [`random\pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1368)

  **Call shape [`pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1368):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-415)

  Source: [pcg_variants.h:415](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L415)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_12f80f2164a8f7ef).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_8_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L415)

- [`random\pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1426)

  **Call shape [`pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1426):**

  ```lm2
  random\pcg_c\pcg_setseq_128_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-657)

  Source: [pcg_variants.h:657](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L657)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_fb6f0fc357e43c28).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L657)

- [`random\pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1491)

  **Call shape [`pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1491):**

  ```lm2
  random\pcg_c\pcg_setseq_16_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-497)

  Source: [pcg_variants.h:497](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f3b806ff95a1aed8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L497)

- [`random\pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1574)

  **Call shape [`pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1574):**

  ```lm2
  random\pcg_c\pcg_setseq_32_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-545)

  Source: [pcg_variants.h:545](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L545)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f6815fc60ccf204c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L545)

- [`random\pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1645)

  **Call shape [`pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1645):**

  ```lm2
  random\pcg_c\pcg_setseq_64_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-593)

  Source: [pcg_variants.h:593](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L593)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_567e0a12ff144f9b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L593)

- [`random\pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1680)

  **Call shape [`pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1680):**

  ```lm2
  random\pcg_c\pcg_setseq_8_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-449)

  Source: [pcg_variants.h:449](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L449)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ba3a420e673fe4d9).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_8_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L449)

- [`random\pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L844)

  **Call shape [`pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L844):**

  ```lm2
  random\pcg_c\pcg_unique_128_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-641)

  Source: [pcg_variants.h:641](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L641)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_69deb3aedcc47a74).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L641)

- [`random\pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L984)

  **Call shape [`pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L984):**

  ```lm2
  random\pcg_c\pcg_unique_16_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-485)

  Source: [pcg_variants.h:485](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c1e9a8ea276336ee).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L485)

- [`random\pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1166)

  **Call shape [`pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1166):**

  ```lm2
  random\pcg_c\pcg_unique_32_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-533)

  Source: [pcg_variants.h:533](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L533)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f540f6cf940007db).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L533)

- [`random\pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1318)

  **Call shape [`pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1318):**

  ```lm2
  random\pcg_c\pcg_unique_64_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-581)

  Source: [pcg_variants.h:581](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_39209439ad62d786).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L581)

- [`random\pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1374)

  **Call shape [`pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1374):**

  ```lm2
  random\pcg_c\pcg_unique_8_advance_r(input_rng input_delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-438)

  Source: [pcg_variants.h:438](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e2a529dfc44bc698).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_8_advance_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L438)

<a id="purpose-low-discrepancy"></a>
## Low-discrepancy sequences

A Sobol sequence provides low-discrepancy coverage of a multidimensional region. Dimension and sequence state are explicit; related integer helpers appear alongside it.

| Arguments | Meaning and use |
| --- | --- |
| `dim_num`, `m`, `quasi` | Sequence dimension and output vector with one coordinate per dimension. |
| `seed`, `skip` | Mutable point index or count of initial points to skip. |
| `n`, `table` | Point count and result table of dimension dim×n. |
| `i1`, `i2`, `b`, `c` | Integer arguments to auxiliary bit/arithmetic operations. |

- [`random\lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3291)

  **LMX example:**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_hi1(1024)
  ```

  Source-grounded example from the component help. Expected result: 11. Execution: NOT_RUN.

  **Call shape [`lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3291):**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_hi1(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-36)

  Source: [lmx_sobol.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L8) · [sobol_c99.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_e2f2b23ce8df5e52).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3296)

  **Call shape [`lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3296):**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_lo0(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-105)

  Source: [lmx_sobol.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L9) · [sobol_c99.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_4293619bb2990ed0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L3370)

  **Call shape [`lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L3370):**

  ```lm2
  random\sobol\lmx_sobol_i4_sobol(input_dim_num input_seed input_quasi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:28523](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28523)

  Source: [lmx_sobol.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L10)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_21a3a5887bf50a42).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3281)

  **Call shape [`lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3281):**

  ```lm2
  random\sobol\lmx_sobol_i4_sobol_generate(input_m input_n input_skip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:28537](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28537)

  Source: [lmx_sobol.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_eaecd999e5c8238f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L3357)

  **Call shape [`lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L3357):**

  ```lm2
  random\sobol\lmx_sobol_i4_uniform(input_b input_c input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:13893](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-13893)

  Source: [lmx_sobol.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L12) · [sobol_c99.c:13944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L13944)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_1bb9e7eb8ef21eb4).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3323)

  **Call shape [`lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3323):**

  ```lm2
  random\sobol\lmx_sobol_i8_bit_hi1(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:13991](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-13991)

  Source: [lmx_sobol.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_4bf5803722066863).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3328)

  **Call shape [`lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3328):**

  ```lm2
  random\sobol\lmx_sobol_i8_bit_lo0(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:14060](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-14060)

  Source: [lmx_sobol.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_6aec9f78144493d4).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L3308)

  **Call shape [`lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L3308):**

  ```lm2
  random\sobol\lmx_sobol_i8_max(input_i1 input_i2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:27858](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27858)

  Source: [lmx_sobol.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_5d89d35b53330372).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L3314)

  **Call shape [`lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L3314):**

  ```lm2
  random\sobol\lmx_sobol_i8_min(input_i1 input_i2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:27897](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27897)

  Source: [lmx_sobol.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_c7432dabe4d0b62b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L3383)

  **Call shape [`lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L3383):**

  ```lm2
  random\sobol\lmx_sobol_i8_sobol(input_dim_num input_seed input_quasi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:28530](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28530)

  Source: [lmx_sobol.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_ecc1af41f18c7ad4).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3268)

  **Call shape [`lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3268):**

  ```lm2
  random\sobol\lmx_sobol_i8_sobol_generate(input_m input_n input_skip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:28546](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28546)

  Source: [lmx_sobol.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_a3d3f56dd0689856).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L3397)

  **Call shape [`lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L3397):**

  ```lm2
  random\sobol\lmx_sobol_i8_uniform(input_b input_c input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:27936](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27936)

  Source: [lmx_sobol.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L20) · [sobol_c99.c:27989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L27989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_1fb22e8da2737599).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L3245)

  **Call shape [`lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L3245):**

  ```lm2
  random\sobol\lmx_sobol_r4_nint(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:28034](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28034)

  Source: [lmx_sobol.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L22) · [sobol_c99.c:28069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28069)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_ee6516435c4caafb).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3418)

  **Call shape [`lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3418):**

  ```lm2
  random\sobol\lmx_sobol_r4_uniform_01(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:28089](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28089)

  Source: [lmx_sobol.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L23) · [sobol_c99.c:28154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_7b372a982e3c3a3b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L3235)

  **Call shape [`lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L3235):**

  ```lm2
  random\sobol\lmx_sobol_r8_nint(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:28190](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28190)

  Source: [lmx_sobol.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L25) · [sobol_c99.c:28225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_9703ea58babe1d68).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3408)

  **Call shape [`lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3408):**

  ```lm2
  random\sobol\lmx_sobol_r8_uniform_01(input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:28245](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28245)

  Source: [lmx_sobol.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L26) · [sobol_c99.c:28310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28310)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_0de5ce3d6c26ad63).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L3343)

  **Call shape [`lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L3343):**

  ```lm2
  random\sobol\lmx_sobol_r8mat_write(input_output_filename input_m input_n input_table)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:28346](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28346)

  Source: [lmx_sobol.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L28) · [sobol_c99.c:28374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_31fbb99a05d7ccf8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L3255)

  **Call shape [`lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L3255):**

  ```lm2
  random\sobol\lmx_sobol_tau_sobol(input_dim_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sobol_c99.c:28398](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28398)

  Source: [lmx_sobol.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sobol.h#L30) · [sobol_c99.c:28468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/src/quadrature/sobol_c99.c#L28468)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_336debb95638c716).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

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

[LMX example](../../docs/core_catalog/bindings/base_sobol.help.lm2#L42) · [LMX test](../../docs/core_catalog/bindings/base_sobol.help.lm2#L54)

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

- [`random\crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L137)

  Allocate and initialize the SHA-256 context

  **Call shape [`apr_crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L137):**

  ```lm2
  random\apr\crypto_sha256_new(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [sha2_glue.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fsha2_glue.c&lang=en#line-38)

  Source: [apr_random.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L56) · [apr_random.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2138d1aa91721d2c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L85)

  Mix the randomness pools.

  **Call shape [`apr_random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L85):**

  ```lm2
  random\apr\random_add_entropy(input_g input_entropy_ input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_random.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-226)

  Source: [apr_random.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L83) · [apr_random.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4a8a1d1159d364bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L160)

  Mix the randomness pools after forking. Call this in the child after forking to mix the randomness pools. Note that its generally a bad idea to fork a process with a real PRNG in it - better to have the PRNG externally and get the randomness from there. However, if you really must do it, then you should supply all your entropy to all the PRNGs - don't worry, they won't produce the same output. Note that apr_proc_fork() calls this for you, so only weird applications need ever call it themselves.

  **Call shape [`apr_random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L160):**

  ```lm2
  random\apr\random_after_fork(input_proc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_random.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-175)

  Source: [apr_random.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L132) · [apr_random.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2a4868e783cf5acd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_barrier`](../../docs/core_catalog/bindings/random.lm2#L170)

  Ensures that E bits of conditional entropy are mixed into the PRNG before any further randomness is extracted.

  **Call shape [`apr_random_barrier`](../../docs/core_catalog/bindings/random.lm2#L170):**

  ```lm2
  random\apr\random_barrier(input_g)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_random.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-308)

  Source: [apr_random.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L111) · [apr_random.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8359bf13a12286fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_init`](../../docs/core_catalog/bindings/random.lm2#L126)

  Initialize a PRNG state

  **Call shape [`apr_random_init`](../../docs/core_catalog/bindings/random.lm2#L126):**

  ```lm2
  random\apr\random_init(input_g input_p input_pool_hash input_key_hash input_prng_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_random.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-106)

  Source: [apr_random.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L65) · [apr_random.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9d1d43dd36251ef3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L100)

  Generate cryptographically insecure random bytes.

  **Call shape [`apr_random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L100):**

  ```lm2
  random\apr\random_insecure_bytes(input_g input_random input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_random.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-298)

  Source: [apr_random.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L92) · [apr_random.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_943dbc67fa2274c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L180)

  Return APR_SUCCESS if the PRNG has been seeded with enough data, APR_ENOTENOUGHENTROPY otherwise.

  **Call shape [`apr_random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L180):**

  ```lm2
  random\apr\random_insecure_ready(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_random.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-321)

  Source: [apr_random.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L125) · [apr_random.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7097c4b924104409).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L108)

  Generate cryptographically secure random bytes.

  **Call shape [`apr_random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L108):**

  ```lm2
  random\apr\random_secure_bytes(input_g input_random input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_random.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-288)

  Source: [apr_random.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L102) · [apr_random.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7326c957fecf2a12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L186)

  Return APR_SUCCESS if the cryptographic PRNG has been seeded with enough data, APR_ENOTENOUGHENTROPY otherwise.

  **Call shape [`apr_random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L186):**

  ```lm2
  random\apr\random_secure_ready(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_random.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-314)

  Source: [apr_random.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L118) · [apr_random.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_17be0c1ef0ac75b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L147)

  Allocate and initialize (apr_crypto_sha256_new) a new PRNG state.

  **Call shape [`apr_random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L147):**

  ```lm2
  random\apr\random_standard_new(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_random.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-188)

  Source: [apr_random.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L77) · [apr_random.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f4ea98b6c7ecb778).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L727)

  Adds an entropy source to poll (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** 0 if successful or MBEDTLS_ERR_ENTROPY_MAX_SOURCES

  **Call shape [`mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L727):**

  ```lm2
  random\mbedtls\mbedtls_entropy_add_source(input_ctx input_f_source input_p_source input_threshold input_strong)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entropy.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-86)

  Source: [entropy.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L144) · [entropy.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d3d17acfdede26c4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L755)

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

  **Call shape [`mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L755):**

  ```lm2
  random\mbedtls\mbedtls_entropy_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entropy.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-62)

  Source: [entropy.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L137) · [entropy.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ec8c19fe5c92e88d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L666)

  Retrieve entropy from the accumulator (Maximum length: MBEDTLS_ENTROPY_BLOCK_SIZE) (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** 0 if successful, or MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Call shape [`mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L666):**

  ```lm2
  random\mbedtls\mbedtls_entropy_func(input_data input_output input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entropy.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-270)

  Source: [entropy.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L175) · [entropy.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_97ebd74f82ebc8e2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L739)

  Trigger an extra gather poll for the accumulator (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** 0 if successful, or MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Call shape [`mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L739):**

  ```lm2
  random\mbedtls\mbedtls_entropy_gather(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entropy.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-249)

  Source: [entropy.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/entropy.c#L246) · [entropy.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_50add35ac93435e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L761)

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

  **Call shape [`mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L761):**

  ```lm2
  random\mbedtls\mbedtls_entropy_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entropy.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-27)

  Source: [entropy.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L130) · [entropy.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_966a304ceb121f16).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L622)

  Checkup routine

  **Result:** 0 if successful, or 1 if a test failed

  **Call shape [`mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L622):**

  ```lm2
  random\mbedtls\mbedtls_entropy_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entropy.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-603)

  Source: [entropy.c:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/entropy.c#L598) · [entropy.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_568c5855cf473421).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L629)

  Checkup routine

  **Result:** 0 if successful, or 1 if a test failed

  **Call shape [`mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L629):**

  ```lm2
  random\mbedtls\mbedtls_entropy_source_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entropy.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-550)

  Source: [entropy.c:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/entropy.c#L539) · [entropy.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_579e218801dfb961).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L705)

  Add data to the accumulator manually (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** 0 if successful

  **Call shape [`mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L705):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_manual(input_ctx input_data input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entropy.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-173)

  Source: [entropy.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L188) · [entropy.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_089ed8b52c65daa4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L746)

  Trigger an update of the seed file in NV by using the current entropy pool.

  **Result:** 0 if successful

  **Call shape [`mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L746):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_nv_seed(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entropy.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-383)

  Source: [entropy.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L202) · [entropy.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0a373dd05bf750d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L681)

  Read and update a seed file. Seed is added to this instance. No more than MBEDTLS_ENTROPY_MAX_SEED_SIZE bytes are read from the seed file. The rest is ignored.

  **Result:** 0 if successful,
  MBEDTLS_ERR_ENTROPY_FILE_IO_ERROR on file error,
  MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Call shape [`mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L681):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_seed_file(input_ctx input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entropy.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-442)

  Source: [entropy.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L226) · [entropy.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_12f632056d46028a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L689)

  Write a seed file

  **Result:** 0 if successful,
  MBEDTLS_ERR_ENTROPY_FILE_IO_ERROR on file error, or
  MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Call shape [`mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L689):**

  ```lm2
  random\mbedtls\mbedtls_entropy_write_seed_file(input_ctx input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [entropy.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-406)

  Source: [entropy.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L214) · [entropy.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e23c84f9aa8139a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\randombytes`](../../docs/core_catalog/bindings/random.lm2#L515)

  -- NaCl compatibility interface --

  **Call shape [`randombytes`](../../docs/core_catalog/bindings/random.lm2#L515):**

  ```lm2
  random\libsodium\randombytes(input_buf input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [randombytes.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-194)

  Source: [randombytes.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L62) · [randombytes.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7b510d3d3aada5a0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L526)

  **Call shape [`randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L526):**

  ```lm2
  random\libsodium\randombytes_buf(input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [randombytes.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-151)

  Source: [randombytes.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_74b85365313baa3d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L539)

  **Call shape [`randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L539):**

  ```lm2
  random\libsodium\randombytes_buf_deterministic(input_buf input_size input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [randombytes.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-160)

  Source: [randombytes.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fc17fa4684b3cc68).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L556)

  **Call shape [`randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L556):**

  ```lm2
  random\libsodium\randombytes_close()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [randombytes.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-185)

  Source: [randombytes.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b7ffeccd4b7a8b99).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L548)

  **Call shape [`randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L548):**

  ```lm2
  random\libsodium\randombytes_implementation_name()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [randombytes.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-105)

  Source: [randombytes.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cb11e2acdde2aa59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L572)

  **Call shape [`randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L572):**

  ```lm2
  random\libsodium\randombytes_random()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [randombytes.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-112)

  Source: [randombytes.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7bc7907883e6a844).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L564)

  **Call shape [`randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L564):**

  ```lm2
  random\libsodium\randombytes_seedbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [randombytes.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-179)

  Source: [randombytes.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f32bb24173b1fc87).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L589)

  **Call shape [`randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L589):**

  ```lm2
  random\libsodium\randombytes_set_implementation(input_impl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [randombytes.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-98)

  Source: [randombytes.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f6d31744785b325a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L579)

  **Call shape [`randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L579):**

  ```lm2
  random\libsodium\randombytes_stir()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [randombytes.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-119)

  Source: [randombytes.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_48a83c6137a1c246).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L493)

  **Call shape [`randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L493):**

  ```lm2
  random\libsodium\randombytes_uniform(input_upper_bound)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [randombytes.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-128)

  Source: [randombytes.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3e4b0ab1000ae1ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

<a id="purpose-state"></a>
## State transformations

These operations transform a generator's state encoding or output word. A pure output transformation takes a state value and returns a number; separate step operations advance the generator.


<a id="family-pcg-mcg-3"></a>
### PCG: multiplicative generator

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1938)

  **Call shape [`pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1938):**

  ```lm2
  random\pcg_c\pcg_mcg_128_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-618)

  Source: [pcg_variants.h:618](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L618)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2ea24c83e6ecc7c5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_128_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L618)

- [`random\pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2023)

  **Call shape [`pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2023):**

  ```lm2
  random\pcg_c\pcg_mcg_16_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-468)

  Source: [pcg_variants.h:468](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_cf7c92c6cc9c9138).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_16_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L468)

- [`random\pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2105)

  **Call shape [`pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2105):**

  ```lm2
  random\pcg_c\pcg_mcg_32_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-516)

  Source: [pcg_variants.h:516](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d590edc412813fd1).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_32_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L516)

- [`random\pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2214)

  **Call shape [`pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2214):**

  ```lm2
  random\pcg_c\pcg_mcg_64_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-564)

  Source: [pcg_variants.h:564](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L564)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_af098140c81eb9d2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_64_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L564)

- [`random\pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2244)

  **Call shape [`pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2244):**

  ```lm2
  random\pcg_c\pcg_mcg_8_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-421)

  Source: [pcg_variants.h:421](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f45dd730f271d06a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_mcg_8_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L421)

<a id="family-pcg-single-3"></a>
### PCG: shared stream parameter

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1943)

  **Call shape [`pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1943):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-601)

  Source: [pcg_variants.h:601](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L601)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_271d42e3b592bafb).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_128_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L601)

- [`random\pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2028)

  **Call shape [`pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2028):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-456)

  Source: [pcg_variants.h:456](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L456)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0560a6c6972facd6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_16_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L456)

- [`random\pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2110)

  **Call shape [`pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2110):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-504)

  Source: [pcg_variants.h:504](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_40441bda36c931a8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_32_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L504)

- [`random\pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2219)

  **Call shape [`pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2219):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-552)

  Source: [pcg_variants.h:552](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9aab5cfec310b5c3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_64_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L552)

- [`random\pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2251)

  Functions to advance the underlying LCG, one version for each size and each style. These functions are considered semi-private. There is rarely a good reason to call them directly.

  **Call shape [`pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2251):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-409)

  Source: [pcg_variants.h:404](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L404) · [pcg_variants.h:409](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6f62801bec8a7cc0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_oneseq_8_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L409)

<a id="family-pcg-common-3"></a>
### PCG: shared transformations

| Arguments | Meaning and use |
| --- | --- |
| `state` | Numeric state transformed by the PCG output function; it is passed by value. |
| `value`, `rot` | Bit word and rotation count. |

- [`random\pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1826)

  **Call shape [`pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1826):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_128_64(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-225)

  Source: [pcg_variants.h:225](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_18c52caf12dae04a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_128_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L225)

- [`random\pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L2578)

  RXS M

  **Call shape [`pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L2578):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_16_8(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-208)

  Source: [pcg_variants.h:206](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L206) · [pcg_variants.h:208](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_91cf6ca547688e22).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_16_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L208)

- [`random\pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L2634)

  **Call shape [`pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L2634):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_32_16(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-213)

  Source: [pcg_variants.h:213](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L213)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7100709028e7f878).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_32_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L213)

- [`random\pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L2712)

  **Call shape [`pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L2712):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_64_32(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-218)

  Source: [pcg_variants.h:218](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c37a96102b2e7d45).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_64_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L218)

- [`random\pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1797)

  **Call shape [`pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1797):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_128_128(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-196)

  Source: [pcg_variants.h:196](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_76431fc0c0fa7b9e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_xs_128_128](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L196)

- [`random\pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L2552)

  **Call shape [`pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L2552):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_16_16(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-176)

  Source: [pcg_variants.h:176](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9ededd30c47967fe).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_xs_16_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L176)

- [`random\pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L2609)

  **Call shape [`pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L2609):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_32_32(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-182)

  Source: [pcg_variants.h:182](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_29228789d5154372).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_xs_32_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L182)

- [`random\pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L2681)

  **Call shape [`pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L2681):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_64_64(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-188)

  Source: [pcg_variants.h:188](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f3bd9cf6d602ee7f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_xs_64_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L188)

- [`random\pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L2739)

  RXS M XS

  **Call shape [`pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L2739):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_8_8(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-170)

  Source: [pcg_variants.h:168](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L168) · [pcg_variants.h:170](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_cbf4b3b1f4a1a21c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_rxs_m_xs_8_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L170)

- [`random\pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1831)

  **Call shape [`pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1831):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_128_64(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-162)

  Source: [pcg_variants.h:162](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_626247e930ffe1e3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rr_128_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L162)

- [`random\pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L2584)

  XSH RR

  **Call shape [`pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L2584):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_16_8(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-146)

  Source: [pcg_variants.h:144](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L144) · [pcg_variants.h:146](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8b03f2d50c489aff).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rr_16_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L146)

- [`random\pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L2639)

  **Call shape [`pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L2639):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_32_16(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-151)

  Source: [pcg_variants.h:151](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3db0da1708211245).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rr_32_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L151)

- [`random\pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2717)

  **Call shape [`pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2717):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_64_32(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-156)

  Source: [pcg_variants.h:156](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_08b3bd63c21be8b8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rr_64_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L156)

- [`random\pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1836)

  **Call shape [`pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1836):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_128_64(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-138)

  Source: [pcg_variants.h:138](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_939e7300341cad1b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rs_128_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L138)

- [`random\pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L2590)

  XSH RS

  **Call shape [`pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L2590):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_16_8(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-121)

  Source: [pcg_variants.h:119](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L119) · [pcg_variants.h:121](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_da6e315c62fef63b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rs_16_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L121)

- [`random\pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L2644)

  **Call shape [`pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L2644):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_32_16(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-126)

  Source: [pcg_variants.h:126](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_defddfcd18dc2c4f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rs_32_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L126)

- [`random\pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L2722)

  **Call shape [`pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L2722):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_64_32(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-131)

  Source: [pcg_variants.h:131](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_db76e632941d62d6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsh_rs_64_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L131)

- [`random\pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1841)

  **Call shape [`pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1841):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_128_64(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-243)

  Source: [pcg_variants.h:243](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e2eb4f9fe839ea5a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsl_rr_128_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L243)

- [`random\pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2728)

  XSL RR (only defined for >= 64 bits)

  **Call shape [`pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2728):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_64_32(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-236)

  Source: [pcg_variants.h:234](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L234) · [pcg_variants.h:236](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_465cc051c3a7faf9).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsl_rr_64_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L236)

- [`random\pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1802)

  **Call shape [`pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1802):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_rr_128_128(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-264)

  Source: [pcg_variants.h:264](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_df650bdff5ac8312).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsl_rr_rr_128_128](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L264)

- [`random\pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L2687)

  XSL RR RR (only defined for >= 64 bits)

  **Call shape [`pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L2687):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_rr_64_64(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-252)

  Source: [pcg_variants.h:250](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L250) · [pcg_variants.h:252](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_26d668aa85cf7482).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_output_xsl_rr_rr_64_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L252)

- [`random\pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L792)

  **Call shape [`pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L792):**

  ```lm2
  random\pcg_c\pcg_rotr_128(input_value input_rot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-109)

  Source: [pcg_variants.h:109](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9c57dc7331564dea).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_rotr_128](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L109)

- [`random\pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L1705)

  **Call shape [`pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L1705):**

  ```lm2
  random\pcg_c\pcg_rotr_16(input_value input_rot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-76)

  Source: [pcg_variants.h:76](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_62d6371796764174).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_rotr_16](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L76)

- [`random\pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L1717)

  **Call shape [`pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L1717):**

  ```lm2
  random\pcg_c\pcg_rotr_32(input_value input_rot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-86)

  Source: [pcg_variants.h:86](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4f29a9cd2f2ca546).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_rotr_32](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L86)

- [`random\pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L1729)

  **Call shape [`pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L1729):**

  ```lm2
  random\pcg_c\pcg_rotr_64(input_value input_rot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-96)

  Source: [pcg_variants.h:96](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7249e14e362ba561).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_rotr_64](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L96)

- [`random\pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L1742)

  Rotate helper functions.

  **Call shape [`pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L1742):**

  ```lm2
  random\pcg_c\pcg_rotr_8(input_value input_rot)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-62)

  Source: [pcg_variants.h:58](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L58) · [pcg_variants.h:62](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4f1b77aa4f1093d9).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_rotr_8](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L62)

<a id="example-capi_29228789d5154372"></a>
#### Call template: `random\pcg_output_rxs_m_xs_32_32`

Apply the pinned 32-bit RXS-M-XS output permutation to the fixed state 42.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        uint32_t: state
        return: uint32_t
        run:
            return: random\pcg_output_rxs_m_xs_32_32(state)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `state` | `42` — The uint32_t input state for the output permutation; this function does not mutate a generator. |

The check expects the native result: `2522215345`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2#L47) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2#L60)

Test execution status: `NOT_RUN`.

<a id="family-pcg-selected-3"></a>
### PCG: selected stream

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L2303)

  **Call shape [`pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L2303):**

  ```lm2
  random\pcg_c\pcg_setseq_128_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-650)

  Source: [pcg_variants.h:650](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L650)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_386edb8b2808683a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_128_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L650)

- [`random\pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2340)

  **Call shape [`pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2340):**

  ```lm2
  random\pcg_c\pcg_setseq_16_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-492)

  Source: [pcg_variants.h:492](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2dbdcb9375b0cf96).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_16_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L492)

- [`random\pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2377)

  **Call shape [`pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2377):**

  ```lm2
  random\pcg_c\pcg_setseq_32_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-540)

  Source: [pcg_variants.h:540](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3c8105777190659a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_32_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L540)

- [`random\pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2424)

  **Call shape [`pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2424):**

  ```lm2
  random\pcg_c\pcg_setseq_64_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-588)

  Source: [pcg_variants.h:588](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e232ab3a1ce16dd6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_64_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L588)

- [`random\pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2442)

  **Call shape [`pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2442):**

  ```lm2
  random\pcg_c\pcg_setseq_8_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-444)

  Source: [pcg_variants.h:444](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ef957a575cb0001c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_setseq_8_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L444)

<a id="family-pcg-unique-3"></a>
### PCG: per-instance stream

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1948)

  **Call shape [`pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1948):**

  ```lm2
  random\pcg_c\pcg_unique_128_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-633)

  Source: [pcg_variants.h:633](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L633)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c2fffa71ec2e9b86).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_128_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L633)

- [`random\pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2033)

  **Call shape [`pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2033):**

  ```lm2
  random\pcg_c\pcg_unique_16_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-479)

  Source: [pcg_variants.h:479](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6a256a82f3f2c9d2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_16_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L479)

- [`random\pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2115)

  **Call shape [`pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2115):**

  ```lm2
  random\pcg_c\pcg_unique_32_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-527)

  Source: [pcg_variants.h:527](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f3043c8df4332114).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_32_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L527)

- [`random\pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2224)

  **Call shape [`pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2224):**

  ```lm2
  random\pcg_c\pcg_unique_64_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-575)

  Source: [pcg_variants.h:575](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_231b7725c74f1aaf).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_64_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L575)

- [`random\pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2256)

  **Call shape [`pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2256):**

  ```lm2
  random\pcg_c\pcg_unique_8_step_r(input_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pcg_variants.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-432)

  Source: [pcg_variants.h:432](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_582a1125e29160ce).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [Repository: pcg-c: pcg_unique_8_step_r](https://github.com/imneme/pcg-c/blob/83252d9c23df9c82ecb42210afed61a7b42402d7/include/pcg_variants.h#L432)

[All operator groups](../operators.en.md)
