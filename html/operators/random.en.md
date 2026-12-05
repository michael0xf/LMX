# Random numbers

[All operator groups](../operators.en.md)

Group: `random`.

## Libraries

- [libsodium](#library-base-libsodium)
- [Mbed TLS](#library-base-mbedtls)
- [sobol](#library-base-sobol)
- [xoshiro](#library-base-xoshiro)
- [Embedded Artistry libc](#library-bundles-extra-ea-libc)
- [gb](#library-bundles-extra-gb)
- [pcg-c](#library-numeric-extra-pcg-c)
- [APR](#library-platform-extra-apr)
- [APR-util](#library-platform-extra-apr-util)
- [SDL3](#library-platform-extra-sdl3)

<a id="library-base-libsodium"></a>
## libsodium

Authenticated encryption, hashing and secure-memory utilities. Cryptographic operations require algorithm-specific key/nonce sizes and successful initialization.

[Library help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) · [Operation catalog](../../docs/core_catalog/catalog/base_libsodium.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`random\randombytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L65) | `SODIUM_EXPORT void randombytes ( unsigned char * const buf , const unsigned long long buf_len ) __attribute__ ( ( nonnull ) )` |
| [`random\randombytes_buf`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L35) | `SODIUM_EXPORT void randombytes_buf ( void * const buf , const size_t size ) __attribute__ ( ( nonnull ) )` |
| [`random\randombytes_buf_deterministic`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L39) | `SODIUM_EXPORT void randombytes_buf_deterministic ( void * const buf , const size_t size , const unsigned char seed [ randombytes_SEEDBYTES ] ) __attribute__ ( ( nonnull ) )` |
| [`random\randombytes_close`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L53) | `SODIUM_EXPORT int randombytes_close ( void )` |
| [`random\randombytes_implementation_name`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L60) | `SODIUM_EXPORT const char * randombytes_implementation_name ( void )` |
| [`random\randombytes_random`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L44) | `SODIUM_EXPORT uint32_t randombytes_random ( void )` |
| [`random\randombytes_seedbytes`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L32) | `SODIUM_EXPORT size_t randombytes_seedbytes ( void )` |
| [`random\randombytes_set_implementation`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L56) | `SODIUM_EXPORT int randombytes_set_implementation ( const randombytes_implementation * impl ) __attribute__ ( ( nonnull ) )` |
| [`random\randombytes_stir`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L50) | `SODIUM_EXPORT void randombytes_stir ( void )` |
| [`random\randombytes_uniform`](../../third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/randombytes.h#L47) | `SODIUM_EXPORT uint32_t randombytes_uniform ( const uint32_t upper_bound )` |

<a id="library-base-mbedtls"></a>
## Mbed TLS

TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. Version queries require no network or key material.

[Library help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) · [Operation catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`random\mbedtls_entropy_add_source`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L161) | Adds an entropy source to poll (Thread-safe if MBEDTLS\_THREADING\_C is enabled) `int mbedtls_entropy_add_source ( mbedtls_entropy_context * ctx , mbedtls_entropy_f_source_ptr f_source , void * p_source , size_t threshold , int strong )` |
| [`random\mbedtls_entropy_free`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L142) | Free the data in the context `void mbedtls_entropy_free ( mbedtls_entropy_context * ctx )` |
| [`random\mbedtls_entropy_func`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L186) | Retrieve entropy from the accumulator (Maximum length: MBEDTLS\_ENTROPY\_BLOCK\_SIZE) (Thread-safe if MBEDTLS\_THREADING\_C is enabled) `int mbedtls_entropy_func ( void * data , unsigned char * output , size_t len )` |
| [`random\mbedtls_entropy_gather`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L173) | Trigger an extra gather poll for the accumulator (Thread-safe if MBEDTLS\_THREADING\_C is enabled) `int mbedtls_entropy_gather ( mbedtls_entropy_context * ctx )` |
| [`random\mbedtls_entropy_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L135) | `void mbedtls_entropy_init ( mbedtls_entropy_context * ctx )` |
| [`random\mbedtls_entropy_self_test`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L250) | `int mbedtls_entropy_self_test ( int verbose )` |
| [`random\mbedtls_entropy_source_self_test`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L266) | `int mbedtls_entropy_source_self_test ( int verbose )` |
| [`random\mbedtls_entropy_update_manual`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L198) | Add data to the accumulator manually (Thread-safe if MBEDTLS\_THREADING\_C is enabled) `int mbedtls_entropy_update_manual ( mbedtls_entropy_context * ctx , const unsigned char * data , size_t len )` |
| [`random\mbedtls_entropy_update_nv_seed`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L210) | Trigger an update of the seed file in NV by using the current entropy pool. `int mbedtls_entropy_update_nv_seed ( mbedtls_entropy_context * ctx )` |
| [`random\mbedtls_entropy_update_seed_file`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L238) | Read and update a seed file. `int mbedtls_entropy_update_seed_file ( mbedtls_entropy_context * ctx , const char * path )` |
| [`random\mbedtls_entropy_write_seed_file`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L224) | Write a seed file `int mbedtls_entropy_write_seed_file ( mbedtls_entropy_context * ctx , const char * path )` |

<a id="library-base-sobol"></a>
## sobol

Sobol sequence generation and integer helpers under the collection namespace. Seed/state updates are explicit and sequence buffers are caller owned.

[Library help](../../docs/core_catalog/bindings/base_sobol.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/base_sobol.lm3) · [Operation catalog](../../docs/core_catalog/catalog/base_sobol.lmx)

### Example

Find the one-based position of the most significant set bit.

```lmx
Examples:
    usage:
        int: n 1024
        return: int
        run:
            return: C99Direct_capi_e2f2b23ce8df5e52\invoke(n := n)
```

The example check expects: `11`.

[Example, result check and source references](../../docs/core_catalog/bindings/base_sobol.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`random\lmx_sobol_i4_bit_hi1`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L8) | `int lmx_sobol_i4_bit_hi1 ( int n )` |
| [`random\lmx_sobol_i4_bit_lo0`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L9) | `int lmx_sobol_i4_bit_lo0 ( int n )` |
| [`random\lmx_sobol_i4_sobol`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L10) | `void lmx_sobol_i4_sobol ( int dim_num , int * seed , float quasi [ ] )` |
| [`random\lmx_sobol_i4_sobol_generate`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L11) | `float * lmx_sobol_i4_sobol_generate ( int m , int n , int skip )` |
| [`random\lmx_sobol_i4_uniform`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L12) | `int lmx_sobol_i4_uniform ( int b , int c , int * seed )` |
| [`random\lmx_sobol_i8_bit_hi1`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L14) | `int lmx_sobol_i8_bit_hi1 ( long long int n )` |
| [`random\lmx_sobol_i8_bit_lo0`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L15) | `int lmx_sobol_i8_bit_lo0 ( long long int n )` |
| [`random\lmx_sobol_i8_max`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L16) | `long long int lmx_sobol_i8_max ( long long int i1 , long long int i2 )` |
| [`random\lmx_sobol_i8_min`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L17) | `long long int lmx_sobol_i8_min ( long long int i1 , long long int i2 )` |
| [`random\lmx_sobol_i8_sobol`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L18) | `void lmx_sobol_i8_sobol ( int dim_num , long long int * seed , double quasi [ ] )` |
| [`random\lmx_sobol_i8_sobol_generate`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L19) | `double * lmx_sobol_i8_sobol_generate ( int m , int n , int skip )` |
| [`random\lmx_sobol_i8_uniform`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L20) | `long long int lmx_sobol_i8_uniform ( long long int b , long long int c , int * seed )` |
| [`random\lmx_sobol_r4_nint`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L22) | `int lmx_sobol_r4_nint ( float x )` |
| [`random\lmx_sobol_r4_uniform_01`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L23) | `float lmx_sobol_r4_uniform_01 ( int * seed )` |
| [`random\lmx_sobol_r8_nint`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L25) | `int lmx_sobol_r8_nint ( double x )` |
| [`random\lmx_sobol_r8_uniform_01`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L26) | `double lmx_sobol_r8_uniform_01 ( int * seed )` |
| [`random\lmx_sobol_r8mat_write`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L28) | `void lmx_sobol_r8mat_write ( const char * output_filename , int m , int n , double table [ ] )` |
| [`random\lmx_sobol_tau_sobol`](../../third_party/lmx_c99_compact/include/lmx_sobol.h#L30) | `int lmx_sobol_tau_sobol ( int dim_num )` |

<a id="library-base-xoshiro"></a>
## xoshiro

Caller-owned pseudorandom state with deterministic stepping and jump operations. State must not consist entirely of zeros; this is not a cryptographic generator.

[Library help](../../docs/core_catalog/bindings/base_xoshiro.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/base_xoshiro.lm3) · [Operation catalog](../../docs/core_catalog/catalog/base_xoshiro.lmx)

### Example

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
| `rng` | A writable lmx\_rng whose four uint64\_t state words are exactly \[1, 2, 3, 4\], reset before each example or test. |

Conditions of this example:

- Use an isolated deterministic test state; the call mutates it, so reset it before repeating the expected-value test.

The example check expects: `11520`.

[Example, result check and source references](../../docs/core_catalog/bindings/base_xoshiro.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `c99_gsl.h`

| Operation | Reference and C signature |
| --- | --- |
| [`random\c99_gsl_rng_uniform`](../../third_party/lmx_c99_compact/include/c99_gsl.h#L34) | `static inline double c99_gsl_rng_uniform ( lmx_rng * rng )` |

#### `lmx_rng.h`

| Operation | Reference and C signature |
| --- | --- |
| [`random\lmx_rng_jump`](../../third_party/lmx_c99_compact/include/lmx_rng.h#L12) | `void lmx_rng_jump ( lmx_rng * rng )` |
| [`random\lmx_rng_jump_ce`](../../third_party/lmx_c99_compact/include/lmx_rng.h#L14) | `void lmx_rng_jump_ce ( lmx_rng * rng , uint64_t c , uint32_t e )` |
| [`random\lmx_rng_jump_n`](../../third_party/lmx_c99_compact/include/lmx_rng.h#L15) | `void lmx_rng_jump_n ( lmx_rng * rng , const uint64_t jump [ 4 ] )` |
| [`random\lmx_rng_long_jump`](../../third_party/lmx_c99_compact/include/lmx_rng.h#L13) | `void lmx_rng_long_jump ( lmx_rng * rng )` |
| [`random\lmx_rng_next`](../../third_party/lmx_c99_compact/include/lmx_rng.h#L11) | `uint64_t lmx_rng_next ( lmx_rng * rng )` |
| [`random\lmx_rng_seed`](../../third_party/lmx_c99_compact/include/lmx_rng.h#L10) | `void lmx_rng_seed ( lmx_rng * rng , uint64_t seed )` |
| [`random\lmx_rng_uniform`](../../third_party/lmx_c99_compact/include/lmx_rng.h#L17) | `double lmx_rng_uniform ( lmx_rng * rng )` |

<a id="library-bundles-extra-ea-libc"></a>
## Embedded Artistry libc

Portable libc-style helpers behind the lmx_ea_ namespace, avoiding collisions with host libc exports. Each allocation, stream and formatting helper retains its specific ownership contract.

[Library help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`random\lmx_ea_rand`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L74) | `int lmx_ea_rand ( void )` |
| [`random\lmx_ea_rand_r`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L75) | `int lmx_ea_rand_r ( unsigned int * state )` |
| [`random\lmx_ea_srand`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L76) | `void lmx_ea_srand ( unsigned int seed )` |

<a id="library-bundles-extra-gb"></a>
## gb

C utilities covering memory, strings, containers and platform services. Use the exact platform profile and each returned allocation owner.

[Library help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`random\gb_random_gen_isize`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2140) | `GB_DEF isize gb_random_gen_isize ( gbRandom * r )` |
| [`random\gb_random_gen_u32`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2137) | `GB_DEF u32 gb_random_gen_u32 ( gbRandom * r )` |
| [`random\gb_random_gen_u32_unique`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2138) | `GB_DEF u32 gb_random_gen_u32_unique ( gbRandom * r )` |
| [`random\gb_random_gen_u64`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2139) | `GB_DEF u64 gb_random_gen_u64 ( gbRandom * r )` |
| [`random\gb_random_init`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2136) | `GB_DEF void gb_random_init ( gbRandom * r )` |
| [`random\gb_random_range_f64`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2143) | `GB_DEF f64 gb_random_range_f64 ( gbRandom * r , f64 lower_inc , f64 higher_inc )` |
| [`random\gb_random_range_i64`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2141) | `GB_DEF i64 gb_random_range_i64 ( gbRandom * r , i64 lower_inc , i64 higher_inc )` |
| [`random\gb_random_range_isize`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2142) | `GB_DEF isize gb_random_range_isize ( gbRandom * r , isize lower_inc , isize higher_inc )` |

<a id="library-numeric-extra-pcg-c"></a>
## pcg-c

PCG provides reproducible state-based generators and explicit output permutations; deterministic test inputs do not depend on a clock or global seed.

[Library help](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/numeric_extra_pcg_c.lm3) · [Operation catalog](../../docs/core_catalog/catalog/numeric_extra_pcg_c.lmx)

### Example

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
| `arg_state` | `42` — The uint32\_t input state for the output permutation; this function does not mutate a generator. |

The example check expects: `2522215345`.

[Example, result check and source references](../../docs/core_catalog/bindings/numeric_extra_pcg_c.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`random\pcg32_advance`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2497) | `extern void pcg32_advance ( uint64_t delta )` |
| [`random\pcg32_boundedrand`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2495) | `extern uint32_t pcg32_boundedrand ( uint32_t bound )` |
| [`random\pcg32_random`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2494) | `extern uint32_t pcg32_random ( void )` |
| [`random\pcg32_srandom`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2496) | `extern void pcg32_srandom ( uint64_t seed , uint64_t seq )` |
| [`random\pcg64_advance`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2503) | `extern void pcg64_advance ( pcg128_t delta )` |
| [`random\pcg64_boundedrand`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2501) | `extern uint64_t pcg64_boundedrand ( uint64_t bound )` |
| [`random\pcg64_random`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2500) | `extern uint64_t pcg64_random ( void )` |
| [`random\pcg64_srandom`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2502) | `extern void pcg64_srandom ( pcg128_t seed , pcg128_t seq )` |
| [`random\pcg_advance_lcg_128`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L400) | `extern pcg128_t pcg_advance_lcg_128 ( pcg128_t state , pcg128_t delta , pcg128_t cur_mult , pcg128_t cur_plus )` |
| [`random\pcg_advance_lcg_16`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L392) | `extern uint16_t pcg_advance_lcg_16 ( uint16_t state , uint16_t delta , uint16_t cur_mult , uint16_t cur_plus )` |
| [`random\pcg_advance_lcg_32`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L394) | `extern uint32_t pcg_advance_lcg_32 ( uint32_t state , uint32_t delta , uint32_t cur_mult , uint32_t cur_plus )` |
| [`random\pcg_advance_lcg_64`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L396) | `extern uint64_t pcg_advance_lcg_64 ( uint64_t state , uint64_t delta , uint64_t cur_mult , uint64_t cur_plus )` |
| [`random\pcg_advance_lcg_8`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L390) | `extern uint8_t pcg_advance_lcg_8 ( uint8_t state , uint8_t delta , uint8_t cur_mult , uint8_t cur_plus )` |
| [`random\pcg_mcg_128_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L625) | `inline void pcg_mcg_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )` |
| [`random\pcg_mcg_128_rxs_m_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2069) | `inline uint64_t pcg_mcg_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )` |
| [`random\pcg_mcg_128_rxs_m_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2061) | `inline uint64_t pcg_mcg_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_mcg_128_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L812) | `inline void pcg_mcg_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )` |
| [`random\pcg_mcg_128_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L618) | `inline void pcg_mcg_128_step_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_mcg_128_xsh_rr_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1480) | `inline uint64_t pcg_mcg_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )` |
| [`random\pcg_mcg_128_xsh_rr_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1472) | `inline uint64_t pcg_mcg_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_mcg_128_xsh_rs_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1169) | `inline uint64_t pcg_mcg_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )` |
| [`random\pcg_mcg_128_xsh_rs_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1161) | `inline uint64_t pcg_mcg_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_mcg_128_xsl_rr_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2233) | `inline uint64_t pcg_mcg_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )` |
| [`random\pcg_mcg_128_xsl_rr_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2225) | `inline uint64_t pcg_mcg_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_mcg_16_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L473) | `inline void pcg_mcg_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )` |
| [`random\pcg_mcg_16_rxs_m_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2013) | `inline uint8_t pcg_mcg_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )` |
| [`random\pcg_mcg_16_rxs_m_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2006) | `inline uint8_t pcg_mcg_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_mcg_16_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L710) | `inline void pcg_mcg_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )` |
| [`random\pcg_mcg_16_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L468) | `inline void pcg_mcg_16_step_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_mcg_16_xsh_rr_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1424) | `inline uint8_t pcg_mcg_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )` |
| [`random\pcg_mcg_16_xsh_rr_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1417) | `inline uint8_t pcg_mcg_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_mcg_16_xsh_rs_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1113) | `inline uint8_t pcg_mcg_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )` |
| [`random\pcg_mcg_16_xsh_rs_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1106) | `inline uint8_t pcg_mcg_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_mcg_32_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L521) | `inline void pcg_mcg_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )` |
| [`random\pcg_mcg_32_rxs_m_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2031) | `inline uint16_t pcg_mcg_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )` |
| [`random\pcg_mcg_32_rxs_m_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2024) | `inline uint16_t pcg_mcg_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_mcg_32_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L743) | `inline void pcg_mcg_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )` |
| [`random\pcg_mcg_32_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L516) | `inline void pcg_mcg_32_step_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_mcg_32_xsh_rr_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1442) | `inline uint16_t pcg_mcg_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )` |
| [`random\pcg_mcg_32_xsh_rr_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1435) | `inline uint16_t pcg_mcg_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_mcg_32_xsh_rs_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1131) | `inline uint16_t pcg_mcg_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )` |
| [`random\pcg_mcg_32_xsh_rs_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1124) | `inline uint16_t pcg_mcg_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_mcg_64_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L569) | `inline void pcg_mcg_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )` |
| [`random\pcg_mcg_64_rxs_m_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2049) | `inline uint32_t pcg_mcg_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )` |
| [`random\pcg_mcg_64_rxs_m_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2042) | `inline uint32_t pcg_mcg_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_mcg_64_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L776) | `inline void pcg_mcg_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )` |
| [`random\pcg_mcg_64_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L564) | `inline void pcg_mcg_64_step_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_mcg_64_xsh_rr_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1460) | `inline uint32_t pcg_mcg_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )` |
| [`random\pcg_mcg_64_xsh_rr_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1453) | `inline uint32_t pcg_mcg_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_mcg_64_xsh_rs_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1149) | `inline uint32_t pcg_mcg_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )` |
| [`random\pcg_mcg_64_xsh_rs_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1142) | `inline uint32_t pcg_mcg_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_mcg_64_xsl_rr_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2213) | `inline uint32_t pcg_mcg_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )` |
| [`random\pcg_mcg_64_xsl_rr_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2206) | `inline uint32_t pcg_mcg_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_mcg_8_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L426) | `inline void pcg_mcg_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )` |
| [`random\pcg_mcg_8_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L678) | `inline void pcg_mcg_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )` |
| [`random\pcg_mcg_8_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L421) | `inline void pcg_mcg_8_step_r ( struct pcg_state_8 * rng )` |
| [`random\pcg_oneseq_128_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L609) | `inline void pcg_oneseq_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )` |
| [`random\pcg_oneseq_128_rxs_m_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1839) | `inline uint64_t pcg_oneseq_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )` |
| [`random\pcg_oneseq_128_rxs_m_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1831) | `inline uint64_t pcg_oneseq_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_oneseq_128_rxs_m_xs_128_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1581) | `inline pcg128_t pcg_oneseq_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )` |
| [`random\pcg_oneseq_128_rxs_m_xs_128_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1572) | `inline pcg128_t pcg_oneseq_128_rxs_m_xs_128_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_oneseq_128_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L801) | `inline void pcg_oneseq_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )` |
| [`random\pcg_oneseq_128_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L601) | `inline void pcg_oneseq_128_step_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_oneseq_128_xsh_rr_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1247) | `inline uint64_t pcg_oneseq_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )` |
| [`random\pcg_oneseq_128_xsh_rr_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1238) | `inline uint64_t pcg_oneseq_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_oneseq_128_xsh_rs_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L936) | `inline uint64_t pcg_oneseq_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )` |
| [`random\pcg_oneseq_128_xsh_rs_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L927) | `inline uint64_t pcg_oneseq_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_oneseq_128_xsl_rr_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2111) | `inline uint64_t pcg_oneseq_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )` |
| [`random\pcg_oneseq_128_xsl_rr_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2102) | `inline uint64_t pcg_oneseq_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2276) | `inline pcg128_t pcg_oneseq_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )` |
| [`random\pcg_oneseq_128_xsl_rr_rr_128_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2267) | `inline pcg128_t pcg_oneseq_128_xsl_rr_rr_128_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_oneseq_16_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L462) | `inline void pcg_oneseq_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )` |
| [`random\pcg_oneseq_16_rxs_m_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1783) | `inline uint8_t pcg_oneseq_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )` |
| [`random\pcg_oneseq_16_rxs_m_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1776) | `inline uint8_t pcg_oneseq_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_oneseq_16_rxs_m_xs_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1522) | `inline uint16_t pcg_oneseq_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_16 * rng , uint16_t bound )` |
| [`random\pcg_oneseq_16_rxs_m_xs_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1514) | `inline uint16_t pcg_oneseq_16_rxs_m_xs_16_random_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_oneseq_16_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L701) | `inline void pcg_oneseq_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )` |
| [`random\pcg_oneseq_16_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L456) | `inline void pcg_oneseq_16_step_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_oneseq_16_xsh_rr_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1190) | `inline uint8_t pcg_oneseq_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )` |
| [`random\pcg_oneseq_16_xsh_rr_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1183) | `inline uint8_t pcg_oneseq_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_oneseq_16_xsh_rs_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L879) | `inline uint8_t pcg_oneseq_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )` |
| [`random\pcg_oneseq_16_xsh_rs_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L872) | `inline uint8_t pcg_oneseq_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_oneseq_32_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L510) | `inline void pcg_oneseq_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )` |
| [`random\pcg_oneseq_32_rxs_m_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1801) | `inline uint16_t pcg_oneseq_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )` |
| [`random\pcg_oneseq_32_rxs_m_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1794) | `inline uint16_t pcg_oneseq_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_oneseq_32_rxs_m_xs_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1541) | `inline uint32_t pcg_oneseq_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_32 * rng , uint32_t bound )` |
| [`random\pcg_oneseq_32_rxs_m_xs_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1533) | `inline uint32_t pcg_oneseq_32_rxs_m_xs_32_random_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_oneseq_32_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L734) | `inline void pcg_oneseq_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )` |
| [`random\pcg_oneseq_32_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L504) | `inline void pcg_oneseq_32_step_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_oneseq_32_xsh_rr_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1208) | `inline uint16_t pcg_oneseq_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )` |
| [`random\pcg_oneseq_32_xsh_rr_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1201) | `inline uint16_t pcg_oneseq_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_oneseq_32_xsh_rs_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L897) | `inline uint16_t pcg_oneseq_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )` |
| [`random\pcg_oneseq_32_xsh_rs_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L890) | `inline uint16_t pcg_oneseq_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_oneseq_64_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L558) | `inline void pcg_oneseq_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )` |
| [`random\pcg_oneseq_64_rxs_m_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1819) | `inline uint32_t pcg_oneseq_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )` |
| [`random\pcg_oneseq_64_rxs_m_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1812) | `inline uint32_t pcg_oneseq_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_oneseq_64_rxs_m_xs_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1560) | `inline uint64_t pcg_oneseq_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )` |
| [`random\pcg_oneseq_64_rxs_m_xs_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1552) | `inline uint64_t pcg_oneseq_64_rxs_m_xs_64_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_oneseq_64_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L767) | `inline void pcg_oneseq_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )` |
| [`random\pcg_oneseq_64_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L552) | `inline void pcg_oneseq_64_step_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_oneseq_64_xsh_rr_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1226) | `inline uint32_t pcg_oneseq_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )` |
| [`random\pcg_oneseq_64_xsh_rr_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1219) | `inline uint32_t pcg_oneseq_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_oneseq_64_xsh_rs_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L915) | `inline uint32_t pcg_oneseq_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )` |
| [`random\pcg_oneseq_64_xsh_rs_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L908) | `inline uint32_t pcg_oneseq_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_oneseq_64_xsl_rr_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2090) | `inline uint32_t pcg_oneseq_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )` |
| [`random\pcg_oneseq_64_xsl_rr_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2083) | `inline uint32_t pcg_oneseq_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2255) | `inline uint64_t pcg_oneseq_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )` |
| [`random\pcg_oneseq_64_xsl_rr_rr_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2247) | `inline uint64_t pcg_oneseq_64_xsl_rr_rr_64_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_oneseq_8_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L415) | `inline void pcg_oneseq_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )` |
| [`random\pcg_oneseq_8_rxs_m_xs_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1503) | `inline uint8_t pcg_oneseq_8_rxs_m_xs_8_boundedrand_r ( struct pcg_state_8 * rng , uint8_t bound )` |
| [`random\pcg_oneseq_8_rxs_m_xs_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1496) | `inline uint8_t pcg_oneseq_8_rxs_m_xs_8_random_r ( struct pcg_state_8 * rng )` |
| [`random\pcg_oneseq_8_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L670) | `inline void pcg_oneseq_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )` |
| [`random\pcg_oneseq_8_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L409) | `inline void pcg_oneseq_8_step_r ( struct pcg_state_8 * rng )` |
| [`random\pcg_output_rxs_m_128_64`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L225) | `inline uint64_t pcg_output_rxs_m_128_64 ( pcg128_t state )` |
| [`random\pcg_output_rxs_m_16_8`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L208) | `inline uint8_t pcg_output_rxs_m_16_8 ( uint16_t state )` |
| [`random\pcg_output_rxs_m_32_16`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L213) | `inline uint16_t pcg_output_rxs_m_32_16 ( uint32_t state )` |
| [`random\pcg_output_rxs_m_64_32`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L218) | `inline uint32_t pcg_output_rxs_m_64_32 ( uint64_t state )` |
| [`random\pcg_output_rxs_m_xs_128_128`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L196) | `inline pcg128_t pcg_output_rxs_m_xs_128_128 ( pcg128_t state )` |
| [`random\pcg_output_rxs_m_xs_16_16`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L176) | `inline uint16_t pcg_output_rxs_m_xs_16_16 ( uint16_t state )` |
| [`random\pcg_output_rxs_m_xs_32_32`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L182) | `inline uint32_t pcg_output_rxs_m_xs_32_32 ( uint32_t state )` |
| [`random\pcg_output_rxs_m_xs_64_64`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L188) | `inline uint64_t pcg_output_rxs_m_xs_64_64 ( uint64_t state )` |
| [`random\pcg_output_rxs_m_xs_8_8`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L170) | `inline uint8_t pcg_output_rxs_m_xs_8_8 ( uint8_t state )` |
| [`random\pcg_output_xsh_rr_128_64`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L162) | `inline uint64_t pcg_output_xsh_rr_128_64 ( pcg128_t state )` |
| [`random\pcg_output_xsh_rr_16_8`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L146) | `inline uint8_t pcg_output_xsh_rr_16_8 ( uint16_t state )` |
| [`random\pcg_output_xsh_rr_32_16`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L151) | `inline uint16_t pcg_output_xsh_rr_32_16 ( uint32_t state )` |
| [`random\pcg_output_xsh_rr_64_32`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L156) | `inline uint32_t pcg_output_xsh_rr_64_32 ( uint64_t state )` |
| [`random\pcg_output_xsh_rs_128_64`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L138) | `inline uint64_t pcg_output_xsh_rs_128_64 ( pcg128_t state )` |
| [`random\pcg_output_xsh_rs_16_8`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L121) | `inline uint8_t pcg_output_xsh_rs_16_8 ( uint16_t state )` |
| [`random\pcg_output_xsh_rs_32_16`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L126) | `inline uint16_t pcg_output_xsh_rs_32_16 ( uint32_t state )` |
| [`random\pcg_output_xsh_rs_64_32`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L131) | `inline uint32_t pcg_output_xsh_rs_64_32 ( uint64_t state )` |
| [`random\pcg_output_xsl_rr_128_64`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L243) | `inline uint64_t pcg_output_xsl_rr_128_64 ( pcg128_t state )` |
| [`random\pcg_output_xsl_rr_64_32`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L236) | `inline uint32_t pcg_output_xsl_rr_64_32 ( uint64_t state )` |
| [`random\pcg_output_xsl_rr_rr_128_128`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L264) | `inline pcg128_t pcg_output_xsl_rr_rr_128_128 ( pcg128_t state )` |
| [`random\pcg_output_xsl_rr_rr_64_64`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L252) | `inline uint64_t pcg_output_xsl_rr_rr_64_64 ( uint64_t state )` |
| [`random\pcg_rotr_128`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L109) | `inline pcg128_t pcg_rotr_128 ( pcg128_t value , unsigned int rot )` |
| [`random\pcg_rotr_16`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L76) | `inline uint16_t pcg_rotr_16 ( uint16_t value , unsigned int rot )` |
| [`random\pcg_rotr_32`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L86) | `inline uint32_t pcg_rotr_32 ( uint32_t value , unsigned int rot )` |
| [`random\pcg_rotr_64`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L96) | `inline uint64_t pcg_rotr_64 ( uint64_t value , unsigned int rot )` |
| [`random\pcg_rotr_8`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L62) | `inline uint8_t pcg_rotr_8 ( uint8_t value , unsigned int rot )` |
| [`random\pcg_setseq_128_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L657) | `inline void pcg_setseq_128_advance_r ( struct pcg_state_setseq_128 * rng , pcg128_t delta )` |
| [`random\pcg_setseq_128_rxs_m_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1994) | `inline uint64_t pcg_setseq_128_rxs_m_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )` |
| [`random\pcg_setseq_128_rxs_m_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1985) | `inline uint64_t pcg_setseq_128_rxs_m_64_random_r ( struct pcg_state_setseq_128 * rng )` |
| [`random\pcg_setseq_128_rxs_m_xs_128_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1762) | `inline pcg128_t pcg_setseq_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_setseq_128 * rng , pcg128_t bound )` |
| [`random\pcg_setseq_128_rxs_m_xs_128_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1753) | `inline pcg128_t pcg_setseq_128_rxs_m_xs_128_random_r ( struct pcg_state_setseq_128 * rng )` |
| [`random\pcg_setseq_128_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L830) | `inline void pcg_setseq_128_srandom_r ( struct pcg_state_setseq_128 * rng , pcg128_t initstate , pcg128_t initseq )` |
| [`random\pcg_setseq_128_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L650) | `inline void pcg_setseq_128_step_r ( struct pcg_state_setseq_128 * rng )` |
| [`random\pcg_setseq_128_xsh_rr_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1405) | `inline uint64_t pcg_setseq_128_xsh_rr_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )` |
| [`random\pcg_setseq_128_xsh_rr_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1396) | `inline uint64_t pcg_setseq_128_xsh_rr_64_random_r ( struct pcg_state_setseq_128 * rng )` |
| [`random\pcg_setseq_128_xsh_rs_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1094) | `inline uint64_t pcg_setseq_128_xsh_rs_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )` |
| [`random\pcg_setseq_128_xsh_rs_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1085) | `inline uint64_t pcg_setseq_128_xsh_rs_64_random_r ( struct pcg_state_setseq_128 * rng )` |
| [`random\pcg_setseq_128_xsl_rr_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2194) | `inline uint64_t pcg_setseq_128_xsl_rr_64_boundedrand_r ( struct pcg_state_setseq_128 * rng , uint64_t bound )` |
| [`random\pcg_setseq_128_xsl_rr_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2185) | `inline uint64_t pcg_setseq_128_xsl_rr_64_random_r ( struct pcg_state_setseq_128 * rng )` |
| [`random\pcg_setseq_128_xsl_rr_rr_128_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2360) | `inline pcg128_t pcg_setseq_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_setseq_128 * rng , pcg128_t bound )` |
| [`random\pcg_setseq_128_xsl_rr_rr_128_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2351) | `inline pcg128_t pcg_setseq_128_xsl_rr_rr_128_random_r ( struct pcg_state_setseq_128 * rng )` |
| [`random\pcg_setseq_16_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L497) | `inline void pcg_setseq_16_advance_r ( struct pcg_state_setseq_16 * rng , uint16_t delta )` |
| [`random\pcg_setseq_16_rxs_m_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1934) | `inline uint8_t pcg_setseq_16_rxs_m_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )` |
| [`random\pcg_setseq_16_rxs_m_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1926) | `inline uint8_t pcg_setseq_16_rxs_m_8_random_r ( struct pcg_state_setseq_16 * rng )` |
| [`random\pcg_setseq_16_rxs_m_xs_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1700) | `inline uint16_t pcg_setseq_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint16_t bound )` |
| [`random\pcg_setseq_16_rxs_m_xs_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1692) | `inline uint16_t pcg_setseq_16_rxs_m_xs_16_random_r ( struct pcg_state_setseq_16 * rng )` |
| [`random\pcg_setseq_16_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L724) | `inline void pcg_setseq_16_srandom_r ( struct pcg_state_setseq_16 * rng , uint16_t initstate , uint16_t initseq )` |
| [`random\pcg_setseq_16_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L492) | `inline void pcg_setseq_16_step_r ( struct pcg_state_setseq_16 * rng )` |
| [`random\pcg_setseq_16_xsh_rr_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1343) | `inline uint8_t pcg_setseq_16_xsh_rr_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )` |
| [`random\pcg_setseq_16_xsh_rr_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1335) | `inline uint8_t pcg_setseq_16_xsh_rr_8_random_r ( struct pcg_state_setseq_16 * rng )` |
| [`random\pcg_setseq_16_xsh_rs_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1032) | `inline uint8_t pcg_setseq_16_xsh_rs_8_boundedrand_r ( struct pcg_state_setseq_16 * rng , uint8_t bound )` |
| [`random\pcg_setseq_16_xsh_rs_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1024) | `inline uint8_t pcg_setseq_16_xsh_rs_8_random_r ( struct pcg_state_setseq_16 * rng )` |
| [`random\pcg_setseq_32_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L545) | `inline void pcg_setseq_32_advance_r ( struct pcg_state_setseq_32 * rng , uint32_t delta )` |
| [`random\pcg_setseq_32_rxs_m_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1953) | `inline uint16_t pcg_setseq_32_rxs_m_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )` |
| [`random\pcg_setseq_32_rxs_m_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1945) | `inline uint16_t pcg_setseq_32_rxs_m_16_random_r ( struct pcg_state_setseq_32 * rng )` |
| [`random\pcg_setseq_32_rxs_m_xs_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1720) | `inline uint32_t pcg_setseq_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint32_t bound )` |
| [`random\pcg_setseq_32_rxs_m_xs_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1712) | `inline uint32_t pcg_setseq_32_rxs_m_xs_32_random_r ( struct pcg_state_setseq_32 * rng )` |
| [`random\pcg_setseq_32_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L757) | `inline void pcg_setseq_32_srandom_r ( struct pcg_state_setseq_32 * rng , uint32_t initstate , uint32_t initseq )` |
| [`random\pcg_setseq_32_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L540) | `inline void pcg_setseq_32_step_r ( struct pcg_state_setseq_32 * rng )` |
| [`random\pcg_setseq_32_xsh_rr_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1363) | `inline uint16_t pcg_setseq_32_xsh_rr_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )` |
| [`random\pcg_setseq_32_xsh_rr_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1355) | `inline uint16_t pcg_setseq_32_xsh_rr_16_random_r ( struct pcg_state_setseq_32 * rng )` |
| [`random\pcg_setseq_32_xsh_rs_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1052) | `inline uint16_t pcg_setseq_32_xsh_rs_16_boundedrand_r ( struct pcg_state_setseq_32 * rng , uint16_t bound )` |
| [`random\pcg_setseq_32_xsh_rs_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1044) | `inline uint16_t pcg_setseq_32_xsh_rs_16_random_r ( struct pcg_state_setseq_32 * rng )` |
| [`random\pcg_setseq_64_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L593) | `inline void pcg_setseq_64_advance_r ( struct pcg_state_setseq_64 * rng , uint64_t delta )` |
| [`random\pcg_setseq_64_rxs_m_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1972) | `inline uint32_t pcg_setseq_64_rxs_m_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )` |
| [`random\pcg_setseq_64_rxs_m_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1964) | `inline uint32_t pcg_setseq_64_rxs_m_32_random_r ( struct pcg_state_setseq_64 * rng )` |
| [`random\pcg_setseq_64_rxs_m_xs_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1740) | `inline uint64_t pcg_setseq_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint64_t bound )` |
| [`random\pcg_setseq_64_rxs_m_xs_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1732) | `inline uint64_t pcg_setseq_64_rxs_m_xs_64_random_r ( struct pcg_state_setseq_64 * rng )` |
| [`random\pcg_setseq_64_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L790) | `inline void pcg_setseq_64_srandom_r ( struct pcg_state_setseq_64 * rng , uint64_t initstate , uint64_t initseq )` |
| [`random\pcg_setseq_64_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L588) | `inline void pcg_setseq_64_step_r ( struct pcg_state_setseq_64 * rng )` |
| [`random\pcg_setseq_64_xsh_rr_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1383) | `inline uint32_t pcg_setseq_64_xsh_rr_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )` |
| [`random\pcg_setseq_64_xsh_rr_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1375) | `inline uint32_t pcg_setseq_64_xsh_rr_32_random_r ( struct pcg_state_setseq_64 * rng )` |
| [`random\pcg_setseq_64_xsh_rs_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1072) | `inline uint32_t pcg_setseq_64_xsh_rs_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )` |
| [`random\pcg_setseq_64_xsh_rs_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1064) | `inline uint32_t pcg_setseq_64_xsh_rs_32_random_r ( struct pcg_state_setseq_64 * rng )` |
| [`random\pcg_setseq_64_xsl_rr_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2172) | `inline uint32_t pcg_setseq_64_xsl_rr_32_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint32_t bound )` |
| [`random\pcg_setseq_64_xsl_rr_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2164) | `inline uint32_t pcg_setseq_64_xsl_rr_32_random_r ( struct pcg_state_setseq_64 * rng )` |
| [`random\pcg_setseq_64_xsl_rr_rr_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2338) | `inline uint64_t pcg_setseq_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_setseq_64 * rng , uint64_t bound )` |
| [`random\pcg_setseq_64_xsl_rr_rr_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2330) | `inline uint64_t pcg_setseq_64_xsl_rr_rr_64_random_r ( struct pcg_state_setseq_64 * rng )` |
| [`random\pcg_setseq_8_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L449) | `inline void pcg_setseq_8_advance_r ( struct pcg_state_setseq_8 * rng , uint8_t delta )` |
| [`random\pcg_setseq_8_rxs_m_xs_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1680) | `inline uint8_t pcg_setseq_8_rxs_m_xs_8_boundedrand_r ( struct pcg_state_setseq_8 * rng , uint8_t bound )` |
| [`random\pcg_setseq_8_rxs_m_xs_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1672) | `inline uint8_t pcg_setseq_8_rxs_m_xs_8_random_r ( struct pcg_state_setseq_8 * rng )` |
| [`random\pcg_setseq_8_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L691) | `inline void pcg_setseq_8_srandom_r ( struct pcg_state_setseq_8 * rng , uint8_t initstate , uint8_t initseq )` |
| [`random\pcg_setseq_8_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L444) | `inline void pcg_setseq_8_step_r ( struct pcg_state_setseq_8 * rng )` |
| [`random\pcg_unique_128_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L641) | `inline void pcg_unique_128_advance_r ( struct pcg_state_128 * rng , pcg128_t delta )` |
| [`random\pcg_unique_128_rxs_m_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1914) | `inline uint64_t pcg_unique_128_rxs_m_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )` |
| [`random\pcg_unique_128_rxs_m_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1906) | `inline uint64_t pcg_unique_128_rxs_m_64_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_unique_128_rxs_m_xs_128_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1660) | `inline pcg128_t pcg_unique_128_rxs_m_xs_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )` |
| [`random\pcg_unique_128_rxs_m_xs_128_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1651) | `inline pcg128_t pcg_unique_128_rxs_m_xs_128_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_unique_128_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L819) | `inline void pcg_unique_128_srandom_r ( struct pcg_state_128 * rng , pcg128_t initstate )` |
| [`random\pcg_unique_128_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L633) | `inline void pcg_unique_128_step_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_unique_128_xsh_rr_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1323) | `inline uint64_t pcg_unique_128_xsh_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )` |
| [`random\pcg_unique_128_xsh_rr_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1314) | `inline uint64_t pcg_unique_128_xsh_rr_64_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_unique_128_xsh_rs_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1012) | `inline uint64_t pcg_unique_128_xsh_rs_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )` |
| [`random\pcg_unique_128_xsh_rs_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1003) | `inline uint64_t pcg_unique_128_xsh_rs_64_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_unique_128_xsl_rr_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2151) | `inline uint64_t pcg_unique_128_xsl_rr_64_boundedrand_r ( struct pcg_state_128 * rng , uint64_t bound )` |
| [`random\pcg_unique_128_xsl_rr_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2142) | `inline uint64_t pcg_unique_128_xsl_rr_64_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_unique_128_xsl_rr_rr_128_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2317) | `inline pcg128_t pcg_unique_128_xsl_rr_rr_128_boundedrand_r ( struct pcg_state_128 * rng , pcg128_t bound )` |
| [`random\pcg_unique_128_xsl_rr_rr_128_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2308) | `inline pcg128_t pcg_unique_128_xsl_rr_rr_128_random_r ( struct pcg_state_128 * rng )` |
| [`random\pcg_unique_16_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L485) | `inline void pcg_unique_16_advance_r ( struct pcg_state_16 * rng , uint16_t delta )` |
| [`random\pcg_unique_16_rxs_m_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1858) | `inline uint8_t pcg_unique_16_rxs_m_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )` |
| [`random\pcg_unique_16_rxs_m_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1851) | `inline uint8_t pcg_unique_16_rxs_m_8_random_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_unique_16_rxs_m_xs_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1601) | `inline uint16_t pcg_unique_16_rxs_m_xs_16_boundedrand_r ( struct pcg_state_16 * rng , uint16_t bound )` |
| [`random\pcg_unique_16_rxs_m_xs_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1593) | `inline uint16_t pcg_unique_16_rxs_m_xs_16_random_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_unique_16_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L715) | `inline void pcg_unique_16_srandom_r ( struct pcg_state_16 * rng , uint16_t initstate )` |
| [`random\pcg_unique_16_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L479) | `inline void pcg_unique_16_step_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_unique_16_xsh_rr_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1266) | `inline uint8_t pcg_unique_16_xsh_rr_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )` |
| [`random\pcg_unique_16_xsh_rr_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1259) | `inline uint8_t pcg_unique_16_xsh_rr_8_random_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_unique_16_xsh_rs_8_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L955) | `inline uint8_t pcg_unique_16_xsh_rs_8_boundedrand_r ( struct pcg_state_16 * rng , uint8_t bound )` |
| [`random\pcg_unique_16_xsh_rs_8_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L948) | `inline uint8_t pcg_unique_16_xsh_rs_8_random_r ( struct pcg_state_16 * rng )` |
| [`random\pcg_unique_32_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L533) | `inline void pcg_unique_32_advance_r ( struct pcg_state_32 * rng , uint32_t delta )` |
| [`random\pcg_unique_32_rxs_m_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1876) | `inline uint16_t pcg_unique_32_rxs_m_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )` |
| [`random\pcg_unique_32_rxs_m_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1869) | `inline uint16_t pcg_unique_32_rxs_m_16_random_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_unique_32_rxs_m_xs_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1620) | `inline uint32_t pcg_unique_32_rxs_m_xs_32_boundedrand_r ( struct pcg_state_32 * rng , uint32_t bound )` |
| [`random\pcg_unique_32_rxs_m_xs_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1612) | `inline uint32_t pcg_unique_32_rxs_m_xs_32_random_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_unique_32_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L748) | `inline void pcg_unique_32_srandom_r ( struct pcg_state_32 * rng , uint32_t initstate )` |
| [`random\pcg_unique_32_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L527) | `inline void pcg_unique_32_step_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_unique_32_xsh_rr_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1284) | `inline uint16_t pcg_unique_32_xsh_rr_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )` |
| [`random\pcg_unique_32_xsh_rr_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1277) | `inline uint16_t pcg_unique_32_xsh_rr_16_random_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_unique_32_xsh_rs_16_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L973) | `inline uint16_t pcg_unique_32_xsh_rs_16_boundedrand_r ( struct pcg_state_32 * rng , uint16_t bound )` |
| [`random\pcg_unique_32_xsh_rs_16_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L966) | `inline uint16_t pcg_unique_32_xsh_rs_16_random_r ( struct pcg_state_32 * rng )` |
| [`random\pcg_unique_64_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L581) | `inline void pcg_unique_64_advance_r ( struct pcg_state_64 * rng , uint64_t delta )` |
| [`random\pcg_unique_64_rxs_m_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1894) | `inline uint32_t pcg_unique_64_rxs_m_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )` |
| [`random\pcg_unique_64_rxs_m_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1887) | `inline uint32_t pcg_unique_64_rxs_m_32_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_unique_64_rxs_m_xs_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1639) | `inline uint64_t pcg_unique_64_rxs_m_xs_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )` |
| [`random\pcg_unique_64_rxs_m_xs_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1631) | `inline uint64_t pcg_unique_64_rxs_m_xs_64_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_unique_64_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L781) | `inline void pcg_unique_64_srandom_r ( struct pcg_state_64 * rng , uint64_t initstate )` |
| [`random\pcg_unique_64_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L575) | `inline void pcg_unique_64_step_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_unique_64_xsh_rr_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1302) | `inline uint32_t pcg_unique_64_xsh_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )` |
| [`random\pcg_unique_64_xsh_rr_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L1295) | `inline uint32_t pcg_unique_64_xsh_rr_32_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_unique_64_xsh_rs_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L991) | `inline uint32_t pcg_unique_64_xsh_rs_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )` |
| [`random\pcg_unique_64_xsh_rs_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L984) | `inline uint32_t pcg_unique_64_xsh_rs_32_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_unique_64_xsl_rr_32_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2130) | `inline uint32_t pcg_unique_64_xsl_rr_32_boundedrand_r ( struct pcg_state_64 * rng , uint32_t bound )` |
| [`random\pcg_unique_64_xsl_rr_32_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2123) | `inline uint32_t pcg_unique_64_xsl_rr_32_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_unique_64_xsl_rr_rr_64_boundedrand_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2296) | `inline uint64_t pcg_unique_64_xsl_rr_rr_64_boundedrand_r ( struct pcg_state_64 * rng , uint64_t bound )` |
| [`random\pcg_unique_64_xsl_rr_rr_64_random_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L2288) | `inline uint64_t pcg_unique_64_xsl_rr_rr_64_random_r ( struct pcg_state_64 * rng )` |
| [`random\pcg_unique_8_advance_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L438) | `inline void pcg_unique_8_advance_r ( struct pcg_state_8 * rng , uint8_t delta )` |
| [`random\pcg_unique_8_srandom_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L683) | `inline void pcg_unique_8_srandom_r ( struct pcg_state_8 * rng , uint8_t initstate )` |
| [`random\pcg_unique_8_step_r`](../../third_party/lmx_c99_compact/vendor/pcg-c/include/pcg_variants.h#L432) | `inline void pcg_unique_8_step_r ( struct pcg_state_8 * rng )` |

<a id="library-platform-extra-apr"></a>
## APR

Apache Portable Runtime provides pools, collections and operating-system abstractions. Hash tables belong to a pool.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`random\apr_crypto_sha256_new`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L60) | Allocate and initialize the SHA-256 context `APR_DECLARE ( apr_crypto_hash_t * ) apr_crypto_sha256_new ( apr_pool_t * p )` |
| [`random\apr_random_add_entropy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L89) | Mix the randomness pools. `APR_DECLARE ( void ) apr_random_add_entropy ( apr_random_t * g , const void * entropy_ , apr_size_t bytes )` |
| [`random\apr_random_after_fork`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L145) | Mix the randomness pools after forking. `APR_DECLARE ( void ) apr_random_after_fork ( apr_proc_t * proc )` |
| [`random\apr_random_barrier`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L116) | Ensures that E bits of conditional entropy are mixed into the PRNG before any further randomness is extracted. `APR_DECLARE ( void ) apr_random_barrier ( apr_random_t * g )` |
| [`random\apr_random_init`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L73) | Initialize a PRNG state `APR_DECLARE ( void ) apr_random_init ( apr_random_t * g , apr_pool_t * p , apr_crypto_hash_t * pool_hash , apr_crypto_hash_t * key_hash , apr_crypto_hash_t * prng_hash )` |
| [`random\apr_random_insecure_bytes`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L98) | Generate cryptographically insecure random bytes. `APR_DECLARE ( apr_status_t ) apr_random_insecure_bytes ( apr_random_t * g , void * random , apr_size_t bytes )` |
| [`random\apr_random_insecure_ready`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L130) | `APR_DECLARE ( apr_status_t ) apr_random_insecure_ready ( apr_random_t * r )` |
| [`random\apr_random_secure_bytes`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L108) | Generate cryptographically secure random bytes. `APR_DECLARE ( apr_status_t ) apr_random_secure_bytes ( apr_random_t * g , void * random , apr_size_t bytes )` |
| [`random\apr_random_secure_ready`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L123) | `APR_DECLARE ( apr_status_t ) apr_random_secure_ready ( apr_random_t * r )` |
| [`random\apr_random_standard_new`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L81) | Allocate and initialize (apr\_crypto\_sha256\_new) a new PRNG state. `APR_DECLARE ( apr_random_t * ) apr_random_standard_new ( apr_pool_t * p )` |

<a id="library-platform-extra-apr-util"></a>
## APR-util

Companion utilities for APR include Base64 encoding with explicit destination sizing.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`random\apr_uuid_format`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L62) | Format a UUID into a string, following the standard format `APU_DECLARE ( void ) apr_uuid_format ( char * buffer , const apr_uuid_t * uuid )` |
| [`random\apr_uuid_get`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L53) | Generate and return a (new) UUID `APU_DECLARE ( void ) apr_uuid_get ( apr_uuid_t * uuid )` |
| [`random\apr_uuid_parse`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L69) | Parse a standard-format string into a UUID `APU_DECLARE ( apr_status_t ) apr_uuid_parse ( apr_uuid_t * uuid , const char * uuid_str )` |

<a id="library-platform-extra-sdl3"></a>
## SDL3

SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities.

[Library help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`random\SDL_rand`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4336) | Generate a pseudo-random number less than n for positive n `extern SDL_DECLSPEC Sint32 SDLCALL SDL_rand ( Sint32 n )` |
| [`random\SDL_rand_bits`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4382) | Generate 32 pseudo-random bits. `extern SDL_DECLSPEC Uint32 SDLCALL SDL_rand_bits ( void )` |
| [`random\SDL_rand_bits_r`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4469) | Generate 32 pseudo-random bits. `extern SDL_DECLSPEC Uint32 SDLCALL SDL_rand_bits_r ( Uint64 * state )` |
| [`random\SDL_rand_r`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4417) | Generate a pseudo-random number less than n for positive n `extern SDL_DECLSPEC Sint32 SDLCALL SDL_rand_r ( Uint64 * state , Sint32 n )` |
| [`random\SDL_randf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4359) | Generate a uniform pseudo-random floating point number less than 1.0 `extern SDL_DECLSPEC float SDLCALL SDL_randf ( void )` |
| [`random\SDL_randf_r`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4444) | Generate a uniform pseudo-random floating point number less than 1.0 `extern SDL_DECLSPEC float SDLCALL SDL_randf_r ( Uint64 * state )` |
| [`random\SDL_srand`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L4302) | Seeds the pseudo-random number generator. `extern SDL_DECLSPEC void SDLCALL SDL_srand ( Uint64 seed )` |

[All operator groups](../operators.en.md)
