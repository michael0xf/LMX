# Random numbers

Random numbers — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, libsodium, Mbed TLS, PCG, SDL 3, Sobol and xoshiro / xoroshiro libraries.

[All operator groups](../operators.en.md)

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

- `random\SDL_srand` — Seeds the pseudo-random number generator.
- `random\gb_random_init`
- `random\lmx_ea_srand`
- `random\lmx_rng_seed`
- `random\pcg32_srandom`
- `random\pcg64_srandom`
- `random\pcg_mcg_128_srandom_r`
- `random\pcg_mcg_16_srandom_r`
- `random\pcg_mcg_32_srandom_r`
- `random\pcg_mcg_64_srandom_r`
- `random\pcg_mcg_8_srandom_r`
- `random\pcg_oneseq_128_srandom_r`
- `random\pcg_oneseq_16_srandom_r`
- `random\pcg_oneseq_32_srandom_r`
- `random\pcg_oneseq_64_srandom_r`
- `random\pcg_oneseq_8_srandom_r`
- `random\pcg_setseq_128_srandom_r`
- `random\pcg_setseq_16_srandom_r`
- `random\pcg_setseq_32_srandom_r`
- `random\pcg_setseq_64_srandom_r`
- `random\pcg_setseq_8_srandom_r`
- `random\pcg_unique_128_srandom_r`
- `random\pcg_unique_16_srandom_r`
- `random\pcg_unique_32_srandom_r`
- `random\pcg_unique_64_srandom_r`
- `random\pcg_unique_8_srandom_r`

<a id="purpose-generation"></a>
## Value generation


<a id="family-random-common"></a>
### Generating numbers and identifiers

- `random\SDL_rand` — Generate a pseudo-random number less than n for positive n
- `random\SDL_rand_bits` — Generate 32 pseudo-random bits.
- `random\SDL_rand_bits_r` — Generate 32 pseudo-random bits.
- `random\SDL_rand_r` — Generate a pseudo-random number less than n for positive n
- `random\apr_uuid_format` — Format a UUID into a string, following the standard format
- `random\apr_uuid_get` — Generate and return a (new) UUID
- `random\apr_uuid_parse` — Parse a standard-format string into a UUID
- `random\gb_random_gen_isize`
- `random\gb_random_gen_u32`
- `random\gb_random_gen_u32_unique`
- `random\gb_random_gen_u64`
- `random\lmx_ea_rand`
- `random\lmx_ea_rand_r`
- `random\lmx_rng_next`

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

- `random\pcg32_random`
- `random\pcg64_random`


<a id="family-pcg-mcg"></a>
### PCG: multiplicative generator

- `random\pcg_mcg_128_rxs_m_64_random_r`
- `random\pcg_mcg_128_xsh_rr_64_random_r`
- `random\pcg_mcg_128_xsh_rs_64_random_r`
- `random\pcg_mcg_128_xsl_rr_64_random_r`
- `random\pcg_mcg_16_rxs_m_8_random_r`
- `random\pcg_mcg_16_xsh_rr_8_random_r`
- `random\pcg_mcg_16_xsh_rs_8_random_r`
- `random\pcg_mcg_32_rxs_m_16_random_r`
- `random\pcg_mcg_32_xsh_rr_16_random_r`
- `random\pcg_mcg_32_xsh_rs_16_random_r`
- `random\pcg_mcg_64_rxs_m_32_random_r`
- `random\pcg_mcg_64_xsh_rr_32_random_r`
- `random\pcg_mcg_64_xsh_rs_32_random_r`
- `random\pcg_mcg_64_xsl_rr_32_random_r`


<a id="family-pcg-single"></a>
### PCG: shared stream parameter

- `random\pcg_oneseq_128_rxs_m_64_random_r`
- `random\pcg_oneseq_128_rxs_m_xs_128_random_r`
- `random\pcg_oneseq_128_xsh_rr_64_random_r`
- `random\pcg_oneseq_128_xsh_rs_64_random_r`
- `random\pcg_oneseq_128_xsl_rr_64_random_r`
- `random\pcg_oneseq_128_xsl_rr_rr_128_random_r`
- `random\pcg_oneseq_16_rxs_m_8_random_r`
- `random\pcg_oneseq_16_rxs_m_xs_16_random_r`
- `random\pcg_oneseq_16_xsh_rr_8_random_r`
- `random\pcg_oneseq_16_xsh_rs_8_random_r`
- `random\pcg_oneseq_32_rxs_m_16_random_r`
- `random\pcg_oneseq_32_rxs_m_xs_32_random_r`
- `random\pcg_oneseq_32_xsh_rr_16_random_r`
- `random\pcg_oneseq_32_xsh_rs_16_random_r`
- `random\pcg_oneseq_64_rxs_m_32_random_r`
- `random\pcg_oneseq_64_rxs_m_xs_64_random_r`
- `random\pcg_oneseq_64_xsh_rr_32_random_r`
- `random\pcg_oneseq_64_xsh_rs_32_random_r`
- `random\pcg_oneseq_64_xsl_rr_32_random_r`
- `random\pcg_oneseq_64_xsl_rr_rr_64_random_r`
- `random\pcg_oneseq_8_rxs_m_xs_8_random_r`


<a id="family-pcg-selected"></a>
### PCG: selected stream

- `random\pcg_setseq_128_rxs_m_64_random_r`
- `random\pcg_setseq_128_rxs_m_xs_128_random_r`
- `random\pcg_setseq_128_xsh_rr_64_random_r`
- `random\pcg_setseq_128_xsh_rs_64_random_r`
- `random\pcg_setseq_128_xsl_rr_64_random_r`
- `random\pcg_setseq_128_xsl_rr_rr_128_random_r`
- `random\pcg_setseq_16_rxs_m_8_random_r`
- `random\pcg_setseq_16_rxs_m_xs_16_random_r`
- `random\pcg_setseq_16_xsh_rr_8_random_r`
- `random\pcg_setseq_16_xsh_rs_8_random_r`
- `random\pcg_setseq_32_rxs_m_16_random_r`
- `random\pcg_setseq_32_rxs_m_xs_32_random_r`
- `random\pcg_setseq_32_xsh_rr_16_random_r`
- `random\pcg_setseq_32_xsh_rs_16_random_r`
- `random\pcg_setseq_64_rxs_m_32_random_r`
- `random\pcg_setseq_64_rxs_m_xs_64_random_r`
- `random\pcg_setseq_64_xsh_rr_32_random_r`
- `random\pcg_setseq_64_xsh_rs_32_random_r`
- `random\pcg_setseq_64_xsl_rr_32_random_r`
- `random\pcg_setseq_64_xsl_rr_rr_64_random_r`
- `random\pcg_setseq_8_rxs_m_xs_8_random_r`


<a id="family-pcg-unique"></a>
### PCG: per-instance stream

- `random\pcg_unique_128_rxs_m_64_random_r`
- `random\pcg_unique_128_rxs_m_xs_128_random_r`
- `random\pcg_unique_128_xsh_rr_64_random_r`
- `random\pcg_unique_128_xsh_rs_64_random_r`
- `random\pcg_unique_128_xsl_rr_64_random_r`
- `random\pcg_unique_128_xsl_rr_rr_128_random_r`
- `random\pcg_unique_16_rxs_m_8_random_r`
- `random\pcg_unique_16_rxs_m_xs_16_random_r`
- `random\pcg_unique_16_xsh_rr_8_random_r`
- `random\pcg_unique_16_xsh_rs_8_random_r`
- `random\pcg_unique_32_rxs_m_16_random_r`
- `random\pcg_unique_32_rxs_m_xs_32_random_r`
- `random\pcg_unique_32_xsh_rr_16_random_r`
- `random\pcg_unique_32_xsh_rs_16_random_r`
- `random\pcg_unique_64_rxs_m_32_random_r`
- `random\pcg_unique_64_rxs_m_xs_64_random_r`
- `random\pcg_unique_64_xsh_rr_32_random_r`
- `random\pcg_unique_64_xsh_rs_32_random_r`
- `random\pcg_unique_64_xsl_rr_32_random_r`
- `random\pcg_unique_64_xsl_rr_rr_64_random_r`


<a id="purpose-bounded"></a>
## Bounded ranges and distributions

A bounded generator accepts a bound or distribution parameters. Use that interface when the result must follow a specified range.


<a id="family-random-bounded"></a>
### Values in a specified range

- `random\SDL_randf` — Generate a uniform pseudo-random floating point number less than 1.0
- `random\SDL_randf_r` — Generate a uniform pseudo-random floating point number less than 1.0
- `random\c99_gsl_rng_uniform`
- `random\gb_random_range_f64`
- `random\gb_random_range_i64`
- `random\gb_random_range_isize`
- `random\lmx_rng_uniform`


<a id="family-pcg-common-2"></a>
### PCG: shared transformations

- `random\pcg32_boundedrand`
- `random\pcg64_boundedrand`


<a id="family-pcg-mcg-2"></a>
### PCG: multiplicative generator

- `random\pcg_mcg_128_rxs_m_64_boundedrand_r`
- `random\pcg_mcg_128_xsh_rr_64_boundedrand_r`
- `random\pcg_mcg_128_xsh_rs_64_boundedrand_r`
- `random\pcg_mcg_128_xsl_rr_64_boundedrand_r`
- `random\pcg_mcg_16_rxs_m_8_boundedrand_r`
- `random\pcg_mcg_16_xsh_rr_8_boundedrand_r`
- `random\pcg_mcg_16_xsh_rs_8_boundedrand_r`
- `random\pcg_mcg_32_rxs_m_16_boundedrand_r`
- `random\pcg_mcg_32_xsh_rr_16_boundedrand_r`
- `random\pcg_mcg_32_xsh_rs_16_boundedrand_r`
- `random\pcg_mcg_64_rxs_m_32_boundedrand_r`
- `random\pcg_mcg_64_xsh_rr_32_boundedrand_r`
- `random\pcg_mcg_64_xsh_rs_32_boundedrand_r`
- `random\pcg_mcg_64_xsl_rr_32_boundedrand_r`


<a id="family-pcg-single-2"></a>
### PCG: shared stream parameter

- `random\pcg_oneseq_128_rxs_m_64_boundedrand_r`
- `random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`
- `random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`
- `random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`
- `random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`
- `random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`
- `random\pcg_oneseq_16_rxs_m_8_boundedrand_r`
- `random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`
- `random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`
- `random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`
- `random\pcg_oneseq_32_rxs_m_16_boundedrand_r`
- `random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`
- `random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`
- `random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`
- `random\pcg_oneseq_64_rxs_m_32_boundedrand_r`
- `random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`
- `random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`
- `random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`
- `random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`
- `random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`
- `random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`


<a id="family-pcg-selected-2"></a>
### PCG: selected stream

- `random\pcg_setseq_128_rxs_m_64_boundedrand_r`
- `random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`
- `random\pcg_setseq_128_xsh_rr_64_boundedrand_r`
- `random\pcg_setseq_128_xsh_rs_64_boundedrand_r`
- `random\pcg_setseq_128_xsl_rr_64_boundedrand_r`
- `random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`
- `random\pcg_setseq_16_rxs_m_8_boundedrand_r`
- `random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`
- `random\pcg_setseq_16_xsh_rr_8_boundedrand_r`
- `random\pcg_setseq_16_xsh_rs_8_boundedrand_r`
- `random\pcg_setseq_32_rxs_m_16_boundedrand_r`
- `random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`
- `random\pcg_setseq_32_xsh_rr_16_boundedrand_r`
- `random\pcg_setseq_32_xsh_rs_16_boundedrand_r`
- `random\pcg_setseq_64_rxs_m_32_boundedrand_r`
- `random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`
- `random\pcg_setseq_64_xsh_rr_32_boundedrand_r`
- `random\pcg_setseq_64_xsh_rs_32_boundedrand_r`
- `random\pcg_setseq_64_xsl_rr_32_boundedrand_r`
- `random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`
- `random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`


<a id="family-pcg-unique-2"></a>
### PCG: per-instance stream

- `random\pcg_unique_128_rxs_m_64_boundedrand_r`
- `random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`
- `random\pcg_unique_128_xsh_rr_64_boundedrand_r`
- `random\pcg_unique_128_xsh_rs_64_boundedrand_r`
- `random\pcg_unique_128_xsl_rr_64_boundedrand_r`
- `random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`
- `random\pcg_unique_16_rxs_m_8_boundedrand_r`
- `random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`
- `random\pcg_unique_16_xsh_rr_8_boundedrand_r`
- `random\pcg_unique_16_xsh_rs_8_boundedrand_r`
- `random\pcg_unique_32_rxs_m_16_boundedrand_r`
- `random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`
- `random\pcg_unique_32_xsh_rr_16_boundedrand_r`
- `random\pcg_unique_32_xsh_rs_16_boundedrand_r`
- `random\pcg_unique_64_rxs_m_32_boundedrand_r`
- `random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`
- `random\pcg_unique_64_xsh_rr_32_boundedrand_r`
- `random\pcg_unique_64_xsh_rs_32_boundedrand_r`
- `random\pcg_unique_64_xsl_rr_32_boundedrand_r`
- `random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`


<a id="purpose-jump"></a>
## Jumps and independent streams

- `random\lmx_rng_jump`
- `random\lmx_rng_jump_ce`
- `random\lmx_rng_jump_n`
- `random\lmx_rng_long_jump`
- `random\pcg32_advance`
- `random\pcg64_advance`
- `random\pcg_advance_lcg_128`
- `random\pcg_advance_lcg_16`
- `random\pcg_advance_lcg_32`
- `random\pcg_advance_lcg_64`
- `random\pcg_advance_lcg_8`
- `random\pcg_mcg_128_advance_r`
- `random\pcg_mcg_16_advance_r`
- `random\pcg_mcg_32_advance_r`
- `random\pcg_mcg_64_advance_r`
- `random\pcg_mcg_8_advance_r`
- `random\pcg_oneseq_128_advance_r`
- `random\pcg_oneseq_16_advance_r`
- `random\pcg_oneseq_32_advance_r`
- `random\pcg_oneseq_64_advance_r`
- `random\pcg_oneseq_8_advance_r`
- `random\pcg_setseq_128_advance_r`
- `random\pcg_setseq_16_advance_r`
- `random\pcg_setseq_32_advance_r`
- `random\pcg_setseq_64_advance_r`
- `random\pcg_setseq_8_advance_r`
- `random\pcg_unique_128_advance_r`
- `random\pcg_unique_16_advance_r`
- `random\pcg_unique_32_advance_r`
- `random\pcg_unique_64_advance_r`
- `random\pcg_unique_8_advance_r`

<a id="purpose-low-discrepancy"></a>
## Low-discrepancy sequences

A Sobol sequence provides low-discrepancy coverage of a multidimensional region. Dimension and sequence state are explicit; related integer helpers appear alongside it.

- `random\lmx_sobol_i4_bit_hi1`
- `random\lmx_sobol_i4_bit_lo0`
- `random\lmx_sobol_i4_sobol`
- `random\lmx_sobol_i4_sobol_generate`
- `random\lmx_sobol_i4_uniform`
- `random\lmx_sobol_i8_bit_hi1`
- `random\lmx_sobol_i8_bit_lo0`
- `random\lmx_sobol_i8_max`
- `random\lmx_sobol_i8_min`
- `random\lmx_sobol_i8_sobol`
- `random\lmx_sobol_i8_sobol_generate`
- `random\lmx_sobol_i8_uniform`
- `random\lmx_sobol_r4_nint`
- `random\lmx_sobol_r4_uniform_01`
- `random\lmx_sobol_r8_nint`
- `random\lmx_sobol_r8_uniform_01`
- `random\lmx_sobol_r8mat_write`
- `random\lmx_sobol_tau_sobol`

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

- `random\apr_crypto_sha256_new` — Allocate and initialize the SHA-256 context
- `random\apr_random_add_entropy` — Mix the randomness pools.
- `random\apr_random_after_fork` — Mix the randomness pools after forking.
- `random\apr_random_barrier` — Ensures that E bits of conditional entropy are mixed into the PRNG before any further randomness is extracted.
- `random\apr_random_init` — Initialize a PRNG state
- `random\apr_random_insecure_bytes` — Generate cryptographically insecure random bytes.
- `random\apr_random_insecure_ready`
- `random\apr_random_secure_bytes` — Generate cryptographically secure random bytes.
- `random\apr_random_secure_ready`
- `random\apr_random_standard_new` — Allocate and initialize (apr_crypto_sha256_new) a new PRNG state.
- `random\mbedtls_entropy_add_source` — Adds an entropy source to poll (Thread-safe if MBEDTLS_THREADING_C is enabled)
- `random\mbedtls_entropy_free` — Free the data in the context
- `random\mbedtls_entropy_func` — Retrieve entropy from the accumulator (Maximum length: MBEDTLS_ENTROPY_BLOCK_SIZE) (Thread-safe if MBEDTLS_THREADING_C is enabled)
- `random\mbedtls_entropy_gather` — Trigger an extra gather poll for the accumulator (Thread-safe if MBEDTLS_THREADING_C is enabled)
- `random\mbedtls_entropy_init`
- `random\mbedtls_entropy_self_test`
- `random\mbedtls_entropy_source_self_test`
- `random\mbedtls_entropy_update_manual` — Add data to the accumulator manually (Thread-safe if MBEDTLS_THREADING_C is enabled)
- `random\mbedtls_entropy_update_nv_seed` — Trigger an update of the seed file in NV by using the current entropy pool.
- `random\mbedtls_entropy_update_seed_file` — Read and update a seed file.
- `random\mbedtls_entropy_write_seed_file` — Write a seed file
- `random\randombytes`
- `random\randombytes_buf`
- `random\randombytes_buf_deterministic`
- `random\randombytes_close`
- `random\randombytes_implementation_name`
- `random\randombytes_random`
- `random\randombytes_seedbytes`
- `random\randombytes_set_implementation`
- `random\randombytes_stir`
- `random\randombytes_uniform`

<a id="purpose-state"></a>
## State transformations

These operations transform a generator's state encoding or output word. A pure output transformation takes a state value and returns a number; separate step operations advance the generator.


<a id="family-pcg-mcg-3"></a>
### PCG: multiplicative generator

- `random\pcg_mcg_128_step_r`
- `random\pcg_mcg_16_step_r`
- `random\pcg_mcg_32_step_r`
- `random\pcg_mcg_64_step_r`
- `random\pcg_mcg_8_step_r`


<a id="family-pcg-single-3"></a>
### PCG: shared stream parameter

- `random\pcg_oneseq_128_step_r`
- `random\pcg_oneseq_16_step_r`
- `random\pcg_oneseq_32_step_r`
- `random\pcg_oneseq_64_step_r`
- `random\pcg_oneseq_8_step_r`


<a id="family-pcg-common-3"></a>
### PCG: shared transformations

- `random\pcg_output_rxs_m_128_64`
- `random\pcg_output_rxs_m_16_8`
- `random\pcg_output_rxs_m_32_16`
- `random\pcg_output_rxs_m_64_32`
- `random\pcg_output_rxs_m_xs_128_128`
- `random\pcg_output_rxs_m_xs_16_16`
- `random\pcg_output_rxs_m_xs_32_32`
- `random\pcg_output_rxs_m_xs_64_64`
- `random\pcg_output_rxs_m_xs_8_8`
- `random\pcg_output_xsh_rr_128_64`
- `random\pcg_output_xsh_rr_16_8`
- `random\pcg_output_xsh_rr_32_16`
- `random\pcg_output_xsh_rr_64_32`
- `random\pcg_output_xsh_rs_128_64`
- `random\pcg_output_xsh_rs_16_8`
- `random\pcg_output_xsh_rs_32_16`
- `random\pcg_output_xsh_rs_64_32`
- `random\pcg_output_xsl_rr_128_64`
- `random\pcg_output_xsl_rr_64_32`
- `random\pcg_output_xsl_rr_rr_128_128`
- `random\pcg_output_xsl_rr_rr_64_64`
- `random\pcg_rotr_128`
- `random\pcg_rotr_16`
- `random\pcg_rotr_32`
- `random\pcg_rotr_64`
- `random\pcg_rotr_8`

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

- `random\pcg_setseq_128_step_r`
- `random\pcg_setseq_16_step_r`
- `random\pcg_setseq_32_step_r`
- `random\pcg_setseq_64_step_r`
- `random\pcg_setseq_8_step_r`


<a id="family-pcg-unique-3"></a>
### PCG: per-instance stream

- `random\pcg_unique_128_step_r`
- `random\pcg_unique_16_step_r`
- `random\pcg_unique_32_step_r`
- `random\pcg_unique_64_step_r`
- `random\pcg_unique_8_step_r`


[All operator groups](../operators.en.md)
