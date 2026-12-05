# Hashing

Hashing — the Apache APR-util, gb, SDL 3 and xxHash libraries.

[All operator groups](../operators.en.md)

Group: `hash`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |
| xxHash | [Help](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3) | [Catalog](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx) |

## Contents

- [Incremental hashing](#purpose-incremental)
- [Hash calculation](#purpose-hashes)
- [Representation and comparison](#purpose-representation)

<a id="purpose-incremental"></a>
## Incremental hashing

- [`hash\XXH32_copyState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L107) — Copies one XXH32_state_t to another.
- [`hash\XXH32_createState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L108)
- [`hash\XXH32_freeState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L112)
- [`hash\XXH32_initAccs`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L114) — Sets up the initial accumulator state for XXH32().
- [`hash\XXH32_reset`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L116) — Resets an XXH32_state_t to begin a new hash.
- [`hash\XXH32_update`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L118) — Consumes a block of input to an XXH32_state_t.
- [`hash\XXH3_128bits_reset`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L122) — Resets an XXH3_state_t to begin a new hash.
- [`hash\XXH3_128bits_reset_withSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L123) — Resets an XXH3_state_t with secret data to begin a new hash.
- [`hash\XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L124) — Resets an XXH3_state_t with secret data to begin a new hash.
- [`hash\XXH3_128bits_reset_withSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L125) — Resets an XXH3_state_t with 64-bit seed to begin a new hash.
- [`hash\XXH3_128bits_update`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L126) — Consumes a block of input to an XXH3_state_t.
- [`hash\XXH3_64bits_reset`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L133) — Resets an XXH3_state_t to begin a new hash.
- [`hash\XXH3_64bits_reset_withSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L134) — Resets an XXH3_state_t with secret data to begin a new hash.
- [`hash\XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L135) — Resets an XXH3_state_t with secret data to begin a new hash.
- [`hash\XXH3_64bits_reset_withSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L136) — Resets an XXH3_state_t with 64-bit seed to begin a new hash.
- [`hash\XXH3_64bits_update`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L137) — Consumes a block of input to an XXH3_state_t.
- [`hash\XXH3_copyState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L159) — Copies one XXH3_state_t to another.
- [`hash\XXH3_createState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L160)
- [`hash\XXH3_freeState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L167)
- [`hash\XXH3_initCustomSecret_avx2`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L184)
- [`hash\XXH3_initCustomSecret_avx512`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L185)
- [`hash\XXH3_initCustomSecret_rvv`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L186)
- [`hash\XXH3_initCustomSecret_scalar`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L187)
- [`hash\XXH3_initCustomSecret_sse2`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L188)
- [`hash\XXH3_update`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L219)
- [`hash\XXH3_update_regular`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L220)
- [`hash\XXH64_copyState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L225) — Copies one XXH64_state_t to another.
- [`hash\XXH64_createState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L226)
- [`hash\XXH64_finalize`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L229) — Processes the last 0-31 bytes of ptr.
- [`hash\XXH64_freeState`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L230)
- [`hash\XXH64_initAccs`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L232) — Sets up the initial accumulator state for XXH64().
- [`hash\XXH64_reset`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L235) — Resets an XXH64_state_t to begin a new hash.
- [`hash\XXH64_update`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L237) — Consumes a block of input to an XXH64_state_t.
- [`hash\apr_md4_final`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L308)
- [`hash\apr_md4_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L309)
- [`hash\apr_md4_update`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L312) — MD4 block update operation.
- [`hash\apr_md5_final`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L315)
- [`hash\apr_md5_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L316)
- [`hash\apr_md5_update`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L318) — MD5 block update operation.
- [`hash\apr_sha1_final`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L412) — Finish computing the SHA digest
- [`hash\apr_sha1_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L413) — Initialize the SHA digest
- [`hash\apr_sha1_update`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L414) — Update the SHA digest
- [`hash\apr_sha1_update_binary`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L415) — Update the SHA digest with binary data

<a id="purpose-hashes"></a>
## Hash calculation

- [`hash\SDL_crc16`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6220) — Calculate a CRC-16 value.
- [`hash\SDL_crc32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6221) — Calculate a CRC-32 value.
- [`hash\SDL_murmur3_32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6310) — Calculate a 32-bit MurmurHash3 value for a block of data.
- [`hash\XXH128`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L97) — Calculates the 128-bit hash of data using XXH3.
- [`hash\XXH128_canonicalFromHash`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L98) — Converts an XXH128_hash_t to a big endian XXH128_canonical_t.
- [`hash\XXH128_cmp`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L99)
- [`hash\XXH128_hashFromCanonical`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L100) — Converts an XXH128_canonical_t to a native XXH128_hash_t.
- [`hash\XXH128_isEqual`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L101) — Check equality of two XXH128_hash_t values
- [`hash\XXH128_mix32B`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L102)
- [`hash\XXH32`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L103) — Calculates the 32-bit hash of input using xxHash32.
- [`hash\XXH32_canonicalFromHash`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L105) — Converts an XXH32_hash_t to a big endian XXH32_canonical_t.
- [`hash\XXH32_consumeLong`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L106) — Consumes a block of data for XXH32().
- [`hash\XXH32_digest`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L109) — Returns the calculated hash value from an XXH32_state_t.
- [`hash\XXH32_endian_align`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L110)
- [`hash\XXH32_hashFromCanonical`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L113) — Converts an XXH32_canonical_t to a native XXH32_hash_t.
- [`hash\XXH32_mergeAccs`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L115) — Merges the accumulator lanes together for XXH32()
- [`hash\XXH3_128bits`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L119) — Calculates 128-bit unseeded variant of XXH3 of data.
- [`hash\XXH3_128bits_digest`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L120) — Returns the calculated XXH3 128-bit hash value from an XXH3_state_t.
- [`hash\XXH3_128bits_internal`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L121)
- [`hash\XXH3_128bits_withSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L127) — Calculates 128-bit variant of XXH3 with a custom "secret".
- [`hash\XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L128) — Calculates 128-bit seeded variant of XXH3 hash of data.
- [`hash\XXH3_128bits_withSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L129) — Calculates 128-bit seeded variant of XXH3 hash of data.
- [`hash\XXH3_64bits`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L130) — Calculates 64-bit unseeded variant of XXH3 hash of input.
- [`hash\XXH3_64bits_digest`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L131) — Returns the calculated XXH3 64-bit hash value from an XXH3_state_t.
- [`hash\XXH3_64bits_internal`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L132)
- [`hash\XXH3_64bits_withSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L138) — Calculates 64-bit variant of XXH3 with a custom "secret".
- [`hash\XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L139) — Calculates 64/128-bit seeded variant of XXH3 hash of data.
- [`hash\XXH3_64bits_withSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L140) — Calculates 64-bit seeded variant of XXH3 hash of input.
- [`hash\XXH3_accumulate_512_avx2`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L145)
- [`hash\XXH3_accumulate_512_avx512`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L146)
- [`hash\XXH3_accumulate_512_lasx`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L147)
- [`hash\XXH3_accumulate_512_lsx`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L148)
- [`hash\XXH3_accumulate_512_neon`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L149) — The bulk processing loop for NEON and WASM SIMD128.
- [`hash\XXH3_accumulate_512_rvv`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L150)
- [`hash\XXH3_accumulate_512_scalar`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L151) — Processes a 64 byte block of data using the scalar path.
- [`hash\XXH3_accumulate_512_sse2`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L152)
- [`hash\XXH3_accumulate_512_sve`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L153)
- [`hash\XXH3_accumulate_512_vsx`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L154)
- [`hash\XXH3_accumulate_sve`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L155)
- [`hash\XXH3_combine16`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L157)
- [`hash\XXH3_consumeStripes`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L158) — Processes a large input for XXH3_update() and XXH3_digest_long().
- [`hash\XXH3_digest_long`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L161)
- [`hash\XXH3_generateSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L168) — Derive a high-entropy secret from any user-defined content, named customSeed.
- [`hash\XXH3_generateSecret_fromSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L169) — Generate the same secret as the _withSeed() variants.
- [`hash\XXH3_hashLong_128b_default`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L172)
- [`hash\XXH3_hashLong_128b_internal`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L173)
- [`hash\XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L174)
- [`hash\XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L175)
- [`hash\XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L176)
- [`hash\XXH3_hashLong_64b_default`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L177)
- [`hash\XXH3_hashLong_64b_internal`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L178)
- [`hash\XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L179)
- [`hash\XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L180)
- [`hash\XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L181)
- [`hash\XXH3_hashLong_internal_loop`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L182)
- [`hash\XXH3_len_0to16_128b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L189)
- [`hash\XXH3_len_0to16_64b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L190)
- [`hash\XXH3_len_129to240_128b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L191)
- [`hash\XXH3_len_129to240_64b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L192)
- [`hash\XXH3_len_17to128_128b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L193)
- [`hash\XXH3_len_17to128_64b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L194)
- [`hash\XXH3_len_1to3_128b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L195)
- [`hash\XXH3_len_1to3_64b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L196)
- [`hash\XXH3_len_4to8_128b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L197)
- [`hash\XXH3_len_4to8_64b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L198)
- [`hash\XXH3_len_9to16_128b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L199)
- [`hash\XXH3_len_9to16_64b`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L200)
- [`hash\XXH3_mix16B`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L202)
- [`hash\XXH3_mix2Accs`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L203)
- [`hash\XXH3_scalarRound`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L207)
- [`hash\XXH3_scalarScrambleRound`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L208)
- [`hash\XXH3_scrambleAcc_avx2`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L210)
- [`hash\XXH3_scrambleAcc_avx512`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L211)
- [`hash\XXH3_scrambleAcc_lasx`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L212)
- [`hash\XXH3_scrambleAcc_lsx`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L213)
- [`hash\XXH3_scrambleAcc_neon`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L214)
- [`hash\XXH3_scrambleAcc_rvv`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L215)
- [`hash\XXH3_scrambleAcc_scalar`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L216) — Scrambles the accumulators after a large chunk has been read
- [`hash\XXH3_scrambleAcc_sse2`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L217)
- [`hash\XXH3_scrambleAcc_vsx`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L218)
- [`hash\XXH64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L221) — Calculates the 64-bit hash of input using xxHash64.
- [`hash\XXH64_canonicalFromHash`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L223) — Converts an XXH64_hash_t to a big endian XXH64_canonical_t.
- [`hash\XXH64_consumeLong`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L224) — Consumes a block of data for XXH64().
- [`hash\XXH64_digest`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L227) — Returns the calculated hash value from an XXH64_state_t.
- [`hash\XXH64_endian_align`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L228) — The implementation for XXH64().
- [`hash\XXH64_hashFromCanonical`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L231) — Converts an XXH64_canonical_t to a native XXH64_hash_t.
- [`hash\XXH64_mergeAccs`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L233) — Merges the accumulator lanes together for XXH64()
- [`hash\XXH_mult32to64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L270) — Calculates a 32-bit to 64-bit long multiply.
- [`hash\XXH_mult32to64_add64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L271)
- [`hash\XXH_readBE32`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L275)
- [`hash\XXH_readBE64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L276)
- [`hash\XXH_readLE32`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L277)
- [`hash\XXH_readLE32_align`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L278)
- [`hash\XXH_readLE64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L279)
- [`hash\XXH_readLE64_align`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L280)
- [`hash\XXH_vec_loadu`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L286) — Performs an unaligned vector load and byte swaps it on big endian.
- [`hash\XXH_vec_mule`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L287)
- [`hash\XXH_vec_mulo`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L288)
- [`hash\XXH_vec_revb`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L289) — Reverse the byte order in each of the two 64-bit vector lanes.
- [`hash\XXH_versionNumber`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L290) — Obtains the xxHash version.
- [`hash\XXH_vld1q_u64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L291)
- [`hash\XXH_vmlal_high_u32`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L292)
- [`hash\XXH_vmlal_low_u32`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L293)
- [`hash\XXH_writeLE64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L294)
- [`hash\XXH_xorshift64`](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx#L295) — XOR a 64-bit value with a copy shifted right by shift bits; 0 ≤ shift < 64.
- [`hash\apr_bcrypt_encode`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L151) — Encode a password using the bcrypt algorithm
- [`hash\apr_md5`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L313) — MD5 in one step
- [`hash\apr_md5_encode`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L314) — Encode a password using an MD5 algorithm
- [`hash\apr_md5_set_xlate`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L317)
- [`hash\apr_password_validate`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L346) — Validate hashes created by APR-supported algorithms: md5, bcrypt, and sha1. hashes created by crypt are supported only on platforms that provide crypt(3), so don't rely on that function unless you know that your application will be run only on platforms that support it.
- [`hash\apr_sha1_base64`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L411) — Provide a means to SHA1 crypt/encode a plaintext password in a way which makes password file compatible with those commonly use in netscape web and ldap installations.
- [`hash\apr_siphash`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L416) — Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.
- [`hash\apr_siphash24`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L417) — Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.
- [`hash\apr_siphash24_auth`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L418) — Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.
- [`hash\apr_siphash48`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L419) — Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.
- [`hash\apr_siphash48_auth`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L420) — Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.
- [`hash\apr_siphash_auth`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L421) — Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.
- [`hash\gb_adler32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L351)
- [`hash\gb_crc32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L448)
- [`hash\gb_crc64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L449)
- [`hash\gb_fnv32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L488)
- [`hash\gb_fnv32a`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L489)
- [`hash\gb_fnv64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L490)
- [`hash\gb_fnv64a`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L491)
- [`hash\gb_murmur32`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L534)
- [`hash\gb_murmur32_seed`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L535)
- [`hash\gb_murmur64`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L536)
- [`hash\gb_murmur64_seed`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L537)

<a id="example-capi_327485432ae5d732"></a>
### Example: `hash\XXH32`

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

[Example and result check](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx)

<a id="purpose-representation"></a>
## Representation and comparison

- [`hash\apr_md4`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L307)
- [`hash\apr_md4_set_xlate`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L310)

[All operator groups](../operators.en.md)
