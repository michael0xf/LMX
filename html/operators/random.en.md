# Random numbers

Random numbers — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol and xoshiro / xoroshiro libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `random`.

Prepare generator state and an initial value for a reproducible sequence. Each step advances the state; jump operations move it forward by a specified large interval. Cryptographic bytes and Sobol sequences use separate interfaces.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Sobol | [Help](../../docs/core_catalog/bindings/base_sobol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_sobol.lm3) | Sobol sequence generation and integer helpers under the collection namespace. |
| xoshiro / xoroshiro | [Help](../../docs/core_catalog/bindings/base_xoshiro.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_xoshiro.lm3) | Caller-owned pseudorandom state with deterministic stepping and jump operations. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Memory, strings, containers, files and system services. |
| PCG | [Help](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3) | PCG provides reproducible state-based generators and explicit output permutations; deterministic test inputs do not depend on a clock or global seed. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Calling `lmx_sobol_i4_bit_hi1` through a named signature](../../docs/core_catalog/signatures/examples/usage.lm3#L6)

### A named signature for a scalar call

`highest` is a pointer to the adapter method with the named signature `lmx_sobol_i4_bit_hi1`. For `n = 7`, the highest set bit has one-based position `3`.

```lmx
DirectSignatureExample:
    return: int
    run:
        @C99Signatures_base_sobol\Facades\lmx_sobol_i4_bit_hi1: highest @C99Direct_capi_e2f2b23ce8df5e52\invoke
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

- [`random\SDL_srand`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58144) — Seeds the pseudo-random number generator.
- [`random\gb_random_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5149)
- [`random\lmx_ea_srand`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L674)
- [`random\lmx_rng_seed`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L156)
- [`random\pcg32_srandom`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2303)
- [`random\pcg64_srandom`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2351)
- [`random\pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2477)
- [`random\pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2615)
- [`random\pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2728)
- [`random\pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2841)
- [`random\pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2954)
- [`random\pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3042)
- [`random\pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3230)
- [`random\pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3368)
- [`random\pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3506)
- [`random\pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3669)
- [`random\pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4074)
- [`random\pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4263)
- [`random\pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4402)
- [`random\pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4541)
- [`random\pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4705)
- [`random\pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4794)
- [`random\pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4982)
- [`random\pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5120)
- [`random\pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5258)
- [`random\pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5396)

<a id="purpose-generation"></a>
## Value generation


<a id="family-random-common"></a>
### Generating numbers and identifiers

| Arguments | Meaning and use |
| --- | --- |
| `state`, `r`, `rng` | Mutable generator state; each call advances its sequence. |
| `n` | In `SDL_rand`/`SDL_rand_r`, exclusive upper bound: result is from 0 to n−1. |
| `uuid`, `buffer`, `uuid_str` | UUID to generate/parse, output text buffer or input UUID string. |

- [`random\SDL_rand`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57986) — Generate a pseudo-random number less than n for positive n
- [`random\SDL_rand_bits`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57998) — Generate 32 pseudo-random bits.
- [`random\SDL_rand_bits_r`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58009) — Generate 32 pseudo-random bits.
- [`random\SDL_rand_r`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58021) — Generate a pseudo-random number less than n for positive n
- [`random\apr_uuid_format`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6923) — Format a UUID into a string, following the standard format
- [`random\apr_uuid_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6936) — Generate and return a (new) UUID
- [`random\apr_uuid_parse`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6948) — Parse a standard-format string into a UUID
- [`random\gb_random_gen_isize`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5101)
- [`random\gb_random_gen_u32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5113)
- [`random\gb_random_gen_u32_unique`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5125)
- [`random\gb_random_gen_u64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5137)
- [`random\lmx_ea_rand`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L668)
- [`random\lmx_ea_rand_r`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1153)
- [`random\lmx_rng_next`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L144)

<a id="example-capi_7976a554554eb93e"></a>
#### Example: `random\lmx_rng_next`

Advance the fixed state [1, 2, 3, 4] once and verify its first output.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_xoshiro\capi_7976a554554eb93e(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `rng` | A writable lmx_rng whose four uint64_t state words are exactly [1, 2, 3, 4], reset before each example or test. |

Conditions of this example:

- Use an isolated deterministic test state; the call mutates it, so reset it before repeating the expected-value test.

The example check expects: `11520`.

[LMX example](../../docs/core_catalog/bindings/base_xoshiro.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/base_xoshiro.help.lmx#L61)


<a id="family-pcg-common"></a>
### PCG: shared transformations

There are no arguments: `pcg32_random` and `pcg64_random` return the next 32- or 64-bit value from the shared generator and advance its state.

- [`random\pcg32_random`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2292)
- [`random\pcg64_random`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2340)


<a id="family-pcg-mcg"></a>
### PCG: multiplicative generator

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2465)
- [`random\pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2515)
- [`random\pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2540)
- [`random\pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2565)
- [`random\pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2603)
- [`random\pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2653)
- [`random\pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2678)
- [`random\pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2716)
- [`random\pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2766)
- [`random\pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2791)
- [`random\pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2829)
- [`random\pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2879)
- [`random\pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2904)
- [`random\pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2929)


<a id="family-pcg-single"></a>
### PCG: shared stream parameter

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3005)
- [`random\pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3030)
- [`random\pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3080)
- [`random\pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3105)
- [`random\pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3130)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3155)
- [`random\pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3193)
- [`random\pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3218)
- [`random\pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3268)
- [`random\pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3293)
- [`random\pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3331)
- [`random\pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3356)
- [`random\pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3406)
- [`random\pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3431)
- [`random\pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3469)
- [`random\pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3494)
- [`random\pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3544)
- [`random\pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3569)
- [`random\pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3594)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3619)
- [`random\pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3657)


<a id="family-pcg-selected"></a>
### PCG: selected stream

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4037)
- [`random\pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4062)
- [`random\pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4113)
- [`random\pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4138)
- [`random\pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4163)
- [`random\pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4188)
- [`random\pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4226)
- [`random\pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4251)
- [`random\pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4302)
- [`random\pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4327)
- [`random\pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4365)
- [`random\pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4390)
- [`random\pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4441)
- [`random\pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4466)
- [`random\pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4504)
- [`random\pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4529)
- [`random\pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4580)
- [`random\pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4605)
- [`random\pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4630)
- [`random\pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4655)
- [`random\pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4693)


<a id="family-pcg-unique"></a>
### PCG: per-instance stream

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4757)
- [`random\pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4782)
- [`random\pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4832)
- [`random\pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4857)
- [`random\pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4882)
- [`random\pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4907)
- [`random\pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4945)
- [`random\pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4970)
- [`random\pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5020)
- [`random\pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5045)
- [`random\pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5083)
- [`random\pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5108)
- [`random\pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5158)
- [`random\pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5183)
- [`random\pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5221)
- [`random\pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5246)
- [`random\pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5296)
- [`random\pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5321)
- [`random\pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5346)
- [`random\pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5371)


<a id="purpose-bounded"></a>
## Bounded ranges and distributions

A bounded generator accepts a bound or distribution parameters. Use that interface when the result must follow a specified range.


<a id="family-random-bounded"></a>
### Values in a specified range

| Arguments | Meaning and use |
| --- | --- |
| `r`, `rng`, `state` | Mutable generator state; no-argument forms use shared state. |
| `lower_inc`, `higher_inc` | Lower and upper `gb_random_range_*` bounds. Uniform/SDL_randf forms return a number in [0, 1). |

- [`random\SDL_randf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L42274) — Generate a uniform pseudo-random floating point number less than 1.0
- [`random\SDL_randf_r`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58034) — Generate a uniform pseudo-random floating point number less than 1.0
- [`random\c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L81)
- [`random\gb_random_range_f64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5161)
- [`random\gb_random_range_i64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5175)
- [`random\gb_random_range_isize`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5189)
- [`random\lmx_rng_uniform`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L169)


<a id="family-pcg-common-2"></a>
### PCG: shared transformations

**Arguments:** `bound` — Positive upper bound: result lies in [0, bound). Uses the shared PCG state.

- [`random\pcg32_boundedrand`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2280)
- [`random\pcg64_boundedrand`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2328)


<a id="family-pcg-mcg-2"></a>
### PCG: multiplicative generator

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2452)
- [`random\pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2502)
- [`random\pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2527)
- [`random\pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2552)
- [`random\pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2590)
- [`random\pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2640)
- [`random\pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2665)
- [`random\pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2703)
- [`random\pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2753)
- [`random\pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2778)
- [`random\pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2816)
- [`random\pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2866)
- [`random\pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2891)
- [`random\pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2916)


<a id="family-pcg-single-2"></a>
### PCG: shared stream parameter

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2992)
- [`random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3017)
- [`random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3067)
- [`random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3092)
- [`random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3117)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3142)
- [`random\pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3180)
- [`random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3205)
- [`random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3255)
- [`random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3280)
- [`random\pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3318)
- [`random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3343)
- [`random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3393)
- [`random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3418)
- [`random\pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3456)
- [`random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3481)
- [`random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3531)
- [`random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3556)
- [`random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3581)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3606)
- [`random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3644)


<a id="family-pcg-selected-2"></a>
### PCG: selected stream

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4024)
- [`random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4049)
- [`random\pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4100)
- [`random\pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4125)
- [`random\pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4150)
- [`random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4175)
- [`random\pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4213)
- [`random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4238)
- [`random\pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4289)
- [`random\pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4314)
- [`random\pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4352)
- [`random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4377)
- [`random\pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4428)
- [`random\pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4453)
- [`random\pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4491)
- [`random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4516)
- [`random\pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4567)
- [`random\pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4592)
- [`random\pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4617)
- [`random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4642)
- [`random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4680)


<a id="family-pcg-unique-2"></a>
### PCG: per-instance stream

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4744)
- [`random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4769)
- [`random\pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4819)
- [`random\pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4844)
- [`random\pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4869)
- [`random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4894)
- [`random\pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4932)
- [`random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4957)
- [`random\pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5007)
- [`random\pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5032)
- [`random\pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5070)
- [`random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5095)
- [`random\pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5145)
- [`random\pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5170)
- [`random\pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5208)
- [`random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5233)
- [`random\pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5283)
- [`random\pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5308)
- [`random\pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5333)
- [`random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5358)


<a id="purpose-jump"></a>
## Jumps and independent streams

| Arguments | Meaning and use |
| --- | --- |
| `rng`, `state` | State advanced along the sequence; xoshiro stores four 64-bit words. |
| `delta` | Number of PCG steps to advance. |
| `cur_mult`, `cur_plus` | Multiplier and increment of the linear state transition. |
| `jump` | xoshiro jump polynomial selecting a distant sequence segment. |

- [`random\lmx_rng_jump`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L93)
- [`random\lmx_rng_jump_ce`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L105)
- [`random\lmx_rng_jump_n`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L119)
- [`random\lmx_rng_long_jump`](../../docs/core_catalog/bindings/base_xoshiro.lm3#L132)
- [`random\pcg32_advance`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2268)
- [`random\pcg64_advance`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2316)
- [`random\pcg_advance_lcg_128`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2364)
- [`random\pcg_advance_lcg_16`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2379)
- [`random\pcg_advance_lcg_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2394)
- [`random\pcg_advance_lcg_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2409)
- [`random\pcg_advance_lcg_8`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2424)
- [`random\pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2439)
- [`random\pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2577)
- [`random\pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2690)
- [`random\pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2803)
- [`random\pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2941)
- [`random\pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2979)
- [`random\pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3167)
- [`random\pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3305)
- [`random\pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3443)
- [`random\pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3631)
- [`random\pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4011)
- [`random\pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4200)
- [`random\pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4339)
- [`random\pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4478)
- [`random\pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4667)
- [`random\pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4731)
- [`random\pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4919)
- [`random\pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5057)
- [`random\pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5195)
- [`random\pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5383)

<a id="purpose-low-discrepancy"></a>
## Low-discrepancy sequences

A Sobol sequence provides low-discrepancy coverage of a multidimensional region. Dimension and sequence state are explicit; related integer helpers appear alongside it.

| Arguments | Meaning and use |
| --- | --- |
| `dim_num`, `m`, `quasi` | Sequence dimension and output vector with one coordinate per dimension. |
| `seed`, `skip` | Mutable point index or count of initial points to skip. |
| `n`, `table` | Point count and result table of dimension dim×n. |
| `i1`, `i2`, `b`, `c` | Integer arguments to auxiliary bit/arithmetic operations. |

- [`random\lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/base_sobol.lm3#L127)
- [`random\lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/base_sobol.lm3#L135)
- [`random\lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/base_sobol.lm3#L169)
- [`random\lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/base_sobol.lm3#L183)
- [`random\lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/base_sobol.lm3#L197)
- [`random\lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/base_sobol.lm3#L211)
- [`random\lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/base_sobol.lm3#L223)
- [`random\lmx_sobol_i8_max`](../../docs/core_catalog/bindings/base_sobol.lm3#L235)
- [`random\lmx_sobol_i8_min`](../../docs/core_catalog/bindings/base_sobol.lm3#L248)
- [`random\lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/base_sobol.lm3#L261)
- [`random\lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/base_sobol.lm3#L275)
- [`random\lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/base_sobol.lm3#L289)
- [`random\lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/base_sobol.lm3#L143)
- [`random\lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/base_sobol.lm3#L303)
- [`random\lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/base_sobol.lm3#L151)
- [`random\lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/base_sobol.lm3#L315)
- [`random\lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/base_sobol.lm3#L327)
- [`random\lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/base_sobol.lm3#L159)

<a id="example-capi_e2f2b23ce8df5e52"></a>
### Example: `random\lmx_sobol_i4_bit_hi1`

Find the one-based position of the most significant set bit.

```lmx
Examples:
    usage:
        int: n 1024
        return: int
        run:
            return: C99Direct_capi_e2f2b23ce8df5e52\invoke(n := n)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_sobol\Examples\usage\run(1024)
C99Help_base_sobol\Examples\usage\run(0)
```

Results in order: `11`, `0`.


The example check expects: `11`.

[LMX example](../../docs/core_catalog/bindings/base_sobol.help.lmx#L39) · [LMX test](../../docs/core_catalog/bindings/base_sobol.help.lmx#L53)


<a id="purpose-entropy"></a>
## Entropy and secure random bytes

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `g`, `r` | Entropy-collector or cryptographic-generator state. |
| `buf`, `bytes`, `random`, `data`, `len`, `size` | Output random bytes or supplied entropy data; lengths are measured in bytes. |
| `f_source`, `p_source`, `threshold` | Entropy-source callback, its data and minimum required byte count. |
| `path` | File used to save/update the generator seed. |

- [`random\apr_crypto_sha256_new`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5570) — Allocate and initialize the SHA-256 context
- [`random\apr_random_add_entropy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10072) — Mix the randomness pools.
- [`random\apr_random_after_fork`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10086) — Mix the randomness pools after forking.
- [`random\apr_random_barrier`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10098) — Ensures that E bits of conditional entropy are mixed into the PRNG before any further randomness is extracted.
- [`random\apr_random_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10110) — Initialize a PRNG state
- [`random\apr_random_insecure_bytes`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10126) — Generate cryptographically insecure random bytes.
- [`random\apr_random_insecure_ready`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10140)
- [`random\apr_random_secure_bytes`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10152) — Generate cryptographically secure random bytes.
- [`random\apr_random_secure_ready`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10166)
- [`random\apr_random_standard_new`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10178) — Allocate and initialize (apr_crypto_sha256_new) a new PRNG state.
- [`random\mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13468) — Adds an entropy source to poll (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`random\mbedtls_entropy_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13484) — Free the data in the context
- [`random\mbedtls_entropy_func`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13496) — Retrieve entropy from the accumulator (Maximum length: MBEDTLS_ENTROPY_BLOCK_SIZE) (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`random\mbedtls_entropy_gather`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13510) — Trigger an extra gather poll for the accumulator (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`random\mbedtls_entropy_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13522)
- [`random\mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9246)
- [`random\mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9254)
- [`random\mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13534) — Add data to the accumulator manually (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`random\mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13548) — Trigger an update of the seed file in NV by using the current entropy pool.
- [`random\mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13560) — Read and update a seed file.
- [`random\mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L13573) — Write a seed file
- [`random\randombytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11227)
- [`random\randombytes_buf`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11240)
- [`random\randombytes_buf_deterministic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11253)
- [`random\randombytes_close`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5678)
- [`random\randombytes_implementation_name`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11267)
- [`random\randombytes_random`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11278)
- [`random\randombytes_seedbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5684)
- [`random\randombytes_set_implementation`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11289)
- [`random\randombytes_stir`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5690)
- [`random\randombytes_uniform`](../../docs/core_catalog/bindings/base_libsodium.lm3#L11301)

<a id="purpose-state"></a>
## State transformations

These operations transform a generator's state encoding or output word. A pure output transformation takes a state value and returns a number; separate step operations advance the generator.


<a id="family-pcg-mcg-3"></a>
### PCG: multiplicative generator

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2490)
- [`random\pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2628)
- [`random\pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2741)
- [`random\pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2854)
- [`random\pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L2967)


<a id="family-pcg-single-3"></a>
### PCG: shared stream parameter

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3055)
- [`random\pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3243)
- [`random\pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3381)
- [`random\pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3519)
- [`random\pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3682)


<a id="family-pcg-common-3"></a>
### PCG: shared transformations

| Arguments | Meaning and use |
| --- | --- |
| `state` | Numeric state transformed by the PCG output function; it is passed by value. |
| `value`, `rot` | Bit word and rotation count. |

- [`random\pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3694)
- [`random\pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3706)
- [`random\pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3718)
- [`random\pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3730)
- [`random\pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3742)
- [`random\pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3754)
- [`random\pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3766)
- [`random\pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3778)
- [`random\pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3790)
- [`random\pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3802)
- [`random\pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3814)
- [`random\pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3826)
- [`random\pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3838)
- [`random\pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3850)
- [`random\pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3862)
- [`random\pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3874)
- [`random\pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3886)
- [`random\pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3898)
- [`random\pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3910)
- [`random\pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3922)
- [`random\pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3934)
- [`random\pcg_rotr_128`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3946)
- [`random\pcg_rotr_16`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3959)
- [`random\pcg_rotr_32`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3972)
- [`random\pcg_rotr_64`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3985)
- [`random\pcg_rotr_8`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L3998)

<a id="example-capi_29228789d5154372"></a>
#### Example: `random\pcg_output_rxs_m_xs_32_32`

Apply the pinned 32-bit RXS-M-XS output permutation to the fixed state 42.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_pcg_c\capi_29228789d5154372(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_state` | `42` — The uint32_t input state for the output permutation; this function does not mutate a generator. |

The example check expects: `2522215345`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx#L61)


<a id="family-pcg-selected-3"></a>
### PCG: selected stream

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4088)
- [`random\pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4277)
- [`random\pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4416)
- [`random\pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4555)
- [`random\pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4719)


<a id="family-pcg-unique-3"></a>
### PCG: per-instance stream

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_unique_128_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4807)
- [`random\pcg_unique_16_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L4995)
- [`random\pcg_unique_32_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5133)
- [`random\pcg_unique_64_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5271)
- [`random\pcg_unique_8_step_r`](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3#L5409)


[All operator groups](../operators.en.md)
