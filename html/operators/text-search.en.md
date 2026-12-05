# Text search

[All operator groups](../operators.en.md)

Group: `text\search`.

## Libraries

- [APR-util](#library-platform-extra-apr-util)
- [libdivsufsort](#library-text-hash-extra-libdivsufsort)

<a id="library-platform-extra-apr-util"></a>
## APR-util

Companion utilities for APR include Base64 encoding with explicit destination sizing.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`text\search\apr_strmatch`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L61) | Search for a precompiled pattern within a string `APU_DECLARE ( const char * ) apr_strmatch ( const apr_strmatch_pattern * pattern , const char * s , apr_size_t slen )` |
| [`text\search\apr_strmatch_precompile`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L74) | Precompile a pattern for matching using the Boyer-Moore-Horspool algorithm `APU_DECLARE ( const apr_strmatch_pattern * ) apr_strmatch_precompile ( apr_pool_t * p , const char * s , int case_sensitive )` |

<a id="library-text-hash-extra-libdivsufsort"></a>
## libdivsufsort

Suffix-array construction and search expose exact index arrays for byte strings.

[Library help](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3) · [Operation catalog](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx)

### Example

Search for ana in banana using its suffix array and find two occurrences.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_libdivsufsort\capi_c8c7c525f1a33517(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_T` | A readable six-byte text buffer containing banana. |
| `arg_Tsize` | `6` — Text byte count. |
| `arg_P` | A readable three-byte pattern containing ana. |
| `arg_Psize` | `3` — Pattern byte count. |
| `arg_SA` | A readable native saidx\_t array \[5,3,1,0,4,2\], the suffix array of banana. |
| `arg_SAsize` | `6` — Suffix-array entry count. |
| `arg_left` | A writable native saidx\_t output slot for the left search boundary. |

Conditions of this example:

- Use the 32-bit index API and the same byte ordering used to construct this suffix array; lengths exclude terminators.
- Text, pattern and suffix array are borrowed; the left output remains caller-owned.

The example check expects: `2`.

[Example, result check and source references](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `divsufsort.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\search\bw_transform`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L112) | Constructs the burrows-wheeler transformed string of a given string and suffix array. `DIVSUFSORT_API saint_t bw_transform ( const sauchar_t * T , sauchar_t * U , saidx_t * SA , saidx_t n , saidx_t * idx )` |
| [`text\search\divbwt`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L90) | Constructs the burrows-wheeler transformed string of a given string. `DIVSUFSORT_API saidx_t divbwt ( const sauchar_t * T , sauchar_t * U , saidx_t * A , saidx_t n )` |
| [`text\search\divsufsort`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L78) | Constructs the suffix array of a given string. `DIVSUFSORT_API saint_t divsufsort ( const sauchar_t * T , saidx_t * SA , saidx_t n )` |
| [`text\search\divsufsort_version`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L98) | `DIVSUFSORT_API const char * divsufsort_version ( void )` |
| [`text\search\inverse_bw_transform`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L127) | Inverse BW-transforms a given BWTed string. `DIVSUFSORT_API saint_t inverse_bw_transform ( const sauchar_t * T , sauchar_t * U , saidx_t * A , saidx_t n , saidx_t idx )` |
| [`text\search\sa_search`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L156) | Search for the pattern P in the string T. `DIVSUFSORT_API saidx_t sa_search ( const sauchar_t * T , saidx_t Tsize , const sauchar_t * P , saidx_t Psize , const saidx_t * SA , saidx_t SAsize , saidx_t * left )` |
| [`text\search\sa_simplesearch`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L173) | Search for the character c in the string T. `DIVSUFSORT_API saidx_t sa_simplesearch ( const sauchar_t * T , saidx_t Tsize , const saidx_t * SA , saidx_t SAsize , saint_t c , saidx_t * left )` |
| [`text\search\sufcheck`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort.h#L141) | Checks the correctness of a given suffix array. `DIVSUFSORT_API saint_t sufcheck ( const sauchar_t * T , const saidx_t * SA , saidx_t n , saint_t verbose )` |

#### `divsufsort64.h`

| Operation | Reference and C signature |
| --- | --- |
| [`text\search\bw_transform64`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L112) | Constructs the burrows-wheeler transformed string of a given string and suffix array. `DIVSUFSORT_API saint_t bw_transform64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * SA , saidx64_t n , saidx64_t * idx )` |
| [`text\search\divbwt64`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L90) | Constructs the burrows-wheeler transformed string of a given string. `DIVSUFSORT_API saidx64_t divbwt64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * A , saidx64_t n )` |
| [`text\search\divsufsort64`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L78) | Constructs the suffix array of a given string. `DIVSUFSORT_API saint_t divsufsort64 ( const sauchar_t * T , saidx64_t * SA , saidx64_t n )` |
| [`text\search\divsufsort64_version`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L98) | `DIVSUFSORT_API const char * divsufsort64_version ( void )` |
| [`text\search\inverse_bw_transform64`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L127) | Inverse BW-transforms a given BWTed string. `DIVSUFSORT_API saint_t inverse_bw_transform64 ( const sauchar_t * T , sauchar_t * U , saidx64_t * A , saidx64_t n , saidx64_t idx )` |
| [`text\search\sa_search64`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L156) | Search for the pattern P in the string T. `DIVSUFSORT_API saidx64_t sa_search64 ( const sauchar_t * T , saidx64_t Tsize , const sauchar_t * P , saidx64_t Psize , const saidx64_t * SA , saidx64_t SAsize , saidx64_t * left )` |
| [`text\search\sa_simplesearch64`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L173) | Search for the character c in the string T. `DIVSUFSORT_API saidx64_t sa_simplesearch64 ( const sauchar_t * T , saidx64_t Tsize , const saidx64_t * SA , saidx64_t SAsize , saint_t c , saidx64_t * left )` |
| [`text\search\sufcheck64`](../../third_party/lmx_c99_compact/extensions/text_hash_extra/include/divsufsort64.h#L141) | Checks the correctness of a given suffix array. `DIVSUFSORT_API saint_t sufcheck64 ( const sauchar_t * T , const saidx64_t * SA , saidx64_t n , saint_t verbose )` |

[All operator groups](../operators.en.md)
