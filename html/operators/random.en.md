# Random numbers

Random numbers — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol and xoshiro / xoroshiro libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `random`.

Prepare generator state and an initial value for a reproducible sequence. Each step advances the state; jump operations move it forward by a specified large interval. Cryptographic bytes and Sobol sequences use separate interfaces.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L489) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L620) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Sobol | [Help](../../docs/core_catalog/bindings/base_sobol.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_sobol.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L3248) | Sobol sequence generation and integer helpers under the collection namespace. |
| xoshiro / xoroshiro | [Help](../../docs/core_catalog/bindings/base_xoshiro.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_xoshiro.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L3474) | Caller-owned pseudorandom state with deterministic stepping and jump operations. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L284) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L319) | Memory, strings, containers, files and system services. |
| PCG | [Help](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2) · [Example](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L797) | PCG provides reproducible state-based generators and explicit output permutations; deterministic test inputs do not depend on a clock or global seed. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L13) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L217) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L3117) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`random\srand`](../../docs/core_catalog/bindings/random.lm2#L3173)

  Seeds the pseudo-random number generator.

  **Call shape [`SDL_srand`](../../docs/core_catalog/bindings/random.lm2#L3173):**

  ```lm2
  random\sdl\srand(input_seed)
  ```

  <a id="worked-capi_67a88708949a8190"></a>
  **LMX example · `SDL_srand`**

  Count calls to `srand` while processing the next item.

  ```lm2
  if: hasItem
      random\sdl\srand(seed)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  <details>
  <summary>Details from the library documentation</summary>

  Reusing the seed number will cause SDL_rand() to repeat the same stream of
  'random' numbers.

  threadsafety: This should be called on the same thread that calls
  SDL_rand()

  since: This function is available since SDL 3.2.0.

  sa: SDL_rand
  sa: SDL_rand_bits
  sa: SDL_randf

  </details>

  **C implementation:** [SDL_random.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-28)

  Source: [SDL_stdinc.h:4284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4284) · [LMX adapter: random.lm2:3168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3168) · [SDL_stdinc.h:4302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4302) · [LMX adapter: random.lm2:3168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3168)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_67a88708949a8190).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_srand](https://wiki.libsdl.org/SDL3/SDL_srand) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\gb\random_init`](../../docs/core_catalog/bindings/random.lm2#L446)

  Generates from numerous sources to produce a decent pseudo-random seed

  **Call shape [`gb_random_init`](../../docs/core_catalog/bindings/random.lm2#L446):**

  ```lm2
  random\gb\random_init(input_r)
  ```

  **Implementation in header:** [gb.h:8851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8851) · [LMX adapter: random.lm2:441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-441)

  Source: [gb.h:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2135) · [LMX adapter: random.lm2:441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-441) · [gb.h:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2136) · [LMX adapter: random.lm2:441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-441)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f6763c5bd52734f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2136 (gb: gb_random_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2136) · [LMX adapter: random.lm2:441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-441)

- [`random\lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L310)

  **Call shape [`lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L310):**

  ```lm2
  random\ea_libc\lmx_ea_srand(input_seed)
  ```

  **C implementation:** [rand.c:90 (srand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=en#line-90)

  Source: [lmx_ea_libc.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-76) · [LMX adapter: random.lm2:306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-306)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_477788641df03cf1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`random\lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L3510)

  Seed before first use; SplitMix64 expands any 64-bit seed to a valid state.

  **Call shape [`lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L3510):**

  ```lm2
  random\xoshiro\lmx_rng_seed(input_rng input_seed)
  ```

  **C implementation:** [scientific_rng.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-228)

  Source: [lmx_rng.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-9) · [LMX adapter: random.lm2:3502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3502) · [lmx_rng.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-10) · [LMX adapter: random.lm2:3502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3502)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_57e95fda36331ea3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

- [`random\pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L2693)

  **Call shape [`pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L2693):**

  ```lm2
  random\pcg_c\pcg32_srandom(input_seed input_seq)
  ```

  **C implementation:** [pcg-global-32.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-45)

  Source: [pcg_variants.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2496) · [LMX adapter: random.lm2:2688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2688)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_5971cc980d84298c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2496 (pcg-c: pcg32_srandom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2496) · [LMX adapter: random.lm2:2688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2688)

- [`random\pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1799)

  **Call shape [`pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1799):**

  ```lm2
  random\pcg_c\pcg64_srandom(input_seed input_seq)
  ```

  Source: [pcg_variants.h:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2502) · [LMX adapter: random.lm2:1794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1794)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f92079e77ad6691a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2502 (pcg-c: pcg64_srandom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2502) · [LMX adapter: random.lm2:1794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1794)

- [`random\pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L869)

  **Call shape [`pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L869):**

  ```lm2
  random\pcg_c\pcg_mcg_128_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-812) · [LMX adapter: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

  Source: [pcg_variants.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-812) · [LMX adapter: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_485f42077a7dbeab).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:812 (pcg-c: pcg_mcg_128_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-812) · [LMX adapter: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

- [`random\pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1009)

  **Call shape [`pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1009):**

  ```lm2
  random\pcg_c\pcg_mcg_16_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-710) · [LMX adapter: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

  Source: [pcg_variants.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-710) · [LMX adapter: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_fb07d877f4d21bae).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:710 (pcg-c: pcg_mcg_16_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-710) · [LMX adapter: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

- [`random\pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1191)

  **Call shape [`pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1191):**

  ```lm2
  random\pcg_c\pcg_mcg_32_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-743) · [LMX adapter: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

  Source: [pcg_variants.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-743) · [LMX adapter: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ddf27cf90bccb526).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:743 (pcg-c: pcg_mcg_32_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-743) · [LMX adapter: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

- [`random\pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1343)

  **Call shape [`pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1343):**

  ```lm2
  random\pcg_c\pcg_mcg_64_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-776) · [LMX adapter: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

  Source: [pcg_variants.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-776) · [LMX adapter: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a5e7d24f6efa6373).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:776 (pcg-c: pcg_mcg_64_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-776) · [LMX adapter: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

- [`random\pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1399)

  **Call shape [`pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1399):**

  ```lm2
  random\pcg_c\pcg_mcg_8_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-678) · [LMX adapter: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

  Source: [pcg_variants.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-678) · [LMX adapter: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a56651c32f65409a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:678 (pcg-c: pcg_mcg_8_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-678) · [LMX adapter: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

- [`random\pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L875)

  **Call shape [`pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L875):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-801) · [LMX adapter: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

  Source: [pcg_variants.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-801) · [LMX adapter: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ee8ebedc76a2be7b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:801 (pcg-c: pcg_oneseq_128_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-801) · [LMX adapter: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

- [`random\pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1015)

  **Call shape [`pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1015):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-701) · [LMX adapter: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

  Source: [pcg_variants.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-701) · [LMX adapter: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_75e3764763cf19fa).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:701 (pcg-c: pcg_oneseq_16_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-701) · [LMX adapter: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

- [`random\pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1197)

  **Call shape [`pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1197):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-734) · [LMX adapter: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

  Source: [pcg_variants.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-734) · [LMX adapter: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6399f7e6ea7875bd).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:734 (pcg-c: pcg_oneseq_32_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-734) · [LMX adapter: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

- [`random\pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1349)

  **Call shape [`pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1349):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-767) · [LMX adapter: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

  Source: [pcg_variants.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-767) · [LMX adapter: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e769c4bdb43fd285).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:767 (pcg-c: pcg_oneseq_64_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-767) · [LMX adapter: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

- [`random\pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1407)

  Functions to seed the RNG state, one version for each size and each style. Unlike the step functions, regular users can and should call these functions.

  **Call shape [`pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1407):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-670) · [LMX adapter: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

  Source: [pcg_variants.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-665) · [LMX adapter: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393) · [pcg_variants.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-670) · [LMX adapter: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_93920cefc66320a8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:670 (pcg-c: pcg_oneseq_8_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-670) · [LMX adapter: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

- [`random\pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1453)

  **Call shape [`pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1453):**

  ```lm2
  random\pcg_c\pcg_setseq_128_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Implementation in header:** [pcg_variants.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-830) · [LMX adapter: random.lm2:1446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1446)

  Source: [pcg_variants.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-830) · [LMX adapter: random.lm2:1446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1446)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4345d1718715cb60).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:830 (pcg-c: pcg_setseq_128_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-830) · [LMX adapter: random.lm2:1446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1446)

- [`random\pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1517)

  **Call shape [`pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1517):**

  ```lm2
  random\pcg_c\pcg_setseq_16_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Implementation in header:** [pcg_variants.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-724) · [LMX adapter: random.lm2:1510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1510)

  Source: [pcg_variants.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-724) · [LMX adapter: random.lm2:1510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1510)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9666adc5c84cba8f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:724 (pcg-c: pcg_setseq_16_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-724) · [LMX adapter: random.lm2:1510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1510)

- [`random\pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1599)

  **Call shape [`pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1599):**

  ```lm2
  random\pcg_c\pcg_setseq_32_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Implementation in header:** [pcg_variants.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-757) · [LMX adapter: random.lm2:1592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1592)

  Source: [pcg_variants.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-757) · [LMX adapter: random.lm2:1592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1592)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f18e28abf138b9db).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:757 (pcg-c: pcg_setseq_32_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-757) · [LMX adapter: random.lm2:1592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1592)

- [`random\pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1669)

  **Call shape [`pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1669):**

  ```lm2
  random\pcg_c\pcg_setseq_64_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Implementation in header:** [pcg_variants.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-790) · [LMX adapter: random.lm2:1662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1662)

  Source: [pcg_variants.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-790) · [LMX adapter: random.lm2:1662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1662)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_46c6b8f65765acb1).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:790 (pcg-c: pcg_setseq_64_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-790) · [LMX adapter: random.lm2:1662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1662)

- [`random\pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1703)

  **Call shape [`pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1703):**

  ```lm2
  random\pcg_c\pcg_setseq_8_srandom_r(input_rng input_initstate input_initseq)
  ```

  **Implementation in header:** [pcg_variants.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-691) · [LMX adapter: random.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1696)

  Source: [pcg_variants.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-691) · [LMX adapter: random.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1696)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d93c106b0cf1558c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:691 (pcg-c: pcg_setseq_8_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-691) · [LMX adapter: random.lm2:1696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1696)

- [`random\pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L881)

  **Call shape [`pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L881):**

  ```lm2
  random\pcg_c\pcg_unique_128_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-819) · [LMX adapter: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

  Source: [pcg_variants.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-819) · [LMX adapter: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7f19bad2b739a529).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:819 (pcg-c: pcg_unique_128_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-819) · [LMX adapter: random.lm2:863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-863)

- [`random\pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1021)

  **Call shape [`pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1021):**

  ```lm2
  random\pcg_c\pcg_unique_16_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-715) · [LMX adapter: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

  Source: [pcg_variants.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-715) · [LMX adapter: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_73398861602c3366).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:715 (pcg-c: pcg_unique_16_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-715) · [LMX adapter: random.lm2:1003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1003)

- [`random\pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1203)

  **Call shape [`pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1203):**

  ```lm2
  random\pcg_c\pcg_unique_32_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-748) · [LMX adapter: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

  Source: [pcg_variants.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-748) · [LMX adapter: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2f9e73c4eb0ba821).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:748 (pcg-c: pcg_unique_32_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-748) · [LMX adapter: random.lm2:1185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1185)

- [`random\pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1355)

  **Call shape [`pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1355):**

  ```lm2
  random\pcg_c\pcg_unique_64_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-781) · [LMX adapter: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

  Source: [pcg_variants.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-781) · [LMX adapter: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2701047ef2719977).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:781 (pcg-c: pcg_unique_64_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-781) · [LMX adapter: random.lm2:1337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1337)

- [`random\pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1413)

  **Call shape [`pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1413):**

  ```lm2
  random\pcg_c\pcg_unique_8_srandom_r(input_rng input_initstate)
  ```

  **Implementation in header:** [pcg_variants.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-683) · [LMX adapter: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

  Source: [pcg_variants.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-683) · [LMX adapter: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_64d9de1ae5a3d874).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:683 (pcg-c: pcg_unique_8_srandom_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-683) · [LMX adapter: random.lm2:1393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1393)

<a id="purpose-generation"></a>
## Value generation


<a id="family-random-common"></a>
### Generating numbers and identifiers

| Arguments | Meaning and use |
| --- | --- |
| `state`, `r`, `rng` | Mutable generator state; each call advances its sequence. |
| `n` | In `SDL_rand`/`SDL_rand_r`, exclusive upper bound: result is from 0 to n−1. |
| `uuid`, `buffer`, `uuid_str` | UUID to generate/parse, output text buffer or input UUID string. |

- [`random\rand`](../../docs/core_catalog/bindings/random.lm2#L3139)

  Generate a pseudo-random number less than n for positive n

  **Result:** a random value in the range of [0 .. n-1].

  **Call shape [`SDL_rand`](../../docs/core_catalog/bindings/random.lm2#L3139):**

  ```lm2
  random\sdl\rand(input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The method used is faster and of better quality than `rand() % n`. Odds are
  roughly 99.9% even for n = 1 million. Evenness is better for smaller n, and
  much worse as n gets bigger.

  Example: to simulate a d6 use `SDL_rand(6) + 1` The +1 converts 0..5 to
  1..6

  If you want to generate a pseudo-random number in the full range of Sint32,
  you should use: (Sint32)SDL_rand_bits()

  If you want reproducible output, be sure to initialize with SDL_srand()
  first.

  There are no guarantees as to the quality of the random sequence produced,
  and this should not be used for security (cryptography, passwords) or where
  money is on the line (loot-boxes, casinos). There are many random number
  libraries available with different characteristics and you should pick one
  of those to meet any serious needs.

  threadsafety: All calls should be made from a single thread

  since: This function is available since SDL 3.2.0.

  sa: SDL_srand
  sa: SDL_randf

  </details>

  **C implementation:** [SDL_random.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-37)

  Source: [SDL_stdinc.h:4304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4304) · [LMX adapter: random.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3132) · [SDL_stdinc.h:4336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4336) · [LMX adapter: random.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3132)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_76264f2094f6e424).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_rand](https://wiki.libsdl.org/SDL3/SDL_rand) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\rand_bits`](../../docs/core_catalog/bindings/random.lm2#L3198)

  Generate 32 pseudo-random bits.

  **Result:** a random value in the range of [0-SDL_MAX_UINT32].

  **Call shape [`SDL_rand_bits`](../../docs/core_catalog/bindings/random.lm2#L3198):**

  ```lm2
  random\sdl\rand_bits()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You likely want to use SDL_rand() to get a psuedo-random number instead.

  There are no guarantees as to the quality of the random sequence produced,
  and this should not be used for security (cryptography, passwords) or where
  money is on the line (loot-boxes, casinos). There are many random number
  libraries available with different characteristics and you should pick one
  of those to meet any serious needs.

  threadsafety: All calls should be made from a single thread

  since: This function is available since SDL 3.2.0.

  sa: SDL_rand
  sa: SDL_randf
  sa: SDL_srand

  </details>

  **C implementation:** [SDL_random.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-55)

  Source: [SDL_stdinc.h:4361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4361) · [LMX adapter: random.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3191) · [SDL_stdinc.h:4382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4382) · [LMX adapter: random.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3191)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d0eed45122ffbd8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_rand_bits](https://wiki.libsdl.org/SDL3/SDL_rand_bits) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L3220)

  Generate 32 pseudo-random bits.

  **Result:** a random value in the range of [0-SDL_MAX_UINT32].

  **Call shape [`SDL_rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L3220):**

  ```lm2
  random\sdl\rand_bits_r(input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You likely want to use SDL_rand_r() to get a psuedo-random number instead.

  There are no guarantees as to the quality of the random sequence produced,
  and this should not be used for security (cryptography, passwords) or where
  money is on the line (loot-boxes, casinos). There are many random number
  libraries available with different characteristics and you should pick one
  of those to meet any serious needs.

  threadsafety: This function is thread-safe, as long as the state pointer
  isn't shared between threads.

  since: This function is available since SDL 3.2.0.

  sa: SDL_rand_r
  sa: SDL_randf_r

  </details>

  **C implementation:** [SDL_random.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-64)

  Source: [SDL_stdinc.h:4446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4446) · [LMX adapter: random.lm2:3213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3213) · [SDL_stdinc.h:4469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4469) · [LMX adapter: random.lm2:3213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3213)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8fb16c0c8b340b66).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_rand_bits_r](https://wiki.libsdl.org/SDL3/SDL_rand_bits_r) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\rand_r`](../../docs/core_catalog/bindings/random.lm2#L3187)

  Generate a pseudo-random number less than n for positive n

  **Result:** a random value in the range of [0 .. n-1].

  **Call shape [`SDL_rand_r`](../../docs/core_catalog/bindings/random.lm2#L3187):**

  ```lm2
  random\sdl\rand_r(input_state input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The method used is faster and of better quality than `rand() % n`. Odds are
  roughly 99.9% even for n = 1 million. Evenness is better for smaller n, and
  much worse as n gets bigger.

  Example: to simulate a d6 use `SDL_rand_r(state, 6) + 1` The +1 converts
  0..5 to 1..6

  If you want to generate a pseudo-random number in the full range of Sint32,
  you should use: (Sint32)SDL_rand_bits_r(state)

  There are no guarantees as to the quality of the random sequence produced,
  and this should not be used for security (cryptography, passwords) or where
  money is on the line (loot-boxes, casinos). There are many random number
  libraries available with different characteristics and you should pick one
  of those to meet any serious needs.

  threadsafety: This function is thread-safe, as long as the state pointer
  isn't shared between threads.

  since: This function is available since SDL 3.2.0.

  sa: SDL_rand
  sa: SDL_rand_bits_r
  sa: SDL_randf_r

  </details>

  **C implementation:** [SDL_random.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-91)

  Source: [SDL_stdinc.h:4384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4384) · [LMX adapter: random.lm2:3178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3178) · [SDL_stdinc.h:4417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4417) · [LMX adapter: random.lm2:3178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3178)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_544f262ba894999e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_rand_r](https://wiki.libsdl.org/SDL3/SDL_rand_r) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\uuid_format`](../../docs/core_catalog/bindings/random.lm2#L265)

  Format a UUID into a string, following the standard format

  **Call shape [`apr_uuid_format`](../../docs/core_catalog/bindings/random.lm2#L265):**

  ```lm2
  random\apr_util\uuid_format(input_buffer input_uuid)
  ```

  **C implementation:** [uuid.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=en#line-25)

  Source: [apr_uuid.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=en#line-55) · [LMX adapter: random.lm2:257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-257) · [apr_uuid.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=en#line-62) · [LMX adapter: random.lm2:257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-257)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_fbe994e41d96a8ff).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`random\uuid_get`](../../docs/core_catalog/bindings/random.lm2#L275)

  Generate and return a (new) UUID

  **Call shape [`apr_uuid_get`](../../docs/core_catalog/bindings/random.lm2#L275):**

  ```lm2
  random\apr_util\uuid_get(input_uuid)
  ```

  **C implementation:** [getuuid.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fgetuuid.c&lang=en#line-175)

  Source: [apr_uuid.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=en#line-49) · [LMX adapter: random.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-270) · [apr_uuid.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=en#line-53) · [LMX adapter: random.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-270)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_87c7ce6e046291dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`random\uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L252)

  Parse a standard-format string into a UUID

  **Call shape [`apr_uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L252):**

  ```lm2
  random\apr_util\uuid_parse(input_uuid input_uuid_str)
  ```

  **C implementation:** [uuid.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=en#line-94)

  Source: [apr_uuid.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=en#line-64) · [LMX adapter: random.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-244) · [apr_uuid.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=en#line-69) · [LMX adapter: random.lm2:244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-244)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_34b97f96923644e7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`random\random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L414)

  **Call shape [`gb_random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L414):**

  ```lm2
  random\gb\random_gen_isize(input_r)
  ```

  <a id="worked-capi_bb1d9da401702747"></a>
  **LMX example · `gb_random_gen_isize`**

  Collect the inputs of `random_gen_isize` in one method description.

  ```lm2
  ReadRandomGenIsize:
      @random\gb\gbRandom: r
      return: random\gb\isize
      run:
          return: random\gb\random_gen_isize(r)
  ```

  Calling `run` yields a `isize` value that another method of the same input type can receive.

  **Implementation in header:** [gb.h:8906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8906) · [LMX adapter: random.lm2:409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-409)

  Source: [gb.h:2140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2140) · [LMX adapter: random.lm2:409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-409)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_bb1d9da401702747).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2140 (gb: gb_random_gen_isize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2140) · [LMX adapter: random.lm2:409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-409)

- [`random\random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L423)

  **Call shape [`gb_random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L423):**

  ```lm2
  random\gb\random_gen_u32(input_r)
  ```

  **Implementation in header:** [gb.h:8875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8875) · [LMX adapter: random.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-418)

  Source: [gb.h:2137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2137) · [LMX adapter: random.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-418)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1540cbcf7135fecc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2137 (gb: gb_random_gen_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2137) · [LMX adapter: random.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-418)

- [`random\random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L428)

  **Call shape [`gb_random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L428):**

  ```lm2
  random\gb\random_gen_u32_unique(input_r)
  ```

  **Implementation in header:** [gb.h:8890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8890) · [LMX adapter: random.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-418)

  Source: [gb.h:2138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2138) · [LMX adapter: random.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-418)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_dabe801b69efbeef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2138 (gb: gb_random_gen_u32_unique)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2138) · [LMX adapter: random.lm2:418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-418)

- [`random\random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L437)

  **Call shape [`gb_random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L437):**

  ```lm2
  random\gb\random_gen_u64(input_r)
  ```

  **Implementation in header:** [gb.h:8901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8901) · [LMX adapter: random.lm2:432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-432)

  Source: [gb.h:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2139) · [LMX adapter: random.lm2:432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-432)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_078870cb0b0e5d2a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2139 (gb: gb_random_gen_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2139) · [LMX adapter: random.lm2:432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-432)

- [`random\lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L291)

  **Call shape [`lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L291):**

  ```lm2
  random\ea_libc\lmx_ea_rand()
  ```

  **C implementation:** [rand.c:85 (rand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=en#line-85)

  Source: [lmx_ea_libc.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-74) · [LMX adapter: random.lm2:286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-286)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_8a0f7e5dfb168d21).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`random\lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L301)

  **Call shape [`lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L301):**

  ```lm2
  random\ea_libc\lmx_ea_rand_r(input_state)
  ```

  **C implementation:** [rand.c:76 (rand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=en#line-76)

  Source: [lmx_ea_libc.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-75) · [LMX adapter: random.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-296)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_7f214dd7071225bf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`random\lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L3554)

  **Call shape [`lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L3554):**

  ```lm2
  random\xoshiro\lmx_rng_next(input_rng)
  ```

  **C implementation:** [scientific_rng.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-38)

  Source: [lmx_rng.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-11) · [LMX adapter: random.lm2:3548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3548)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_7976a554554eb93e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

<a id="example-capi_7976a554554eb93e"></a>
#### LMX example · `lmx_rng_next`

Start the xoshiro generator with the four state words `[1, 2, 3, 4]`. Request the first value.

```lm2
FirstDraw:
    @random\xoshiro\lmx_rng: generator
    return: uint64_t
    run:
        return: random\xoshiro\lmx_rng_next(generator)
```

The result is 11520. The call advances the state, so repeating the sequence requires restoring all four words.

[`lmx_rng_next`](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_7976a554554eb93e) · [Reference inputs](../../docs/core_catalog/bindings/base_xoshiro.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/base_xoshiro.help.lm2#L67)

**Practical examples**

- [Repeating random coordinates](../../docs/core_catalog/bindings/help/base_xoshiro.md#scenario-more_science_repeatable_uniform)

<a id="family-pcg-common"></a>
### PCG: shared transformations

There are no arguments: `pcg32_random` and `pcg64_random` return the next 32- or 64-bit value from the shared generator and advance its state.

- [`random\pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L1761)

  **Call shape [`pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L1761):**

  ```lm2
  random\pcg_c\pcg32_random()
  ```

  <a id="worked-capi_6cacf3f78955b313"></a>
  **LMX example · `pcg32_random`**

  Compare the result of `pcg32_random` with a reference value `expected` of the same type.

  ```lm2
  uint32_t: observed := random\pcg_c\pcg32_random()
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [pcg-global-32.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-35)

  Source: [pcg_variants.h:2494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2494) · [LMX adapter: random.lm2:1756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1756)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6cacf3f78955b313).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2494 (pcg-c: pcg32_random)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2494) · [LMX adapter: random.lm2:1756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1756)

- [`random\pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L1769)

  **Call shape [`pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L1769):**

  ```lm2
  random\pcg_c\pcg64_random()
  ```

  Source: [pcg_variants.h:2500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2500) · [LMX adapter: random.lm2:1764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1764)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8a8c907238750d0e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2500 (pcg-c: pcg64_random)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2500) · [LMX adapter: random.lm2:1764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1764)

<a id="family-pcg-mcg"></a>
### PCG: multiplicative generator

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1883)

  **Call shape [`pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1883):**

  ```lm2
  random\pcg_c\pcg_mcg_128_rxs_m_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2061) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  Source: [pcg_variants.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2061) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_77d9402eeed530c2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2061 (pcg-c: pcg_mcg_128_rxs_m_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2061) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

- [`random\pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1888)

  **Call shape [`pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1888):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rr_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1472) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  Source: [pcg_variants.h:1472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1472) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0aa19787a855ab51).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1472 (pcg-c: pcg_mcg_128_xsh_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1472) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

- [`random\pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1893)

  **Call shape [`pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1893):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rs_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1161) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  Source: [pcg_variants.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1161) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2d7001d0e0bceea0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1161 (pcg-c: pcg_mcg_128_xsh_rs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1161) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

- [`random\pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1898)

  **Call shape [`pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1898):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsl_rr_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2225) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  Source: [pcg_variants.h:2225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2225) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0898f8b101e7f21f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2225 (pcg-c: pcg_mcg_128_xsl_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2225) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

- [`random\pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1980)

  **Call shape [`pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1980):**

  ```lm2
  random\pcg_c\pcg_mcg_16_rxs_m_8_random_r(input_rng)
  ```

  <a id="worked-capi_4a0d30f716c037cc"></a>
  **LMX example · `pcg_mcg_16_rxs_m_8_random_r`**

  Compare the result of `pcg_mcg_16_rxs_m_8_random_r` with a reference value `expected` of the same type.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_mcg_16_rxs_m_8_random_r(rng)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [pcg_variants.h:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2006) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  Source: [pcg_variants.h:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2006) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4a0d30f716c037cc).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2006 (pcg-c: pcg_mcg_16_rxs_m_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2006) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

- [`random\pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1985)

  **Call shape [`pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1985):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rr_8_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1417) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  Source: [pcg_variants.h:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1417) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_abea6e4544cb03d8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1417 (pcg-c: pcg_mcg_16_xsh_rr_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1417) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

- [`random\pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1990)

  **Call shape [`pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1990):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rs_8_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1106) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  Source: [pcg_variants.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1106) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_533d0776b7e6f1a2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1106 (pcg-c: pcg_mcg_16_xsh_rs_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1106) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

- [`random\pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2051)

  **Call shape [`pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2051):**

  ```lm2
  random\pcg_c\pcg_mcg_32_rxs_m_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2024) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  Source: [pcg_variants.h:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2024) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0ca0c5a6a34aeb81).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2024 (pcg-c: pcg_mcg_32_rxs_m_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2024) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

- [`random\pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2056)

  **Call shape [`pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2056):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rr_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1435) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  Source: [pcg_variants.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1435) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_277c72e356ecdca0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1435 (pcg-c: pcg_mcg_32_xsh_rr_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1435) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

- [`random\pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2061)

  **Call shape [`pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2061):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rs_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1124) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  Source: [pcg_variants.h:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1124) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8e0a5d2e735bb2ae).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1124 (pcg-c: pcg_mcg_32_xsh_rs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1124) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

- [`random\pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2133)

  **Call shape [`pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2133):**

  ```lm2
  random\pcg_c\pcg_mcg_64_rxs_m_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2042) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  Source: [pcg_variants.h:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2042) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4eabf1e7d5578f80).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2042 (pcg-c: pcg_mcg_64_rxs_m_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2042) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

- [`random\pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2138)

  **Call shape [`pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2138):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rr_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1453) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  Source: [pcg_variants.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1453) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0af115dece32ab23).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1453 (pcg-c: pcg_mcg_64_xsh_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1453) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

- [`random\pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2143)

  **Call shape [`pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2143):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rs_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1142) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  Source: [pcg_variants.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1142) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c16a08d7e41b3471).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1142 (pcg-c: pcg_mcg_64_xsh_rs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1142) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

- [`random\pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2148)

  **Call shape [`pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2148):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsl_rr_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2206) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  Source: [pcg_variants.h:2206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2206) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2848bb94cae716e0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2206 (pcg-c: pcg_mcg_64_xsl_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2206) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

<a id="family-pcg-single"></a>
### PCG: shared stream parameter

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1903)

  **Call shape [`pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1903):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1831) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  Source: [pcg_variants.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1831) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f2900f5154f6f48d).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1831 (pcg-c: pcg_oneseq_128_rxs_m_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1831) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

- [`random\pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1859)

  **Call shape [`pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1859):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1572) · [LMX adapter: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

  Source: [pcg_variants.h:1572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1572) · [LMX adapter: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9e567e940e19edf3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1572 (pcg-c: pcg_oneseq_128_rxs_m_xs_128_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1572) · [LMX adapter: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

- [`random\pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1908)

  **Call shape [`pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1908):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rr_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1238) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  Source: [pcg_variants.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1238) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b6bec9dc7cf062b1).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1238 (pcg-c: pcg_oneseq_128_xsh_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1238) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

- [`random\pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1913)

  **Call shape [`pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1913):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rs_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-927) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  Source: [pcg_variants.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-927) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2fb1a8894ec065ae).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:927 (pcg-c: pcg_oneseq_128_xsh_rs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-927) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

- [`random\pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1918)

  **Call shape [`pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1918):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2102) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  Source: [pcg_variants.h:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2102) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_fde3e0f255b24e15).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2102 (pcg-c: pcg_oneseq_128_xsl_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2102) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

- [`random\pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1864)

  **Call shape [`pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1864):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2267) · [LMX adapter: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

  Source: [pcg_variants.h:2267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2267) · [LMX adapter: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_de869eca00a8218c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2267 (pcg-c: pcg_oneseq_128_xsl_rr_rr_128_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2267) · [LMX adapter: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

- [`random\pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1996)

  Generation functions for RXS M

  **Call shape [`pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1996):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_8_random_r(input_rng)
  ```

  <a id="worked-capi_501cd816b56f49a3"></a>
  **LMX example · `pcg_oneseq_16_rxs_m_8_random_r`**

  Compare the result of `pcg_oneseq_16_rxs_m_8_random_r` with a reference value `expected` of the same type.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_oneseq_16_rxs_m_8_random_r(rng)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [pcg_variants.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1776) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  Source: [pcg_variants.h:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1774) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975) · [pcg_variants.h:1776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1776) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_501cd816b56f49a3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1776 (pcg-c: pcg_oneseq_16_rxs_m_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1776) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

- [`random\pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1966)

  **Call shape [`pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1966):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1514) · [LMX adapter: random.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1961)

  Source: [pcg_variants.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1514) · [LMX adapter: random.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1961)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_69c1e0ffad3a33d4).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1514 (pcg-c: pcg_oneseq_16_rxs_m_xs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1514) · [LMX adapter: random.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1961)

- [`random\pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2002)

  Generation functions for XSH RR

  **Call shape [`pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2002):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rr_8_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1183) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  Source: [pcg_variants.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1181) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975) · [pcg_variants.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1183) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2c3feb7e0607a66a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1183 (pcg-c: pcg_oneseq_16_xsh_rr_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1183) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

- [`random\pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2008)

  Generation functions for XSH RS

  **Call shape [`pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2008):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rs_8_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-872) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  Source: [pcg_variants.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-870) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975) · [pcg_variants.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-872) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_fd3bdc617da22ae2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:872 (pcg-c: pcg_oneseq_16_xsh_rs_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-872) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

- [`random\pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2066)

  **Call shape [`pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2066):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1794) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  Source: [pcg_variants.h:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1794) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_bde30eabd2d27980).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1794 (pcg-c: pcg_oneseq_32_rxs_m_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1794) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

- [`random\pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2100)

  **Call shape [`pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2100):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1533) · [LMX adapter: random.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2095)

  Source: [pcg_variants.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1533) · [LMX adapter: random.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2095)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_71be1db371407af7).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1533 (pcg-c: pcg_oneseq_32_rxs_m_xs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1533) · [LMX adapter: random.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2095)

- [`random\pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2071)

  **Call shape [`pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2071):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rr_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1201) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  Source: [pcg_variants.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1201) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ecbe551e0259cbd6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1201 (pcg-c: pcg_oneseq_32_xsh_rr_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1201) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

- [`random\pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2076)

  **Call shape [`pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2076):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rs_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-890) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  Source: [pcg_variants.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-890) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_764b87aac1d83311).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:890 (pcg-c: pcg_oneseq_32_xsh_rs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-890) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

- [`random\pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2153)

  **Call shape [`pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2153):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1812) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  Source: [pcg_variants.h:1812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1812) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9847527ac1a0e84e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1812 (pcg-c: pcg_oneseq_64_rxs_m_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1812) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

- [`random\pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2198)

  **Call shape [`pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2198):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1552) · [LMX adapter: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

  Source: [pcg_variants.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1552) · [LMX adapter: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ea996d9a1817be5d).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1552 (pcg-c: pcg_oneseq_64_rxs_m_xs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1552) · [LMX adapter: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

- [`random\pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2158)

  **Call shape [`pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2158):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rr_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1219) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  Source: [pcg_variants.h:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1219) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a77e639a6f13317a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1219 (pcg-c: pcg_oneseq_64_xsh_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1219) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

- [`random\pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2163)

  **Call shape [`pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2163):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rs_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-908) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  Source: [pcg_variants.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-908) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0da45422c6fc092c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:908 (pcg-c: pcg_oneseq_64_xsh_rs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-908) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

- [`random\pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2169)

  Generation functions for XSL RR (only defined for "large" types)

  **Call shape [`pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2169):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2083) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  Source: [pcg_variants.h:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2081) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128) · [pcg_variants.h:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2083) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0f87796dc209ed7c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2083 (pcg-c: pcg_oneseq_64_xsl_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2083) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

- [`random\pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2204)

  Generation functions for XSL RR RR (only defined for "large" types)

  **Call shape [`pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2204):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2247) · [LMX adapter: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

  Source: [pcg_variants.h:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2245) · [LMX adapter: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193) · [pcg_variants.h:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2247) · [LMX adapter: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_77a2737c374e2d80).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2247 (pcg-c: pcg_oneseq_64_xsl_rr_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2247) · [LMX adapter: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

- [`random\pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2244)

  Generation functions for RXS M XS (no MCG versions because they don't make sense when you want to use the entire state)

  **Call shape [`pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2244):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1496) · [LMX adapter: random.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2237)

  Source: [pcg_variants.h:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1492) · [LMX adapter: random.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2237) · [pcg_variants.h:1496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1496) · [LMX adapter: random.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2237)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b2c1e9fde94e9d79).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1496 (pcg-c: pcg_oneseq_8_rxs_m_xs_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1496) · [LMX adapter: random.lm2:2237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2237)

<a id="family-pcg-selected"></a>
### PCG: selected stream

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2288)

  **Call shape [`pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2288):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1985) · [LMX adapter: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

  Source: [pcg_variants.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1985) · [LMX adapter: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1e3ad047327b06f9).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1985 (pcg-c: pcg_setseq_128_rxs_m_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1985) · [LMX adapter: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

- [`random\pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2274)

  **Call shape [`pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2274):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_xs_128_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1753) · [LMX adapter: random.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2269)

  Source: [pcg_variants.h:1753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1753) · [LMX adapter: random.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2269)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d6593826ea017c60).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1753 (pcg-c: pcg_setseq_128_rxs_m_xs_128_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1753) · [LMX adapter: random.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2269)

- [`random\pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2293)

  **Call shape [`pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2293):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rr_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1396) · [LMX adapter: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

  Source: [pcg_variants.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1396) · [LMX adapter: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d9da785e03a8d3d0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1396 (pcg-c: pcg_setseq_128_xsh_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1396) · [LMX adapter: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

- [`random\pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2298)

  **Call shape [`pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2298):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rs_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1085) · [LMX adapter: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

  Source: [pcg_variants.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1085) · [LMX adapter: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7bb626169480575f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1085 (pcg-c: pcg_setseq_128_xsh_rs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1085) · [LMX adapter: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

- [`random\pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2303)

  **Call shape [`pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2303):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2185) · [LMX adapter: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

  Source: [pcg_variants.h:2185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2185) · [LMX adapter: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c7a03c1ec5b081a6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2185 (pcg-c: pcg_setseq_128_xsl_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2185) · [LMX adapter: random.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2283)

- [`random\pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2279)

  **Call shape [`pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2279):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2351) · [LMX adapter: random.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2269)

  Source: [pcg_variants.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2351) · [LMX adapter: random.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2269)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1ce9daa6b8d090b5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2351 (pcg-c: pcg_setseq_128_xsl_rr_rr_128_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2351) · [LMX adapter: random.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2269)

- [`random\pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2330)

  **Call shape [`pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2330):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_8_random_r(input_rng)
  ```

  <a id="worked-capi_db8d67e833c630e5"></a>
  **LMX example · `pcg_setseq_16_rxs_m_8_random_r`**

  Compare the result of `pcg_setseq_16_rxs_m_8_random_r` with a reference value `expected` of the same type.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_setseq_16_rxs_m_8_random_r(rng)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [pcg_variants.h:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1926) · [LMX adapter: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

  Source: [pcg_variants.h:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1926) · [LMX adapter: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_db8d67e833c630e5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1926 (pcg-c: pcg_setseq_16_rxs_m_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1926) · [LMX adapter: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

- [`random\pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2321)

  **Call shape [`pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2321):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_xs_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1692) · [LMX adapter: random.lm2:2316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2316)

  Source: [pcg_variants.h:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1692) · [LMX adapter: random.lm2:2316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2316)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9917aa21848abd92).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1692 (pcg-c: pcg_setseq_16_rxs_m_xs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1692) · [LMX adapter: random.lm2:2316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2316)

- [`random\pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2335)

  **Call shape [`pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2335):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rr_8_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1335) · [LMX adapter: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

  Source: [pcg_variants.h:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1335) · [LMX adapter: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_36c6e3955e48cd84).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1335 (pcg-c: pcg_setseq_16_xsh_rr_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1335) · [LMX adapter: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

- [`random\pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2340)

  **Call shape [`pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2340):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rs_8_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1024) · [LMX adapter: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

  Source: [pcg_variants.h:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1024) · [LMX adapter: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_828aa695ecd56059).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1024 (pcg-c: pcg_setseq_16_xsh_rs_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1024) · [LMX adapter: random.lm2:2325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2325)

- [`random\pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2358)

  **Call shape [`pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2358):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1945) · [LMX adapter: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

  Source: [pcg_variants.h:1945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1945) · [LMX adapter: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1aae5abebec41f39).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1945 (pcg-c: pcg_setseq_32_rxs_m_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1945) · [LMX adapter: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

- [`random\pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2377)

  **Call shape [`pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2377):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_xs_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1712) · [LMX adapter: random.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2372)

  Source: [pcg_variants.h:1712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1712) · [LMX adapter: random.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2372)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f8b5b23420d6496a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1712 (pcg-c: pcg_setseq_32_rxs_m_xs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1712) · [LMX adapter: random.lm2:2372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2372)

- [`random\pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2363)

  **Call shape [`pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2363):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rr_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1355) · [LMX adapter: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

  Source: [pcg_variants.h:1355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1355) · [LMX adapter: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_be263e99412a18e7).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1355 (pcg-c: pcg_setseq_32_xsh_rr_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1355) · [LMX adapter: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

- [`random\pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2368)

  **Call shape [`pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2368):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rs_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1044) · [LMX adapter: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

  Source: [pcg_variants.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1044) · [LMX adapter: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9758ef78d9119c61).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1044 (pcg-c: pcg_setseq_32_xsh_rs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1044) · [LMX adapter: random.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2353)

- [`random\pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2395)

  **Call shape [`pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2395):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1964) · [LMX adapter: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

  Source: [pcg_variants.h:1964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1964) · [LMX adapter: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1e892625cefd4c06).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1964 (pcg-c: pcg_setseq_64_rxs_m_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1964) · [LMX adapter: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

- [`random\pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2419)

  **Call shape [`pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2419):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_xs_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1732) · [LMX adapter: random.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2414)

  Source: [pcg_variants.h:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1732) · [LMX adapter: random.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2414)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0f124a7d240347c6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1732 (pcg-c: pcg_setseq_64_rxs_m_xs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1732) · [LMX adapter: random.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2414)

- [`random\pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2400)

  **Call shape [`pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2400):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rr_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1375) · [LMX adapter: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

  Source: [pcg_variants.h:1375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1375) · [LMX adapter: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7f3ece29f5af3379).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1375 (pcg-c: pcg_setseq_64_xsh_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1375) · [LMX adapter: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

  <a id="scenario-pcg-repeatable-sequence"></a>
  **A reproducible random sequence**

  Initialize two PCG generators with state 42 and stream number 54. Draw six 32-bit values from each and compare them. Also check the first two values against fixed reference numbers.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/random.lm2"

  PcgRepeatableSequence:
      return: int
      run:
          random\pcg_c\struct_pcg_state_setseq_64: first second
          [6]uint32_t: sequence
          random\pcg_setseq_64_srandom_r(@first 42 54)
          random\pcg_setseq_64_srandom_r(@second 42 54)
          int: i := 0
          while: i < 6
              sequence[i] := random\pcg_setseq_64_xsh_rr_32_random_r(@first)
              Standard\assert(sequence[i] = random\pcg_setseq_64_xsh_rr_32_random_r(@second))
              i := i + 1
          Standard\assert(sequence[0] = 2707161783)
          Standard\assert(sequence[1] = 2068313097)
          Standard\puts("repeatable prefix = 2707161783, 2068313097")
          return: 0
  ```

  Both generators produce the same sequence, starting with 2,707,161,783 and 2,068,313,097. Saving the initialization pair makes a randomized experiment reproducible.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-repeatable-sequence.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-repeatable-sequence.lm3&lang=en&ref=main#line-1)

- [`random\pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2405)

  **Call shape [`pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2405):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rs_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1064) · [LMX adapter: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

  Source: [pcg_variants.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1064) · [LMX adapter: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_42ab6e6f1c355ff0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1064 (pcg-c: pcg_setseq_64_xsh_rs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1064) · [LMX adapter: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

- [`random\pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2410)

  **Call shape [`pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2410):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2164) · [LMX adapter: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

  Source: [pcg_variants.h:2164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2164) · [LMX adapter: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_29ca632a6853e939).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2164 (pcg-c: pcg_setseq_64_xsl_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2164) · [LMX adapter: random.lm2:2390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2390)

- [`random\pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2424)

  **Call shape [`pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2424):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2330) · [LMX adapter: random.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2414)

  Source: [pcg_variants.h:2330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2330) · [LMX adapter: random.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2414)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_598626ceda32126a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2330 (pcg-c: pcg_setseq_64_xsl_rr_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2330) · [LMX adapter: random.lm2:2414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2414)

- [`random\pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2442)

  **Call shape [`pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2442):**

  ```lm2
  random\pcg_c\pcg_setseq_8_rxs_m_xs_8_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1672) · [LMX adapter: random.lm2:2437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2437)

  Source: [pcg_variants.h:1672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1672) · [LMX adapter: random.lm2:2437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2437)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8e1987c97a9fcb15).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1672 (pcg-c: pcg_setseq_8_rxs_m_xs_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1672) · [LMX adapter: random.lm2:2437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2437)

<a id="family-pcg-unique"></a>
### PCG: per-instance stream

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1923)

  **Call shape [`pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1923):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1906) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  Source: [pcg_variants.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1906) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ace26f722be6be78).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1906 (pcg-c: pcg_unique_128_rxs_m_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1906) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

- [`random\pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1869)

  **Call shape [`pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1869):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_xs_128_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1651) · [LMX adapter: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

  Source: [pcg_variants.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1651) · [LMX adapter: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_687725c376c067dd).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1651 (pcg-c: pcg_unique_128_rxs_m_xs_128_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1651) · [LMX adapter: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

- [`random\pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1928)

  **Call shape [`pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1928):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rr_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1314) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  Source: [pcg_variants.h:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1314) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a2a3164ab737df18).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1314 (pcg-c: pcg_unique_128_xsh_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1314) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

- [`random\pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1933)

  **Call shape [`pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1933):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rs_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1003) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  Source: [pcg_variants.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1003) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_343d22021f071ed6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1003 (pcg-c: pcg_unique_128_xsh_rs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1003) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

- [`random\pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1938)

  **Call shape [`pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1938):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2142) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  Source: [pcg_variants.h:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2142) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_21f5ebf28e82bc49).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2142 (pcg-c: pcg_unique_128_xsl_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2142) · [LMX adapter: random.lm2:1878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1878)

- [`random\pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1874)

  **Call shape [`pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1874):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_rr_128_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2308) · [LMX adapter: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

  Source: [pcg_variants.h:2308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2308) · [LMX adapter: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_41b45c27e0f3708b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2308 (pcg-c: pcg_unique_128_xsl_rr_rr_128_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2308) · [LMX adapter: random.lm2:1854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1854)

- [`random\pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2013)

  **Call shape [`pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2013):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_8_random_r(input_rng)
  ```

  <a id="worked-capi_0fb0e028e13e6874"></a>
  **LMX example · `pcg_unique_16_rxs_m_8_random_r`**

  Compare the result of `pcg_unique_16_rxs_m_8_random_r` with a reference value `expected` of the same type.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_unique_16_rxs_m_8_random_r(rng)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [pcg_variants.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1851) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  Source: [pcg_variants.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1851) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0fb0e028e13e6874).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1851 (pcg-c: pcg_unique_16_rxs_m_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1851) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

- [`random\pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1971)

  **Call shape [`pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1971):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_xs_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1593) · [LMX adapter: random.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1961)

  Source: [pcg_variants.h:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1593) · [LMX adapter: random.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1961)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7fd1b4c759f962f3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1593 (pcg-c: pcg_unique_16_rxs_m_xs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1593) · [LMX adapter: random.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1961)

- [`random\pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2018)

  **Call shape [`pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2018):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rr_8_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1259) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  Source: [pcg_variants.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1259) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_41925012425037b2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1259 (pcg-c: pcg_unique_16_xsh_rr_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1259) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

- [`random\pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2023)

  **Call shape [`pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2023):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rs_8_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-948) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  Source: [pcg_variants.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-948) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b253331a369dae01).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:948 (pcg-c: pcg_unique_16_xsh_rs_8_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-948) · [LMX adapter: random.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1975)

- [`random\pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2081)

  **Call shape [`pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2081):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1869) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  Source: [pcg_variants.h:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1869) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_5ffe36aabe0f37a9).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1869 (pcg-c: pcg_unique_32_rxs_m_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1869) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

- [`random\pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2105)

  **Call shape [`pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2105):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_xs_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1612) · [LMX adapter: random.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2095)

  Source: [pcg_variants.h:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1612) · [LMX adapter: random.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2095)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_200e15fa28cc0978).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1612 (pcg-c: pcg_unique_32_rxs_m_xs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1612) · [LMX adapter: random.lm2:2095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2095)

- [`random\pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2086)

  **Call shape [`pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2086):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rr_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1277) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  Source: [pcg_variants.h:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1277) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c754f0c1421617b6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1277 (pcg-c: pcg_unique_32_xsh_rr_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1277) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

- [`random\pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2091)

  **Call shape [`pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2091):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rs_16_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-966) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  Source: [pcg_variants.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-966) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0003c362653ff32c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:966 (pcg-c: pcg_unique_32_xsh_rs_16_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-966) · [LMX adapter: random.lm2:2046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2046)

- [`random\pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2174)

  **Call shape [`pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2174):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1887) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  Source: [pcg_variants.h:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1887) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a0e836d96266bb17).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1887 (pcg-c: pcg_unique_64_rxs_m_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1887) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

- [`random\pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2209)

  **Call shape [`pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2209):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_xs_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1631) · [LMX adapter: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

  Source: [pcg_variants.h:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1631) · [LMX adapter: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2ed62443c2af5792).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1631 (pcg-c: pcg_unique_64_rxs_m_xs_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1631) · [LMX adapter: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

- [`random\pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2179)

  **Call shape [`pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2179):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rr_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1295) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  Source: [pcg_variants.h:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1295) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f6085746025dfd64).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1295 (pcg-c: pcg_unique_64_xsh_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1295) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

- [`random\pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2184)

  **Call shape [`pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2184):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rs_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-984) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  Source: [pcg_variants.h:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-984) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_dfb0c29775d6ec81).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:984 (pcg-c: pcg_unique_64_xsh_rs_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-984) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

- [`random\pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2189)

  **Call shape [`pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2189):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_32_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2123) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  Source: [pcg_variants.h:2123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2123) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_492c61ae407faf76).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2123 (pcg-c: pcg_unique_64_xsl_rr_32_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2123) · [LMX adapter: random.lm2:2128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2128)

- [`random\pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2214)

  **Call shape [`pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2214):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_rr_64_random_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2288) · [LMX adapter: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

  Source: [pcg_variants.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2288) · [LMX adapter: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3e9c4cccb29354b5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2288 (pcg-c: pcg_unique_64_xsl_rr_rr_64_random_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2288) · [LMX adapter: random.lm2:2193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2193)

<a id="purpose-bounded"></a>
## Bounded ranges and distributions

A bounded generator accepts a bound or distribution parameters. Use that interface when the result must follow a specified range.


<a id="family-random-bounded"></a>
### Values in a specified range

| Arguments | Meaning and use |
| --- | --- |
| `r`, `rng`, `state` | Mutable generator state; no-argument forms use shared state. |
| `lower_inc`, `higher_inc` | Lower and upper `gb_random_range_*` bounds. Uniform/SDL_randf forms return a number in [0, 1). |

- [`random\randf`](../../docs/core_catalog/bindings/random.lm2#L3208)

  Generate a uniform pseudo-random floating point number less than 1.0

  **Result:** a random value in the range of [0.0, 1.0).

  **Call shape [`SDL_randf`](../../docs/core_catalog/bindings/random.lm2#L3208):**

  ```lm2
  random\sdl\randf()
  ```

  <a id="worked-capi_fa146755d939bb57"></a>
  **LMX example · `SDL_randf`**

  Measure how far the result of `randf` lies from `reference`.

  ```lm2
  float: observed := random\sdl\randf(), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  <details>
  <summary>Details from the library documentation</summary>

  If you want reproducible output, be sure to initialize with SDL_srand()
  first.

  There are no guarantees as to the quality of the random sequence produced,
  and this should not be used for security (cryptography, passwords) or where
  money is on the line (loot-boxes, casinos). There are many random number
  libraries available with different characteristics and you should pick one
  of those to meet any serious needs.

  threadsafety: All calls should be made from a single thread

  since: This function is available since SDL 3.2.0.

  sa: SDL_srand
  sa: SDL_rand

  </details>

  **C implementation:** [SDL_random.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-46)

  Source: [SDL_stdinc.h:4338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4338) · [LMX adapter: random.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3201) · [SDL_stdinc.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4359) · [LMX adapter: random.lm2:3201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3201)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fa146755d939bb57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_randf](https://wiki.libsdl.org/SDL3/SDL_randf) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\randf_r`](../../docs/core_catalog/bindings/random.lm2#L3231)

  Generate a uniform pseudo-random floating point number less than 1.0

  **Result:** a random value in the range of [0.0, 1.0).

  **Call shape [`SDL_randf_r`](../../docs/core_catalog/bindings/random.lm2#L3231):**

  ```lm2
  random\sdl\randf_r(input_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you want reproducible output, be sure to initialize with SDL_srand()
  first.

  There are no guarantees as to the quality of the random sequence produced,
  and this should not be used for security (cryptography, passwords) or where
  money is on the line (loot-boxes, casinos). There are many random number
  libraries available with different characteristics and you should pick one
  of those to meet any serious needs.

  threadsafety: This function is thread-safe, as long as the state pointer
  isn't shared between threads.

  since: This function is available since SDL 3.2.0.

  sa: SDL_rand_bits_r
  sa: SDL_rand_r
  sa: SDL_randf

  </details>

  **C implementation:** [SDL_random.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_random.c&lang=en#line-110)

  Source: [SDL_stdinc.h:4419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4419) · [LMX adapter: random.lm2:3224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3224) · [SDL_stdinc.h:4444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-4444) · [LMX adapter: random.lm2:3224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3224)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d7795d9c5525cde1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_randf_r](https://wiki.libsdl.org/SDL3/SDL_randf_r) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`random\c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3537)

  Enabled by default in the complete mathematical target. This uses the current permissive implementations selected instead of GPL Cubature.

  **Call shape [`c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3537):**

  ```lm2
  random\xoshiro\c99_gsl_rng_uniform(input_rng)
  ```

  **Implementation in header:** [c99_gsl.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=en#line-34) · [LMX adapter: random.lm2:3529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3529)

  Source: [c99_gsl.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=en#line-27) · [LMX adapter: random.lm2:3529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3529) · [c99_gsl.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_gsl.h&lang=en#line-34) · [LMX adapter: random.lm2:3529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3529)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_f2f92e1e72142ad3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

- [`random\random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L378)

  **Call shape [`gb_random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L378):**

  ```lm2
  random\gb\random_range_f64(input_r input_lower_inc input_higher_inc)
  ```

  **Implementation in header:** [gb.h:8959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8959) · [LMX adapter: random.lm2:370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-370)

  Source: [gb.h:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2143) · [LMX adapter: random.lm2:370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-370)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ccf0940d17054247).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2143 (gb: gb_random_range_f64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2143) · [LMX adapter: random.lm2:370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-370)

- [`random\random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L391)

  **Call shape [`gb_random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L391):**

  ```lm2
  random\gb\random_range_i64(input_r input_lower_inc input_higher_inc)
  ```

  **Implementation in header:** [gb.h:8914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8914) · [LMX adapter: random.lm2:383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-383)

  Source: [gb.h:2141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2141) · [LMX adapter: random.lm2:383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-383)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_278c8e3b0a9f02d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2141 (gb: gb_random_range_i64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2141) · [LMX adapter: random.lm2:383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-383)

- [`random\random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L404)

  **Call shape [`gb_random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L404):**

  ```lm2
  random\gb\random_range_isize(input_r input_lower_inc input_higher_inc)
  ```

  **Implementation in header:** [gb.h:8923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8923) · [LMX adapter: random.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-396)

  Source: [gb.h:2142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2142) · [LMX adapter: random.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-396)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_532176c5187f581a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2142 (gb: gb_random_range_isize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2142) · [LMX adapter: random.lm2:396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-396)

- [`random\lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3544)

  Uniform dyadic double in [0, 1), using the high 53 bits.

  **Call shape [`lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L3544):**

  ```lm2
  random\xoshiro\lmx_rng_uniform(input_rng)
  ```

  **C implementation:** [scientific_rng.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-232)

  Source: [lmx_rng.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-16) · [LMX adapter: random.lm2:3529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3529) · [lmx_rng.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-17) · [LMX adapter: random.lm2:3529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3529)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_134ad63c085e06c4).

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
          random\xoshiro\lmx_rng: a b
          random\lmx_rng_seed(@a 2026)
          random\lmx_rng_seed(@b 2026)
          double: first := 0
          int: i := 0
          while: i < 8
              double:
                  x := random\lmx_rng_uniform(@a)
                  y := random\lmx_rng_uniform(@b)
              Standard\assert(x = y && x >= 0 && x < 1)
              if: i = 0
                  first := x
              i := i + 1
          Standard\assert(first = 0.5737315027932676)
          Standard\puts("8 uniform coordinates reproduced in [0,1)")
          return: 0
  ```

  All eight pairs match and stay within the bounds. The first sample is also checked against 0.5737315027932676; reusing the seed reproduces the whole set.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_repeatable_uniform.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_repeatable_uniform.lm3&lang=en&ref=main#line-1)

<a id="family-pcg-common-2"></a>
### PCG: shared transformations

**Arguments:** `bound` — Positive upper bound: result lies in [0, bound). Uses the shared PCG state.

- [`random\pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2625)

  **Call shape [`pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2625):**

  ```lm2
  random\pcg_c\pcg32_boundedrand(input_bound)
  ```

  <a id="worked-capi_e504df620dea81e7"></a>
  **LMX example · `pcg32_boundedrand`**

  Roll a six-sided die.

  ```lm2
  uint32_t: sides := 6, face := random\pcg_c\pcg32_boundedrand(sides) + 1
  ```

  The call yields 0 through 5. Adding one produces 1 through 6.

  **C implementation:** [pcg-global-32.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-40)

  Source: [pcg_variants.h:2495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2495) · [LMX adapter: random.lm2:2620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2620)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e504df620dea81e7).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2495 (pcg-c: pcg32_boundedrand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2495) · [LMX adapter: random.lm2:2620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2620)

- [`random\pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2676)

  **Call shape [`pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2676):**

  ```lm2
  random\pcg_c\pcg64_boundedrand(input_bound)
  ```

  Source: [pcg_variants.h:2501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2501) · [LMX adapter: random.lm2:2671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2671)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ee018d3b2a88ffb2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2501 (pcg-c: pcg64_boundedrand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2501) · [LMX adapter: random.lm2:2671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2671)

<a id="family-pcg-mcg-2"></a>
### PCG: multiplicative generator

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L893)

  **Call shape [`pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L893):**

  ```lm2
  random\pcg_c\pcg_mcg_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2069) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  Source: [pcg_variants.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2069) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4e620ae50ec0a2a3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2069 (pcg-c: pcg_mcg_128_rxs_m_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2069) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

- [`random\pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L899)

  **Call shape [`pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L899):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1480) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  Source: [pcg_variants.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1480) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e011c8c5d78fca7c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1480 (pcg-c: pcg_mcg_128_xsh_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1480) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

- [`random\pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L905)

  **Call shape [`pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L905):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1169) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  Source: [pcg_variants.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1169) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_481a05759909255e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1169 (pcg-c: pcg_mcg_128_xsh_rs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1169) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

- [`random\pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L911)

  **Call shape [`pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L911):**

  ```lm2
  random\pcg_c\pcg_mcg_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2233) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  Source: [pcg_variants.h:2233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2233) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a09850d8391e1f73).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2233 (pcg-c: pcg_mcg_128_xsl_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2233) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

- [`random\pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1033)

  **Call shape [`pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1033):**

  ```lm2
  random\pcg_c\pcg_mcg_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  <a id="worked-capi_384b5e895951fe18"></a>
  **LMX example · `pcg_mcg_16_rxs_m_8_boundedrand_r`**

  Compare the result of `pcg_mcg_16_rxs_m_8_boundedrand_r` with a reference value `expected` of the same type.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_mcg_16_rxs_m_8_boundedrand_r(rng bound)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [pcg_variants.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2013) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  Source: [pcg_variants.h:2013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2013) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_384b5e895951fe18).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2013 (pcg-c: pcg_mcg_16_rxs_m_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2013) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

- [`random\pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1039)

  **Call shape [`pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1039):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1424) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  Source: [pcg_variants.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1424) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_58a5d7e9a6f8b73b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1424 (pcg-c: pcg_mcg_16_xsh_rr_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1424) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

- [`random\pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1045)

  **Call shape [`pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1045):**

  ```lm2
  random\pcg_c\pcg_mcg_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1113) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  Source: [pcg_variants.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1113) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1253f0c848c86fef).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1113 (pcg-c: pcg_mcg_16_xsh_rs_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1113) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

- [`random\pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1093)

  **Call shape [`pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1093):**

  ```lm2
  random\pcg_c\pcg_mcg_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2031) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  Source: [pcg_variants.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2031) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c2232d81c13ec2d6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2031 (pcg-c: pcg_mcg_32_rxs_m_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2031) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

- [`random\pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1099)

  **Call shape [`pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1099):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1442) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  Source: [pcg_variants.h:1442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1442) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f2a5d2e6d270736a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1442 (pcg-c: pcg_mcg_32_xsh_rr_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1442) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

- [`random\pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1105)

  **Call shape [`pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1105):**

  ```lm2
  random\pcg_c\pcg_mcg_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1131) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  Source: [pcg_variants.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1131) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_87bc803d70e66f80).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1131 (pcg-c: pcg_mcg_32_xsh_rs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1131) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

- [`random\pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1215)

  **Call shape [`pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1215):**

  ```lm2
  random\pcg_c\pcg_mcg_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2049) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  Source: [pcg_variants.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2049) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_bb976145bbab438d).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2049 (pcg-c: pcg_mcg_64_rxs_m_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2049) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

- [`random\pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1221)

  **Call shape [`pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1221):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1460) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  Source: [pcg_variants.h:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1460) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_71d47cccf9a07b6f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1460 (pcg-c: pcg_mcg_64_xsh_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1460) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

- [`random\pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1227)

  **Call shape [`pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1227):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1149) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  Source: [pcg_variants.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1149) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f11aa83b64a612f3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1149 (pcg-c: pcg_mcg_64_xsh_rs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1149) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

- [`random\pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1233)

  **Call shape [`pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1233):**

  ```lm2
  random\pcg_c\pcg_mcg_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2213) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  Source: [pcg_variants.h:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2213) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_eff099859e59ff83).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2213 (pcg-c: pcg_mcg_64_xsl_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2213) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

<a id="family-pcg-single-2"></a>
### PCG: shared stream parameter

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L917)

  **Call shape [`pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L917):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1839) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  Source: [pcg_variants.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1839) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4b06a58d11c610b5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1839 (pcg-c: pcg_oneseq_128_rxs_m_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1839) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

- [`random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L819)

  **Call shape [`pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L819):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1581) · [LMX adapter: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

  Source: [pcg_variants.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1581) · [LMX adapter: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d1e139d4cafa5abb).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1581 (pcg-c: pcg_oneseq_128_rxs_m_xs_128_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1581) · [LMX adapter: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

- [`random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L923)

  **Call shape [`pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L923):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1247) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  Source: [pcg_variants.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1247) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_41828eb97a01a35d).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1247 (pcg-c: pcg_oneseq_128_xsh_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1247) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

- [`random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L929)

  **Call shape [`pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L929):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-936) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  Source: [pcg_variants.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-936) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9e4a0170375de54b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:936 (pcg-c: pcg_oneseq_128_xsh_rs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-936) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

- [`random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L935)

  **Call shape [`pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L935):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2111) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  Source: [pcg_variants.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2111) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_39f119b0afdb77f5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2111 (pcg-c: pcg_oneseq_128_xsl_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2111) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

- [`random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L825)

  **Call shape [`pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L825):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2276) · [LMX adapter: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

  Source: [pcg_variants.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2276) · [LMX adapter: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f3ca2055211e8cd1).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2276 (pcg-c: pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2276) · [LMX adapter: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

- [`random\pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1051)

  **Call shape [`pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1051):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  <a id="worked-capi_97bfb1fd1d0e92c1"></a>
  **LMX example · `pcg_oneseq_16_rxs_m_8_boundedrand_r`**

  Compare the result of `pcg_oneseq_16_rxs_m_8_boundedrand_r` with a reference value `expected` of the same type.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_oneseq_16_rxs_m_8_boundedrand_r(rng bound)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [pcg_variants.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1783) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  Source: [pcg_variants.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1783) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_97bfb1fd1d0e92c1).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1783 (pcg-c: pcg_oneseq_16_rxs_m_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1783) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

- [`random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L971)

  **Call shape [`pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L971):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1522) · [LMX adapter: random.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-964)

  Source: [pcg_variants.h:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1522) · [LMX adapter: random.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-964)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_98df24e0a4a0672a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1522 (pcg-c: pcg_oneseq_16_rxs_m_xs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1522) · [LMX adapter: random.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-964)

- [`random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1057)

  **Call shape [`pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1057):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1190) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  Source: [pcg_variants.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1190) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4edc5709be983b83).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1190 (pcg-c: pcg_oneseq_16_xsh_rr_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1190) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

- [`random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1063)

  **Call shape [`pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1063):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-879) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  Source: [pcg_variants.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-879) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_34f7bac947f1ce0b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:879 (pcg-c: pcg_oneseq_16_xsh_rs_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-879) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

- [`random\pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1111)

  **Call shape [`pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1111):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1801) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  Source: [pcg_variants.h:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1801) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_caf983b07d91275e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1801 (pcg-c: pcg_oneseq_32_rxs_m_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1801) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

- [`random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1153)

  **Call shape [`pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1153):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1541) · [LMX adapter: random.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1146)

  Source: [pcg_variants.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1541) · [LMX adapter: random.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1146)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_06cb0d49ee1593be).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1541 (pcg-c: pcg_oneseq_32_rxs_m_xs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1541) · [LMX adapter: random.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1146)

- [`random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1117)

  **Call shape [`pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1117):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1208) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  Source: [pcg_variants.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1208) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1ddc73ea577e45cc).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1208 (pcg-c: pcg_oneseq_32_xsh_rr_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1208) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

- [`random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1123)

  **Call shape [`pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1123):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-897) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  Source: [pcg_variants.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-897) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3f367bcec7a5febd).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:897 (pcg-c: pcg_oneseq_32_xsh_rs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-897) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

- [`random\pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1239)

  **Call shape [`pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1239):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1819) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  Source: [pcg_variants.h:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1819) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_94c4431a0cbfb22a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1819 (pcg-c: pcg_oneseq_64_rxs_m_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1819) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

- [`random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1293)

  **Call shape [`pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1293):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1560) · [LMX adapter: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

  Source: [pcg_variants.h:1560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1560) · [LMX adapter: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_976f47f7cd46e142).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1560 (pcg-c: pcg_oneseq_64_rxs_m_xs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1560) · [LMX adapter: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

- [`random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1245)

  **Call shape [`pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1245):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1226) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  Source: [pcg_variants.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1226) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a02c6db75b7a7d7d).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1226 (pcg-c: pcg_oneseq_64_xsh_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1226) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

- [`random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1251)

  **Call shape [`pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1251):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-915) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  Source: [pcg_variants.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-915) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_cdb85f61eb9afb9b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:915 (pcg-c: pcg_oneseq_64_xsh_rs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-915) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

- [`random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1257)

  **Call shape [`pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1257):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2090) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  Source: [pcg_variants.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2090) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8f02453f3820eabd).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2090 (pcg-c: pcg_oneseq_64_xsl_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2090) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

- [`random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1299)

  **Call shape [`pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1299):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2255) · [LMX adapter: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

  Source: [pcg_variants.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2255) · [LMX adapter: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_90e6cf3d9c7d4335).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2255 (pcg-c: pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2255) · [LMX adapter: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

- [`random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1367)

  **Call shape [`pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1367):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1503) · [LMX adapter: random.lm2:1360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1360)

  Source: [pcg_variants.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1503) · [LMX adapter: random.lm2:1360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1360)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b9573cac2996157a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1503 (pcg-c: pcg_oneseq_8_rxs_m_xs_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1503) · [LMX adapter: random.lm2:1360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1360)

<a id="family-pcg-selected-2"></a>
### PCG: selected stream

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1465)

  **Call shape [`pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1465):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1994) · [LMX adapter: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

  Source: [pcg_variants.h:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1994) · [LMX adapter: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1074f7f1a48f2ea6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1994 (pcg-c: pcg_setseq_128_rxs_m_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1994) · [LMX adapter: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

- [`random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1425)

  **Call shape [`pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1425):**

  ```lm2
  random\pcg_c\pcg_setseq_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1762) · [LMX adapter: random.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1418)

  Source: [pcg_variants.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1762) · [LMX adapter: random.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1418)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_36fe166bf0766b61).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1762 (pcg-c: pcg_setseq_128_rxs_m_xs_128_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1762) · [LMX adapter: random.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1418)

- [`random\pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1471)

  **Call shape [`pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1471):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1405) · [LMX adapter: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

  Source: [pcg_variants.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1405) · [LMX adapter: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_44af70dac4e90a67).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1405 (pcg-c: pcg_setseq_128_xsh_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1405) · [LMX adapter: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

- [`random\pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1477)

  **Call shape [`pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1477):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1094) · [LMX adapter: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

  Source: [pcg_variants.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1094) · [LMX adapter: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7310bb1a8058bac8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1094 (pcg-c: pcg_setseq_128_xsh_rs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1094) · [LMX adapter: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

- [`random\pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1483)

  **Call shape [`pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1483):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2194) · [LMX adapter: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

  Source: [pcg_variants.h:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2194) · [LMX adapter: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c58a2a71bd63f583).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2194 (pcg-c: pcg_setseq_128_xsl_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2194) · [LMX adapter: random.lm2:1458](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1458)

- [`random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1431)

  **Call shape [`pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1431):**

  ```lm2
  random\pcg_c\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2360) · [LMX adapter: random.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1418)

  Source: [pcg_variants.h:2360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2360) · [LMX adapter: random.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1418)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a7f1ebc8b6bea40a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2360 (pcg-c: pcg_setseq_128_xsl_rr_rr_128_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2360) · [LMX adapter: random.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1418)

- [`random\pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1529)

  **Call shape [`pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1529):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  <a id="worked-capi_0f74905c382ddc8b"></a>
  **LMX example · `pcg_setseq_16_rxs_m_8_boundedrand_r`**

  Compare the result of `pcg_setseq_16_rxs_m_8_boundedrand_r` with a reference value `expected` of the same type.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_setseq_16_rxs_m_8_boundedrand_r(rng bound)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [pcg_variants.h:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1934) · [LMX adapter: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

  Source: [pcg_variants.h:1934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1934) · [LMX adapter: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0f74905c382ddc8b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1934 (pcg-c: pcg_setseq_16_rxs_m_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1934) · [LMX adapter: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

- [`random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1495)

  **Call shape [`pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1495):**

  ```lm2
  random\pcg_c\pcg_setseq_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1700) · [LMX adapter: random.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1488)

  Source: [pcg_variants.h:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1700) · [LMX adapter: random.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1488)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3cc90009c1248fae).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1700 (pcg-c: pcg_setseq_16_rxs_m_xs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1700) · [LMX adapter: random.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1488)

- [`random\pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1535)

  **Call shape [`pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1535):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1343) · [LMX adapter: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

  Source: [pcg_variants.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1343) · [LMX adapter: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d8c302c078c50d78).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1343 (pcg-c: pcg_setseq_16_xsh_rr_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1343) · [LMX adapter: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

- [`random\pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1541)

  **Call shape [`pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1541):**

  ```lm2
  random\pcg_c\pcg_setseq_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1032) · [LMX adapter: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

  Source: [pcg_variants.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1032) · [LMX adapter: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1115b67dc4f4daf6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1032 (pcg-c: pcg_setseq_16_xsh_rs_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1032) · [LMX adapter: random.lm2:1522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1522)

- [`random\pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1553)

  **Call shape [`pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1553):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1953) · [LMX adapter: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

  Source: [pcg_variants.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1953) · [LMX adapter: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0977ea334dbdc8bf).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1953 (pcg-c: pcg_setseq_32_rxs_m_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1953) · [LMX adapter: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

- [`random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1577)

  **Call shape [`pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1577):**

  ```lm2
  random\pcg_c\pcg_setseq_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1720) · [LMX adapter: random.lm2:1570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1570)

  Source: [pcg_variants.h:1720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1720) · [LMX adapter: random.lm2:1570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1570)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e60e5e0bff393dff).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1720 (pcg-c: pcg_setseq_32_rxs_m_xs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1720) · [LMX adapter: random.lm2:1570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1570)

- [`random\pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1559)

  **Call shape [`pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1559):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1363) · [LMX adapter: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

  Source: [pcg_variants.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1363) · [LMX adapter: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c5525100d130cb68).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1363 (pcg-c: pcg_setseq_32_xsh_rr_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1363) · [LMX adapter: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

- [`random\pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1565)

  **Call shape [`pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1565):**

  ```lm2
  random\pcg_c\pcg_setseq_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1052) · [LMX adapter: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

  Source: [pcg_variants.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1052) · [LMX adapter: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c515d2fbd2c59c89).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1052 (pcg-c: pcg_setseq_32_xsh_rs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1052) · [LMX adapter: random.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1546)

- [`random\pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1611)

  **Call shape [`pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1611):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1972) · [LMX adapter: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

  Source: [pcg_variants.h:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1972) · [LMX adapter: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_de7fbee6a5ef8cb0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1972 (pcg-c: pcg_setseq_64_rxs_m_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1972) · [LMX adapter: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

- [`random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1641)

  **Call shape [`pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1641):**

  ```lm2
  random\pcg_c\pcg_setseq_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1740) · [LMX adapter: random.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1634)

  Source: [pcg_variants.h:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1740) · [LMX adapter: random.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1634)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7f160badbf351733).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1740 (pcg-c: pcg_setseq_64_rxs_m_xs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1740) · [LMX adapter: random.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1634)

- [`random\pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1617)

  **Call shape [`pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1617):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1383) · [LMX adapter: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

  Source: [pcg_variants.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1383) · [LMX adapter: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f0d444d7d4a762b2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1383 (pcg-c: pcg_setseq_64_xsh_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1383) · [LMX adapter: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

  <a id="scenario-pcg-six-sided-die"></a>
  **A die without modulo bias**

  Simulate six die rolls with PCG initialized to state 42 and stream 54. boundedrand_r selects 0 through 5 by rejecting the excess part of the source range; adding one produces faces 1 through 6.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/random.lm2"

  PcgSixSidedDie:
      return: int
      run:
          random\pcg_c\struct_pcg_state_setseq_64: generator
          [6]uint32_t: expected := [4, 4, 3, 2, 2, 5]
          random\pcg_setseq_64_srandom_r(@generator 42 54)
          int: i := 0
          while: i < 6
              uint32_t: face := 1 + random\pcg_setseq_64_xsh_rr_32_boundedrand_r(@generator 6)
              Standard\assert(face >= 1)
              Standard\assert(face <= 6)
              Standard\assert(face = expected[i])
              i := i + 1
          Standard\puts("die rolls = 4, 4, 3, 2, 2, 5")
          return: 0
  ```

  This reproducible experiment yields 4,4,3,2,2,5. The checks verify both the exact sequence and the allowed range.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-six-sided-die.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpcg-six-sided-die.lm3&lang=en&ref=main#line-1)

- [`random\pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1623)

  **Call shape [`pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1623):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1072) · [LMX adapter: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

  Source: [pcg_variants.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1072) · [LMX adapter: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9ecd49ff11f185a4).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1072 (pcg-c: pcg_setseq_64_xsh_rs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1072) · [LMX adapter: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

- [`random\pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1629)

  **Call shape [`pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1629):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2172) · [LMX adapter: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

  Source: [pcg_variants.h:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2172) · [LMX adapter: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1187d13081d675ec).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2172 (pcg-c: pcg_setseq_64_xsl_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2172) · [LMX adapter: random.lm2:1604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1604)

- [`random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1647)

  **Call shape [`pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1647):**

  ```lm2
  random\pcg_c\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2338) · [LMX adapter: random.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1634)

  Source: [pcg_variants.h:2338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2338) · [LMX adapter: random.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1634)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6522081f0390abed).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2338 (pcg-c: pcg_setseq_64_xsl_rr_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2338) · [LMX adapter: random.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1634)

- [`random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1681)

  **Call shape [`pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1681):**

  ```lm2
  random\pcg_c\pcg_setseq_8_rxs_m_xs_8_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1680) · [LMX adapter: random.lm2:1674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1674)

  Source: [pcg_variants.h:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1680) · [LMX adapter: random.lm2:1674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1674)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_5afe2d7bd8862f41).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1680 (pcg-c: pcg_setseq_8_rxs_m_xs_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1680) · [LMX adapter: random.lm2:1674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1674)

<a id="family-pcg-unique-2"></a>
### PCG: per-instance stream

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L941)

  **Call shape [`pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L941):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1914) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  Source: [pcg_variants.h:1914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1914) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b3926941df6583a1).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1914 (pcg-c: pcg_unique_128_rxs_m_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1914) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

- [`random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L831)

  **Call shape [`pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L831):**

  ```lm2
  random\pcg_c\pcg_unique_128_rxs_m_xs_128_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1660) · [LMX adapter: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

  Source: [pcg_variants.h:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1660) · [LMX adapter: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_b1749c95b267bf05).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1660 (pcg-c: pcg_unique_128_rxs_m_xs_128_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1660) · [LMX adapter: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

- [`random\pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L947)

  **Call shape [`pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L947):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1323) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  Source: [pcg_variants.h:1323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1323) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_48953b1ad160dd24).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1323 (pcg-c: pcg_unique_128_xsh_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1323) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

- [`random\pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L953)

  **Call shape [`pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L953):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsh_rs_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1012) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  Source: [pcg_variants.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1012) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_07f0d0750f8328ef).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1012 (pcg-c: pcg_unique_128_xsh_rs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1012) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

- [`random\pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L959)

  **Call shape [`pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L959):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2151) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  Source: [pcg_variants.h:2151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2151) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e125e4e3b8c89c8c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2151 (pcg-c: pcg_unique_128_xsl_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2151) · [LMX adapter: random.lm2:886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-886)

- [`random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L837)

  **Call shape [`pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L837):**

  ```lm2
  random\pcg_c\pcg_unique_128_xsl_rr_rr_128_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2317) · [LMX adapter: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

  Source: [pcg_variants.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2317) · [LMX adapter: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4a766cefb7bebd84).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2317 (pcg-c: pcg_unique_128_xsl_rr_rr_128_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2317) · [LMX adapter: random.lm2:812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-812)

- [`random\pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1069)

  **Call shape [`pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1069):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_8_boundedrand_r(input_rng input_bound)
  ```

  <a id="worked-capi_1e5d955c16e22d2a"></a>
  **LMX example · `pcg_unique_16_rxs_m_8_boundedrand_r`**

  Compare the result of `pcg_unique_16_rxs_m_8_boundedrand_r` with a reference value `expected` of the same type.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_unique_16_rxs_m_8_boundedrand_r(rng bound)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [pcg_variants.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1858) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  Source: [pcg_variants.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1858) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_1e5d955c16e22d2a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1858 (pcg-c: pcg_unique_16_rxs_m_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1858) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

- [`random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L977)

  **Call shape [`pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L977):**

  ```lm2
  random\pcg_c\pcg_unique_16_rxs_m_xs_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1601) · [LMX adapter: random.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-964)

  Source: [pcg_variants.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1601) · [LMX adapter: random.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-964)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_5aa23bf7b163f1ea).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1601 (pcg-c: pcg_unique_16_rxs_m_xs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1601) · [LMX adapter: random.lm2:964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-964)

- [`random\pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1075)

  **Call shape [`pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1075):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rr_8_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1266) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  Source: [pcg_variants.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1266) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_606957d4d1bf22b4).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1266 (pcg-c: pcg_unique_16_xsh_rr_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1266) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

- [`random\pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1081)

  **Call shape [`pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1081):**

  ```lm2
  random\pcg_c\pcg_unique_16_xsh_rs_8_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-955) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  Source: [pcg_variants.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-955) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4231db207c6da996).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:955 (pcg-c: pcg_unique_16_xsh_rs_8_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-955) · [LMX adapter: random.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1026)

- [`random\pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1129)

  **Call shape [`pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1129):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1876) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  Source: [pcg_variants.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1876) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d305b0cbd0455956).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1876 (pcg-c: pcg_unique_32_rxs_m_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1876) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

- [`random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1159)

  **Call shape [`pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1159):**

  ```lm2
  random\pcg_c\pcg_unique_32_rxs_m_xs_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1620) · [LMX adapter: random.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1146)

  Source: [pcg_variants.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1620) · [LMX adapter: random.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1146)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_668eda75048321f9).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1620 (pcg-c: pcg_unique_32_rxs_m_xs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1620) · [LMX adapter: random.lm2:1146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1146)

- [`random\pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1135)

  **Call shape [`pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1135):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rr_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1284) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  Source: [pcg_variants.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1284) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d41b02514baf51e7).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1284 (pcg-c: pcg_unique_32_xsh_rr_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1284) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

- [`random\pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1141)

  **Call shape [`pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1141):**

  ```lm2
  random\pcg_c\pcg_unique_32_xsh_rs_16_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-973) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  Source: [pcg_variants.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-973) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_81d93aa7abd3d269).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:973 (pcg-c: pcg_unique_32_xsh_rs_16_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-973) · [LMX adapter: random.lm2:1086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1086)

- [`random\pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1263)

  **Call shape [`pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1263):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1894) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  Source: [pcg_variants.h:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1894) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_181149d1bb34a207).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1894 (pcg-c: pcg_unique_64_rxs_m_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1894) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

- [`random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1305)

  **Call shape [`pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1305):**

  ```lm2
  random\pcg_c\pcg_unique_64_rxs_m_xs_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1639) · [LMX adapter: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

  Source: [pcg_variants.h:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1639) · [LMX adapter: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_bccbdb40d991011f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1639 (pcg-c: pcg_unique_64_rxs_m_xs_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1639) · [LMX adapter: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

- [`random\pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1269)

  **Call shape [`pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1269):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1302) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  Source: [pcg_variants.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1302) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_20bf3fc909614362).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:1302 (pcg-c: pcg_unique_64_xsh_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-1302) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

- [`random\pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1275)

  **Call shape [`pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1275):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsh_rs_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-991) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  Source: [pcg_variants.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-991) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_eab368e6577f7a93).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:991 (pcg-c: pcg_unique_64_xsh_rs_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-991) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

- [`random\pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1281)

  **Call shape [`pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1281):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_32_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2130) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  Source: [pcg_variants.h:2130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2130) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_daea004da0a17b21).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2130 (pcg-c: pcg_unique_64_xsl_rr_32_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2130) · [LMX adapter: random.lm2:1208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1208)

- [`random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1311)

  **Call shape [`pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1311):**

  ```lm2
  random\pcg_c\pcg_unique_64_xsl_rr_rr_64_boundedrand_r(input_rng input_bound)
  ```

  **Implementation in header:** [pcg_variants.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2296) · [LMX adapter: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

  Source: [pcg_variants.h:2296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2296) · [LMX adapter: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_21511586ac55e9c2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2296 (pcg-c: pcg_unique_64_xsl_rr_rr_64_boundedrand_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2296) · [LMX adapter: random.lm2:1286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1286)

<a id="purpose-jump"></a>
## Jumps and independent streams

| Arguments | Meaning and use |
| --- | --- |
| `rng`, `state` | State advanced along the sequence; xoshiro stores four 64-bit words. |
| `delta` | Number of PCG steps to advance. |
| `cur_mult`, `cur_plus` | Multiplier and increment of the linear state transition. |
| `jump` | xoshiro jump polynomial selecting a distant sequence segment. |

- [`random\lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L3563)

  **Call shape [`lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L3563):**

  ```lm2
  random\xoshiro\lmx_rng_jump(input_rng)
  ```

  **C implementation:** [scientific_rng.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-61)

  Source: [lmx_rng.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-12) · [LMX adapter: random.lm2:3558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3558)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_f2777f54811d33f3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

- [`random\lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L3524)

  **Call shape [`lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L3524):**

  ```lm2
  random\xoshiro\lmx_rng_jump_ce(input_rng input_c input_e)
  ```

  **C implementation:** [scientific_rng.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-164)

  Source: [lmx_rng.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-14) · [LMX adapter: random.lm2:3515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3515)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_00e5ef6fcc01711f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

- [`random\lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L3497)

  **Call shape [`lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L3497):**

  ```lm2
  random\xoshiro\lmx_rng_jump_n(input_rng input_jump)
  ```

  **C implementation:** [scientific_rng.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-176)

  Source: [lmx_rng.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-15) · [LMX adapter: random.lm2:3489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3489) · [scientific_rng.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-176)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_6c3cf423212f5210).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

- [`random\lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L3569)

  **Call shape [`lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L3569):**

  ```lm2
  random\xoshiro\lmx_rng_long_jump(input_rng)
  ```

  **C implementation:** [scientific_rng.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fscientific_rng.c&lang=en#line-93)

  Source: [lmx_rng.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_rng.h&lang=en#line-13) · [LMX adapter: random.lm2:3558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3558)

  [Full method reference](../../docs/core_catalog/bindings/help/base_xoshiro.md#method-capi_ad1bf3aec6be9f2e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Xorshift](https://en.wikipedia.org/wiki/Xorshift) · [Author's source: xoshiro](https://prng.di.unimi.it/)

- [`random\pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L2684)

  **Call shape [`pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L2684):**

  ```lm2
  random\pcg_c\pcg32_advance(input_delta)
  ```

  <a id="worked-capi_a81c2d614052124c"></a>
  **LMX example · `pcg32_advance`**

  Count calls to `pcg32_advance` while processing the next item.

  ```lm2
  if: hasItem
      random\pcg_c\pcg32_advance(delta)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [pcg-global-32.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-global-32.c&lang=en#line-50)

  Source: [pcg_variants.h:2497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2497) · [LMX adapter: random.lm2:2680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2680)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_a81c2d614052124c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2497 (pcg-c: pcg32_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2497) · [LMX adapter: random.lm2:2680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2680)

- [`random\pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1790)

  **Call shape [`pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1790):**

  ```lm2
  random\pcg_c\pcg64_advance(input_delta)
  ```

  Source: [pcg_variants.h:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2503) · [LMX adapter: random.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1786)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_74bbb2706c65b166).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:2503 (pcg-c: pcg64_advance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-2503) · [LMX adapter: random.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1786)

- [`random\pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1825)

  **Call shape [`pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1825):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_128(input_state input_delta input_cur_mult input_cur_plus)
  ```

  Source: [pcg_variants.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-400) · [LMX adapter: random.lm2:1817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1817)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6ccb3ebc25abf562).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:400 (pcg-c: pcg_advance_lcg_128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-400) · [LMX adapter: random.lm2:1817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1817)

- [`random\pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L2593)

  Multi-step advance functions (jump-ahead, jump-back)

  **Call shape [`pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L2593):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_16(input_state input_delta input_cur_mult input_cur_plus)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The method used here is based on Brown, "Random Number Generation
  with Arbitrary Stride,", Transactions of the American Nuclear
  Society (Nov. 1994).  The algorithm is very similar to fast
  exponentiation.

  Even though delta is an unsigned integer, we can pass a
  signed integer to go backwards, it just goes "the long way round".

  </details>

  **C implementation:** [pcg-advance-16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=en#line-44)

  Source: [pcg-advance-16.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-16.c&lang=en#line-33) · [pcg_variants.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-392) · [LMX adapter: random.lm2:2584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2584)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_952fea5211ca5731).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:392 (pcg-c: pcg_advance_lcg_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-392) · [LMX adapter: random.lm2:2584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2584)

- [`random\pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L2647)

  Multi-step advance functions (jump-ahead, jump-back)

  **Call shape [`pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L2647):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_32(input_state input_delta input_cur_mult input_cur_plus)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The method used here is based on Brown, "Random Number Generation
  with Arbitrary Stride,", Transactions of the American Nuclear
  Society (Nov. 1994).  The algorithm is very similar to fast
  exponentiation.

  Even though delta is an unsigned integer, we can pass a
  signed integer to go backwards, it just goes "the long way round".

  </details>

  **C implementation:** [pcg-advance-32.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=en#line-44)

  Source: [pcg-advance-32.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-32.c&lang=en#line-33) · [pcg_variants.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-394) · [LMX adapter: random.lm2:2638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2638)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e000c6683127fa83).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:394 (pcg-c: pcg_advance_lcg_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-394) · [LMX adapter: random.lm2:2638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2638)

- [`random\pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L2721)

  Multi-step advance functions (jump-ahead, jump-back)

  **Call shape [`pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L2721):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_64(input_state input_delta input_cur_mult input_cur_plus)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The method used here is based on Brown, "Random Number Generation
  with Arbitrary Stride,", Transactions of the American Nuclear
  Society (Nov. 1994).  The algorithm is very similar to fast
  exponentiation.

  Even though delta is an unsigned integer, we can pass a
  signed integer to go backwards, it just goes "the long way round".

  </details>

  **C implementation:** [pcg-advance-64.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=en#line-44)

  Source: [pcg-advance-64.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-64.c&lang=en#line-33) · [pcg_variants.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-396) · [LMX adapter: random.lm2:2712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2712)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ca9649cb98eec0d8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:396 (pcg-c: pcg_advance_lcg_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-396) · [LMX adapter: random.lm2:2712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2712)

- [`random\pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L2770)

  Multi-step advance functions (jump-ahead, jump-back)

  **Call shape [`pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L2770):**

  ```lm2
  random\pcg_c\pcg_advance_lcg_8(input_state input_delta input_cur_mult input_cur_plus)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Multi-step advance functions (jump-ahead, jump-back)

  The method used here is based on Brown, "Random Number Generation
  with Arbitrary Stride,", Transactions of the American Nuclear
  Society (Nov. 1994).  The algorithm is very similar to fast
  exponentiation.

  Even though delta is an unsigned integer, we can pass a
  signed integer to go backwards, it just goes "the long way round".

  </details>

  **C implementation:** [pcg-advance-8.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=en#line-44)

  Source: [pcg-advance-8.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Fsrc%2Fpcg-advance-8.c&lang=en#line-33) · [pcg_variants.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-388) · [LMX adapter: random.lm2:2761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2761)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_99c5fdabb60cd9ad).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:390 (pcg-c: pcg_advance_lcg_8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-390) · [LMX adapter: random.lm2:2761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2761)

- [`random\pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L847)

  **Call shape [`pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L847):**

  ```lm2
  random\pcg_c\pcg_mcg_128_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-625) · [LMX adapter: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

  Source: [pcg_variants.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-625) · [LMX adapter: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_315539de2b3d6c0e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:625 (pcg-c: pcg_mcg_128_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-625) · [LMX adapter: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

- [`random\pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L987)

  **Call shape [`pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L987):**

  ```lm2
  random\pcg_c\pcg_mcg_16_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-473) · [LMX adapter: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

  Source: [pcg_variants.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-473) · [LMX adapter: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8b99675462eb5062).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:473 (pcg-c: pcg_mcg_16_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-473) · [LMX adapter: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

- [`random\pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1169)

  **Call shape [`pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1169):**

  ```lm2
  random\pcg_c\pcg_mcg_32_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-521) · [LMX adapter: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

  Source: [pcg_variants.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-521) · [LMX adapter: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4ba60886e68d39f8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:521 (pcg-c: pcg_mcg_32_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-521) · [LMX adapter: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

- [`random\pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1321)

  **Call shape [`pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1321):**

  ```lm2
  random\pcg_c\pcg_mcg_64_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-569) · [LMX adapter: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

  Source: [pcg_variants.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-569) · [LMX adapter: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_20d8d9d15e88695b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:569 (pcg-c: pcg_mcg_64_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-569) · [LMX adapter: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

- [`random\pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1377)

  **Call shape [`pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1377):**

  ```lm2
  random\pcg_c\pcg_mcg_8_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-426) · [LMX adapter: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

  Source: [pcg_variants.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-426) · [LMX adapter: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_deffe3a4bada7f8c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:426 (pcg-c: pcg_mcg_8_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-426) · [LMX adapter: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

- [`random\pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L853)

  **Call shape [`pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L853):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-609) · [LMX adapter: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

  Source: [pcg_variants.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-609) · [LMX adapter: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d897b771ec04af1f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:609 (pcg-c: pcg_oneseq_128_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-609) · [LMX adapter: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

- [`random\pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L993)

  **Call shape [`pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L993):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-462) · [LMX adapter: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

  Source: [pcg_variants.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-462) · [LMX adapter: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e53e067c7ea173f5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:462 (pcg-c: pcg_oneseq_16_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-462) · [LMX adapter: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

- [`random\pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1175)

  **Call shape [`pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1175):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-510) · [LMX adapter: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

  Source: [pcg_variants.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-510) · [LMX adapter: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_bb4ecf84019e8676).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:510 (pcg-c: pcg_oneseq_32_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-510) · [LMX adapter: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

- [`random\pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1327)

  **Call shape [`pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1327):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-558) · [LMX adapter: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

  Source: [pcg_variants.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-558) · [LMX adapter: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_96fbdbd062a37cb8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:558 (pcg-c: pcg_oneseq_64_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-558) · [LMX adapter: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

- [`random\pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1383)

  **Call shape [`pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1383):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-415) · [LMX adapter: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

  Source: [pcg_variants.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-415) · [LMX adapter: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_12f80f2164a8f7ef).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:415 (pcg-c: pcg_oneseq_8_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-415) · [LMX adapter: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

- [`random\pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1441)

  **Call shape [`pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1441):**

  ```lm2
  random\pcg_c\pcg_setseq_128_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-657) · [LMX adapter: random.lm2:1435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1435)

  Source: [pcg_variants.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-657) · [LMX adapter: random.lm2:1435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1435)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_fb6f0fc357e43c28).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:657 (pcg-c: pcg_setseq_128_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-657) · [LMX adapter: random.lm2:1435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1435)

- [`random\pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1505)

  **Call shape [`pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1505):**

  ```lm2
  random\pcg_c\pcg_setseq_16_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-497) · [LMX adapter: random.lm2:1499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1499)

  Source: [pcg_variants.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-497) · [LMX adapter: random.lm2:1499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1499)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f3b806ff95a1aed8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:497 (pcg-c: pcg_setseq_16_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-497) · [LMX adapter: random.lm2:1499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1499)

- [`random\pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1587)

  **Call shape [`pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1587):**

  ```lm2
  random\pcg_c\pcg_setseq_32_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-545) · [LMX adapter: random.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1581)

  Source: [pcg_variants.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-545) · [LMX adapter: random.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1581)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f6815fc60ccf204c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:545 (pcg-c: pcg_setseq_32_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-545) · [LMX adapter: random.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1581)

- [`random\pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1657)

  **Call shape [`pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1657):**

  ```lm2
  random\pcg_c\pcg_setseq_64_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-593) · [LMX adapter: random.lm2:1651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1651)

  Source: [pcg_variants.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-593) · [LMX adapter: random.lm2:1651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1651)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_567e0a12ff144f9b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:593 (pcg-c: pcg_setseq_64_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-593) · [LMX adapter: random.lm2:1651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1651)

- [`random\pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1691)

  **Call shape [`pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1691):**

  ```lm2
  random\pcg_c\pcg_setseq_8_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-449) · [LMX adapter: random.lm2:1685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1685)

  Source: [pcg_variants.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-449) · [LMX adapter: random.lm2:1685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1685)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ba3a420e673fe4d9).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:449 (pcg-c: pcg_setseq_8_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-449) · [LMX adapter: random.lm2:1685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1685)

- [`random\pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L859)

  **Call shape [`pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L859):**

  ```lm2
  random\pcg_c\pcg_unique_128_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-641) · [LMX adapter: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

  Source: [pcg_variants.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-641) · [LMX adapter: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_69deb3aedcc47a74).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:641 (pcg-c: pcg_unique_128_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-641) · [LMX adapter: random.lm2:841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-841)

- [`random\pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L999)

  **Call shape [`pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L999):**

  ```lm2
  random\pcg_c\pcg_unique_16_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-485) · [LMX adapter: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

  Source: [pcg_variants.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-485) · [LMX adapter: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c1e9a8ea276336ee).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:485 (pcg-c: pcg_unique_16_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-485) · [LMX adapter: random.lm2:981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-981)

- [`random\pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1181)

  **Call shape [`pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1181):**

  ```lm2
  random\pcg_c\pcg_unique_32_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-533) · [LMX adapter: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

  Source: [pcg_variants.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-533) · [LMX adapter: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f540f6cf940007db).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:533 (pcg-c: pcg_unique_32_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-533) · [LMX adapter: random.lm2:1163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1163)

- [`random\pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1333)

  **Call shape [`pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1333):**

  ```lm2
  random\pcg_c\pcg_unique_64_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-581) · [LMX adapter: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

  Source: [pcg_variants.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-581) · [LMX adapter: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_39209439ad62d786).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:581 (pcg-c: pcg_unique_64_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-581) · [LMX adapter: random.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1315)

- [`random\pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1389)

  **Call shape [`pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1389):**

  ```lm2
  random\pcg_c\pcg_unique_8_advance_r(input_rng input_delta)
  ```

  **Implementation in header:** [pcg_variants.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-438) · [LMX adapter: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

  Source: [pcg_variants.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-438) · [LMX adapter: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e2a529dfc44bc698).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:438 (pcg-c: pcg_unique_8_advance_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-438) · [LMX adapter: random.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1371)

<a id="purpose-low-discrepancy"></a>
## Low-discrepancy sequences

A Sobol sequence provides low-discrepancy coverage of a multidimensional region. Dimension and sequence state are explicit; related integer helpers appear alongside it.

| Arguments | Meaning and use |
| --- | --- |
| `dim_num`, `m`, `quasi` | Sequence dimension and output vector with one coordinate per dimension. |
| `seed`, `skip` | Mutable point index or count of initial points to skip. |
| `n`, `table` | Point count and result table of dimension dim×n. |
| `i1`, `i2`, `b`, `c` | Integer arguments to auxiliary bit/arithmetic operations. |

- [`random\lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3308)

  **LMX example:**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_hi1(1024)
  ```

  Expected result — `11`.

  **Call shape [`lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3308):**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_hi1(input_n)
  ```

  **C implementation:** [sobol_c99.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-36)

  Source: [lmx_sobol.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-8) · [LMX adapter: random.lm2:3302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3302) · [sobol_c99.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_e2f2b23ce8df5e52).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3313)

  **Call shape [`lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3313):**

  ```lm2
  random\sobol\lmx_sobol_i4_bit_lo0(input_n)
  ```

  **C implementation:** [sobol_c99.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-105)

  Source: [lmx_sobol.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-9) · [LMX adapter: random.lm2:3302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3302) · [sobol_c99.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-153)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_4293619bb2990ed0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L3385)

  **Call shape [`lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L3385):**

  ```lm2
  random\sobol\lmx_sobol_i4_sobol(input_dim_num input_seed input_quasi)
  ```

  **C implementation:** [sobol_c99.c:28523](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28523)

  Source: [lmx_sobol.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-10) · [LMX adapter: random.lm2:3376](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3376)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_21a3a5887bf50a42).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

  <a id="scenario-more_science_sobol_square_samples"></a>
  **The first Sobol sampling points**

  Generate four two-dimensional Sobol points for reproducible sampling of the unit square. Starting at index 0 includes the origin.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/random.lm2"

  SobolSquareSamples:
      return: int
      run:
          int: seed := 0
          [2]float: point
          [8]float: expected := [0, 0, 0.5, 0.5, 0.75, 0.25, 0.25, 0.75]
          int: i := 0
          while: i < 4
              random\lmx_sobol_i4_sobol(2 @seed @point[0])
              Standard\assert(point[0] = expected[2 * i] && point[1] = expected[2 * i + 1])
              i := i + 1
          Standard\assert(seed = 4)
          Standard\puts("Sobol points = (0,0), (0.5,0.5), (0.75,0.25), (0.25,0.75)")
          return: 0
  ```

  The sequence starts at (0,0), (0.5,0.5), (0.75,0.25), and (0.25,0.75); the next point index is 4.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_sobol_square_samples.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_sobol_square_samples.lm3&lang=en&ref=main#line-1)

- [`random\lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3298)

  **Call shape [`lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3298):**

  ```lm2
  random\sobol\lmx_sobol_i4_sobol_generate(input_m input_n input_skip)
  ```

  <a id="worked-capi_eaecd999e5c8238f"></a>
  **LMX example · `lmx_sobol_i4_sobol_generate`**

  Save the address returned by `lmx_sobol_i4_sobol_generate` and check it before accessing the data.

  ```lm2
  @float: address := random\sobol\lmx_sobol_i4_sobol_generate(m n skip)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [sobol_c99.c:28537](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28537)

  Source: [lmx_sobol.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-11) · [LMX adapter: random.lm2:3291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3291)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_eaecd999e5c8238f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L3371)

  **Call shape [`lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L3371):**

  ```lm2
  random\sobol\lmx_sobol_i4_uniform(input_b input_c input_seed)
  ```

  **C implementation:** [sobol_c99.c:13893](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-13893)

  Source: [lmx_sobol.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-12) · [LMX adapter: random.lm2:3363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3363) · [sobol_c99.c:13944](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-13944)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_1bb9e7eb8ef21eb4).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3339)

  **Call shape [`lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L3339):**

  ```lm2
  random\sobol\lmx_sobol_i8_bit_hi1(input_n)
  ```

  **C implementation:** [sobol_c99.c:13991](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-13991)

  Source: [lmx_sobol.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-14) · [LMX adapter: random.lm2:3334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3334)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_4bf5803722066863).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3344)

  **Call shape [`lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L3344):**

  ```lm2
  random\sobol\lmx_sobol_i8_bit_lo0(input_n)
  ```

  **C implementation:** [sobol_c99.c:14060](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-14060)

  Source: [lmx_sobol.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-15) · [LMX adapter: random.lm2:3334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3334)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_6aec9f78144493d4).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L3324)

  **Call shape [`lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L3324):**

  ```lm2
  random\sobol\lmx_sobol_i8_max(input_i1 input_i2)
  ```

  **C implementation:** [sobol_c99.c:27858](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27858)

  Source: [lmx_sobol.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-16) · [LMX adapter: random.lm2:3318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3318)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_5d89d35b53330372).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L3330)

  **Call shape [`lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L3330):**

  ```lm2
  random\sobol\lmx_sobol_i8_min(input_i1 input_i2)
  ```

  **C implementation:** [sobol_c99.c:27897](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27897)

  Source: [lmx_sobol.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-17) · [LMX adapter: random.lm2:3318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3318)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_c7432dabe4d0b62b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L3399)

  **Call shape [`lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L3399):**

  ```lm2
  random\sobol\lmx_sobol_i8_sobol(input_dim_num input_seed input_quasi)
  ```

  **C implementation:** [sobol_c99.c:28530](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28530)

  Source: [lmx_sobol.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-18) · [LMX adapter: random.lm2:3390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3390)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_ecc1af41f18c7ad4).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3287)

  **Call shape [`lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L3287):**

  ```lm2
  random\sobol\lmx_sobol_i8_sobol_generate(input_m input_n input_skip)
  ```

  **C implementation:** [sobol_c99.c:28546](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28546)

  Source: [lmx_sobol.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-19) · [LMX adapter: random.lm2:3280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3280)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_a3d3f56dd0689856).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L3414)

  **Call shape [`lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L3414):**

  ```lm2
  random\sobol\lmx_sobol_i8_uniform(input_b input_c input_seed)
  ```

  **C implementation:** [sobol_c99.c:27936](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27936)

  Source: [lmx_sobol.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-20) · [LMX adapter: random.lm2:3404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3404) · [sobol_c99.c:27989](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-27989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_1fb22e8da2737599).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L3266)

  **Call shape [`lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L3266):**

  ```lm2
  random\sobol\lmx_sobol_r4_nint(input_x)
  ```

  **C implementation:** [sobol_c99.c:28034](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28034)

  Source: [lmx_sobol.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-22) · [LMX adapter: random.lm2:3261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3261) · [sobol_c99.c:28069](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28069)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_ee6516435c4caafb).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3435)

  **Call shape [`lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3435):**

  ```lm2
  random\sobol\lmx_sobol_r4_uniform_01(input_seed)
  ```

  **C implementation:** [sobol_c99.c:28089](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28089)

  Source: [lmx_sobol.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-23) · [LMX adapter: random.lm2:3429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3429) · [sobol_c99.c:28154](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_7b372a982e3c3a3b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L3256)

  **Call shape [`lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L3256):**

  ```lm2
  random\sobol\lmx_sobol_r8_nint(input_x)
  ```

  **C implementation:** [sobol_c99.c:28190](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28190)

  Source: [lmx_sobol.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-25) · [LMX adapter: random.lm2:3251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3251) · [sobol_c99.c:28225](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_9703ea58babe1d68).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3425)

  **Call shape [`lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L3425):**

  ```lm2
  random\sobol\lmx_sobol_r8_uniform_01(input_seed)
  ```

  **C implementation:** [sobol_c99.c:28245](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28245)

  Source: [lmx_sobol.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-26) · [LMX adapter: random.lm2:3419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3419) · [sobol_c99.c:28310](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28310)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_0de5ce3d6c26ad63).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Continuous uniform distribution](https://en.wikipedia.org/wiki/Continuous_uniform_distribution) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L3358)

  **Call shape [`lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L3358):**

  ```lm2
  random\sobol\lmx_sobol_r8mat_write(input_output_filename input_m input_n input_table)
  ```

  **C implementation:** [sobol_c99.c:28346](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28346)

  Source: [lmx_sobol.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-28) · [LMX adapter: random.lm2:3349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3349) · [sobol_c99.c:28374](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_31fbb99a05d7ccf8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

- [`random\lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L3276)

  **Call shape [`lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L3276):**

  ```lm2
  random\sobol\lmx_sobol_tau_sobol(input_dim_num)
  ```

  **C implementation:** [sobol_c99.c:28398](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28398)

  Source: [lmx_sobol.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sobol.h&lang=en#line-30) · [LMX adapter: random.lm2:3271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-3271) · [sobol_c99.c:28468](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fsobol_c99.c&lang=en#line-28468)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_336debb95638c716).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Sobol sequence](https://en.wikipedia.org/wiki/Sobol_sequence) · [Wikipedia: Low-discrepancy sequence](https://en.wikipedia.org/wiki/Low-discrepancy_sequence) · [Author's source: sobol](https://people.sc.fsu.edu/~jburkardt/cpp_src/sobol/sobol.html)

<a id="example-capi_e2f2b23ce8df5e52"></a>
### LMX example · `lmx_sobol_i4_bit_hi1`

How many binary digits are needed for 1024? Positions start at 1 for the least significant bit.

```lm2
BitWidth:
    return: int
    run:
        int: number := 1024
        return: random\sobol\lmx_sobol_i4_bit_hi1(number)
```

Since 1024 is two to the tenth power, the highest set bit is in position 11. Zero gives 0.

[`lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/help/base_sobol.md#method-capi_e2f2b23ce8df5e52) · [Reference inputs](../../docs/core_catalog/bindings/base_sobol.help.lm2#L46) · [Call check](../../docs/core_catalog/bindings/base_sobol.help.lm2#L59)

**Practical examples**

- [The first Sobol sampling points](../../docs/core_catalog/bindings/help/base_sobol.md#scenario-more_science_sobol_square_samples)

<a id="purpose-entropy"></a>
## Entropy and secure random bytes

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `g`, `r` | Entropy-collector or cryptographic-generator state. |
| `buf`, `bytes`, `random`, `data`, `len`, `size` | Output random bytes or supplied entropy data; lengths are measured in bytes. |
| `f_source`, `p_source`, `threshold` | Entropy-source callback, its data and minimum required byte count. |
| `path` | File used to save/update the generator seed. |

- [`random\crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L147)

  Allocate and initialize the SHA-256 context

  **Call shape [`apr_crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L147):**

  ```lm2
  random\apr\crypto_sha256_new(input_p)
  ```

  **C implementation:** [sha2_glue.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fsha2_glue.c&lang=en#line-38)

  Source: [apr_random.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-56) · [LMX adapter: random.lm2:141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-141) · [apr_random.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-60) · [LMX adapter: random.lm2:141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-141)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2138d1aa91721d2c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L97)

  Mix the randomness pools.

  **Call shape [`apr_random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L97):**

  ```lm2
  random\apr\random_add_entropy(input_g input_entropy_ input_bytes)
  ```

  **C implementation:** [apr_random.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-226)

  Source: [apr_random.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-83) · [LMX adapter: random.lm2:88](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-88) · [apr_random.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-89) · [LMX adapter: random.lm2:88](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-88)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4a8a1d1159d364bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L170)

  Mix the randomness pools after forking. Call this in the child after forking to mix the randomness pools. Note that its generally a bad idea to fork a process with a real PRNG in it - better to have the PRNG externally and get the randomness from there. However, if you really must do it, then you should supply all your entropy to all the PRNGs - don't worry, they won't produce the same output. Note that apr_proc_fork() calls this for you, so only weird applications need ever call it themselves.

  **Call shape [`apr_random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L170):**

  ```lm2
  random\apr\random_after_fork(input_proc)
  ```

  **C implementation:** [apr_random.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-175)

  Source: [apr_random.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-132) · [LMX adapter: random.lm2:162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-162) · [apr_random.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-145) · [LMX adapter: random.lm2:162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-162)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2a4868e783cf5acd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_barrier`](../../docs/core_catalog/bindings/random.lm2#L180)

  Ensures that E bits of conditional entropy are mixed into the PRNG before any further randomness is extracted.

  **Call shape [`apr_random_barrier`](../../docs/core_catalog/bindings/random.lm2#L180):**

  ```lm2
  random\apr\random_barrier(input_g)
  ```

  **C implementation:** [apr_random.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-308)

  Source: [apr_random.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-111) · [LMX adapter: random.lm2:175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-175) · [apr_random.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-116) · [LMX adapter: random.lm2:175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8359bf13a12286fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_init`](../../docs/core_catalog/bindings/random.lm2#L136)

  Initialize a PRNG state

  **Call shape [`apr_random_init`](../../docs/core_catalog/bindings/random.lm2#L136):**

  ```lm2
  random\apr\random_init(input_g input_p input_pool_hash input_key_hash input_prng_hash)
  ```

  **C implementation:** [apr_random.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-106)

  Source: [apr_random.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-65) · [LMX adapter: random.lm2:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-125) · [apr_random.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-73) · [LMX adapter: random.lm2:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-125)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9d1d43dd36251ef3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L112)

  Generate cryptographically insecure random bytes.

  **Call shape [`apr_random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L112):**

  ```lm2
  random\apr\random_insecure_bytes(input_g input_random input_bytes)
  ```

  **C implementation:** [apr_random.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-298)

  Source: [apr_random.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-92) · [LMX adapter: random.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-102) · [apr_random.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-98) · [LMX adapter: random.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_943dbc67fa2274c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L190)

  Return APR_SUCCESS if the PRNG has been seeded with enough data, APR_ENOTENOUGHENTROPY otherwise.

  **Call shape [`apr_random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L190):**

  ```lm2
  random\apr\random_insecure_ready(input_r)
  ```

  **C implementation:** [apr_random.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-321)

  Source: [apr_random.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-125) · [LMX adapter: random.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-184) · [apr_random.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-130) · [LMX adapter: random.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7097c4b924104409).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L120)

  Generate cryptographically secure random bytes.

  **Call shape [`apr_random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L120):**

  ```lm2
  random\apr\random_secure_bytes(input_g input_random input_bytes)
  ```

  **C implementation:** [apr_random.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-288)

  Source: [apr_random.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-102) · [LMX adapter: random.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-102) · [apr_random.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-108) · [LMX adapter: random.lm2:102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-102)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7326c957fecf2a12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L196)

  Return APR_SUCCESS if the cryptographic PRNG has been seeded with enough data, APR_ENOTENOUGHENTROPY otherwise.

  **Call shape [`apr_random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L196):**

  ```lm2
  random\apr\random_secure_ready(input_r)
  ```

  **C implementation:** [apr_random.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-314)

  Source: [apr_random.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-118) · [LMX adapter: random.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-184) · [apr_random.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-123) · [LMX adapter: random.lm2:184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_17be0c1ef0ac75b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L157)

  Allocate and initialize (apr_crypto_sha256_new) a new PRNG state.

  **Call shape [`apr_random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L157):**

  ```lm2
  random\apr\random_standard_new(input_p)
  ```

  **C implementation:** [apr_random.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Frandom%2Funix%2Fapr_random.c&lang=en#line-188)

  Source: [apr_random.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-77) · [LMX adapter: random.lm2:151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-151) · [apr_random.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_random.h&lang=en#line-81) · [LMX adapter: random.lm2:151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f4ea98b6c7ecb778).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`random\mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L739)

  Adds an entropy source to poll (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** 0 if successful or MBEDTLS_ERR_ENTROPY_MAX_SOURCES

  **Call shape [`mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L739):**

  ```lm2
  random\mbedtls\mbedtls_entropy_add_source(input_ctx input_f_source input_p_source input_threshold input_strong)
  ```

  **C implementation:** [entropy.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-86)

  Source: [entropy.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-144) · [LMX adapter: random.lm2:722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-722) · [entropy.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-161) · [LMX adapter: random.lm2:722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d3d17acfdede26c4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L767)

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

  The first argument gives the output path. An existing file will be overwritten. Example license — Apache-2.0.

  **Call shape [`mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L767):**

  ```lm2
  random\mbedtls\mbedtls_entropy_free(input_ctx)
  ```

  **C implementation:** [entropy.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-62)

  Source: [entropy.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-137) · [LMX adapter: random.lm2:762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-762) · [entropy.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-142) · [LMX adapter: random.lm2:762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-762)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ec8c19fe5c92e88d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L678)

  Retrieve entropy from the accumulator (Maximum length: MBEDTLS_ENTROPY_BLOCK_SIZE) (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** 0 if successful, or MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Call shape [`mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L678):**

  ```lm2
  random\mbedtls\mbedtls_entropy_func(input_data input_output input_len)
  ```

  **C implementation:** [entropy.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-270)

  Source: [entropy.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-175) · [LMX adapter: random.lm2:666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-666) · [entropy.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-186) · [LMX adapter: random.lm2:666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-666)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_97ebd74f82ebc8e2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L751)

  Trigger an extra gather poll for the accumulator (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** 0 if successful, or MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Call shape [`mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L751):**

  ```lm2
  random\mbedtls\mbedtls_entropy_gather(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Thread-safe wrapper for entropy_gather_internal()

  </details>

  **C implementation:** [entropy.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-249)

  Source: [entropy.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-246) · [entropy.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-165) · [LMX adapter: random.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-744)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_50add35ac93435e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L773)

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

  The first argument gives the output path. An existing file will be overwritten. Example license — Apache-2.0.

  **Call shape [`mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L773):**

  ```lm2
  random\mbedtls\mbedtls_entropy_init(input_ctx)
  ```

  **C implementation:** [entropy.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-27)

  Source: [entropy.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-130) · [LMX adapter: random.lm2:762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-762) · [entropy.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-135) · [LMX adapter: random.lm2:762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-762)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_966a304ceb121f16).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L630)

  Checkup routine

  **Result:** 0 if successful, or 1 if a test failed

  **Call shape [`mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L630):**

  ```lm2
  random\mbedtls\mbedtls_entropy_self_test(input_verbose)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This module self-test also calls the entropy self-test,
  mbedtls_entropy_source_self_test();

  The actual entropy quality is hard to test, but we can at least
  test that the functions don't cause errors and write the correct
  amount of data to buffers.

  </details>

  **C implementation:** [entropy.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-603)

  Source: [entropy.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-598) · [entropy.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-242) · [LMX adapter: random.lm2:623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-623)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_568c5855cf473421).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L637)

  Checkup routine

  **Result:** 0 if successful, or 1 if a test failed

  **Call shape [`mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L637):**

  ```lm2
  random\mbedtls\mbedtls_entropy_source_self_test(input_verbose)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Verifies the integrity of the hardware entropy source
  provided by the function 'mbedtls_hardware_poll()'.

  Note this is the only hardware entropy source that is known
  at link time, and other entropy sources configured
  dynamically at runtime by the function
  mbedtls_entropy_add_source() will not be tested.

  A test to ensure that the entropy sources are functioning correctly
  and there is no obvious failure. The test performs the following checks:
  - The entropy source is not providing only 0s (all bits unset) or 1s (all
  bits set).
  - The entropy source is not providing values in a pattern. Because the
  hardware could be providing data in an arbitrary length, this check polls
  the hardware entropy source twice and compares the result to ensure they
  are not equal.
  - The error code returned by the entropy source is not an error.

  </details>

  **C implementation:** [entropy.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-550)

  Source: [entropy.c:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-539) · [entropy.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-253) · [LMX adapter: random.lm2:623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-623)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_579e218801dfb961).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L717)

  Add data to the accumulator manually (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** 0 if successful

  **Call shape [`mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L717):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_manual(input_ctx input_data input_len)
  ```

  **C implementation:** [entropy.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-173)

  Source: [entropy.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-188) · [LMX adapter: random.lm2:706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-706) · [entropy.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-198) · [LMX adapter: random.lm2:706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-706)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_089ed8b52c65daa4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L758)

  Trigger an update of the seed file in NV by using the current entropy pool.

  **Result:** 0 if successful

  **Call shape [`mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L758):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_nv_seed(input_ctx)
  ```

  **C implementation:** [entropy.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-383)

  Source: [entropy.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-202) · [LMX adapter: random.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-744) · [entropy.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-210) · [LMX adapter: random.lm2:744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-744)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0a373dd05bf750d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L693)

  Read and update a seed file. Seed is added to this instance. No more than MBEDTLS_ENTROPY_MAX_SEED_SIZE bytes are read from the seed file. The rest is ignored.

  **Result:** 0 if successful,
  MBEDTLS_ERR_ENTROPY_FILE_IO_ERROR on file error,
  MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Call shape [`mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L693):**

  ```lm2
  random\mbedtls\mbedtls_entropy_update_seed_file(input_ctx input_path)
  ```

  **C implementation:** [entropy.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-442)

  Source: [entropy.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-226) · [LMX adapter: random.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-683) · [entropy.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-238) · [LMX adapter: random.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-683)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_12f632056d46028a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L701)

  Write a seed file

  **Result:** 0 if successful,
  MBEDTLS_ERR_ENTROPY_FILE_IO_ERROR on file error, or
  MBEDTLS_ERR_ENTROPY_SOURCE_FAILED

  **Call shape [`mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L701):**

  ```lm2
  random\mbedtls\mbedtls_entropy_write_seed_file(input_ctx input_path)
  ```

  **C implementation:** [entropy.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy.c&lang=en#line-406)

  Source: [entropy.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-214) · [LMX adapter: random.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-683) · [entropy.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-224) · [LMX adapter: random.lm2:683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-683)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e23c84f9aa8139a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`random\randombytes`](../../docs/core_catalog/bindings/random.lm2#L509)

  -- NaCl compatibility interface --

  **Call shape [`randombytes`](../../docs/core_catalog/bindings/random.lm2#L509):**

  ```lm2
  random\libsodium\randombytes(input_buf input_buf_len)
  ```

  **C implementation:** [randombytes.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-194)

  Source: [randombytes.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=en#line-62) · [LMX adapter: random.lm2:502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-502) · [randombytes.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=en#line-65) · [LMX adapter: random.lm2:502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-502)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7b510d3d3aada5a0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L520)

  **Call shape [`randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L520):**

  ```lm2
  random\libsodium\randombytes_buf(input_buf input_size)
  ```

  **C implementation:** [randombytes.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-151)

  Source: [randombytes.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=en#line-35) · [LMX adapter: random.lm2:514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-514)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_74b85365313baa3d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L534)

  **Call shape [`randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L534):**

  ```lm2
  random\libsodium\randombytes_buf_deterministic(input_buf input_size input_seed)
  ```

  **C implementation:** [randombytes.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-160)

  Source: [randombytes.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=en#line-39) · [LMX adapter: random.lm2:525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fc17fa4684b3cc68).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L551)

  **Call shape [`randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L551):**

  ```lm2
  random\libsodium\randombytes_close()
  ```

  **C implementation:** [randombytes.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-185)

  Source: [randombytes.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=en#line-53) · [LMX adapter: random.lm2:546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-546)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b7ffeccd4b7a8b99).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L543)

  **Call shape [`randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L543):**

  ```lm2
  random\libsodium\randombytes_implementation_name()
  ```

  **C implementation:** [randombytes.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-105)

  Source: [randombytes.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=en#line-60) · [LMX adapter: random.lm2:538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-538)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cb11e2acdde2aa59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L567)

  **Call shape [`randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L567):**

  ```lm2
  random\libsodium\randombytes_random()
  ```

  **C implementation:** [randombytes.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-112)

  Source: [randombytes.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=en#line-44) · [LMX adapter: random.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-562)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7bc7907883e6a844).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L559)

  **Call shape [`randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L559):**

  ```lm2
  random\libsodium\randombytes_seedbytes()
  ```

  **C implementation:** [randombytes.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-179)

  Source: [randombytes.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=en#line-32) · [LMX adapter: random.lm2:554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-554)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f32bb24173b1fc87).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L597)

  **Call shape [`randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L597):**

  ```lm2
  random\libsodium\randombytes_set_implementation(input_impl)
  ```

  **C implementation:** [randombytes.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-98)

  Source: [randombytes.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=en#line-56) · [LMX adapter: random.lm2:591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-591)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f6d31744785b325a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L574)

  **Call shape [`randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L574):**

  ```lm2
  random\libsodium\randombytes_stir()
  ```

  **C implementation:** [randombytes.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-119)

  Source: [randombytes.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=en#line-50) · [LMX adapter: random.lm2:570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-570)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_48a83c6137a1c246).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`random\randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L497)

  **Call shape [`randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L497):**

  ```lm2
  random\libsodium\randombytes_uniform(input_upper_bound)
  ```

  <a id="worked-capi_3e4b0ab1000ae1ad"></a>
  **LMX example · `randombytes_uniform`**

  Pick a seat in a row of twelve, with seat numbers starting at one.

  ```lm2
  uint32_t:
      seats := 12
      index := random\libsodium\randombytes_uniform(seats)
      seat := index + 1
  ```

  The upper bound is exclusive, so `index` ranges from 0 to 11. Adding one gives a seat number from 1 to 12.

  **C implementation:** [randombytes.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Frandombytes%2Frandombytes.c&lang=en#line-128)

  Source: [randombytes.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Frandombytes.h&lang=en#line-47) · [LMX adapter: random.lm2:492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-492)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3e4b0ab1000ae1ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

<a id="purpose-state"></a>
## State transformations

These operations transform a generator's state encoding or output word. A pure output transformation takes a state value and returns a number; separate step operations advance the generator.


<a id="family-pcg-mcg-3"></a>
### PCG: multiplicative generator

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1946)

  **Call shape [`pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1946):**

  ```lm2
  random\pcg_c\pcg_mcg_128_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-618) · [LMX adapter: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

  Source: [pcg_variants.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-618) · [LMX adapter: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2ea24c83e6ecc7c5).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:618 (pcg-c: pcg_mcg_128_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-618) · [LMX adapter: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

- [`random\pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2031)

  **Call shape [`pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2031):**

  ```lm2
  random\pcg_c\pcg_mcg_16_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-468) · [LMX adapter: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

  Source: [pcg_variants.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-468) · [LMX adapter: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_cf7c92c6cc9c9138).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:468 (pcg-c: pcg_mcg_16_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-468) · [LMX adapter: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

- [`random\pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2113)

  **Call shape [`pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2113):**

  ```lm2
  random\pcg_c\pcg_mcg_32_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-516) · [LMX adapter: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

  Source: [pcg_variants.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-516) · [LMX adapter: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_d590edc412813fd1).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:516 (pcg-c: pcg_mcg_32_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-516) · [LMX adapter: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

- [`random\pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2222)

  **Call shape [`pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2222):**

  ```lm2
  random\pcg_c\pcg_mcg_64_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-564) · [LMX adapter: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

  Source: [pcg_variants.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-564) · [LMX adapter: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_af098140c81eb9d2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:564 (pcg-c: pcg_mcg_64_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-564) · [LMX adapter: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

- [`random\pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2252)

  **Call shape [`pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2252):**

  ```lm2
  random\pcg_c\pcg_mcg_8_step_r(input_rng)
  ```

  <a id="worked-capi_f45dd730f271d06a"></a>
  **LMX example · `pcg_mcg_8_step_r`**

  Count calls to `pcg_mcg_8_step_r` while processing the next item.

  ```lm2
  if: hasItem
      random\pcg_c\pcg_mcg_8_step_r(rng)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [pcg_variants.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-421) · [LMX adapter: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

  Source: [pcg_variants.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-421) · [LMX adapter: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f45dd730f271d06a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:421 (pcg-c: pcg_mcg_8_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-421) · [LMX adapter: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

<a id="family-pcg-single-3"></a>
### PCG: shared stream parameter

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1951)

  **Call shape [`pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1951):**

  ```lm2
  random\pcg_c\pcg_oneseq_128_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-601) · [LMX adapter: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

  Source: [pcg_variants.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-601) · [LMX adapter: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_271d42e3b592bafb).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:601 (pcg-c: pcg_oneseq_128_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-601) · [LMX adapter: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

- [`random\pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2036)

  **Call shape [`pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2036):**

  ```lm2
  random\pcg_c\pcg_oneseq_16_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-456) · [LMX adapter: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

  Source: [pcg_variants.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-456) · [LMX adapter: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_0560a6c6972facd6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:456 (pcg-c: pcg_oneseq_16_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-456) · [LMX adapter: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

- [`random\pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2118)

  **Call shape [`pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2118):**

  ```lm2
  random\pcg_c\pcg_oneseq_32_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-504) · [LMX adapter: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

  Source: [pcg_variants.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-504) · [LMX adapter: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_40441bda36c931a8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:504 (pcg-c: pcg_oneseq_32_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-504) · [LMX adapter: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

- [`random\pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2227)

  **Call shape [`pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2227):**

  ```lm2
  random\pcg_c\pcg_oneseq_64_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-552) · [LMX adapter: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

  Source: [pcg_variants.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-552) · [LMX adapter: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9aab5cfec310b5c3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:552 (pcg-c: pcg_oneseq_64_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-552) · [LMX adapter: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

- [`random\pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2259)

  Functions to advance the underlying LCG, one version for each size and each style. These functions are considered semi-private. There is rarely a good reason to call them directly.

  **Call shape [`pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2259):**

  ```lm2
  random\pcg_c\pcg_oneseq_8_step_r(input_rng)
  ```

  <a id="worked-capi_6f62801bec8a7cc0"></a>
  **LMX example · `pcg_oneseq_8_step_r`**

  Count calls to `pcg_oneseq_8_step_r` while processing the next item.

  ```lm2
  if: hasItem
      random\pcg_c\pcg_oneseq_8_step_r(rng)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [pcg_variants.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-409) · [LMX adapter: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

  Source: [pcg_variants.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-404) · [LMX adapter: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248) · [pcg_variants.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-409) · [LMX adapter: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6f62801bec8a7cc0).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:409 (pcg-c: pcg_oneseq_8_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-409) · [LMX adapter: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

<a id="family-pcg-common-3"></a>
### PCG: shared transformations

| Arguments | Meaning and use |
| --- | --- |
| `state` | Numeric state transformed by the PCG output function; it is passed by value. |
| `value`, `rot` | Bit word and rotation count. |

- [`random\pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1834)

  **Call shape [`pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1834):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_128_64(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-225) · [LMX adapter: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

  Source: [pcg_variants.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-225) · [LMX adapter: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_18c52caf12dae04a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:225 (pcg-c: pcg_output_rxs_m_128_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-225) · [LMX adapter: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

- [`random\pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L2603)

  RXS M

  **Call shape [`pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L2603):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_16_8(input_state)
  ```

  <a id="worked-capi_91cf6ca547688e22"></a>
  **LMX example · `pcg_output_rxs_m_16_8`**

  Compare the result of `pcg_output_rxs_m_16_8` with a reference value `expected` of the same type.

  ```lm2
  uint8_t: observed := random\pcg_c\pcg_output_rxs_m_16_8(state)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [pcg_variants.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-208) · [LMX adapter: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

  Source: [pcg_variants.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-206) · [LMX adapter: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597) · [pcg_variants.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-208) · [LMX adapter: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_91cf6ca547688e22).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:208 (pcg-c: pcg_output_rxs_m_16_8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-208) · [LMX adapter: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

- [`random\pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L2656)

  **Call shape [`pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L2656):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_32_16(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-213) · [LMX adapter: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

  Source: [pcg_variants.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-213) · [LMX adapter: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7100709028e7f878).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:213 (pcg-c: pcg_output_rxs_m_32_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-213) · [LMX adapter: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

- [`random\pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L2730)

  **Call shape [`pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L2730):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_64_32(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-218) · [LMX adapter: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

  Source: [pcg_variants.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-218) · [LMX adapter: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c37a96102b2e7d45).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:218 (pcg-c: pcg_output_rxs_m_64_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-218) · [LMX adapter: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

- [`random\pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1808)

  **Call shape [`pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1808):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_128_128(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-196) · [LMX adapter: random.lm2:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1803)

  Source: [pcg_variants.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-196) · [LMX adapter: random.lm2:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1803)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_76431fc0c0fa7b9e).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:196 (pcg-c: pcg_output_rxs_m_xs_128_128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-196) · [LMX adapter: random.lm2:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1803)

- [`random\pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L2580)

  **Call shape [`pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L2580):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_16_16(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-176) · [LMX adapter: random.lm2:2575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2575)

  Source: [pcg_variants.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-176) · [LMX adapter: random.lm2:2575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2575)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9ededd30c47967fe).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:176 (pcg-c: pcg_output_rxs_m_xs_16_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-176) · [LMX adapter: random.lm2:2575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2575)

- [`random\pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L2634)

  **Call shape [`pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L2634):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_32_32(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-182) · [LMX adapter: random.lm2:2629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2629)

  Source: [pcg_variants.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-182) · [LMX adapter: random.lm2:2629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2629)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_29228789d5154372).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:182 (pcg-c: pcg_output_rxs_m_xs_32_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-182) · [LMX adapter: random.lm2:2629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2629)

- [`random\pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L2702)

  **Call shape [`pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L2702):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_64_64(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-188) · [LMX adapter: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697)

  Source: [pcg_variants.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-188) · [LMX adapter: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f3bd9cf6d602ee7f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:188 (pcg-c: pcg_output_rxs_m_xs_64_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-188) · [LMX adapter: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697)

- [`random\pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L2757)

  RXS M XS

  **Call shape [`pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L2757):**

  ```lm2
  random\pcg_c\pcg_output_rxs_m_xs_8_8(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-170) · [LMX adapter: random.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2751)

  Source: [pcg_variants.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-168) · [LMX adapter: random.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2751) · [pcg_variants.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-170) · [LMX adapter: random.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2751)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_cbf4b3b1f4a1a21c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:170 (pcg-c: pcg_output_rxs_m_xs_8_8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-170) · [LMX adapter: random.lm2:2751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2751)

- [`random\pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1839)

  **Call shape [`pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1839):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_128_64(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-162) · [LMX adapter: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

  Source: [pcg_variants.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-162) · [LMX adapter: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_626247e930ffe1e3).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:162 (pcg-c: pcg_output_xsh_rr_128_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-162) · [LMX adapter: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

- [`random\pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L2609)

  XSH RR

  **Call shape [`pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L2609):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_16_8(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-146) · [LMX adapter: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

  Source: [pcg_variants.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-144) · [LMX adapter: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597) · [pcg_variants.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-146) · [LMX adapter: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_8b03f2d50c489aff).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:146 (pcg-c: pcg_output_xsh_rr_16_8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-146) · [LMX adapter: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

- [`random\pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L2661)

  **Call shape [`pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L2661):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_32_16(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-151) · [LMX adapter: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

  Source: [pcg_variants.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-151) · [LMX adapter: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3db0da1708211245).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:151 (pcg-c: pcg_output_xsh_rr_32_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-151) · [LMX adapter: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

- [`random\pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2735)

  **Call shape [`pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2735):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rr_64_32(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-156) · [LMX adapter: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

  Source: [pcg_variants.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-156) · [LMX adapter: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_08b3bd63c21be8b8).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:156 (pcg-c: pcg_output_xsh_rr_64_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-156) · [LMX adapter: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

- [`random\pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1844)

  **Call shape [`pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1844):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_128_64(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-138) · [LMX adapter: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

  Source: [pcg_variants.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-138) · [LMX adapter: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_939e7300341cad1b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:138 (pcg-c: pcg_output_xsh_rs_128_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-138) · [LMX adapter: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

- [`random\pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L2615)

  XSH RS

  **Call shape [`pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L2615):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_16_8(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-121) · [LMX adapter: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

  Source: [pcg_variants.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-119) · [LMX adapter: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597) · [pcg_variants.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-121) · [LMX adapter: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_da6e315c62fef63b).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:121 (pcg-c: pcg_output_xsh_rs_16_8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-121) · [LMX adapter: random.lm2:2597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2597)

- [`random\pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L2666)

  **Call shape [`pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L2666):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_32_16(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-126) · [LMX adapter: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

  Source: [pcg_variants.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-126) · [LMX adapter: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_defddfcd18dc2c4f).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:126 (pcg-c: pcg_output_xsh_rs_32_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-126) · [LMX adapter: random.lm2:2651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2651)

- [`random\pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L2740)

  **Call shape [`pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L2740):**

  ```lm2
  random\pcg_c\pcg_output_xsh_rs_64_32(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-131) · [LMX adapter: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

  Source: [pcg_variants.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-131) · [LMX adapter: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_db76e632941d62d6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:131 (pcg-c: pcg_output_xsh_rs_64_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-131) · [LMX adapter: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

- [`random\pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1849)

  **Call shape [`pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1849):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_128_64(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-243) · [LMX adapter: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

  Source: [pcg_variants.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-243) · [LMX adapter: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e2eb4f9fe839ea5a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:243 (pcg-c: pcg_output_xsl_rr_128_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-243) · [LMX adapter: random.lm2:1829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1829)

- [`random\pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2746)

  XSL RR (only defined for >= 64 bits)

  **Call shape [`pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2746):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_64_32(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-236) · [LMX adapter: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

  Source: [pcg_variants.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-234) · [LMX adapter: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725) · [pcg_variants.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-236) · [LMX adapter: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_465cc051c3a7faf9).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:236 (pcg-c: pcg_output_xsl_rr_64_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-236) · [LMX adapter: random.lm2:2725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2725)

- [`random\pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1813)

  **Call shape [`pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1813):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_rr_128_128(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-264) · [LMX adapter: random.lm2:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1803)

  Source: [pcg_variants.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-264) · [LMX adapter: random.lm2:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1803)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_df650bdff5ac8312).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:264 (pcg-c: pcg_output_xsl_rr_rr_128_128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-264) · [LMX adapter: random.lm2:1803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1803)

- [`random\pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L2708)

  XSL RR RR (only defined for >= 64 bits)

  **Call shape [`pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L2708):**

  ```lm2
  random\pcg_c\pcg_output_xsl_rr_rr_64_64(input_state)
  ```

  **Implementation in header:** [pcg_variants.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-252) · [LMX adapter: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697)

  Source: [pcg_variants.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-250) · [LMX adapter: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697) · [pcg_variants.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-252) · [LMX adapter: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_26d668aa85cf7482).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:252 (pcg-c: pcg_output_xsl_rr_rr_64_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-252) · [LMX adapter: random.lm2:2697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2697)

- [`random\pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L807)

  **Call shape [`pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L807):**

  ```lm2
  random\pcg_c\pcg_rotr_128(input_value input_rot)
  ```

  **Implementation in header:** [pcg_variants.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-109) · [LMX adapter: random.lm2:800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-800)

  Source: [pcg_variants.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-109) · [LMX adapter: random.lm2:800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-800)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_9c57dc7331564dea).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:109 (pcg-c: pcg_rotr_128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-109) · [LMX adapter: random.lm2:800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-800)

- [`random\pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L1715)

  **Call shape [`pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L1715):**

  ```lm2
  random\pcg_c\pcg_rotr_16(input_value input_rot)
  ```

  **Implementation in header:** [pcg_variants.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-76) · [LMX adapter: random.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1708)

  Source: [pcg_variants.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-76) · [LMX adapter: random.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1708)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_62d6371796764174).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:76 (pcg-c: pcg_rotr_16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-76) · [LMX adapter: random.lm2:1708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1708)

- [`random\pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L1727)

  **Call shape [`pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L1727):**

  ```lm2
  random\pcg_c\pcg_rotr_32(input_value input_rot)
  ```

  **Implementation in header:** [pcg_variants.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-86) · [LMX adapter: random.lm2:1720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1720)

  Source: [pcg_variants.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-86) · [LMX adapter: random.lm2:1720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1720)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4f29a9cd2f2ca546).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:86 (pcg-c: pcg_rotr_32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-86) · [LMX adapter: random.lm2:1720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1720)

- [`random\pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L1739)

  **Call shape [`pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L1739):**

  ```lm2
  random\pcg_c\pcg_rotr_64(input_value input_rot)
  ```

  **Implementation in header:** [pcg_variants.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-96) · [LMX adapter: random.lm2:1732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1732)

  Source: [pcg_variants.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-96) · [LMX adapter: random.lm2:1732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1732)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_7249e14e362ba561).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:96 (pcg-c: pcg_rotr_64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-96) · [LMX adapter: random.lm2:1732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1732)

- [`random\pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L1752)

  Rotate helper functions.

  **Call shape [`pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L1752):**

  ```lm2
  random\pcg_c\pcg_rotr_8(input_value input_rot)
  ```

  **Implementation in header:** [pcg_variants.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-62) · [LMX adapter: random.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1744)

  Source: [pcg_variants.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-58) · [LMX adapter: random.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1744) · [pcg_variants.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-62) · [LMX adapter: random.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1744)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_4f1b77aa4f1093d9).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:62 (pcg-c: pcg_rotr_8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-62) · [LMX adapter: random.lm2:1744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1744)

<a id="example-capi_29228789d5154372"></a>
#### LMX example · `pcg_output_rxs_m_xs_32_32`

Map 32-bit PCG state 42 to an output word.

```lm2
OutputWord:
    return: uint32_t
    run:
        uint32_t: state := 42
        return: random\pcg_c\pcg_output_rxs_m_xs_32_32(state)
```

This yields 2522215345. Advancing the state to generate the next word is a separate operation.

[`pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_29228789d5154372) · [Reference inputs](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2#L53) · [Call check](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lm2#L67)

**Practical examples**

- [A reproducible random sequence](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#scenario-pcg-repeatable-sequence)
- [A die without modulo bias](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#scenario-pcg-six-sided-die)

<a id="family-pcg-selected-3"></a>
### PCG: selected stream

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L2311)

  **Call shape [`pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L2311):**

  ```lm2
  random\pcg_c\pcg_setseq_128_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-650) · [LMX adapter: random.lm2:2307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2307)

  Source: [pcg_variants.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-650) · [LMX adapter: random.lm2:2307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2307)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_386edb8b2808683a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:650 (pcg-c: pcg_setseq_128_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-650) · [LMX adapter: random.lm2:2307](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2307)

- [`random\pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2348)

  **Call shape [`pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2348):**

  ```lm2
  random\pcg_c\pcg_setseq_16_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-492) · [LMX adapter: random.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2344)

  Source: [pcg_variants.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-492) · [LMX adapter: random.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2344)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_2dbdcb9375b0cf96).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:492 (pcg-c: pcg_setseq_16_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-492) · [LMX adapter: random.lm2:2344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2344)

- [`random\pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2385)

  **Call shape [`pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2385):**

  ```lm2
  random\pcg_c\pcg_setseq_32_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-540) · [LMX adapter: random.lm2:2381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2381)

  Source: [pcg_variants.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-540) · [LMX adapter: random.lm2:2381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2381)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_3c8105777190659a).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:540 (pcg-c: pcg_setseq_32_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-540) · [LMX adapter: random.lm2:2381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2381)

- [`random\pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2432)

  **Call shape [`pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2432):**

  ```lm2
  random\pcg_c\pcg_setseq_64_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-588) · [LMX adapter: random.lm2:2428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2428)

  Source: [pcg_variants.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-588) · [LMX adapter: random.lm2:2428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2428)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_e232ab3a1ce16dd6).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:588 (pcg-c: pcg_setseq_64_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-588) · [LMX adapter: random.lm2:2428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2428)

- [`random\pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2450)

  **Call shape [`pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2450):**

  ```lm2
  random\pcg_c\pcg_setseq_8_step_r(input_rng)
  ```

  <a id="worked-capi_ef957a575cb0001c"></a>
  **LMX example · `pcg_setseq_8_step_r`**

  Call `pcg_setseq_8_step_r` only after a settings change.

  ```lm2
  if: settingsChanged
      random\pcg_c\pcg_setseq_8_step_r(rng)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **Implementation in header:** [pcg_variants.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-444) · [LMX adapter: random.lm2:2446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2446)

  Source: [pcg_variants.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-444) · [LMX adapter: random.lm2:2446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2446)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_ef957a575cb0001c).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:444 (pcg-c: pcg_setseq_8_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-444) · [LMX adapter: random.lm2:2446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2446)

<a id="family-pcg-unique-3"></a>
### PCG: per-instance stream

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1956)

  **Call shape [`pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1956):**

  ```lm2
  random\pcg_c\pcg_unique_128_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-633) · [LMX adapter: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

  Source: [pcg_variants.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-633) · [LMX adapter: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_c2fffa71ec2e9b86).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:633 (pcg-c: pcg_unique_128_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-633) · [LMX adapter: random.lm2:1942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-1942)

- [`random\pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2041)

  **Call shape [`pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2041):**

  ```lm2
  random\pcg_c\pcg_unique_16_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-479) · [LMX adapter: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

  Source: [pcg_variants.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-479) · [LMX adapter: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_6a256a82f3f2c9d2).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:479 (pcg-c: pcg_unique_16_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-479) · [LMX adapter: random.lm2:2027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2027)

- [`random\pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2123)

  **Call shape [`pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2123):**

  ```lm2
  random\pcg_c\pcg_unique_32_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-527) · [LMX adapter: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

  Source: [pcg_variants.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-527) · [LMX adapter: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_f3043c8df4332114).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:527 (pcg-c: pcg_unique_32_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-527) · [LMX adapter: random.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2109)

- [`random\pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2232)

  **Call shape [`pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2232):**

  ```lm2
  random\pcg_c\pcg_unique_64_step_r(input_rng)
  ```

  **Implementation in header:** [pcg_variants.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-575) · [LMX adapter: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

  Source: [pcg_variants.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-575) · [LMX adapter: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_231b7725c74f1aaf).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:575 (pcg-c: pcg_unique_64_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-575) · [LMX adapter: random.lm2:2218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2218)

- [`random\pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2264)

  **Call shape [`pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2264):**

  ```lm2
  random\pcg_c\pcg_unique_8_step_r(input_rng)
  ```

  <a id="worked-capi_582a1125e29160ce"></a>
  **LMX example · `pcg_unique_8_step_r`**

  Count calls to `pcg_unique_8_step_r` while processing the next item.

  ```lm2
  if: hasItem
      random\pcg_c\pcg_unique_8_step_r(rng)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **Implementation in header:** [pcg_variants.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-432) · [LMX adapter: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

  Source: [pcg_variants.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-432) · [LMX adapter: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_pcg_c.md#method-capi_582a1125e29160ce).

  **Further reading:** [DevDocs: Pseudo-random numbers (related C reference)](https://devdocs.io/c/numeric/random) · [Wikipedia: Permuted congruential generator](https://en.wikipedia.org/wiki/Permuted_congruential_generator) · [Wikipedia: Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) · [C source: pcg_variants.h:432 (pcg-c: pcg_unique_8_step_r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcg-c%2Finclude%2Fpcg_variants.h&lang=en#line-432) · [LMX adapter: random.lm2:2248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-2248)

[All operator groups](../operators.en.md)
