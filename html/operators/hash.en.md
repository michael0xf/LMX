# Hashing

[All operator groups](../operators.en.md)

Group: `hash`.

## Libraries

- [gb](#library-bundles-extra-gb)
- [APR-util](#library-platform-extra-apr-util)
- [SDL3](#library-platform-extra-sdl3)
- [xxhash_modern](#library-text-hash-extra-xxhash-modern)

<a id="library-bundles-extra-gb"></a>
## gb

C utilities covering memory, strings, containers and platform services. Use the exact platform profile and each returned allocation owner.

[Library help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`hash\gb_adler32`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1756) | `GB_EXTERN u32 gb_adler32 ( void const * data , isize len )` |
| [`hash\gb_crc32`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1758) | `GB_EXTERN u32 gb_crc32 ( void const * data , isize len )` |
| [`hash\gb_crc64`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1759) | `GB_EXTERN u64 gb_crc64 ( void const * data , isize len )` |
| [`hash\gb_fnv32`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1761) | `GB_EXTERN u32 gb_fnv32 ( void const * data , isize len )` |
| [`hash\gb_fnv32a`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1763) | `GB_EXTERN u32 gb_fnv32a ( void const * data , isize len )` |
| [`hash\gb_fnv64`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1762) | `GB_EXTERN u64 gb_fnv64 ( void const * data , isize len )` |
| [`hash\gb_fnv64a`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1764) | `GB_EXTERN u64 gb_fnv64a ( void const * data , isize len )` |
| [`hash\gb_murmur32`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1768) | `GB_EXTERN u32 gb_murmur32 ( void const * data , isize len )` |
| [`hash\gb_murmur32_seed`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1771) | `GB_EXTERN u32 gb_murmur32_seed ( void const * data , isize len , u32 seed )` |
| [`hash\gb_murmur64`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1769) | `GB_EXTERN u64 gb_murmur64 ( void const * data , isize len )` |
| [`hash\gb_murmur64_seed`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1772) | `GB_EXTERN u64 gb_murmur64_seed ( void const * data , isize len , u64 seed )` |

<a id="library-platform-extra-apr-util"></a>
## APR-util

Companion utilities for APR include Base64 encoding with explicit destination sizing.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `apr_md4.h`

| Operation | Reference and C signature |
| --- | --- |
| [`hash\apr_md4`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L126) | `APU_DECLARE ( apr_status_t ) apr_md4 ( unsigned char digest [ APR_MD4_DIGESTSIZE ] , const unsigned char * input , apr_size_t inputLen )` |
| [`hash\apr_md4_final`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L116) | `APU_DECLARE ( apr_status_t ) apr_md4_final ( unsigned char digest [ APR_MD4_DIGESTSIZE ] , apr_md4_ctx_t * context )` |
| [`hash\apr_md4_init`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L84) | `APU_DECLARE ( apr_status_t ) apr_md4_init ( apr_md4_ctx_t * context )` |
| [`hash\apr_md4_set_xlate`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L93) | `APU_DECLARE ( apr_status_t ) apr_md4_set_xlate ( apr_md4_ctx_t * context , apr_xlate_t * xlate )` |
| [`hash\apr_md4_update`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L106) | MD4 block update operation. `APU_DECLARE ( apr_status_t ) apr_md4_update ( apr_md4_ctx_t * context , const unsigned char * input , apr_size_t inputLen )` |

#### `apr_md5.h`

| Operation | Reference and C signature |
| --- | --- |
| [`hash\apr_bcrypt_encode`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L151) | Encode a password using the bcrypt algorithm `APU_DECLARE ( apr_status_t ) apr_bcrypt_encode ( const char * pw , unsigned int count , const unsigned char * salt , apr_size_t salt_len , char * out , apr_size_t out_len )` |
| [`hash\apr_md5`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L128) | MD5 in one step `APU_DECLARE ( apr_status_t ) apr_md5 ( unsigned char digest [ APR_MD5_DIGESTSIZE ] , const void * input , apr_size_t inputLen )` |
| [`hash\apr_md5_encode`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L139) | Encode a password using an MD5 algorithm `APU_DECLARE ( apr_status_t ) apr_md5_encode ( const char * password , const char * salt , char * result , apr_size_t nbytes )` |
| [`hash\apr_md5_final`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L119) | `APU_DECLARE ( apr_status_t ) apr_md5_final ( unsigned char digest [ APR_MD5_DIGESTSIZE ] , apr_md5_ctx_t * context )` |
| [`hash\apr_md5_init`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L91) | `APU_DECLARE ( apr_status_t ) apr_md5_init ( apr_md5_ctx_t * context )` |
| [`hash\apr_md5_set_xlate`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L99) | `APU_DECLARE ( apr_status_t ) apr_md5_set_xlate ( apr_md5_ctx_t * context , apr_xlate_t * xlate )` |
| [`hash\apr_md5_update`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L109) | MD5 block update operation. `APU_DECLARE ( apr_status_t ) apr_md5_update ( apr_md5_ctx_t * context , const void * input , apr_size_t inputLen )` |
| [`hash\apr_password_validate`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L167) | Validate hashes created by APR-supported algorithms: md5, bcrypt, and sha1. hashes created by crypt are supported only on platforms that provide crypt(3), so don't rely on that function unless you know that your application will be run only on platforms that support it. `APU_DECLARE ( apr_status_t ) apr_password_validate ( const char * passwd , const char * hash )` |

#### `apr_sha1.h`

| Operation | Reference and C signature |
| --- | --- |
| [`hash\apr_sha1_base64`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L82) | Provide a means to SHA1 crypt/encode a plaintext password in a way which makes password file compatible with those commonly use in netscape web and ldap installations. `APU_DECLARE ( void ) apr_sha1_base64 ( const char * clear , int len , char * out )` |
| [`hash\apr_sha1_final`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L114) | Finish computing the SHA digest `APU_DECLARE ( void ) apr_sha1_final ( unsigned char digest [ APR_SHA1_DIGESTSIZE ] , apr_sha1_ctx_t * context )` |
| [`hash\apr_sha1_init`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L88) | Initialize the SHA digest `APU_DECLARE ( void ) apr_sha1_init ( apr_sha1_ctx_t * context )` |
| [`hash\apr_sha1_update`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L96) | Update the SHA digest `APU_DECLARE ( void ) apr_sha1_update ( apr_sha1_ctx_t * context , const char * input , unsigned int inputLen )` |
| [`hash\apr_sha1_update_binary`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L105) | Update the SHA digest with binary data `APU_DECLARE ( void ) apr_sha1_update_binary ( apr_sha1_ctx_t * context , const unsigned char * input , unsigned int inputLen )` |

#### `apr_siphash.h`

| Operation | Reference and C signature |
| --- | --- |
| [`hash\apr_siphash`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L70) | Computes SipHash-c-d, producing a 64bit (APR\_SIPHASH\_DSIZE) hash from a message and a 128bit (APR\_SIPHASH\_KSIZE) secret key. `APU_DECLARE ( apr_uint64_t ) apr_siphash ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] , unsigned int c , unsigned int d )` |
| [`hash\apr_siphash24`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L100) | Computes SipHash-2-4, producing a 64bit (APR\_SIPHASH\_DSIZE) hash from a message and a 128bit (APR\_SIPHASH\_KSIZE) secret key. `APU_DECLARE ( apr_uint64_t ) apr_siphash24 ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )` |
| [`hash\apr_siphash24_auth`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L114) | Computes SipHash-2-4, producing a 64bit (APR\_SIPHASH\_DSIZE) hash from a message and a 128bit (APR\_SIPHASH\_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC. `APU_DECLARE ( void ) apr_siphash24_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )` |
| [`hash\apr_siphash48`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L126) | Computes SipHash-4-8, producing a 64bit (APR\_SIPHASH\_DSIZE) hash from a message and a 128bit (APR\_SIPHASH\_KSIZE) secret key. `APU_DECLARE ( apr_uint64_t ) apr_siphash48 ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )` |
| [`hash\apr_siphash48_auth`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L140) | Computes SipHash-4-8, producing a 64bit (APR\_SIPHASH\_DSIZE) hash from a message and a 128bit (APR\_SIPHASH\_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC. `APU_DECLARE ( void ) apr_siphash48_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )` |
| [`hash\apr_siphash_auth`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L87) | Computes SipHash-c-d, producing a 64bit (APR\_SIPHASH\_DSIZE) hash from a message and a 128bit (APR\_SIPHASH\_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC. `APU_DECLARE ( void ) apr_siphash_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] , unsigned int c , unsigned int d )` |

<a id="library-platform-extra-sdl3"></a>
## SDL3

SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities.

[Library help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`hash\SDL_crc16`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2438) | Calculate a CRC-16 value. `extern SDL_DECLSPEC Uint16 SDLCALL SDL_crc16 ( Uint16 crc , const void * data , size_t len )` |
| [`hash\SDL_crc32`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2459) | Calculate a CRC-32 value. `extern SDL_DECLSPEC Uint32 SDLCALL SDL_crc32 ( Uint32 crc , const void * data , size_t len )` |
| [`hash\SDL_murmur3_32`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2485) | Calculate a 32-bit MurmurHash3 value for a block of data. `extern SDL_DECLSPEC Uint32 SDLCALL SDL_murmur3_32 ( const void * data , size_t len , Uint32 seed )` |

<a id="library-text-hash-extra-xxhash-modern"></a>
## xxhash_modern

Fast noncryptographic checksums provide reproducible hashes of explicit byte spans.

[Library help](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.lm3) · [Operation catalog](../../docs/core_catalog/catalog/text_hash_extra_xxhash_modern.lmx)

### Example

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
| `arg_seed` | `0` — An admitted XXH32\_hash\_t seed with numeric value zero. |

Conditions of this example:

- The one-shot function borrows input and retains no pointer or hashing state.

The example check expects: `852579327`.

[Example, result check and source references](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`hash\XXH128`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1831) | Calculates the 128-bit hash of data using XXH3. `XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH128 ( XXH_NOESCAPE const void * data , size_t len , XXH64_hash_t seed )` |
| [`hash\XXH128_canonicalFromHash`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1611) | Converts an XXH128\_hash\_t to a big endian XXH128\_canonical\_t. `XXH_PUBLIC_API void XXH128_canonicalFromHash ( XXH_NOESCAPE XXH128_canonical_t * dst , XXH128_hash_t hash )` |
| [`hash\XXH128_cmp`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1594) | `XXH_PUBLIC_API XXH_PUREF int XXH128_cmp ( XXH_NOESCAPE const void * h128_1 , XXH_NOESCAPE const void * h128_2 )` |
| [`hash\XXH128_hashFromCanonical`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1624) | Converts an XXH128\_canonical\_t to a native XXH128\_hash\_t. `XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH128_hashFromCanonical ( XXH_NOESCAPE const XXH128_canonical_t * src )` |
| [`hash\XXH128_isEqual`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1580) | Check equality of two XXH128\_hash\_t values `XXH_PUBLIC_API XXH_PUREF int XXH128_isEqual ( XXH128_hash_t h1 , XXH128_hash_t h2 )` |
| [`hash\XXH128_mix32B`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L7064) | `XXH_FORCE_INLINE XXH128_hash_t XXH128_mix32B ( XXH128_hash_t acc , const xxh_u8 * input_1 , const xxh_u8 * input_2 , const xxh_u8 * secret , XXH64_hash_t seed )` |
| [`hash\XXH32`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L644) | Calculates the 32-bit hash of input using xxHash32. `XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32 ( const void * input , size_t length , XXH32_hash_t seed )` |
| [`hash\XXH32_canonicalFromHash`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L770) | Converts an XXH32\_hash\_t to a big endian XXH32\_canonical\_t. `XXH_PUBLIC_API void XXH32_canonicalFromHash ( XXH32_canonical_t * dst , XXH32_hash_t hash )` |
| [`hash\XXH32_consumeLong`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3037) | Consumes a block of data for XXH32(). `XXH_FORCE_INLINE const xxh_u8 * XXH32_consumeLong ( xxh_u32 * XXH_RESTRICT acc , xxh_u8 const * XXH_RESTRICT input , size_t len , XXH_alignment align )` |
| [`hash\XXH32_copyState`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L688) | Copies one XXH32\_state\_t to another. `XXH_PUBLIC_API void XXH32_copyState ( XXH32_state_t * dst_state , const XXH32_state_t * src_state )` |
| [`hash\XXH32_createState`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L666) | `XXH_PUBLIC_API XXH_MALLOCF XXH32_state_t * XXH32_createState ( void )` |
| [`hash\XXH32_digest`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L747) | Returns the calculated hash value from an XXH32\_state\_t. `XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32_digest ( const XXH32_state_t * statePtr )` |
| [`hash\XXH32_endian_align`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3181) | `XXH_FORCE_INLINE XXH_PUREF xxh_u32 XXH32_endian_align ( const xxh_u8 * input , size_t len , xxh_u32 seed , XXH_alignment align )` |
| [`hash\XXH32_freeState`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L679) | `XXH_PUBLIC_API XXH_errorcode XXH32_freeState ( XXH32_state_t * statePtr )` |
| [`hash\XXH32_hashFromCanonical`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L784) | Converts an XXH32\_canonical\_t to a native XXH32\_hash\_t. `XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32_hashFromCanonical ( const XXH32_canonical_t * src )` |
| [`hash\XXH32_initAccs`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3021) | Sets up the initial accumulator state for XXH32(). `XXH_FORCE_INLINE void XXH32_initAccs ( xxh_u32 * acc , xxh_u32 seed )` |
| [`hash\XXH32_mergeAccs`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3064) | Merges the accumulator lanes together for XXH32() `XXH_FORCE_INLINE XXH_PUREF xxh_u32 XXH32_mergeAccs ( const xxh_u32 * acc )` |
| [`hash\XXH32_reset`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L706) | Resets an XXH32\_state\_t to begin a new hash. `XXH_PUBLIC_API XXH_errorcode XXH32_reset ( XXH32_state_t * statePtr , XXH32_hash_t seed )` |
| [`hash\XXH32_update`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L729) | Consumes a block of input to an XXH32\_state\_t. `XXH_PUBLIC_API XXH_errorcode XXH32_update ( XXH32_state_t * statePtr , const void * input , size_t length )` |
| [`hash\XXH3_128bits`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1398) | Calculates 128-bit unseeded variant of XXH3 of data. `XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits ( XXH_NOESCAPE const void * data , size_t len )` |
| [`hash\XXH3_128bits_digest`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1564) | Returns the calculated XXH3 128-bit hash value from an XXH3\_state\_t. `XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_digest ( XXH_NOESCAPE const XXH3_state_t * statePtr )` |
| [`hash\XXH3_128bits_internal`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L7268) | `XXH_FORCE_INLINE XXH128_hash_t XXH3_128bits_internal ( const void * input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen , XXH3_hashLong128_f f_hl128 )` |
| [`hash\XXH3_128bits_reset`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1480) | Resets an XXH3\_state\_t to begin a new hash. `XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset ( XXH_NOESCAPE XXH3_state_t * statePtr )` |
| [`hash\XXH3_128bits_reset_withSecret`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1524) | Resets an XXH3\_state\_t with secret data to begin a new hash. `XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset_withSecret ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize )` |
| [`hash\XXH3_128bits_reset_withSecretandSeed`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L2041) | Resets an XXH3\_state\_t with secret data to begin a new hash. `XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset_withSecretandSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )` |
| [`hash\XXH3_128bits_reset_withSeed`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1501) | Resets an XXH3\_state\_t with 64-bit seed to begin a new hash. `XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset_withSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH64_hash_t seed )` |
| [`hash\XXH3_128bits_update`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1547) | Consumes a block of input to an XXH3\_state\_t. `XXH_PUBLIC_API XXH_errorcode XXH3_128bits_update ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * input , size_t length )` |
| [`hash\XXH3_128bits_withSecret`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1446) | Calculates 128-bit variant of XXH3 with a custom "secret". `XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_withSecret ( XXH_NOESCAPE const void * data , size_t len , XXH_NOESCAPE const void * secret , size_t secretSize )` |
| [`hash\XXH3_128bits_withSecretandSeed`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1996) | Calculates 128-bit seeded variant of XXH3 hash of data. `XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_withSecretandSeed ( XXH_NOESCAPE const void * input , size_t length , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )` |
| [`hash\XXH3_128bits_withSeed`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1418) | Calculates 128-bit seeded variant of XXH3 hash of data. `XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_withSeed ( XXH_NOESCAPE const void * data , size_t len , XXH64_hash_t seed )` |
| [`hash\XXH3_64bits`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1149) | Calculates 64-bit unseeded variant of XXH3 hash of input. `XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits ( XXH_NOESCAPE const void * input , size_t length )` |
| [`hash\XXH3_64bits_digest`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1358) | Returns the calculated XXH3 64-bit hash value from an XXH3\_state\_t. `XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_digest ( XXH_NOESCAPE const XXH3_state_t * statePtr )` |
| [`hash\XXH3_64bits_internal`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6444) | `XXH_FORCE_INLINE XXH64_hash_t XXH3_64bits_internal ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen , XXH3_hashLong64_f f_hashLong )` |
| [`hash\XXH3_64bits_reset`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1269) | Resets an XXH3\_state\_t to begin a new hash. `XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset ( XXH_NOESCAPE XXH3_state_t * statePtr )` |
| [`hash\XXH3_64bits_reset_withSecret`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1317) | Resets an XXH3\_state\_t with secret data to begin a new hash. `XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSecret ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize )` |
| [`hash\XXH3_64bits_reset_withSecretandSeed`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L2015) | Resets an XXH3\_state\_t with secret data to begin a new hash. `XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSecretandSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )` |
| [`hash\XXH3_64bits_reset_withSeed`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1291) | Resets an XXH3\_state\_t with 64-bit seed to begin a new hash. `XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH64_hash_t seed )` |
| [`hash\XXH3_64bits_update`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1340) | Consumes a block of input to an XXH3\_state\_t. `XXH_PUBLIC_API XXH_errorcode XXH3_64bits_update ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * input , size_t length )` |
| [`hash\XXH3_64bits_withSecret`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1218) | Calculates 64-bit variant of XXH3 with a custom "secret". `XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_withSecret ( XXH_NOESCAPE const void * data , size_t len , XXH_NOESCAPE const void * secret , size_t secretSize )` |
| [`hash\XXH3_64bits_withSecretandSeed`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1977) | Calculates 64/128-bit seeded variant of XXH3 hash of data. `XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_withSecretandSeed ( XXH_NOESCAPE const void * data , size_t len , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed )` |
| [`hash\XXH3_64bits_withSeed`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1175) | Calculates 64-bit seeded variant of XXH3 hash of input. `XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_withSeed ( XXH_NOESCAPE const void * input , size_t length , XXH64_hash_t seed )` |
| [`hash\XXH3_accumulate_512_avx2`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5142) | `XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_accumulate_512_avx2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_accumulate_512_avx512`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5039) | `XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_accumulate_512_avx512 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_accumulate_512_lasx`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5822) | `XXH_FORCE_INLINE void XXH3_accumulate_512_lasx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_accumulate_512_lsx`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5758) | `XXH_FORCE_INLINE void XXH3_accumulate_512_lsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_accumulate_512_neon`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5391) | The bulk processing loop for NEON and WASM SIMD128. `XXH_FORCE_INLINE void XXH3_accumulate_512_neon ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_accumulate_512_rvv`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5894) | `XXH_FORCE_INLINE void XXH3_accumulate_512_rvv ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_accumulate_512_scalar`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6073) | Processes a 64 byte block of data using the scalar path. `XXH_FORCE_INLINE void XXH3_accumulate_512_scalar ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_accumulate_512_sse2`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5248) | `XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_accumulate_512_sse2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_accumulate_512_sve`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5648) | `XXH_FORCE_INLINE void XXH3_accumulate_512_sve ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_accumulate_512_vsx`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5578) | `XXH_FORCE_INLINE void XXH3_accumulate_512_vsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_accumulate_sve`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5688) | `XXH_FORCE_INLINE void XXH3_accumulate_sve ( xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT input , const xxh_u8 * XXH_RESTRICT secret , size_t nbStripes )` |
| [`hash\XXH3_combine16`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L7451) | `XXH_FORCE_INLINE void XXH3_combine16 ( void * dst , XXH128_hash_t h128 )` |
| [`hash\XXH3_consumeStripes`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6697) | Processes a large input for XXH3\_update() and XXH3\_digest\_long(). `XXH_FORCE_INLINE const xxh_u8 * XXH3_consumeStripes ( xxh_u64 * XXH_RESTRICT acc , size_t * XXH_RESTRICT nbStripesSoFarPtr , size_t nbStripesPerBlock , const xxh_u8 * XXH_RESTRICT input , size_t nbStripes , const xxh_u8 * XXH_RESTRICT secret , size_t secretLimit , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )` |
| [`hash\XXH3_copyState`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1248) | Copies one XXH3\_state\_t to another. `XXH_PUBLIC_API void XXH3_copyState ( XXH_NOESCAPE XXH3_state_t * dst_state , XXH_NOESCAPE const XXH3_state_t * src_state )` |
| [`hash\XXH3_createState`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1237) | `XXH_PUBLIC_API XXH_MALLOCF XXH3_state_t * XXH3_createState ( void )` |
| [`hash\XXH3_digest_long`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6840) | `XXH_FORCE_INLINE void XXH3_digest_long ( XXH64_hash_t * acc , const XXH3_state_t * state , const unsigned char * secret )` |
| [`hash\XXH3_freeState`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1238) | `XXH_PUBLIC_API XXH_errorcode XXH3_freeState ( XXH3_state_t * statePtr )` |
| [`hash\XXH3_generateSecret`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1895) | Derive a high-entropy secret from any user-defined content, named customSeed. `XXH_PUBLIC_API XXH_errorcode XXH3_generateSecret ( XXH_NOESCAPE void * secretBuffer , size_t secretSize , XXH_NOESCAPE const void * customSeed , size_t customSeedSize )` |
| [`hash\XXH3_generateSecret_fromSeed`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1935) | Generate the same secret as the \_withSeed() variants. `XXH_PUBLIC_API void XXH3_generateSecret_fromSeed ( XXH_NOESCAPE void * secretBuffer , XXH64_hash_t seed )` |
| [`hash\XXH3_hashLong_128b_default`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L7208) | `XXH_NO_INLINE XXH_PUREF XXH128_hash_t XXH3_hashLong_128b_default ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )` |
| [`hash\XXH3_hashLong_128b_internal`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L7189) | `XXH_FORCE_INLINE XXH128_hash_t XXH3_hashLong_128b_internal ( const void * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )` |
| [`hash\XXH3_hashLong_128b_withSecret`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L7225) | `XXH3_WITH_SECRET_INLINE XXH128_hash_t XXH3_hashLong_128b_withSecret ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )` |
| [`hash\XXH3_hashLong_128b_withSeed`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L7256) | `XXH_NO_INLINE XXH128_hash_t XXH3_hashLong_128b_withSeed ( const void * input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )` |
| [`hash\XXH3_hashLong_128b_withSeed_internal`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L7235) | `XXH_FORCE_INLINE XXH128_hash_t XXH3_hashLong_128b_withSeed_internal ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble , XXH3_f_initCustomSecret f_initSec )` |
| [`hash\XXH3_hashLong_64b_default`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6389) | `XXH_NO_INLINE XXH_PUREF XXH64_hash_t XXH3_hashLong_64b_default ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )` |
| [`hash\XXH3_hashLong_64b_internal`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6352) | `XXH_FORCE_INLINE XXH64_hash_t XXH3_hashLong_64b_internal ( const void * XXH_RESTRICT input , size_t len , const void * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )` |
| [`hash\XXH3_hashLong_64b_withSecret`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6375) | `XXH3_WITH_SECRET_INLINE XXH64_hash_t XXH3_hashLong_64b_withSecret ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )` |
| [`hash\XXH3_hashLong_64b_withSeed`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6431) | `XXH_NO_INLINE XXH64_hash_t XXH3_hashLong_64b_withSeed ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )` |
| [`hash\XXH3_hashLong_64b_withSeed_internal`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6408) | `XXH_FORCE_INLINE XXH64_hash_t XXH3_hashLong_64b_withSeed_internal ( const void * input , size_t len , XXH64_hash_t seed , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble , XXH3_f_initCustomSecret f_initSec )` |
| [`hash\XXH3_hashLong_internal_loop`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6272) | `XXH_FORCE_INLINE void XXH3_hashLong_internal_loop ( xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )` |
| [`hash\XXH3_initCustomSecret_avx2`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5205) | `XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_initCustomSecret_avx2 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )` |
| [`hash\XXH3_initCustomSecret_avx512`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5112) | `XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_initCustomSecret_avx512 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )` |
| [`hash\XXH3_initCustomSecret_rvv`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5969) | `XXH_FORCE_INLINE void XXH3_initCustomSecret_rvv ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )` |
| [`hash\XXH3_initCustomSecret_scalar`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6131) | `XXH_FORCE_INLINE void XXH3_initCustomSecret_scalar ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )` |
| [`hash\XXH3_initCustomSecret_sse2`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5312) | `XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_initCustomSecret_sse2 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )` |
| [`hash\XXH3_len_0to16_128b`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L7045) | `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_0to16_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )` |
| [`hash\XXH3_len_0to16_64b`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4741) | `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_0to16_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )` |
| [`hash\XXH3_len_129to240_128b`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L7120) | `XXH_NO_INLINE XXH_PUREF XXH128_hash_t XXH3_len_129to240_128b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )` |
| [`hash\XXH3_len_129to240_64b`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4876) | `XXH_NO_INLINE XXH_PUREF XXH64_hash_t XXH3_len_129to240_64b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )` |
| [`hash\XXH3_len_17to128_128b`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L7076) | `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_17to128_128b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )` |
| [`hash\XXH3_len_17to128_64b`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4840) | `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_17to128_64b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )` |
| [`hash\XXH3_len_1to3_128b`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6914) | `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_1to3_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )` |
| [`hash\XXH3_len_1to3_64b`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4686) | `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_1to3_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )` |
| [`hash\XXH3_len_4to8_128b`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6943) | `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_4to8_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )` |
| [`hash\XXH3_len_4to8_64b`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4708) | `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_4to8_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )` |
| [`hash\XXH3_len_9to16_128b`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6970) | `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_9to16_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )` |
| [`hash\XXH3_len_9to16_64b`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4724) | `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_9to16_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )` |
| [`hash\XXH3_mix16B`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4806) | `XXH_FORCE_INLINE xxh_u64 XXH3_mix16B ( const xxh_u8 * XXH_RESTRICT input , const xxh_u8 * XXH_RESTRICT secret , xxh_u64 seed64 )` |
| [`hash\XXH3_mix2Accs`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6305) | `XXH_FORCE_INLINE xxh_u64 XXH3_mix2Accs ( const xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT secret )` |
| [`hash\XXH3_scalarRound`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5359) | `XXH_FORCE_INLINE void XXH3_scalarRound ( void * XXH_RESTRICT acc , void const * XXH_RESTRICT input , void const * XXH_RESTRICT secret , size_t lane )` |
| [`hash\XXH3_scalarScrambleRound`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5363) | `XXH_FORCE_INLINE void XXH3_scalarScrambleRound ( void * XXH_RESTRICT acc , void const * XXH_RESTRICT secret , size_t lane )` |
| [`hash\XXH3_scrambleAcc_avx2`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5177) | `XXH_FORCE_INLINE XXH_TARGET_AVX2 XXH3_ACCUMULATE_TEMPLATE ( avx2 ) XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_scrambleAcc_avx2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_scrambleAcc_avx512`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5089) | `XXH_FORCE_INLINE XXH_TARGET_AVX512 XXH3_ACCUMULATE_TEMPLATE ( avx512 ) XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_scrambleAcc_avx512 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_scrambleAcc_lasx`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5856) | `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lasx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_lasx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_scrambleAcc_lsx`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5792) | `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lsx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_lsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_scrambleAcc_neon`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5519) | `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( neon ) XXH_FORCE_INLINE void XXH3_scrambleAcc_neon ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_scrambleAcc_rvv`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5939) | `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( rvv ) XXH_FORCE_INLINE void XXH3_scrambleAcc_rvv ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_scrambleAcc_scalar`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6122) | Scrambles the accumulators after a large chunk has been read `XXH_FORCE_INLINE void XXH3_scrambleAcc_scalar ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_scrambleAcc_sse2`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5284) | `XXH_FORCE_INLINE XXH_TARGET_SSE2 XXH3_ACCUMULATE_TEMPLATE ( sse2 ) XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_scrambleAcc_sse2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_scrambleAcc_vsx`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L5614) | `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( vsx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_vsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )` |
| [`hash\XXH3_update`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6742) | `XXH_FORCE_INLINE XXH_errorcode XXH3_update ( XXH3_state_t * XXH_RESTRICT const state , const xxh_u8 * XXH_RESTRICT input , size_t len , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )` |
| [`hash\XXH3_update_regular`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6825) | `XXH_NO_INLINE XXH_errorcode XXH3_update_regular ( XXH_NOESCAPE XXH3_state_t * state , XXH_NOESCAPE const void * input , size_t len )` |
| [`hash\XXH64`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L909) | Calculates the 64-bit hash of input using xxHash64. `XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64 ( XXH_NOESCAPE const void * input , size_t length , XXH64_hash_t seed )` |
| [`hash\XXH64_canonicalFromHash`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1033) | Converts an XXH64\_hash\_t to a big endian XXH64\_canonical\_t. `XXH_PUBLIC_API void XXH64_canonicalFromHash ( XXH_NOESCAPE XXH64_canonical_t * dst , XXH64_hash_t hash )` |
| [`hash\XXH64_consumeLong`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3564) | Consumes a block of data for XXH64(). `XXH_FORCE_INLINE const xxh_u8 * XXH64_consumeLong ( xxh_u64 * XXH_RESTRICT acc , xxh_u8 const * XXH_RESTRICT input , size_t len , XXH_alignment align )` |
| [`hash\XXH64_copyState`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L954) | Copies one XXH64\_state\_t to another. `XXH_PUBLIC_API void XXH64_copyState ( XXH_NOESCAPE XXH64_state_t * dst_state , const XXH64_state_t * src_state )` |
| [`hash\XXH64_createState`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L931) | `XXH_PUBLIC_API XXH_MALLOCF XXH64_state_t * XXH64_createState ( void )` |
| [`hash\XXH64_digest`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1013) | Returns the calculated hash value from an XXH64\_state\_t. `XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64_digest ( XXH_NOESCAPE const XXH64_state_t * statePtr )` |
| [`hash\XXH64_endian_align`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3682) | The implementation for XXH64(). `XXH_FORCE_INLINE XXH_PUREF xxh_u64 XXH64_endian_align ( const xxh_u8 * input , size_t len , xxh_u64 seed , XXH_alignment align )` |
| [`hash\XXH64_finalize`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3638) | Processes the last 0-31 bytes of ptr. `XXH_STATIC XXH_PUREF xxh_u64 XXH64_finalize ( xxh_u64 hash , const xxh_u8 * ptr , size_t len , XXH_alignment align )` |
| [`hash\XXH64_freeState`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L944) | `XXH_PUBLIC_API XXH_errorcode XXH64_freeState ( XXH64_state_t * statePtr )` |
| [`hash\XXH64_hashFromCanonical`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L1047) | Converts an XXH64\_canonical\_t to a native XXH64\_hash\_t. `XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64_hashFromCanonical ( XXH_NOESCAPE const XXH64_canonical_t * src )` |
| [`hash\XXH64_initAccs`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3548) | Sets up the initial accumulator state for XXH64(). `XXH_FORCE_INLINE void XXH64_initAccs ( xxh_u64 * acc , xxh_u64 seed )` |
| [`hash\XXH64_mergeAccs`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3600) | Merges the accumulator lanes together for XXH64() `XXH_FORCE_INLINE XXH_PUREF xxh_u64 XXH64_mergeAccs ( const xxh_u64 * acc )` |
| [`hash\XXH64_reset`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L972) | Resets an XXH64\_state\_t to begin a new hash. `XXH_PUBLIC_API XXH_errorcode XXH64_reset ( XXH_NOESCAPE XXH64_state_t * statePtr , XXH64_hash_t seed )` |
| [`hash\XXH64_update`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L995) | Consumes a block of input to an XXH64\_state\_t. `XXH_PUBLIC_API XXH_errorcode XXH64_update ( XXH_NOESCAPE XXH64_state_t * statePtr , XXH_NOESCAPE const void * input , size_t length )` |
| [`hash\XXH_mult32to64`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4450) | Calculates a 32-bit to 64-bit long multiply. `XXH_FORCE_INLINE xxh_u64 XXH_mult32to64 ( xxh_u64 x , xxh_u64 y )` |
| [`hash\XXH_mult32to64_add64`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6027) | `XXH_FORCE_INLINE xxh_u64 XXH_mult32to64_add64 ( xxh_u64 lhs , xxh_u64 rhs , xxh_u64 acc )` |
| [`hash\XXH_readBE32`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L2871) | `XXH_FORCE_INLINE xxh_u32 XXH_readBE32 ( const void * memPtr )` |
| [`hash\XXH_readBE64`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3436) | `XXH_FORCE_INLINE xxh_u64 XXH_readBE64 ( const void * memPtr )` |
| [`hash\XXH_readLE32`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L2862) | `XXH_FORCE_INLINE xxh_u32 XXH_readLE32 ( const void * memPtr )` |
| [`hash\XXH_readLE32_align`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L2893) | `XXH_FORCE_INLINE xxh_u32 XXH_readLE32_align ( const void * ptr , XXH_alignment align )` |
| [`hash\XXH_readLE64`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3423) | `XXH_FORCE_INLINE xxh_u64 XXH_readLE64 ( const void * memPtr )` |
| [`hash\XXH_readLE64_align`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3462) | `XXH_FORCE_INLINE xxh_u64 XXH_readLE64_align ( const void * ptr , XXH_alignment align )` |
| [`hash\XXH_vec_loadu`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4321) | Performs an unaligned vector load and byte swaps it on big endian. `XXH_FORCE_INLINE xxh_u64x2 XXH_vec_loadu ( const void * ptr )` |
| [`hash\XXH_vec_mule`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4355) | `XXH_FORCE_INLINE xxh_u64x2 XXH_vec_mule ( xxh_u32x4 a , xxh_u32x4 b )` |
| [`hash\XXH_vec_mulo`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4349) | `XXH_FORCE_INLINE xxh_u64x2 XXH_vec_mulo ( xxh_u32x4 a , xxh_u32x4 b )` |
| [`hash\XXH_vec_revb`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4309) | A polyfill for POWER9's vec\_revb(). `XXH_FORCE_INLINE xxh_u64x2 XXH_vec_revb ( xxh_u64x2 val )` |
| [`hash\XXH_versionNumber`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L563) | Obtains the xxHash version. `XXH_PUBLIC_API XXH_CONSTF unsigned XXH_versionNumber ( void )` |
| [`hash\XXH_vld1q_u64`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4148) | `XXH_FORCE_INLINE uint64x2_t XXH_vld1q_u64 ( void const * ptr )` |
| [`hash\XXH_vmlal_high_u32`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4176) | `XXH_FORCE_INLINE uint64x2_t XXH_vmlal_high_u32 ( uint64x2_t acc , uint32x4_t lhs , uint32x4_t rhs )` |
| [`hash\XXH_vmlal_low_u32`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4169) | `XXH_FORCE_INLINE uint64x2_t XXH_vmlal_low_u32 ( uint64x2_t acc , uint32x4_t lhs , uint32x4_t rhs )` |
| [`hash\XXH_writeLE64`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4987) | `XXH_FORCE_INLINE void XXH_writeLE64 ( void * dst , xxh_u64 v64 )` |
| [`hash\XXH_xorshift64`](../../third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4618) | Seems to produce slightly better code on GCC for some reason. `XXH_FORCE_INLINE XXH_CONSTF xxh_u64 XXH_xorshift64 ( xxh_u64 v64 , int shift )` |

[All operator groups](../operators.en.md)
