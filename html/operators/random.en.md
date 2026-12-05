# Random numbers

Random numbers — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol and xoshiro / xoroshiro libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `random`.

Prepare generator state and an initial value for a reproducible sequence. Each step advances the state; jump operations move it forward by a specified large interval. Cryptographic bytes and Sobol sequences use separate interfaces.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L493) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L672) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Sobol | [Help](../../docs/core_catalog/bindings/base_sobol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L5102) | Sobol sequence generation and integer helpers under the collection namespace. |
| xoshiro / xoroshiro | [Help](../../docs/core_catalog/bindings/base_xoshiro.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L5412) | Caller-owned pseudorandom state with deterministic stepping and jump operations. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L289) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L334) | Memory, strings, containers, files and system services. |
| PCG | [Help](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L868) | PCG provides reproducible state-based generators and explicit output permutations; deterministic test inputs do not depend on a clock or global seed. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L11) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L218) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L4964) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Calling `lmx_sobol_i4_bit_hi1` through a named signature](../../docs/core_catalog/signatures/examples/usage.lm2#L6)

### A named signature for a scalar call

`highest` is a pointer to the adapter method with the named signature `lmx_sobol_i4_bit_hi1`. For `n = 7`, the highest set bit has one-based position `3`.

```lmx
DirectSignatureExample:
    return: int
    run:
        @C99Signatures_base_sobol\Facades\lmx_sobol_i4_bit_hi1: highest @random\lmx_sobol_i4_bit_hi1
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

- [`random\srand`](../../docs/core_catalog/bindings/random.lm2#L5893) — Seeds the pseudo-random number generator.
- [`random\gb\random_init`](../../docs/core_catalog/bindings/random.lm2#L489)
- [`random\lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L5573)
- [`random\lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L5579)
- [`random\pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L5613)
- [`random\pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L5617)
- [`random\pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5626)
- [`random\pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5637)
- [`random\pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5646)
- [`random\pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5655)
- [`random\pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5664)
- [`random\pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5671)
- [`random\pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5686)
- [`random\pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5697)
- [`random\pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5708)
- [`random\pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5721)
- [`random\pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5754)
- [`random\pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5769)
- [`random\pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5780)
- [`random\pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5791)
- [`random\pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5804)
- [`random\pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5811)
- [`random\pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5826)
- [`random\pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5837)
- [`random\pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5848)
- [`random\pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L5859)

<a id="purpose-generation"></a>
## Value generation


<a id="family-random-common"></a>
### Generating numbers and identifiers

| Arguments | Meaning and use |
| --- | --- |
| `state`, `r`, `rng` | Mutable generator state; each call advances its sequence. |
| `n` | In `SDL_rand`/`SDL_rand_r`, exclusive upper bound: result is from 0 to n−1. |
| `uuid`, `buffer`, `uuid_str` | UUID to generate/parse, output text buffer or input UUID string. |

- [`random\rand`](../../docs/core_catalog/bindings/random.lm2#L5861) — Generate a pseudo-random number less than n for positive n
- [`random\rand_bits`](../../docs/core_catalog/bindings/random.lm2#L5862) — Generate 32 pseudo-random bits.
- [`random\rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L5863) — Generate 32 pseudo-random bits.
- [`random\rand_r`](../../docs/core_catalog/bindings/random.lm2#L5864) — Generate a pseudo-random number less than n for positive n
- [`random\uuid_format`](../../docs/core_catalog/bindings/random.lm2#L5894) — Format a UUID into a string, following the standard format
- [`random\uuid_get`](../../docs/core_catalog/bindings/random.lm2#L5895) — Generate and return a (new) UUID
- [`random\uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L5896) — Parse a standard-format string into a UUID
- [`random\random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L5870)
- [`random\random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L5871)
- [`random\random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L5872)
- [`random\random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L5873)
- [`random\lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L5571)
- [`random\lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L5572)
- [`random\lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L5578)

<a id="example-capi_7976a554554eb93e"></a>
#### Example: `random\lmx_rng_next`

Advance the fixed state [1, 2, 3, 4] once and verify its first output.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: random\xoshiro\prepared\lmx_rng_next(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `rng` | A writable lmx_rng whose four uint64_t state words are exactly [1, 2, 3, 4], reset before each example or test. |

Conditions of this example:

- Use an isolated deterministic test state; the call mutates it, so reset it before repeating the expected-value test.

The example check expects: `11520`.

[LMX example](../../docs/core_catalog/bindings/base_xoshiro.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/base_xoshiro.help.lmx#L62)


<a id="family-pcg-common"></a>
### PCG: shared transformations

There are no arguments: `pcg32_random` and `pcg64_random` return the next 32- or 64-bit value from the shared generator and advance its state.

- [`random\pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L5612)
- [`random\pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L5616)


<a id="family-pcg-mcg"></a>
### PCG: multiplicative generator

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5625)
- [`random\pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5629)
- [`random\pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5631)
- [`random\pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5633)
- [`random\pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5636)
- [`random\pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5640)
- [`random\pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5642)
- [`random\pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5645)
- [`random\pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5649)
- [`random\pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5651)
- [`random\pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5654)
- [`random\pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5658)
- [`random\pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5660)
- [`random\pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5662)


<a id="family-pcg-single"></a>
### PCG: shared stream parameter

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5668)
- [`random\pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L5670)
- [`random\pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5674)
- [`random\pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5676)
- [`random\pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5678)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L5680)
- [`random\pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5683)
- [`random\pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5685)
- [`random\pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5689)
- [`random\pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5691)
- [`random\pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5694)
- [`random\pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5696)
- [`random\pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5700)
- [`random\pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5702)
- [`random\pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5705)
- [`random\pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5707)
- [`random\pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5711)
- [`random\pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5713)
- [`random\pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5715)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5717)
- [`random\pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5720)


<a id="family-pcg-selected"></a>
### PCG: selected stream

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5751)
- [`random\pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L5753)
- [`random\pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5757)
- [`random\pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5759)
- [`random\pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5761)
- [`random\pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L5763)
- [`random\pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5766)
- [`random\pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5768)
- [`random\pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5772)
- [`random\pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5774)
- [`random\pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5777)
- [`random\pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5779)
- [`random\pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5783)
- [`random\pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5785)
- [`random\pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5788)
- [`random\pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5790)
- [`random\pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5794)
- [`random\pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5796)
- [`random\pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5798)
- [`random\pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5800)
- [`random\pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5803)


<a id="family-pcg-unique"></a>
### PCG: per-instance stream

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5808)
- [`random\pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L5810)
- [`random\pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5814)
- [`random\pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5816)
- [`random\pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5818)
- [`random\pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L5820)
- [`random\pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5823)
- [`random\pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5825)
- [`random\pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5829)
- [`random\pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L5831)
- [`random\pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5834)
- [`random\pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5836)
- [`random\pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5840)
- [`random\pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L5842)
- [`random\pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5845)
- [`random\pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5847)
- [`random\pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5851)
- [`random\pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5853)
- [`random\pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L5855)
- [`random\pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L5857)


<a id="purpose-bounded"></a>
## Bounded ranges and distributions

A bounded generator accepts a bound or distribution parameters. Use that interface when the result must follow a specified range.


<a id="family-random-bounded"></a>
### Values in a specified range

| Arguments | Meaning and use |
| --- | --- |
| `r`, `rng`, `state` | Mutable generator state; no-argument forms use shared state. |
| `lower_inc`, `higher_inc` | Lower and upper `gb_random_range_*` bounds. Uniform/SDL_randf forms return a number in [0, 1). |

- [`random\randf`](../../docs/core_catalog/bindings/random.lm2#L5865) — Generate a uniform pseudo-random floating point number less than 1.0
- [`random\randf_r`](../../docs/core_catalog/bindings/random.lm2#L5866) — Generate a uniform pseudo-random floating point number less than 1.0
- [`random\c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L5569)
- [`random\random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L5877)
- [`random\random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L5878)
- [`random\random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L5879)
- [`random\lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L5580)


<a id="family-pcg-common-2"></a>
### PCG: shared transformations

**Arguments:** `bound` — Positive upper bound: result lies in [0, bound). Uses the shared PCG state.

- [`random\pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L5611)
- [`random\pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L5615)


<a id="family-pcg-mcg-2"></a>
### PCG: multiplicative generator

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5624)
- [`random\pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5628)
- [`random\pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5630)
- [`random\pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5632)
- [`random\pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5635)
- [`random\pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5639)
- [`random\pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5641)
- [`random\pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5644)
- [`random\pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5648)
- [`random\pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5650)
- [`random\pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5653)
- [`random\pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5657)
- [`random\pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5659)
- [`random\pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5661)


<a id="family-pcg-single-2"></a>
### PCG: shared stream parameter

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5667)
- [`random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5669)
- [`random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5673)
- [`random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5675)
- [`random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5677)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5679)
- [`random\pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5682)
- [`random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5684)
- [`random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5688)
- [`random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5690)
- [`random\pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5693)
- [`random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5695)
- [`random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5699)
- [`random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5701)
- [`random\pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5704)
- [`random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5706)
- [`random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5710)
- [`random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5712)
- [`random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5714)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5716)
- [`random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5719)


<a id="family-pcg-selected-2"></a>
### PCG: selected stream

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5750)
- [`random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5752)
- [`random\pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5756)
- [`random\pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5758)
- [`random\pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5760)
- [`random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5762)
- [`random\pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5765)
- [`random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5767)
- [`random\pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5771)
- [`random\pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5773)
- [`random\pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5776)
- [`random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5778)
- [`random\pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5782)
- [`random\pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5784)
- [`random\pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5787)
- [`random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5789)
- [`random\pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5793)
- [`random\pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5795)
- [`random\pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5797)
- [`random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5799)
- [`random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5802)


<a id="family-pcg-unique-2"></a>
### PCG: per-instance stream

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5807)
- [`random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5809)
- [`random\pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5813)
- [`random\pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5815)
- [`random\pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5817)
- [`random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5819)
- [`random\pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5822)
- [`random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5824)
- [`random\pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5828)
- [`random\pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5830)
- [`random\pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5833)
- [`random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5835)
- [`random\pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5839)
- [`random\pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5841)
- [`random\pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5844)
- [`random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5846)
- [`random\pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5850)
- [`random\pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5852)
- [`random\pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5854)
- [`random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L5856)


<a id="purpose-jump"></a>
## Jumps and independent streams

| Arguments | Meaning and use |
| --- | --- |
| `rng`, `state` | State advanced along the sequence; xoshiro stores four 64-bit words. |
| `delta` | Number of PCG steps to advance. |
| `cur_mult`, `cur_plus` | Multiplier and increment of the linear state transition. |
| `jump` | xoshiro jump polynomial selecting a distant sequence segment. |

- [`random\lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L5574)
- [`random\lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L5575)
- [`random\lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L5576)
- [`random\lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L5577)
- [`random\pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L5610)
- [`random\pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L5614)
- [`random\pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L5618)
- [`random\pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L5619)
- [`random\pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L5620)
- [`random\pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L5621)
- [`random\pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L5622)
- [`random\pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5623)
- [`random\pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5634)
- [`random\pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5643)
- [`random\pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5652)
- [`random\pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5663)
- [`random\pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5666)
- [`random\pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5681)
- [`random\pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5692)
- [`random\pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5703)
- [`random\pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5718)
- [`random\pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5749)
- [`random\pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5764)
- [`random\pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5775)
- [`random\pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5786)
- [`random\pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5801)
- [`random\pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5806)
- [`random\pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5821)
- [`random\pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5832)
- [`random\pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5843)
- [`random\pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L5858)

<a id="purpose-low-discrepancy"></a>
## Low-discrepancy sequences

A Sobol sequence provides low-discrepancy coverage of a multidimensional region. Dimension and sequence state are explicit; related integer helpers appear alongside it.

| Arguments | Meaning and use |
| --- | --- |
| `dim_num`, `m`, `quasi` | Sequence dimension and output vector with one coordinate per dimension. |
| `seed`, `skip` | Mutable point index or count of initial points to skip. |
| `n`, `table` | Point count and result table of dimension dim×n. |
| `i1`, `i2`, `b`, `c` | Integer arguments to auxiliary bit/arithmetic operations. |

- [`random\lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L5581)
- [`random\lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L5582)
- [`random\lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L5583)
- [`random\lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L5584)
- [`random\lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L5585)
- [`random\lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L5586)
- [`random\lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L5587)
- [`random\lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L5588)
- [`random\lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L5589)
- [`random\lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L5590)
- [`random\lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L5591)
- [`random\lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L5592)
- [`random\lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L5593)
- [`random\lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L5594)
- [`random\lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L5595)
- [`random\lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L5596)
- [`random\lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L5597)
- [`random\lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L5598)

<a id="example-capi_e2f2b23ce8df5e52"></a>
### Example: `random\lmx_sobol_i4_bit_hi1`

Find the one-based position of the most significant set bit.

```lmx
Examples:
    usage:
        int: n 1024
        return: int
        run:
            return: random\lmx_sobol_i4_bit_hi1(n := n)
```

In CODE, call this example with concrete arguments:

```lmx
C99Help_base_sobol\Examples\usage\run(1024)
C99Help_base_sobol\Examples\usage\run(0)
```

Results in order: `11`, `0`.


The example check expects: `11`.

[LMX example](../../docs/core_catalog/bindings/base_sobol.help.lmx#L41) · [LMX test](../../docs/core_catalog/bindings/base_sobol.help.lmx#L55)


<a id="purpose-entropy"></a>
## Entropy and secure random bytes

| Arguments | Meaning and use |
| --- | --- |
| `ctx`, `g`, `r` | Entropy-collector or cryptographic-generator state. |
| `buf`, `bytes`, `random`, `data`, `len`, `size` | Output random bytes or supplied entropy data; lengths are measured in bytes. |
| `f_source`, `p_source`, `threshold` | Entropy-source callback, its data and minimum required byte count. |
| `path` | File used to save/update the generator seed. |

- [`random\crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L5570) — Allocate and initialize the SHA-256 context
- [`random\random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L5867) — Mix the randomness pools.
- [`random\random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L5868) — Mix the randomness pools after forking.
- [`random\random_barrier`](../../docs/core_catalog/bindings/random.lm2#L5869) — Ensures that E bits of conditional entropy are mixed into the PRNG before any further randomness is extracted.
- [`random\random_init`](../../docs/core_catalog/bindings/random.lm2#L5874) — Initialize a PRNG state
- [`random\random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L5875) — Generate cryptographically insecure random bytes.
- [`random\random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L5876)
- [`random\random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L5880) — Generate cryptographically secure random bytes.
- [`random\random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L5881)
- [`random\random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L5882) — Allocate and initialize (apr_crypto_sha256_new) a new PRNG state.
- [`random\mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L5599) — Adds an entropy source to poll (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`random\mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L5600) — Free the data in the context
- [`random\mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L5601) — Retrieve entropy from the accumulator (Maximum length: MBEDTLS_ENTROPY_BLOCK_SIZE) (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`random\mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L5602) — Trigger an extra gather poll for the accumulator (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`random\mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L5603)
- [`random\mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L5604)
- [`random\mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L5605)
- [`random\mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L5606) — Add data to the accumulator manually (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`random\mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L5607) — Trigger an update of the seed file in NV by using the current entropy pool.
- [`random\mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L5608) — Read and update a seed file.
- [`random\mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L5609) — Write a seed file
- [`random\randombytes`](../../docs/core_catalog/bindings/random.lm2#L5883)
- [`random\randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L5884)
- [`random\randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L5885)
- [`random\randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L5886)
- [`random\randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L5887)
- [`random\randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L5888)
- [`random\randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L5889)
- [`random\randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L5890)
- [`random\randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L5891)
- [`random\randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L5892)

<a id="purpose-state"></a>
## State transformations

These operations transform a generator's state encoding or output word. A pure output transformation takes a state value and returns a number; separate step operations advance the generator.


<a id="family-pcg-mcg-3"></a>
### PCG: multiplicative generator

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L5627)
- [`random\pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L5638)
- [`random\pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L5647)
- [`random\pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L5656)
- [`random\pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L5665)


<a id="family-pcg-single-3"></a>
### PCG: shared stream parameter

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L5672)
- [`random\pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L5687)
- [`random\pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L5698)
- [`random\pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L5709)
- [`random\pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L5722)


<a id="family-pcg-common-3"></a>
### PCG: shared transformations

| Arguments | Meaning and use |
| --- | --- |
| `state` | Numeric state transformed by the PCG output function; it is passed by value. |
| `value`, `rot` | Bit word and rotation count. |

- [`random\pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L5723)
- [`random\pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L5724)
- [`random\pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L5725)
- [`random\pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L5726)
- [`random\pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L5727)
- [`random\pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L5728)
- [`random\pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L5729)
- [`random\pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L5730)
- [`random\pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L5731)
- [`random\pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L5732)
- [`random\pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L5733)
- [`random\pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L5734)
- [`random\pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L5735)
- [`random\pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L5736)
- [`random\pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L5737)
- [`random\pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L5738)
- [`random\pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L5739)
- [`random\pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L5740)
- [`random\pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L5741)
- [`random\pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L5742)
- [`random\pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L5743)
- [`random\pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L5744)
- [`random\pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L5745)
- [`random\pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L5746)
- [`random\pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L5747)
- [`random\pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L5748)

<a id="example-capi_29228789d5154372"></a>
#### Example: `random\pcg_output_rxs_m_xs_32_32`

Apply the pinned 32-bit RXS-M-XS output permutation to the fixed state 42.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: random\pcg_c\prepared\pcg_output_rxs_m_xs_32_32(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_state` | `42` — The uint32_t input state for the output permutation; this function does not mutate a generator. |

The example check expects: `2522215345`.

[LMX example](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx#L62)


<a id="family-pcg-selected-3"></a>
### PCG: selected stream

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L5755)
- [`random\pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L5770)
- [`random\pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L5781)
- [`random\pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L5792)
- [`random\pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L5805)


<a id="family-pcg-unique-3"></a>
### PCG: per-instance stream

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L5812)
- [`random\pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L5827)
- [`random\pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L5838)
- [`random\pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L5849)
- [`random\pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L5860)


[All operator groups](../operators.en.md)
