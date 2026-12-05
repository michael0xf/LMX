# Hashing

Hashing — the Apache APR-util, gb, SDL 3 and xxHash libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `hash`.

A hash provides a compact key for lookup and data comparison. A one-shot operation processes a complete array; streaming initializes state, accepts chunks through update and returns a result through final or digest. Seeded variants include that initial value in the computation.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/hash.lm2#L500) | Memory, strings, containers, files and system services. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/hash.lm2#L6) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/hash.lm2#L687) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |
| xxHash | [Help](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx) | [Adapters](../../docs/core_catalog/bindings/hash.lm2#L755) | Fast noncryptographic checksums provide reproducible hashes of explicit byte spans. |

## Contents

- [Incremental hashing](#purpose-incremental)
- [Hash calculation](#purpose-hashes)
- [Representation and comparison](#purpose-representation)

<a id="purpose-incremental"></a>
## Incremental hashing

Initialize the selected algorithm’s state, feed chunks through update and obtain the result through final or digest.

### XXH32

This is the 32-bit xxHash variant with one-shot and streaming interfaces.

| Arguments | Meaning and use |
| --- | --- |
| `statePtr`, `dst_state`, `src_state` | XXH32 state; copying reads `src_state` and writes `dst_state`, while reset starts a new computation. |
| `input`, `length` | Next input-byte chunk and its length. |
| `seed`, `acc` | 32-bit seed and working accumulators initialized by `initAccs`. |

- [`hash\XXH32_copyState`](../../docs/core_catalog/bindings/hash.lm2#L3298) — Copies one XXH32_state_t to another.
- [`hash\XXH32_createState`](../../docs/core_catalog/bindings/hash.lm2#L3299)
- [`hash\XXH32_freeState`](../../docs/core_catalog/bindings/hash.lm2#L3302)
- [`hash\XXH32_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L3304) — Sets up the initial accumulator state for XXH32().
- [`hash\XXH32_reset`](../../docs/core_catalog/bindings/hash.lm2#L3306) — Resets an XXH32_state_t to begin a new hash.
- [`hash\XXH32_update`](../../docs/core_catalog/bindings/hash.lm2#L3307) — Consumes a block of input to an XXH32_state_t.

### XXH3: 64-bit and 128-bit results

Choose the output size and seed or secret variant, then use the matching interface.

| Arguments | Meaning and use |
| --- | --- |
| `statePtr`, `state`, `dst_state`, `src_state` | Streaming XXH3 state; reset starts computation, update adds input, and copy reads the source and updates the destination. |
| `input`, `length`, `len` | Next input range and byte length. |
| `seed`, `seed64`, `secret`, `secretSize` | 64-bit seed or input secret of at least `XXH3_SECRET_SIZE_MIN` bytes. After reset-with-secret, keep its storage alive throughout state use. |
| `f_acc`, `f_scramble` | XXH3 accumulation/scrambling functions selecting the update implementation. |

- [`hash\XXH3_128bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L3311) — Resets an XXH3_state_t to begin a new hash.
- [`hash\XXH3_128bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L3312) — Resets an XXH3_state_t with secret data to begin a new hash.
- [`hash\XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L3313) — Resets an XXH3_state_t with secret data to begin a new hash.
- [`hash\XXH3_128bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L3314) — Resets an XXH3_state_t with 64-bit seed to begin a new hash.
- [`hash\XXH3_128bits_update`](../../docs/core_catalog/bindings/hash.lm2#L3315) — Consumes a block of input to an XXH3_state_t.
- [`hash\XXH3_64bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L3322) — Resets an XXH3_state_t to begin a new hash.
- [`hash\XXH3_64bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L3323) — Resets an XXH3_state_t with secret data to begin a new hash.
- [`hash\XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L3324) — Resets an XXH3_state_t with secret data to begin a new hash.
- [`hash\XXH3_64bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L3325) — Resets an XXH3_state_t with 64-bit seed to begin a new hash.
- [`hash\XXH3_64bits_update`](../../docs/core_catalog/bindings/hash.lm2#L3326) — Consumes a block of input to an XXH3_state_t.
- [`hash\XXH3_copyState`](../../docs/core_catalog/bindings/hash.lm2#L3343) — Copies one XXH3_state_t to another.
- [`hash\XXH3_createState`](../../docs/core_catalog/bindings/hash.lm2#L3344)
- [`hash\XXH3_freeState`](../../docs/core_catalog/bindings/hash.lm2#L3346)
- [`hash\XXH3_update`](../../docs/core_catalog/bindings/hash.lm2#L3390)
- [`hash\XXH3_update_regular`](../../docs/core_catalog/bindings/hash.lm2#L3391)

### XXH64

This is the 64-bit xxHash variant; the seed and byte sequence determine the result.

| Arguments | Meaning and use |
| --- | --- |
| `statePtr`, `dst_state`, `src_state` | XXH64 state; copying reads `src_state` and writes `dst_state`, while reset starts a new computation. |
| `input`, `length` | Next input-byte chunk and its length. |
| `seed`, `acc` | 64-bit seed and working accumulators initialized by `initAccs`. |
| `hash`, `ptr`, `len`, `align` | For `finalize`: partial hash, input tail, byte length and memory-alignment mode. |

- [`hash\XXH64_copyState`](../../docs/core_catalog/bindings/hash.lm2#L3395) — Copies one XXH64_state_t to another.
- [`hash\XXH64_createState`](../../docs/core_catalog/bindings/hash.lm2#L3396)
- [`hash\XXH64_finalize`](../../docs/core_catalog/bindings/hash.lm2#L3399) — Processes the last 0-31 bytes of ptr.
- [`hash\XXH64_freeState`](../../docs/core_catalog/bindings/hash.lm2#L3400)
- [`hash\XXH64_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L3402) — Sets up the initial accumulator state for XXH64().
- [`hash\XXH64_reset`](../../docs/core_catalog/bindings/hash.lm2#L3404) — Resets an XXH64_state_t to begin a new hash.
- [`hash\XXH64_update`](../../docs/core_catalog/bindings/hash.lm2#L3405) — Consumes a block of input to an XXH64_state_t.

### Checksums and result representation

Supporting operations compute a check value or convert an existing result to the needed representation.

| Arguments | Meaning and use |
| --- | --- |
| `context` | MD4, MD5 or SHA-1 state: init prepares it, update adds a chunk and final completes the computation. |
| `input`, `inputLen` | Input bytes and count; SHA-1 `update_binary` reads them without character-set conversion. |
| `digest` | Hash output: 16 bytes for MD4/MD5 or 20 bytes for SHA-1. |
| `xlate` | Prepared character-set conversion attached to the MD4 context. |

- [`hash\md4_final`](../../docs/core_catalog/bindings/hash.lm2#L3434)
- [`hash\md4_init`](../../docs/core_catalog/bindings/hash.lm2#L3435)
- [`hash\md4_update`](../../docs/core_catalog/bindings/hash.lm2#L3437) — MD4 block update operation.
- [`hash\md5_final`](../../docs/core_catalog/bindings/hash.lm2#L3440)
- [`hash\md5_init`](../../docs/core_catalog/bindings/hash.lm2#L3441)
- [`hash\md5_update`](../../docs/core_catalog/bindings/hash.lm2#L3443) — MD5 block update operation.
- [`hash\sha1_final`](../../docs/core_catalog/bindings/hash.lm2#L3451) — Finish computing the SHA digest
- [`hash\sha1_init`](../../docs/core_catalog/bindings/hash.lm2#L3452) — Initialize the SHA digest
- [`hash\sha1_update`](../../docs/core_catalog/bindings/hash.lm2#L3453) — Update the SHA digest
- [`hash\sha1_update_binary`](../../docs/core_catalog/bindings/hash.lm2#L3454) — Update the SHA digest with binary data
- [`hash\md4_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L3436)

<a id="purpose-hashes"></a>
## Hash calculation

One-shot functions accept the complete input. Supporting steps and instruction-set variants are grouped separately.

### Checksums and result representation

Supporting operations compute a check value or convert an existing result to the needed representation.

| Arguments | Meaning and use |
| --- | --- |
| `data`, `input`, `src`, `len`, `inputLen`, `crc`, `seed` | Input data and byte length. `crc` is the initial/previous CRC value; `seed` initializes MurmurHash. |
| `digest`, `context`, `xlate` | `digest` receives 16 MD4/MD5 bytes; `context/xlate` attach character-set conversion to MD5 state. |
| `pw`, `password`, `passwd`, `clear`, `hash` | Input password; `password_validate` uses `hash` as the stored encoded value. `sha1_base64` reads `len` bytes from `clear`. |
| `salt`, `salt_len`, `count`, `result`, `nbytes`, `out`, `out_len` | Salt and encoded-password output. For bcrypt, `count` is the cost parameter 4…31, `salt_len ≥ 16` and `out_len ≥ 61` bytes. `nbytes` is MD5-result capacity; SipHash-auth writes 8 bytes to `out`. |
| `key`, `c`, `d` | 16-byte SipHash key; compression/finalization round counts. The 24/48 variants fix these counts. |
| `ptr`, `a`, `b`, `lhs`, `rhs`, `acc`, `val` | Source address and vector values for xxHash helper instructions; multiply-accumulate adds products to the `acc` value, and `revb` reorders the bytes of vector `val`. |
| `v64`, `shift` | 64-bit value and bit count: `xorshift64` returns `v64 XOR (v64 >> shift)`. |

- [`hash\crc16`](../../docs/core_catalog/bindings/hash.lm2#L3426) — Calculate a CRC-16 value.
- [`hash\sdl\crc32`](../../docs/core_catalog/bindings/hash.lm2#L753) — Calculate a CRC-32 value.
- [`hash\murmur3_32`](../../docs/core_catalog/bindings/hash.lm2#L3446) — Calculate a 32-bit MurmurHash3 value for a block of data.
- [`hash\XXH_vec_loadu`](../../docs/core_catalog/bindings/hash.lm2#L3414) — Performs an unaligned vector load and byte swaps it on big endian.
- [`hash\XXH_vec_mule`](../../docs/core_catalog/bindings/hash.lm2#L3415)
- [`hash\XXH_vec_mulo`](../../docs/core_catalog/bindings/hash.lm2#L3416)
- [`hash\XXH_vec_revb`](../../docs/core_catalog/bindings/hash.lm2#L3417) — Reverse the byte order in each of the two 64-bit vector lanes.
- [`hash\XXH_versionNumber`](../../docs/core_catalog/bindings/hash.lm2#L3418) — Obtains the xxHash version.
- [`hash\XXH_vld1q_u64`](../../docs/core_catalog/bindings/hash.lm2#L3419)
- [`hash\XXH_vmlal_high_u32`](../../docs/core_catalog/bindings/hash.lm2#L3420)
- [`hash\XXH_vmlal_low_u32`](../../docs/core_catalog/bindings/hash.lm2#L3421)
- [`hash\XXH_xorshift64`](../../docs/core_catalog/bindings/hash.lm2#L3423) — XOR a 64-bit value with a copy shifted right by shift bits; 0 ≤ shift < 64.
- [`hash\bcrypt_encode`](../../docs/core_catalog/bindings/hash.lm2#L3425) — Encode a password using the bcrypt algorithm
- [`hash\md5`](../../docs/core_catalog/bindings/hash.lm2#L3438) — MD5 in one step
- [`hash\md5_encode`](../../docs/core_catalog/bindings/hash.lm2#L3439) — Encode a password using an MD5 algorithm
- [`hash\md5_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L3442)
- [`hash\password_validate`](../../docs/core_catalog/bindings/hash.lm2#L3449) — Validate hashes created by APR-supported algorithms: md5, bcrypt, and sha1. hashes created by crypt are supported only on platforms that provide crypt(3), so don't rely on that function unless you know that your application will be run only on platforms that support it.
- [`hash\sha1_base64`](../../docs/core_catalog/bindings/hash.lm2#L3450) — Provide a means to SHA1 crypt/encode a plaintext password in a way which makes password file compatible with those commonly use in netscape web and ldap installations.
- [`hash\siphash`](../../docs/core_catalog/bindings/hash.lm2#L3455) — Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.
- [`hash\siphash24`](../../docs/core_catalog/bindings/hash.lm2#L3456) — Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.
- [`hash\siphash24_auth`](../../docs/core_catalog/bindings/hash.lm2#L3457) — Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.
- [`hash\siphash48`](../../docs/core_catalog/bindings/hash.lm2#L3458) — Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.
- [`hash\siphash48_auth`](../../docs/core_catalog/bindings/hash.lm2#L3459) — Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.
- [`hash\siphash_auth`](../../docs/core_catalog/bindings/hash.lm2#L3460) — Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.
- [`hash\adler32`](../../docs/core_catalog/bindings/hash.lm2#L3424)
- [`hash\crc32`](../../docs/core_catalog/bindings/hash.lm2#L3427)
- [`hash\crc64`](../../docs/core_catalog/bindings/hash.lm2#L3428)
- [`hash\fnv32`](../../docs/core_catalog/bindings/hash.lm2#L3429)
- [`hash\fnv32a`](../../docs/core_catalog/bindings/hash.lm2#L3430)
- [`hash\fnv64`](../../docs/core_catalog/bindings/hash.lm2#L3431)
- [`hash\fnv64a`](../../docs/core_catalog/bindings/hash.lm2#L3432)
- [`hash\murmur32`](../../docs/core_catalog/bindings/hash.lm2#L3444)
- [`hash\murmur32_seed`](../../docs/core_catalog/bindings/hash.lm2#L3445)
- [`hash\murmur64`](../../docs/core_catalog/bindings/hash.lm2#L3447)
- [`hash\murmur64_seed`](../../docs/core_catalog/bindings/hash.lm2#L3448)
- [`hash\md4`](../../docs/core_catalog/bindings/hash.lm2#L3433)

### XXH3: 64-bit and 128-bit results

Choose the output size and seed or secret variant, then use the matching interface.

| Arguments | Meaning and use |
| --- | --- |
| `data`, `input`, `len`, `length` | Input bytes and length for one-shot XXH3. |
| `state`, `statePtr`, `acc` | Prepared state for digest; `digest_long` writes working accumulators to `acc` without changing the input state. |
| `seed`, `seed64`, `secret`, `secretSize` | 64-bit seed, input secret and byte size. Public with-secret functions require at least `XXH3_SECRET_SIZE_MIN` bytes. |
| `secretBuffer`, `customSeed`, `customSeedSize`, `customSecret` | Output secret and source bytes used to derive it. `generateSecret` writes `secretSize` bytes; from-seed/init-custom-secret variants fill `XXH_SECRET_DEFAULT_SIZE` bytes. |
| `dst`, `h128` | `combine16` updates 16 bytes of `dst` by XOR with the two 64-bit halves of `h128` in little-endian representation. |
| `lane` | Index of the 64-bit accumulator updated by scalar-round/scramble; accumulators and input block have 8 lanes. |

- [`hash\XXH128`](../../docs/core_catalog/bindings/hash.lm2#L3289) — Calculates the 128-bit hash of data using XXH3.
- [`hash\XXH3_128bits`](../../docs/core_catalog/bindings/hash.lm2#L3308) — Calculates 128-bit unseeded variant of XXH3 of data.
- [`hash\XXH3_128bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L3309) — Returns the calculated XXH3 128-bit hash value from an XXH3_state_t.
- [`hash\XXH3_128bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L3316) — Calculates 128-bit variant of XXH3 with a custom "secret".
- [`hash\XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L3317) — Calculates 128-bit seeded variant of XXH3 hash of data.
- [`hash\XXH3_128bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L3318) — Calculates 128-bit seeded variant of XXH3 hash of data.
- [`hash\XXH3_64bits`](../../docs/core_catalog/bindings/hash.lm2#L3319) — Calculates 64-bit unseeded variant of XXH3 hash of input.
- [`hash\XXH3_64bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L3320) — Returns the calculated XXH3 64-bit hash value from an XXH3_state_t.
- [`hash\XXH3_64bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L3327) — Calculates 64-bit variant of XXH3 with a custom "secret".
- [`hash\XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L3328) — Calculates 64/128-bit seeded variant of XXH3 hash of data.
- [`hash\XXH3_64bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L3329) — Calculates 64-bit seeded variant of XXH3 hash of input.
- [`hash\XXH3_combine16`](../../docs/core_catalog/bindings/hash.lm2#L3341)
- [`hash\XXH3_digest_long`](../../docs/core_catalog/bindings/hash.lm2#L3345)
- [`hash\XXH3_generateSecret`](../../docs/core_catalog/bindings/hash.lm2#L3347) — Derive a high-entropy secret from any user-defined content, named customSeed.
- [`hash\XXH3_generateSecret_fromSeed`](../../docs/core_catalog/bindings/hash.lm2#L3348) — Generate the same secret as the _withSeed() variants.
- [`hash\XXH3_scalarRound`](../../docs/core_catalog/bindings/hash.lm2#L3379)
- [`hash\XXH3_scalarScrambleRound`](../../docs/core_catalog/bindings/hash.lm2#L3380)
- [`hash\XXH3_initCustomSecret_rvv`](../../docs/core_catalog/bindings/hash.lm2#L3362)
- [`hash\XXH3_initCustomSecret_scalar`](../../docs/core_catalog/bindings/hash.lm2#L3363)

### Block processing and computational variants

This family contains algorithm steps for different input lengths and instruction sets.

| Arguments | Meaning and use |
| --- | --- |
| `input`, `input_1`, `input_2`, `len` | Input bytes and length. `mix16B` reads 16 bytes, `mix32B` reads 16 bytes from each input, and accumulate-512 processes a 64-byte stripe. |
| `acc` | Working accumulators: XXH3 accumulate/scramble updates 8 64-bit lanes; numeric `mult32to64_add64` takes a 64-bit value to add. |
| `secret`, `secretLen`, `secretSize`, `secretLimit`, `seed`, `seed64`, `customSecret` | Input secret, its byte length and last-stripe offset; seed is 64 bits. `initCustomSecret` writes `XXH_SECRET_DEFAULT_SIZE` bytes to `customSecret`. |
| `nbStripes`, `nbStripesPerBlock`, `nbStripesSoFarPtr` | Number of 64-byte stripes, stripes per block and mutable current-block stripe count. |
| `f_acc`, `f_scramble`, `f_initSec`, `f_hashLong`, `f_hl128` | Selected accumulation, scrambling, secret-initialization and long-input 64/128-bit hash functions. |
| `memPtr`, `ptr`, `align`, `dst`, `v64` | 32/64-bit word address and alignment mode; `writeLE64` stores `v64` into 8 bytes at `dst` in little-endian order. |
| `x`, `y`, `lhs`, `rhs` | Numeric operands for a 64-bit product of 32-bit values. |

- [`hash\XXH128_mix32B`](../../docs/core_catalog/bindings/hash.lm2#L3294)
- [`hash\XXH3_128bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L3310)
- [`hash\XXH3_64bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L3321)
- [`hash\XXH3_accumulate_512_avx2`](../../docs/core_catalog/bindings/hash.lm2#L3330)
- [`hash\XXH3_accumulate_512_avx512`](../../docs/core_catalog/bindings/hash.lm2#L3331)
- [`hash\XXH3_accumulate_512_lasx`](../../docs/core_catalog/bindings/hash.lm2#L3332)
- [`hash\XXH3_accumulate_512_lsx`](../../docs/core_catalog/bindings/hash.lm2#L3333)
- [`hash\XXH3_accumulate_512_neon`](../../docs/core_catalog/bindings/hash.lm2#L3334) — The bulk processing loop for NEON and WASM SIMD128.
- [`hash\XXH3_accumulate_512_rvv`](../../docs/core_catalog/bindings/hash.lm2#L3335)
- [`hash\XXH3_accumulate_512_scalar`](../../docs/core_catalog/bindings/hash.lm2#L3336) — Processes a 64 byte block of data using the scalar path.
- [`hash\XXH3_accumulate_512_sse2`](../../docs/core_catalog/bindings/hash.lm2#L3337)
- [`hash\XXH3_accumulate_512_sve`](../../docs/core_catalog/bindings/hash.lm2#L3338)
- [`hash\XXH3_accumulate_512_vsx`](../../docs/core_catalog/bindings/hash.lm2#L3339)
- [`hash\XXH3_accumulate_sve`](../../docs/core_catalog/bindings/hash.lm2#L3340)
- [`hash\XXH3_consumeStripes`](../../docs/core_catalog/bindings/hash.lm2#L3342) — Processes a large input for XXH3_update() and XXH3_digest_long().
- [`hash\XXH3_hashLong_128b_default`](../../docs/core_catalog/bindings/hash.lm2#L3349)
- [`hash\XXH3_hashLong_128b_internal`](../../docs/core_catalog/bindings/hash.lm2#L3350)
- [`hash\XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L3351)
- [`hash\XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L3352)
- [`hash\XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L3353)
- [`hash\XXH3_hashLong_64b_default`](../../docs/core_catalog/bindings/hash.lm2#L3354)
- [`hash\XXH3_hashLong_64b_internal`](../../docs/core_catalog/bindings/hash.lm2#L3355)
- [`hash\XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L3356)
- [`hash\XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L3357)
- [`hash\XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L3358)
- [`hash\XXH3_hashLong_internal_loop`](../../docs/core_catalog/bindings/hash.lm2#L3359)
- [`hash\XXH3_len_0to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L3365)
- [`hash\XXH3_len_0to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L3366)
- [`hash\XXH3_len_129to240_128b`](../../docs/core_catalog/bindings/hash.lm2#L3367)
- [`hash\XXH3_len_129to240_64b`](../../docs/core_catalog/bindings/hash.lm2#L3368)
- [`hash\XXH3_len_17to128_128b`](../../docs/core_catalog/bindings/hash.lm2#L3369)
- [`hash\XXH3_len_17to128_64b`](../../docs/core_catalog/bindings/hash.lm2#L3370)
- [`hash\XXH3_len_1to3_128b`](../../docs/core_catalog/bindings/hash.lm2#L3371)
- [`hash\XXH3_len_1to3_64b`](../../docs/core_catalog/bindings/hash.lm2#L3372)
- [`hash\XXH3_len_4to8_128b`](../../docs/core_catalog/bindings/hash.lm2#L3373)
- [`hash\XXH3_len_4to8_64b`](../../docs/core_catalog/bindings/hash.lm2#L3374)
- [`hash\XXH3_len_9to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L3375)
- [`hash\XXH3_len_9to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L3376)
- [`hash\XXH3_mix16B`](../../docs/core_catalog/bindings/hash.lm2#L3377)
- [`hash\XXH3_mix2Accs`](../../docs/core_catalog/bindings/hash.lm2#L3378)
- [`hash\XXH3_scrambleAcc_avx2`](../../docs/core_catalog/bindings/hash.lm2#L3381)
- [`hash\XXH3_scrambleAcc_avx512`](../../docs/core_catalog/bindings/hash.lm2#L3382)
- [`hash\XXH3_scrambleAcc_lasx`](../../docs/core_catalog/bindings/hash.lm2#L3383)
- [`hash\XXH3_scrambleAcc_lsx`](../../docs/core_catalog/bindings/hash.lm2#L3384)
- [`hash\XXH3_scrambleAcc_neon`](../../docs/core_catalog/bindings/hash.lm2#L3385)
- [`hash\XXH3_scrambleAcc_rvv`](../../docs/core_catalog/bindings/hash.lm2#L3386)
- [`hash\XXH3_scrambleAcc_scalar`](../../docs/core_catalog/bindings/hash.lm2#L3387) — Scrambles the accumulators after a large chunk has been read
- [`hash\XXH3_scrambleAcc_sse2`](../../docs/core_catalog/bindings/hash.lm2#L3388)
- [`hash\XXH3_scrambleAcc_vsx`](../../docs/core_catalog/bindings/hash.lm2#L3389)
- [`hash\XXH_mult32to64`](../../docs/core_catalog/bindings/hash.lm2#L3406) — Calculates a 32-bit to 64-bit long multiply.
- [`hash\XXH_mult32to64_add64`](../../docs/core_catalog/bindings/hash.lm2#L3407)
- [`hash\XXH_readBE32`](../../docs/core_catalog/bindings/hash.lm2#L3408)
- [`hash\XXH_readBE64`](../../docs/core_catalog/bindings/hash.lm2#L3409)
- [`hash\XXH_readLE32`](../../docs/core_catalog/bindings/hash.lm2#L3410)
- [`hash\XXH_readLE32_align`](../../docs/core_catalog/bindings/hash.lm2#L3411)
- [`hash\XXH_readLE64`](../../docs/core_catalog/bindings/hash.lm2#L3412)
- [`hash\XXH_readLE64_align`](../../docs/core_catalog/bindings/hash.lm2#L3413)
- [`hash\XXH_writeLE64`](../../docs/core_catalog/bindings/hash.lm2#L3422)
- [`hash\XXH3_initCustomSecret_avx2`](../../docs/core_catalog/bindings/hash.lm2#L3360)
- [`hash\XXH3_initCustomSecret_avx512`](../../docs/core_catalog/bindings/hash.lm2#L3361)
- [`hash\XXH3_initCustomSecret_sse2`](../../docs/core_catalog/bindings/hash.lm2#L3364)

### XXH32

This is the 32-bit xxHash variant with one-shot and streaming interfaces.

| Arguments | Meaning and use |
| --- | --- |
| `input`, `length`, `len` | Input bytes and range length. |
| `seed` | Initial 32-bit hash seed. |
| `statePtr` | Prepared streaming state from which digest obtains the hash. |
| `acc`, `align` | Four 32-bit accumulators and input-alignment mode. `consumeLong` updates the accumulators; `mergeAccs` combines them. |

- [`hash\XXH32`](../../docs/core_catalog/bindings/hash.lm2#L3295) — Calculates the 32-bit hash of input using xxHash32.
- [`hash\XXH32_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L3297) — Consumes a block of data for XXH32().
- [`hash\XXH32_digest`](../../docs/core_catalog/bindings/hash.lm2#L3300) — Returns the calculated hash value from an XXH32_state_t.
- [`hash\XXH32_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L3301)
- [`hash\XXH32_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L3305) — Merges the accumulator lanes together for XXH32()

<a id="example-capi_327485432ae5d732"></a>
#### Example: `hash\XXH32`

Hash the three ASCII bytes abc with XXH32 seed zero.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: hash\xxhash_modern\prepared\XXH32(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_input` | An admitted readable three-byte span containing ASCII abc. |
| `arg_length` | `3` — Input byte count. |
| `arg_seed` | `0` — An admitted XXH32_hash_t seed with numeric value zero. |

Conditions of this example:

- The one-shot function borrows input and retains no pointer or hashing state.

The example check expects: `852579327`.

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx#L59) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx#L80)


### XXH64

This is the 64-bit xxHash variant; the seed and byte sequence determine the result.

| Arguments | Meaning and use |
| --- | --- |
| `input`, `length`, `len` | Input bytes and range length. |
| `seed` | Initial 64-bit hash seed. |
| `statePtr` | Prepared streaming state from which digest obtains the hash. |
| `acc`, `align` | Four 64-bit accumulators and input-alignment mode. `consumeLong` updates the accumulators; `mergeAccs` combines them. |

- [`hash\XXH64`](../../docs/core_catalog/bindings/hash.lm2#L3392) — Calculates the 64-bit hash of input using xxHash64.
- [`hash\XXH64_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L3394) — Consumes a block of data for XXH64().
- [`hash\XXH64_digest`](../../docs/core_catalog/bindings/hash.lm2#L3397) — Returns the calculated hash value from an XXH64_state_t.
- [`hash\XXH64_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L3398) — The implementation for XXH64().
- [`hash\XXH64_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L3403) — Merges the accumulator lanes together for XXH64()

<a id="purpose-representation"></a>
## Representation and comparison

An existing hash is converted to a stable byte representation or compared with another result in the same format.

| Arguments | Meaning and use |
| --- | --- |
| `hash`, `dst`, `src` | Numeric hash and canonical big-endian representation of 4/8/16 bytes for XXH32/64/128. `canonicalFromHash` writes `dst`; `hashFromCanonical` reads `src`. |
| `h128_1`, `h128_2`, `h1`, `h2` | Two 128-bit hashes: `cmp` takes addresses and returns their ordering; `isEqual` takes values and tests equality. |

- [`hash\XXH128_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L3290) — Converts an XXH128_hash_t to a big endian XXH128_canonical_t.
- [`hash\XXH128_cmp`](../../docs/core_catalog/bindings/hash.lm2#L3291)
- [`hash\XXH128_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L3292) — Converts an XXH128_canonical_t to a native XXH128_hash_t.
- [`hash\XXH128_isEqual`](../../docs/core_catalog/bindings/hash.lm2#L3293) — Check equality of two XXH128_hash_t values
- [`hash\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L3296) — Converts an XXH32_hash_t to a big endian XXH32_canonical_t.
- [`hash\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L3303) — Converts an XXH32_canonical_t to a native XXH32_hash_t.
- [`hash\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L3393) — Converts an XXH64_hash_t to a big endian XXH64_canonical_t.
- [`hash\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L3401) — Converts an XXH64_canonical_t to a native XXH64_hash_t.


[All operator groups](../operators.en.md)
