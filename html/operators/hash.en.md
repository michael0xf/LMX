# Hashing

Hashing — the Apache APR-util, gb, SDL 3 and xxHash libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `hash`.

A hash provides a compact key for lookup and data comparison. A one-shot operation processes a complete array; streaming initializes state, accepts chunks through update and returns a result through final or digest. Seeded variants include that initial value in the computation.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Memory, strings, containers, files and system services. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |
| xxHash | [Help](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3) | Fast noncryptographic checksums provide reproducible hashes of explicit byte spans. |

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

- [`hash\XXH32_copyState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1347) — Copies one XXH32_state_t to another.
- [`hash\XXH32_createState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1360)
- [`hash\XXH32_freeState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1398)
- [`hash\XXH32_initAccs`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1422) — Sets up the initial accumulator state for XXH32().
- [`hash\XXH32_reset`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1447) — Resets an XXH32_state_t to begin a new hash.
- [`hash\XXH32_update`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1460) — Consumes a block of input to an XXH32_state_t.

### XXH3: 64-bit and 128-bit results

Choose the output size and seed or secret variant, then use the matching interface.

| Arguments | Meaning and use |
| --- | --- |
| `statePtr`, `state`, `dst_state`, `src_state` | Streaming XXH3 state; reset starts computation, update adds input, and copy reads the source and updates the destination. |
| `input`, `length`, `len` | Next input range and byte length. |
| `seed`, `seed64`, `secret`, `secretSize` | 64-bit seed or input secret of at least `XXH3_SECRET_SIZE_MIN` bytes. After reset-with-secret, keep its storage alive throughout state use. |
| `f_acc`, `f_scramble` | XXH3 accumulation/scrambling functions selecting the update implementation. |

- [`hash\XXH3_128bits_reset`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1516) — Resets an XXH3_state_t to begin a new hash.
- [`hash\XXH3_128bits_reset_withSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1528) — Resets an XXH3_state_t with secret data to begin a new hash.
- [`hash\XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1542) — Resets an XXH3_state_t with secret data to begin a new hash.
- [`hash\XXH3_128bits_reset_withSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1557) — Resets an XXH3_state_t with 64-bit seed to begin a new hash.
- [`hash\XXH3_128bits_update`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1570) — Consumes a block of input to an XXH3_state_t.
- [`hash\XXH3_64bits_reset`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1671) — Resets an XXH3_state_t to begin a new hash.
- [`hash\XXH3_64bits_reset_withSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1683) — Resets an XXH3_state_t with secret data to begin a new hash.
- [`hash\XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1697) — Resets an XXH3_state_t with secret data to begin a new hash.
- [`hash\XXH3_64bits_reset_withSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1712) — Resets an XXH3_state_t with 64-bit seed to begin a new hash.
- [`hash\XXH3_64bits_update`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1725) — Consumes a block of input to an XXH3_state_t.
- [`hash\XXH3_copyState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1972) — Copies one XXH3_state_t to another.
- [`hash\XXH3_createState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1985)
- [`hash\XXH3_freeState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2010)
- [`hash\XXH3_update`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2654)
- [`hash\XXH3_update_regular`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2670)

### XXH64

This is the 64-bit xxHash variant; the seed and byte sequence determine the result.

| Arguments | Meaning and use |
| --- | --- |
| `statePtr`, `dst_state`, `src_state` | XXH64 state; copying reads `src_state` and writes `dst_state`, while reset starts a new computation. |
| `input`, `length` | Next input-byte chunk and its length. |
| `seed`, `acc` | 64-bit seed and working accumulators initialized by `initAccs`. |
| `hash`, `ptr`, `len`, `align` | For `finalize`: partial hash, input tail, byte length and memory-alignment mode. |

- [`hash\XXH64_copyState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2726) — Copies one XXH64_state_t to another.
- [`hash\XXH64_createState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2739)
- [`hash\XXH64_finalize`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2777) — Processes the last 0-31 bytes of ptr.
- [`hash\XXH64_freeState`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2792)
- [`hash\XXH64_initAccs`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2816) — Sets up the initial accumulator state for XXH64().
- [`hash\XXH64_reset`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2841) — Resets an XXH64_state_t to begin a new hash.
- [`hash\XXH64_update`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2854) — Consumes a block of input to an XXH64_state_t.

### Checksums and result representation

Supporting operations compute a check value or convert an existing result to the needed representation.

| Arguments | Meaning and use |
| --- | --- |
| `context` | MD4, MD5 or SHA-1 state: init prepares it, update adds a chunk and final completes the computation. |
| `input`, `inputLen` | Input bytes and count; SHA-1 `update_binary` reads them without character-set conversion. |
| `digest` | Hash output: 16 bytes for MD4/MD5 or 20 bytes for SHA-1. |
| `xlate` | Prepared character-set conversion attached to the MD4 context. |

- [`hash\apr_md4_final`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5039)
- [`hash\apr_md4_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5052)
- [`hash\apr_md4_update`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5077) — MD4 block update operation.
- [`hash\apr_md5_final`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5120)
- [`hash\apr_md5_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5133)
- [`hash\apr_md5_update`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5158) — MD5 block update operation.
- [`hash\apr_sha1_final`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6374) — Finish computing the SHA digest
- [`hash\apr_sha1_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6387) — Initialize the SHA digest
- [`hash\apr_sha1_update`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6399) — Update the SHA digest
- [`hash\apr_sha1_update_binary`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6413) — Update the SHA digest with binary data
- [`hash\apr_md4_set_xlate`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5064)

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

- [`hash\SDL_crc16`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57355) — Calculate a CRC-16 value.
- [`hash\SDL_crc32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57369) — Calculate a CRC-32 value.
- [`hash\SDL_murmur3_32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57941) — Calculate a 32-bit MurmurHash3 value for a block of data.
- [`hash\XXH_vec_loadu`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2969) — Performs an unaligned vector load and byte swaps it on big endian.
- [`hash\XXH_vec_mule`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2981)
- [`hash\XXH_vec_mulo`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2994)
- [`hash\XXH_vec_revb`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3007) — Reverse the byte order in each of the two 64-bit vector lanes.
- [`hash\XXH_versionNumber`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3019) — Obtains the xxHash version.
- [`hash\XXH_vld1q_u64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3030)
- [`hash\XXH_vmlal_high_u32`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3042)
- [`hash\XXH_vmlal_low_u32`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3056)
- [`hash\XXH_xorshift64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3083) — XOR a 64-bit value with a copy shifted right by shift bits; 0 ≤ shift < 64.
- [`hash\apr_bcrypt_encode`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2922) — Encode a password using the bcrypt algorithm
- [`hash\apr_md5`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5091) — MD5 in one step
- [`hash\apr_md5_encode`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5105) — Encode a password using an MD5 algorithm
- [`hash\apr_md5_set_xlate`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5145)
- [`hash\apr_password_validate`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5525) — Validate hashes created by APR-supported algorithms: md5, bcrypt, and sha1. hashes created by crypt are supported only on platforms that provide crypt(3), so don't rely on that function unless you know that your application will be run only on platforms that support it.
- [`hash\apr_sha1_base64`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6360) — Provide a means to SHA1 crypt/encode a plaintext password in a way which makes password file compatible with those commonly use in netscape web and ldap installations.
- [`hash\apr_siphash`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6427) — Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.
- [`hash\apr_siphash24`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6443) — Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.
- [`hash\apr_siphash24_auth`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6457) — Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.
- [`hash\apr_siphash48`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6472) — Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.
- [`hash\apr_siphash48_auth`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6486) — Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.
- [`hash\apr_siphash_auth`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6501) — Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.
- [`hash\gb_adler32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2655)
- [`hash\gb_crc32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3528)
- [`hash\gb_crc64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3541)
- [`hash\gb_fnv32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4024)
- [`hash\gb_fnv32a`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4037)
- [`hash\gb_fnv64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4050)
- [`hash\gb_fnv64a`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4063)
- [`hash\gb_murmur32`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4427)
- [`hash\gb_murmur32_seed`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4440)
- [`hash\gb_murmur64`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4454)
- [`hash\gb_murmur64_seed`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4467)
- [`hash\apr_md4`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L5025)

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

- [`hash\XXH128`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1224) — Calculates the 128-bit hash of data using XXH3.
- [`hash\XXH3_128bits`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1474) — Calculates 128-bit unseeded variant of XXH3 of data.
- [`hash\XXH3_128bits_digest`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1487) — Returns the calculated XXH3 128-bit hash value from an XXH3_state_t.
- [`hash\XXH3_128bits_withSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1584) — Calculates 128-bit variant of XXH3 with a custom "secret".
- [`hash\XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1599) — Calculates 128-bit seeded variant of XXH3 hash of data.
- [`hash\XXH3_128bits_withSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1615) — Calculates 128-bit seeded variant of XXH3 hash of data.
- [`hash\XXH3_64bits`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1629) — Calculates 64-bit unseeded variant of XXH3 hash of input.
- [`hash\XXH3_64bits_digest`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1642) — Returns the calculated XXH3 64-bit hash value from an XXH3_state_t.
- [`hash\XXH3_64bits_withSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1739) — Calculates 64-bit variant of XXH3 with a custom "secret".
- [`hash\XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1754) — Calculates 64/128-bit seeded variant of XXH3 hash of data.
- [`hash\XXH3_64bits_withSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1770) — Calculates 64-bit seeded variant of XXH3 hash of input.
- [`hash\XXH3_combine16`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1939)
- [`hash\XXH3_digest_long`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1996)
- [`hash\XXH3_generateSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2022) — Derive a high-entropy secret from any user-defined content, named customSeed.
- [`hash\XXH3_generateSecret_fromSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2037) — Generate the same secret as the _withSeed() variants.
- [`hash\XXH3_scalarRound`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2508)
- [`hash\XXH3_scalarScrambleRound`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2523)
- [`hash\XXH3_initCustomSecret_rvv`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2258)
- [`hash\XXH3_initCustomSecret_scalar`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2271)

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

- [`hash\XXH128_mix32B`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1289)
- [`hash\XXH3_128bits_internal`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1499)
- [`hash\XXH3_64bits_internal`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1654)
- [`hash\XXH3_accumulate_512_avx2`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1784)
- [`hash\XXH3_accumulate_512_avx512`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1798)
- [`hash\XXH3_accumulate_512_lasx`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1812)
- [`hash\XXH3_accumulate_512_lsx`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1826)
- [`hash\XXH3_accumulate_512_neon`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1840) — The bulk processing loop for NEON and WASM SIMD128.
- [`hash\XXH3_accumulate_512_rvv`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1854)
- [`hash\XXH3_accumulate_512_scalar`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1868) — Processes a 64 byte block of data using the scalar path.
- [`hash\XXH3_accumulate_512_sse2`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1882)
- [`hash\XXH3_accumulate_512_sve`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1896)
- [`hash\XXH3_accumulate_512_vsx`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1910)
- [`hash\XXH3_accumulate_sve`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1924)
- [`hash\XXH3_consumeStripes`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1952) — Processes a large input for XXH3_update() and XXH3_digest_long().
- [`hash\XXH3_hashLong_128b_default`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2050)
- [`hash\XXH3_hashLong_128b_internal`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2066)
- [`hash\XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2083)
- [`hash\XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2099)
- [`hash\XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2115)
- [`hash\XXH3_hashLong_64b_default`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2132)
- [`hash\XXH3_hashLong_64b_internal`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2148)
- [`hash\XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2165)
- [`hash\XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2181)
- [`hash\XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2197)
- [`hash\XXH3_hashLong_internal_loop`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2214)
- [`hash\XXH3_len_0to16_128b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2297)
- [`hash\XXH3_len_0to16_64b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2312)
- [`hash\XXH3_len_129to240_128b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2327)
- [`hash\XXH3_len_129to240_64b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2343)
- [`hash\XXH3_len_17to128_128b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2359)
- [`hash\XXH3_len_17to128_64b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2375)
- [`hash\XXH3_len_1to3_128b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2391)
- [`hash\XXH3_len_1to3_64b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2406)
- [`hash\XXH3_len_4to8_128b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2421)
- [`hash\XXH3_len_4to8_64b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2436)
- [`hash\XXH3_len_9to16_128b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2451)
- [`hash\XXH3_len_9to16_64b`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2466)
- [`hash\XXH3_mix16B`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2481)
- [`hash\XXH3_mix2Accs`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2495)
- [`hash\XXH3_scrambleAcc_avx2`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2537)
- [`hash\XXH3_scrambleAcc_avx512`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2550)
- [`hash\XXH3_scrambleAcc_lasx`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2563)
- [`hash\XXH3_scrambleAcc_lsx`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2576)
- [`hash\XXH3_scrambleAcc_neon`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2589)
- [`hash\XXH3_scrambleAcc_rvv`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2602)
- [`hash\XXH3_scrambleAcc_scalar`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2615) — Scrambles the accumulators after a large chunk has been read
- [`hash\XXH3_scrambleAcc_sse2`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2628)
- [`hash\XXH3_scrambleAcc_vsx`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2641)
- [`hash\XXH_mult32to64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2868) — Calculates a 32-bit to 64-bit long multiply.
- [`hash\XXH_mult32to64_add64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2881)
- [`hash\XXH_readBE32`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2895)
- [`hash\XXH_readBE64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2907)
- [`hash\XXH_readLE32`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2919)
- [`hash\XXH_readLE32_align`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2931)
- [`hash\XXH_readLE64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2944)
- [`hash\XXH_readLE64_align`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2956)
- [`hash\XXH_writeLE64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L3070)
- [`hash\XXH3_initCustomSecret_avx2`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2232)
- [`hash\XXH3_initCustomSecret_avx512`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2245)
- [`hash\XXH3_initCustomSecret_sse2`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2284)

### XXH32

This is the 32-bit xxHash variant with one-shot and streaming interfaces.

| Arguments | Meaning and use |
| --- | --- |
| `input`, `length`, `len` | Input bytes and range length. |
| `seed` | Initial 32-bit hash seed. |
| `statePtr` | Prepared streaming state from which digest obtains the hash. |
| `acc`, `align` | Four 32-bit accumulators and input-alignment mode. `consumeLong` updates the accumulators; `mergeAccs` combines them. |

- [`hash\XXH32`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1305) — Calculates the 32-bit hash of input using xxHash32.
- [`hash\XXH32_consumeLong`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1332) — Consumes a block of data for XXH32().
- [`hash\XXH32_digest`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1371) — Returns the calculated hash value from an XXH32_state_t.
- [`hash\XXH32_endian_align`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1383)
- [`hash\XXH32_mergeAccs`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1435) — Merges the accumulator lanes together for XXH32()

<a id="example-capi_327485432ae5d732"></a>
#### Example: `hash\XXH32`

Hash the three ASCII bytes abc with XXH32 seed zero.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_xxhash_modern\capi_327485432ae5d732(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx#L57) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx#L79)


### XXH64

This is the 64-bit xxHash variant; the seed and byte sequence determine the result.

| Arguments | Meaning and use |
| --- | --- |
| `input`, `length`, `len` | Input bytes and range length. |
| `seed` | Initial 64-bit hash seed. |
| `statePtr` | Prepared streaming state from which digest obtains the hash. |
| `acc`, `align` | Four 64-bit accumulators and input-alignment mode. `consumeLong` updates the accumulators; `mergeAccs` combines them. |

- [`hash\XXH64`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2684) — Calculates the 64-bit hash of input using xxHash64.
- [`hash\XXH64_consumeLong`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2711) — Consumes a block of data for XXH64().
- [`hash\XXH64_digest`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2750) — Returns the calculated hash value from an XXH64_state_t.
- [`hash\XXH64_endian_align`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2762) — The implementation for XXH64().
- [`hash\XXH64_mergeAccs`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2829) — Merges the accumulator lanes together for XXH64()

<a id="purpose-representation"></a>
## Representation and comparison

An existing hash is converted to a stable byte representation or compared with another result in the same format.

| Arguments | Meaning and use |
| --- | --- |
| `hash`, `dst`, `src` | Numeric hash and canonical big-endian representation of 4/8/16 bytes for XXH32/64/128. `canonicalFromHash` writes `dst`; `hashFromCanonical` reads `src`. |
| `h128_1`, `h128_2`, `h1`, `h2` | Two 128-bit hashes: `cmp` takes addresses and returns their ordering; `isEqual` takes values and tests equality. |

- [`hash\XXH128_canonicalFromHash`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1238) — Converts an XXH128_hash_t to a big endian XXH128_canonical_t.
- [`hash\XXH128_cmp`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1251)
- [`hash\XXH128_hashFromCanonical`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1264) — Converts an XXH128_canonical_t to a native XXH128_hash_t.
- [`hash\XXH128_isEqual`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1276) — Check equality of two XXH128_hash_t values
- [`hash\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1319) — Converts an XXH32_hash_t to a big endian XXH32_canonical_t.
- [`hash\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L1410) — Converts an XXH32_canonical_t to a native XXH32_hash_t.
- [`hash\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2698) — Converts an XXH64_hash_t to a big endian XXH64_canonical_t.
- [`hash\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3#L2804) — Converts an XXH64_canonical_t to a native XXH64_hash_t.


[All operator groups](../operators.en.md)
