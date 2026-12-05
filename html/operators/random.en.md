# Random numbers

Random numbers — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol and xoshiro / xoroshiro libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `random`.

Prepare generator state and an initial value for a reproducible sequence. Each step advances the state; jump operations move it forward by a specified large interval. Cryptographic bytes and Sobol sequences use separate interfaces.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L444) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L606) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Sobol | [Help](../../docs/core_catalog/bindings/base_sobol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L4501) | Sobol sequence generation and integer helpers under the collection namespace. |
| xoshiro / xoroshiro | [Help](../../docs/core_catalog/bindings/base_xoshiro.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L4780) | Caller-owned pseudorandom state with deterministic stepping and jump operations. |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L260) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L301) | Memory, strings, containers, files and system services. |
| PCG | [Help](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L782) | PCG provides reproducible state-based generators and explicit output permutations; deterministic test inputs do not depend on a clock or global seed. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L8) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L195) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/random.lm2#L4376) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Calling `lmx_sobol_i4_bit_hi1` through a named signature](../../docs/core_catalog/signatures/examples/usage.lm2#L5)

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

- [`random\srand`](../../docs/core_catalog/bindings/random.lm2#L4414) — Seeds the pseudo-random number generator.
- [`random\gb\random_init`](../../docs/core_catalog/bindings/random.lm2#L366)
- [`random\lmx_ea_srand`](../../docs/core_catalog/bindings/random.lm2#L292)
- [`random\lmx_rng_seed`](../../docs/core_catalog/bindings/random.lm2#L4799)
- [`random\pcg32_srandom`](../../docs/core_catalog/bindings/random.lm2#L2243)
- [`random\pcg64_srandom`](../../docs/core_catalog/bindings/random.lm2#L1589)
- [`random\pcg_mcg_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L863)
- [`random\pcg_mcg_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1005)
- [`random\pcg_mcg_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1167)
- [`random\pcg_mcg_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1344)
- [`random\pcg_mcg_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1481)
- [`random\pcg_oneseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L868)
- [`random\pcg_oneseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1010)
- [`random\pcg_oneseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1172)
- [`random\pcg_oneseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1349)
- [`random\pcg_oneseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1486)
- [`random\pcg_setseq_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L886)
- [`random\pcg_setseq_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1028)
- [`random\pcg_setseq_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1190)
- [`random\pcg_setseq_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1367)
- [`random\pcg_setseq_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1504)
- [`random\pcg_unique_128_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L873)
- [`random\pcg_unique_16_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1015)
- [`random\pcg_unique_32_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1177)
- [`random\pcg_unique_64_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1354)
- [`random\pcg_unique_8_srandom_r`](../../docs/core_catalog/bindings/random.lm2#L1491)

<a id="purpose-generation"></a>
## Value generation


<a id="family-random-common"></a>
### Generating numbers and identifiers

| Arguments | Meaning and use |
| --- | --- |
| `state`, `r`, `rng` | Mutable generator state; each call advances its sequence. |
| `n` | In `SDL_rand`/`SDL_rand_r`, exclusive upper bound: result is from 0 to n−1. |
| `uuid`, `buffer`, `uuid_str` | UUID to generate/parse, output text buffer or input UUID string. |

- [`random\rand`](../../docs/core_catalog/bindings/random.lm2#L4404) — Generate a pseudo-random number less than n for positive n
- [`random\rand_bits`](../../docs/core_catalog/bindings/random.lm2#L4393) — Generate 32 pseudo-random bits.
- [`random\rand_bits_r`](../../docs/core_catalog/bindings/random.lm2#L4425) — Generate 32 pseudo-random bits.
- [`random\rand_r`](../../docs/core_catalog/bindings/random.lm2#L4383) — Generate a pseudo-random number less than n for positive n
- [`random\uuid_format`](../../docs/core_catalog/bindings/random.lm2#L202) — Format a UUID into a string, following the standard format
- [`random\uuid_get`](../../docs/core_catalog/bindings/random.lm2#L212) — Generate and return a (new) UUID
- [`random\uuid_parse`](../../docs/core_catalog/bindings/random.lm2#L223) — Parse a standard-format string into a UUID
- [`random\random_gen_isize`](../../docs/core_catalog/bindings/random.lm2#L346)
- [`random\random_gen_u32`](../../docs/core_catalog/bindings/random.lm2#L351)
- [`random\random_gen_u32_unique`](../../docs/core_catalog/bindings/random.lm2#L356)
- [`random\random_gen_u64`](../../docs/core_catalog/bindings/random.lm2#L361)
- [`random\lmx_ea_rand`](../../docs/core_catalog/bindings/random.lm2#L275)
- [`random\lmx_ea_rand_r`](../../docs/core_catalog/bindings/random.lm2#L266)
- [`random\lmx_rng_next`](../../docs/core_catalog/bindings/random.lm2#L4838)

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

- [`random\pcg32_random`](../../docs/core_catalog/bindings/random.lm2#L1562)
- [`random\pcg64_random`](../../docs/core_catalog/bindings/random.lm2#L1567)


<a id="family-pcg-mcg"></a>
### PCG: multiplicative generator

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_mcg_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1648)
- [`random\pcg_mcg_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1658)
- [`random\pcg_mcg_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1663)
- [`random\pcg_mcg_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1668)
- [`random\pcg_mcg_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1673)
- [`random\pcg_mcg_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1683)
- [`random\pcg_mcg_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1688)
- [`random\pcg_mcg_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1693)
- [`random\pcg_mcg_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1703)
- [`random\pcg_mcg_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1708)
- [`random\pcg_mcg_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1713)
- [`random\pcg_mcg_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1723)
- [`random\pcg_mcg_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1728)
- [`random\pcg_mcg_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1733)


<a id="family-pcg-single"></a>
### PCG: shared stream parameter

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_oneseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1743)
- [`random\pcg_oneseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1748)
- [`random\pcg_oneseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1758)
- [`random\pcg_oneseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1763)
- [`random\pcg_oneseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1768)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1773)
- [`random\pcg_oneseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1778)
- [`random\pcg_oneseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1783)
- [`random\pcg_oneseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1793)
- [`random\pcg_oneseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1798)
- [`random\pcg_oneseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1803)
- [`random\pcg_oneseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1808)
- [`random\pcg_oneseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1818)
- [`random\pcg_oneseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1823)
- [`random\pcg_oneseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1828)
- [`random\pcg_oneseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1833)
- [`random\pcg_oneseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1843)
- [`random\pcg_oneseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1848)
- [`random\pcg_oneseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1853)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1858)
- [`random\pcg_oneseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1863)


<a id="family-pcg-selected"></a>
### PCG: selected stream

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_setseq_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1873)
- [`random\pcg_setseq_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1878)
- [`random\pcg_setseq_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1888)
- [`random\pcg_setseq_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1893)
- [`random\pcg_setseq_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1898)
- [`random\pcg_setseq_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L1903)
- [`random\pcg_setseq_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1908)
- [`random\pcg_setseq_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1913)
- [`random\pcg_setseq_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1923)
- [`random\pcg_setseq_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1928)
- [`random\pcg_setseq_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1933)
- [`random\pcg_setseq_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1938)
- [`random\pcg_setseq_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1948)
- [`random\pcg_setseq_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L1953)
- [`random\pcg_setseq_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1958)
- [`random\pcg_setseq_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1963)
- [`random\pcg_setseq_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1973)
- [`random\pcg_setseq_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1978)
- [`random\pcg_setseq_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L1983)
- [`random\pcg_setseq_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L1988)
- [`random\pcg_setseq_8_rxs_m_xs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L1993)


<a id="family-pcg-unique"></a>
### PCG: per-instance stream

**Arguments:** `rng` — Selected PCG variant’s state; the call returns the next number and updates the state. State/output widths are indicated by the method name.

- [`random\pcg_unique_128_rxs_m_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2003)
- [`random\pcg_unique_128_rxs_m_xs_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2008)
- [`random\pcg_unique_128_xsh_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2018)
- [`random\pcg_unique_128_xsh_rs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2023)
- [`random\pcg_unique_128_xsl_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2028)
- [`random\pcg_unique_128_xsl_rr_rr_128_random_r`](../../docs/core_catalog/bindings/random.lm2#L2033)
- [`random\pcg_unique_16_rxs_m_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2038)
- [`random\pcg_unique_16_rxs_m_xs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2043)
- [`random\pcg_unique_16_xsh_rr_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2053)
- [`random\pcg_unique_16_xsh_rs_8_random_r`](../../docs/core_catalog/bindings/random.lm2#L2058)
- [`random\pcg_unique_32_rxs_m_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2063)
- [`random\pcg_unique_32_rxs_m_xs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2068)
- [`random\pcg_unique_32_xsh_rr_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2078)
- [`random\pcg_unique_32_xsh_rs_16_random_r`](../../docs/core_catalog/bindings/random.lm2#L2083)
- [`random\pcg_unique_64_rxs_m_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2088)
- [`random\pcg_unique_64_rxs_m_xs_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2093)
- [`random\pcg_unique_64_xsh_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2103)
- [`random\pcg_unique_64_xsh_rs_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2108)
- [`random\pcg_unique_64_xsl_rr_32_random_r`](../../docs/core_catalog/bindings/random.lm2#L2113)
- [`random\pcg_unique_64_xsl_rr_rr_64_random_r`](../../docs/core_catalog/bindings/random.lm2#L2118)


<a id="purpose-bounded"></a>
## Bounded ranges and distributions

A bounded generator accepts a bound or distribution parameters. Use that interface when the result must follow a specified range.


<a id="family-random-bounded"></a>
### Values in a specified range

| Arguments | Meaning and use |
| --- | --- |
| `r`, `rng`, `state` | Mutable generator state; no-argument forms use shared state. |
| `lower_inc`, `higher_inc` | Lower and upper `gb_random_range_*` bounds. Uniform/SDL_randf forms return a number in [0, 1). |

- [`random\randf`](../../docs/core_catalog/bindings/random.lm2#L4439) — Generate a uniform pseudo-random floating point number less than 1.0
- [`random\randf_r`](../../docs/core_catalog/bindings/random.lm2#L4430) — Generate a uniform pseudo-random floating point number less than 1.0
- [`random\c99_gsl_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L4823)
- [`random\random_range_f64`](../../docs/core_catalog/bindings/random.lm2#L309)
- [`random\random_range_i64`](../../docs/core_catalog/bindings/random.lm2#L335)
- [`random\random_range_isize`](../../docs/core_catalog/bindings/random.lm2#L322)
- [`random\lmx_rng_uniform`](../../docs/core_catalog/bindings/random.lm2#L4843)


<a id="family-pcg-common-2"></a>
### PCG: shared transformations

**Arguments:** `bound` — Positive upper bound: result lies in [0, bound). Uses the shared PCG state.

- [`random\pcg32_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2173)
- [`random\pcg64_boundedrand`](../../docs/core_catalog/bindings/random.lm2#L2222)


<a id="family-pcg-mcg-2"></a>
### PCG: multiplicative generator

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_mcg_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1202)
- [`random\pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1207)
- [`random\pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1212)
- [`random\pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1217)
- [`random\pcg_mcg_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1379)
- [`random\pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1384)
- [`random\pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1389)
- [`random\pcg_mcg_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L898)
- [`random\pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L903)
- [`random\pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L908)
- [`random\pcg_mcg_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1040)
- [`random\pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1045)
- [`random\pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1050)
- [`random\pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1055)


<a id="family-pcg-single-2"></a>
### PCG: shared stream parameter

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1222)
- [`random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L801)
- [`random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1227)
- [`random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1232)
- [`random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1237)
- [`random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L806)
- [`random\pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1394)
- [`random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L913)
- [`random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1399)
- [`random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1404)
- [`random\pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L918)
- [`random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1060)
- [`random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L923)
- [`random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L928)
- [`random\pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1065)
- [`random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1242)
- [`random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1070)
- [`random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1075)
- [`random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1080)
- [`random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1247)
- [`random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1409)


<a id="family-pcg-selected-2"></a>
### PCG: selected stream

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_setseq_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1252)
- [`random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L811)
- [`random\pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1257)
- [`random\pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1262)
- [`random\pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1267)
- [`random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L816)
- [`random\pcg_setseq_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1414)
- [`random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L933)
- [`random\pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1419)
- [`random\pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1424)
- [`random\pcg_setseq_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L938)
- [`random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1085)
- [`random\pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L943)
- [`random\pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L948)
- [`random\pcg_setseq_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1090)
- [`random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1272)
- [`random\pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1095)
- [`random\pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1100)
- [`random\pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1105)
- [`random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1277)
- [`random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1429)


<a id="family-pcg-unique-2"></a>
### PCG: per-instance stream

| Arguments | Meaning and use |
| --- | --- |
| `rng` | Mutable state of the selected PCG generator. |
| `bound` | Positive exclusive upper bound for the result in [0, bound). |

- [`random\pcg_unique_128_rxs_m_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1282)
- [`random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L821)
- [`random\pcg_unique_128_xsh_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1287)
- [`random\pcg_unique_128_xsh_rs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1292)
- [`random\pcg_unique_128_xsl_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1297)
- [`random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L826)
- [`random\pcg_unique_16_rxs_m_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1434)
- [`random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L953)
- [`random\pcg_unique_16_xsh_rr_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1439)
- [`random\pcg_unique_16_xsh_rs_8_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1444)
- [`random\pcg_unique_32_rxs_m_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L958)
- [`random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1110)
- [`random\pcg_unique_32_xsh_rr_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L963)
- [`random\pcg_unique_32_xsh_rs_16_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L968)
- [`random\pcg_unique_64_rxs_m_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1115)
- [`random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1302)
- [`random\pcg_unique_64_xsh_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1120)
- [`random\pcg_unique_64_xsh_rs_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1125)
- [`random\pcg_unique_64_xsl_rr_32_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1130)
- [`random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../docs/core_catalog/bindings/random.lm2#L1307)


<a id="purpose-jump"></a>
## Jumps and independent streams

| Arguments | Meaning and use |
| --- | --- |
| `rng`, `state` | State advanced along the sequence; xoshiro stores four 64-bit words. |
| `delta` | Number of PCG steps to advance. |
| `cur_mult`, `cur_plus` | Multiplier and increment of the linear state transition. |
| `jump` | xoshiro jump polynomial selecting a distant sequence segment. |

- [`random\lmx_rng_jump`](../../docs/core_catalog/bindings/random.lm2#L4828)
- [`random\lmx_rng_jump_ce`](../../docs/core_catalog/bindings/random.lm2#L4812)
- [`random\lmx_rng_jump_n`](../../docs/core_catalog/bindings/random.lm2#L4787)
- [`random\lmx_rng_long_jump`](../../docs/core_catalog/bindings/random.lm2#L4833)
- [`random\pcg32_advance`](../../docs/core_catalog/bindings/random.lm2#L2232)
- [`random\pcg64_advance`](../../docs/core_catalog/bindings/random.lm2#L1578)
- [`random\pcg_advance_lcg_128`](../../docs/core_catalog/bindings/random.lm2#L1637)
- [`random\pcg_advance_lcg_16`](../../docs/core_catalog/bindings/random.lm2#L2162)
- [`random\pcg_advance_lcg_32`](../../docs/core_catalog/bindings/random.lm2#L2211)
- [`random\pcg_advance_lcg_64`](../../docs/core_catalog/bindings/random.lm2#L2291)
- [`random\pcg_advance_lcg_8`](../../docs/core_catalog/bindings/random.lm2#L2315)
- [`random\pcg_mcg_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L837)
- [`random\pcg_mcg_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L979)
- [`random\pcg_mcg_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1141)
- [`random\pcg_mcg_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1318)
- [`random\pcg_mcg_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1455)
- [`random\pcg_oneseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L842)
- [`random\pcg_oneseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L984)
- [`random\pcg_oneseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1146)
- [`random\pcg_oneseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1323)
- [`random\pcg_oneseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1460)
- [`random\pcg_setseq_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L847)
- [`random\pcg_setseq_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L989)
- [`random\pcg_setseq_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1151)
- [`random\pcg_setseq_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1328)
- [`random\pcg_setseq_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1465)
- [`random\pcg_unique_128_advance_r`](../../docs/core_catalog/bindings/random.lm2#L852)
- [`random\pcg_unique_16_advance_r`](../../docs/core_catalog/bindings/random.lm2#L994)
- [`random\pcg_unique_32_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1156)
- [`random\pcg_unique_64_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1333)
- [`random\pcg_unique_8_advance_r`](../../docs/core_catalog/bindings/random.lm2#L1470)

<a id="purpose-low-discrepancy"></a>
## Low-discrepancy sequences

A Sobol sequence provides low-discrepancy coverage of a multidimensional region. Dimension and sequence state are explicit; related integer helpers appear alongside it.

| Arguments | Meaning and use |
| --- | --- |
| `dim_num`, `m`, `quasi` | Sequence dimension and output vector with one coordinate per dimension. |
| `seed`, `skip` | Mutable point index or count of initial points to skip. |
| `n`, `table` | Point count and result table of dimension dim×n. |
| `i1`, `i2`, `b`, `c` | Integer arguments to auxiliary bit/arithmetic operations. |

- [`random\lmx_sobol_i4_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L4650)
- [`random\lmx_sobol_i4_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L4652)
- [`random\lmx_sobol_i4_sobol`](../../docs/core_catalog/bindings/random.lm2#L4572)
- [`random\lmx_sobol_i4_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L4509)
- [`random\lmx_sobol_i4_uniform`](../../docs/core_catalog/bindings/random.lm2#L4559)
- [`random\lmx_sobol_i8_bit_hi1`](../../docs/core_catalog/bindings/random.lm2#L4541)
- [`random\lmx_sobol_i8_bit_lo0`](../../docs/core_catalog/bindings/random.lm2#L4546)
- [`random\lmx_sobol_i8_max`](../../docs/core_catalog/bindings/random.lm2#L4526)
- [`random\lmx_sobol_i8_min`](../../docs/core_catalog/bindings/random.lm2#L4531)
- [`random\lmx_sobol_i8_sobol`](../../docs/core_catalog/bindings/random.lm2#L4577)
- [`random\lmx_sobol_i8_sobol_generate`](../../docs/core_catalog/bindings/random.lm2#L4514)
- [`random\lmx_sobol_i8_uniform`](../../docs/core_catalog/bindings/random.lm2#L4590)
- [`random\lmx_sobol_r4_nint`](../../docs/core_catalog/bindings/random.lm2#L4637)
- [`random\lmx_sobol_r4_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L4615)
- [`random\lmx_sobol_r8_nint`](../../docs/core_catalog/bindings/random.lm2#L4630)
- [`random\lmx_sobol_r8_uniform_01`](../../docs/core_catalog/bindings/random.lm2#L4620)
- [`random\lmx_sobol_r8mat_write`](../../docs/core_catalog/bindings/random.lm2#L4604)
- [`random\lmx_sobol_tau_sobol`](../../docs/core_catalog/bindings/random.lm2#L4644)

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

- [`random\crypto_sha256_new`](../../docs/core_catalog/bindings/random.lm2#L68) — Allocate and initialize the SHA-256 context
- [`random\random_add_entropy`](../../docs/core_catalog/bindings/random.lm2#L16) — Mix the randomness pools.
- [`random\random_after_fork`](../../docs/core_catalog/bindings/random.lm2#L83) — Mix the randomness pools after forking.
- [`random\random_barrier`](../../docs/core_catalog/bindings/random.lm2#L44) — Ensures that E bits of conditional entropy are mixed into the PRNG before any further randomness is extracted.
- [`random\random_init`](../../docs/core_catalog/bindings/random.lm2#L58) — Initialize a PRNG state
- [`random\random_insecure_bytes`](../../docs/core_catalog/bindings/random.lm2#L28) — Generate cryptographically insecure random bytes.
- [`random\random_insecure_ready`](../../docs/core_catalog/bindings/random.lm2#L93)
- [`random\random_secure_bytes`](../../docs/core_catalog/bindings/random.lm2#L33) — Generate cryptographically secure random bytes.
- [`random\random_secure_ready`](../../docs/core_catalog/bindings/random.lm2#L98)
- [`random\random_standard_new`](../../docs/core_catalog/bindings/random.lm2#L73) — Allocate and initialize (apr_crypto_sha256_new) a new PRNG state.
- [`random\mbedtls_entropy_add_source`](../../docs/core_catalog/bindings/random.lm2#L616) — Adds an entropy source to poll (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`random\mbedtls_entropy_free`](../../docs/core_catalog/bindings/random.lm2#L652) — Free the data in the context
- [`random\mbedtls_entropy_func`](../../docs/core_catalog/bindings/random.lm2#L641) — Retrieve entropy from the accumulator (Maximum length: MBEDTLS_ENTROPY_BLOCK_SIZE) (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`random\mbedtls_entropy_gather`](../../docs/core_catalog/bindings/random.lm2#L657) — Trigger an extra gather poll for the accumulator (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`random\mbedtls_entropy_init`](../../docs/core_catalog/bindings/random.lm2#L662)
- [`random\mbedtls_entropy_self_test`](../../docs/core_catalog/bindings/random.lm2#L693)
- [`random\mbedtls_entropy_source_self_test`](../../docs/core_catalog/bindings/random.lm2#L695)
- [`random\mbedtls_entropy_update_manual`](../../docs/core_catalog/bindings/random.lm2#L629) — Add data to the accumulator manually (Thread-safe if MBEDTLS_THREADING_C is enabled)
- [`random\mbedtls_entropy_update_nv_seed`](../../docs/core_catalog/bindings/random.lm2#L667) — Trigger an update of the seed file in NV by using the current entropy pool.
- [`random\mbedtls_entropy_update_seed_file`](../../docs/core_catalog/bindings/random.lm2#L678) — Read and update a seed file.
- [`random\mbedtls_entropy_write_seed_file`](../../docs/core_catalog/bindings/random.lm2#L683) — Write a seed file
- [`random\randombytes`](../../docs/core_catalog/bindings/random.lm2#L476)
- [`random\randombytes_buf`](../../docs/core_catalog/bindings/random.lm2#L451)
- [`random\randombytes_buf_deterministic`](../../docs/core_catalog/bindings/random.lm2#L464)
- [`random\randombytes_close`](../../docs/core_catalog/bindings/random.lm2#L522)
- [`random\randombytes_implementation_name`](../../docs/core_catalog/bindings/random.lm2#L486)
- [`random\randombytes_random`](../../docs/core_catalog/bindings/random.lm2#L491)
- [`random\randombytes_seedbytes`](../../docs/core_catalog/bindings/random.lm2#L527)
- [`random\randombytes_set_implementation`](../../docs/core_catalog/bindings/random.lm2#L502)
- [`random\randombytes_stir`](../../docs/core_catalog/bindings/random.lm2#L531)
- [`random\randombytes_uniform`](../../docs/core_catalog/bindings/random.lm2#L513)

<a id="purpose-state"></a>
## State transformations

These operations transform a generator's state encoding or output word. A pure output transformation takes a state value and returns a number; separate step operations advance the generator.


<a id="family-pcg-mcg-3"></a>
### PCG: multiplicative generator

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_mcg_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1653)
- [`random\pcg_mcg_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1678)
- [`random\pcg_mcg_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L1698)
- [`random\pcg_mcg_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L1718)
- [`random\pcg_mcg_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L1738)


<a id="family-pcg-single-3"></a>
### PCG: shared stream parameter

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_oneseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1753)
- [`random\pcg_oneseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1788)
- [`random\pcg_oneseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L1813)
- [`random\pcg_oneseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L1838)
- [`random\pcg_oneseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L1868)


<a id="family-pcg-common-3"></a>
### PCG: shared transformations

| Arguments | Meaning and use |
| --- | --- |
| `state` | Numeric state transformed by the PCG output function; it is passed by value. |
| `value`, `rot` | Bit word and rotation count. |

- [`random\pcg_output_rxs_m_128_64`](../../docs/core_catalog/bindings/random.lm2#L1599)
- [`random\pcg_output_rxs_m_16_8`](../../docs/core_catalog/bindings/random.lm2#L2134)
- [`random\pcg_output_rxs_m_32_16`](../../docs/core_catalog/bindings/random.lm2#L2183)
- [`random\pcg_output_rxs_m_64_32`](../../docs/core_catalog/bindings/random.lm2#L2253)
- [`random\pcg_output_rxs_m_xs_128_128`](../../docs/core_catalog/bindings/random.lm2#L1604)
- [`random\pcg_output_rxs_m_xs_16_16`](../../docs/core_catalog/bindings/random.lm2#L2139)
- [`random\pcg_output_rxs_m_xs_32_32`](../../docs/core_catalog/bindings/random.lm2#L2188)
- [`random\pcg_output_rxs_m_xs_64_64`](../../docs/core_catalog/bindings/random.lm2#L2258)
- [`random\pcg_output_rxs_m_xs_8_8`](../../docs/core_catalog/bindings/random.lm2#L2302)
- [`random\pcg_output_xsh_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1609)
- [`random\pcg_output_xsh_rr_16_8`](../../docs/core_catalog/bindings/random.lm2#L2144)
- [`random\pcg_output_xsh_rr_32_16`](../../docs/core_catalog/bindings/random.lm2#L2193)
- [`random\pcg_output_xsh_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2263)
- [`random\pcg_output_xsh_rs_128_64`](../../docs/core_catalog/bindings/random.lm2#L1614)
- [`random\pcg_output_xsh_rs_16_8`](../../docs/core_catalog/bindings/random.lm2#L2149)
- [`random\pcg_output_xsh_rs_32_16`](../../docs/core_catalog/bindings/random.lm2#L2198)
- [`random\pcg_output_xsh_rs_64_32`](../../docs/core_catalog/bindings/random.lm2#L2268)
- [`random\pcg_output_xsl_rr_128_64`](../../docs/core_catalog/bindings/random.lm2#L1619)
- [`random\pcg_output_xsl_rr_64_32`](../../docs/core_catalog/bindings/random.lm2#L2273)
- [`random\pcg_output_xsl_rr_rr_128_128`](../../docs/core_catalog/bindings/random.lm2#L1624)
- [`random\pcg_output_xsl_rr_rr_64_64`](../../docs/core_catalog/bindings/random.lm2#L2278)
- [`random\pcg_rotr_128`](../../docs/core_catalog/bindings/random.lm2#L789)
- [`random\pcg_rotr_16`](../../docs/core_catalog/bindings/random.lm2#L1516)
- [`random\pcg_rotr_32`](../../docs/core_catalog/bindings/random.lm2#L1528)
- [`random\pcg_rotr_64`](../../docs/core_catalog/bindings/random.lm2#L1540)
- [`random\pcg_rotr_8`](../../docs/core_catalog/bindings/random.lm2#L1552)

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

- [`random\pcg_setseq_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L1883)
- [`random\pcg_setseq_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L1918)
- [`random\pcg_setseq_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L1943)
- [`random\pcg_setseq_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L1968)
- [`random\pcg_setseq_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L1998)


<a id="family-pcg-unique-3"></a>
### PCG: per-instance stream

**Arguments:** `rng` — PCG state; `_step_r` performs one state transition without returning a random output.

- [`random\pcg_unique_128_step_r`](../../docs/core_catalog/bindings/random.lm2#L2013)
- [`random\pcg_unique_16_step_r`](../../docs/core_catalog/bindings/random.lm2#L2048)
- [`random\pcg_unique_32_step_r`](../../docs/core_catalog/bindings/random.lm2#L2073)
- [`random\pcg_unique_64_step_r`](../../docs/core_catalog/bindings/random.lm2#L2098)
- [`random\pcg_unique_8_step_r`](../../docs/core_catalog/bindings/random.lm2#L2123)


[All operator groups](../operators.en.md)
