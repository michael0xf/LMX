# Hashing

Hashing — the Apache APR-util, gb, SDL 3 and xxHash libraries.

[All operator groups](../operators.en.md)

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

- `hash\XXH32_copyState` — Copies one XXH32_state_t to another.
- `hash\XXH32_createState`
- `hash\XXH32_freeState`
- `hash\XXH32_initAccs` — Sets up the initial accumulator state for XXH32().
- `hash\XXH32_reset` — Resets an XXH32_state_t to begin a new hash.
- `hash\XXH32_update` — Consumes a block of input to an XXH32_state_t.

### XXH3: 64-bit and 128-bit results

Choose the output size and seed or secret variant, then use the matching interface.

- `hash\XXH3_128bits_reset` — Resets an XXH3_state_t to begin a new hash.
- `hash\XXH3_128bits_reset_withSecret` — Resets an XXH3_state_t with secret data to begin a new hash.
- `hash\XXH3_128bits_reset_withSecretandSeed` — Resets an XXH3_state_t with secret data to begin a new hash.
- `hash\XXH3_128bits_reset_withSeed` — Resets an XXH3_state_t with 64-bit seed to begin a new hash.
- `hash\XXH3_128bits_update` — Consumes a block of input to an XXH3_state_t.
- `hash\XXH3_64bits_reset` — Resets an XXH3_state_t to begin a new hash.
- `hash\XXH3_64bits_reset_withSecret` — Resets an XXH3_state_t with secret data to begin a new hash.
- `hash\XXH3_64bits_reset_withSecretandSeed` — Resets an XXH3_state_t with secret data to begin a new hash.
- `hash\XXH3_64bits_reset_withSeed` — Resets an XXH3_state_t with 64-bit seed to begin a new hash.
- `hash\XXH3_64bits_update` — Consumes a block of input to an XXH3_state_t.
- `hash\XXH3_copyState` — Copies one XXH3_state_t to another.
- `hash\XXH3_createState`
- `hash\XXH3_freeState`
- `hash\XXH3_update`
- `hash\XXH3_update_regular`

### XXH64

This is the 64-bit xxHash variant; the seed and byte sequence determine the result.

- `hash\XXH64_copyState` — Copies one XXH64_state_t to another.
- `hash\XXH64_createState`
- `hash\XXH64_finalize` — Processes the last 0-31 bytes of ptr.
- `hash\XXH64_freeState`
- `hash\XXH64_initAccs` — Sets up the initial accumulator state for XXH64().
- `hash\XXH64_reset` — Resets an XXH64_state_t to begin a new hash.
- `hash\XXH64_update` — Consumes a block of input to an XXH64_state_t.

### Checksums and result representation

Supporting operations compute a check value or convert an existing result to the needed representation.

- `hash\apr_md4_final`
- `hash\apr_md4_init`
- `hash\apr_md4_update` — MD4 block update operation.
- `hash\apr_md5_final`
- `hash\apr_md5_init`
- `hash\apr_md5_update` — MD5 block update operation.
- `hash\apr_sha1_final` — Finish computing the SHA digest
- `hash\apr_sha1_init` — Initialize the SHA digest
- `hash\apr_sha1_update` — Update the SHA digest
- `hash\apr_sha1_update_binary` — Update the SHA digest with binary data
- `hash\apr_md4_set_xlate`

<a id="purpose-hashes"></a>
## Hash calculation

One-shot functions accept the complete input. Supporting steps and instruction-set variants are grouped separately.

### Checksums and result representation

Supporting operations compute a check value or convert an existing result to the needed representation.

- `hash\SDL_crc16` — Calculate a CRC-16 value.
- `hash\SDL_crc32` — Calculate a CRC-32 value.
- `hash\SDL_murmur3_32` — Calculate a 32-bit MurmurHash3 value for a block of data.
- `hash\XXH_vec_loadu` — Performs an unaligned vector load and byte swaps it on big endian.
- `hash\XXH_vec_mule`
- `hash\XXH_vec_mulo`
- `hash\XXH_vec_revb` — Reverse the byte order in each of the two 64-bit vector lanes.
- `hash\XXH_versionNumber` — Obtains the xxHash version.
- `hash\XXH_vld1q_u64`
- `hash\XXH_vmlal_high_u32`
- `hash\XXH_vmlal_low_u32`
- `hash\XXH_xorshift64` — XOR a 64-bit value with a copy shifted right by shift bits; 0 ≤ shift < 64.
- `hash\apr_bcrypt_encode` — Encode a password using the bcrypt algorithm
- `hash\apr_md5` — MD5 in one step
- `hash\apr_md5_encode` — Encode a password using an MD5 algorithm
- `hash\apr_md5_set_xlate`
- `hash\apr_password_validate` — Validate hashes created by APR-supported algorithms: md5, bcrypt, and sha1. hashes created by crypt are supported only on platforms that provide crypt(3), so don't rely on that function unless you know that your application will be run only on platforms that support it.
- `hash\apr_sha1_base64` — Provide a means to SHA1 crypt/encode a plaintext password in a way which makes password file compatible with those commonly use in netscape web and ldap installations.
- `hash\apr_siphash` — Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.
- `hash\apr_siphash24` — Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.
- `hash\apr_siphash24_auth` — Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.
- `hash\apr_siphash48` — Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.
- `hash\apr_siphash48_auth` — Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.
- `hash\apr_siphash_auth` — Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.
- `hash\gb_adler32`
- `hash\gb_crc32`
- `hash\gb_crc64`
- `hash\gb_fnv32`
- `hash\gb_fnv32a`
- `hash\gb_fnv64`
- `hash\gb_fnv64a`
- `hash\gb_murmur32`
- `hash\gb_murmur32_seed`
- `hash\gb_murmur64`
- `hash\gb_murmur64_seed`
- `hash\apr_md4`

### XXH3: 64-bit and 128-bit results

Choose the output size and seed or secret variant, then use the matching interface.

- `hash\XXH128` — Calculates the 128-bit hash of data using XXH3.
- `hash\XXH3_128bits` — Calculates 128-bit unseeded variant of XXH3 of data.
- `hash\XXH3_128bits_digest` — Returns the calculated XXH3 128-bit hash value from an XXH3_state_t.
- `hash\XXH3_128bits_withSecret` — Calculates 128-bit variant of XXH3 with a custom "secret".
- `hash\XXH3_128bits_withSecretandSeed` — Calculates 128-bit seeded variant of XXH3 hash of data.
- `hash\XXH3_128bits_withSeed` — Calculates 128-bit seeded variant of XXH3 hash of data.
- `hash\XXH3_64bits` — Calculates 64-bit unseeded variant of XXH3 hash of input.
- `hash\XXH3_64bits_digest` — Returns the calculated XXH3 64-bit hash value from an XXH3_state_t.
- `hash\XXH3_64bits_withSecret` — Calculates 64-bit variant of XXH3 with a custom "secret".
- `hash\XXH3_64bits_withSecretandSeed` — Calculates 64/128-bit seeded variant of XXH3 hash of data.
- `hash\XXH3_64bits_withSeed` — Calculates 64-bit seeded variant of XXH3 hash of input.
- `hash\XXH3_combine16`
- `hash\XXH3_digest_long`
- `hash\XXH3_generateSecret` — Derive a high-entropy secret from any user-defined content, named customSeed.
- `hash\XXH3_generateSecret_fromSeed` — Generate the same secret as the _withSeed() variants.
- `hash\XXH3_scalarRound`
- `hash\XXH3_scalarScrambleRound`
- `hash\XXH3_initCustomSecret_rvv`
- `hash\XXH3_initCustomSecret_scalar`

### Block processing and computational variants

This family contains algorithm steps for different input lengths and instruction sets.

- `hash\XXH128_mix32B`
- `hash\XXH3_128bits_internal`
- `hash\XXH3_64bits_internal`
- `hash\XXH3_accumulate_512_avx2`
- `hash\XXH3_accumulate_512_avx512`
- `hash\XXH3_accumulate_512_lasx`
- `hash\XXH3_accumulate_512_lsx`
- `hash\XXH3_accumulate_512_neon` — The bulk processing loop for NEON and WASM SIMD128.
- `hash\XXH3_accumulate_512_rvv`
- `hash\XXH3_accumulate_512_scalar` — Processes a 64 byte block of data using the scalar path.
- `hash\XXH3_accumulate_512_sse2`
- `hash\XXH3_accumulate_512_sve`
- `hash\XXH3_accumulate_512_vsx`
- `hash\XXH3_accumulate_sve`
- `hash\XXH3_consumeStripes` — Processes a large input for XXH3_update() and XXH3_digest_long().
- `hash\XXH3_hashLong_128b_default`
- `hash\XXH3_hashLong_128b_internal`
- `hash\XXH3_hashLong_128b_withSecret`
- `hash\XXH3_hashLong_128b_withSeed`
- `hash\XXH3_hashLong_128b_withSeed_internal`
- `hash\XXH3_hashLong_64b_default`
- `hash\XXH3_hashLong_64b_internal`
- `hash\XXH3_hashLong_64b_withSecret`
- `hash\XXH3_hashLong_64b_withSeed`
- `hash\XXH3_hashLong_64b_withSeed_internal`
- `hash\XXH3_hashLong_internal_loop`
- `hash\XXH3_len_0to16_128b`
- `hash\XXH3_len_0to16_64b`
- `hash\XXH3_len_129to240_128b`
- `hash\XXH3_len_129to240_64b`
- `hash\XXH3_len_17to128_128b`
- `hash\XXH3_len_17to128_64b`
- `hash\XXH3_len_1to3_128b`
- `hash\XXH3_len_1to3_64b`
- `hash\XXH3_len_4to8_128b`
- `hash\XXH3_len_4to8_64b`
- `hash\XXH3_len_9to16_128b`
- `hash\XXH3_len_9to16_64b`
- `hash\XXH3_mix16B`
- `hash\XXH3_mix2Accs`
- `hash\XXH3_scrambleAcc_avx2`
- `hash\XXH3_scrambleAcc_avx512`
- `hash\XXH3_scrambleAcc_lasx`
- `hash\XXH3_scrambleAcc_lsx`
- `hash\XXH3_scrambleAcc_neon`
- `hash\XXH3_scrambleAcc_rvv`
- `hash\XXH3_scrambleAcc_scalar` — Scrambles the accumulators after a large chunk has been read
- `hash\XXH3_scrambleAcc_sse2`
- `hash\XXH3_scrambleAcc_vsx`
- `hash\XXH_mult32to64` — Calculates a 32-bit to 64-bit long multiply.
- `hash\XXH_mult32to64_add64`
- `hash\XXH_readBE32`
- `hash\XXH_readBE64`
- `hash\XXH_readLE32`
- `hash\XXH_readLE32_align`
- `hash\XXH_readLE64`
- `hash\XXH_readLE64_align`
- `hash\XXH_writeLE64`
- `hash\XXH3_initCustomSecret_avx2`
- `hash\XXH3_initCustomSecret_avx512`
- `hash\XXH3_initCustomSecret_sse2`

### XXH32

This is the 32-bit xxHash variant with one-shot and streaming interfaces.

- `hash\XXH32` — Calculates the 32-bit hash of input using xxHash32.
- `hash\XXH32_consumeLong` — Consumes a block of data for XXH32().
- `hash\XXH32_digest` — Returns the calculated hash value from an XXH32_state_t.
- `hash\XXH32_endian_align`
- `hash\XXH32_mergeAccs` — Merges the accumulator lanes together for XXH32()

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

- `hash\XXH64` — Calculates the 64-bit hash of input using xxHash64.
- `hash\XXH64_consumeLong` — Consumes a block of data for XXH64().
- `hash\XXH64_digest` — Returns the calculated hash value from an XXH64_state_t.
- `hash\XXH64_endian_align` — The implementation for XXH64().
- `hash\XXH64_mergeAccs` — Merges the accumulator lanes together for XXH64()

<a id="purpose-representation"></a>
## Representation and comparison

An existing hash is converted to a stable byte representation or compared with another result in the same format.

- `hash\XXH128_canonicalFromHash` — Converts an XXH128_hash_t to a big endian XXH128_canonical_t.
- `hash\XXH128_cmp`
- `hash\XXH128_hashFromCanonical` — Converts an XXH128_canonical_t to a native XXH128_hash_t.
- `hash\XXH128_isEqual` — Check equality of two XXH128_hash_t values
- `hash\XXH32_canonicalFromHash` — Converts an XXH32_hash_t to a big endian XXH32_canonical_t.
- `hash\XXH32_hashFromCanonical` — Converts an XXH32_canonical_t to a native XXH32_hash_t.
- `hash\XXH64_canonicalFromHash` — Converts an XXH64_hash_t to a big endian XXH64_canonical_t.
- `hash\XXH64_hashFromCanonical` — Converts an XXH64_canonical_t to a native XXH64_hash_t.


[All operator groups](../operators.en.md)
