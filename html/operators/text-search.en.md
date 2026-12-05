# Text search

Text search — the Apache APR-util and libdivsufsort libraries.

[All operator groups](../operators.en.md)

Group: `text\search`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| libdivsufsort | [Help](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3) | [Catalog](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx) |

## Contents

- [Search pattern preparation](#purpose-patterns)
- [Match searching](#purpose-search)
- [Results and resources](#purpose-resources)

<a id="purpose-patterns"></a>
## Search pattern preparation

- [`text\search\apr_strmatch_precompile`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L424) — Precompile a pattern for matching using the Boyer-Moore-Horspool algorithm

<a id="purpose-search"></a>
## Match searching

- [`text\search\apr_strmatch`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L422) — Search for a precompiled pattern within a string
- [`text\search\sa_search`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L51) — Search for the pattern P in the string T.
- [`text\search\sa_search64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L52) — Search for the pattern P in the string T.
- [`text\search\sa_simplesearch`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L53) — Search for the character c in the string T.
- [`text\search\sa_simplesearch64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L54) — Search for the character c in the string T.

<a id="example-capi_c8c7c525f1a33517"></a>
### Example: `text\search\sa_search`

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
| `arg_SA` | A readable native saidx_t array [5,3,1,0,4,2], the suffix array of banana. |
| `arg_SAsize` | `6` — Suffix-array entry count. |
| `arg_left` | A writable native saidx_t output slot for the left search boundary. |

Conditions of this example:

- Use the 32-bit index API and the same byte ordering used to construct this suffix array; lengths exclude terminators.
- Text, pattern and suffix array are borrowed; the left output remains caller-owned.

The example check expects: `2`.

[Example and result check](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx)

<a id="purpose-resources"></a>
## Results and resources

- [`text\search\bw_transform`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L41) — Constructs the burrows-wheeler transformed string of a given string and suffix array.
- [`text\search\bw_transform64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L42) — Constructs the burrows-wheeler transformed string of a given string and suffix array.
- [`text\search\divbwt`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L43) — Constructs the burrows-wheeler transformed string of a given string.
- [`text\search\divbwt64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L44) — Constructs the burrows-wheeler transformed string of a given string.
- [`text\search\divsufsort`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L45) — Constructs the suffix array of a given string.
- [`text\search\divsufsort64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L46) — Constructs the suffix array of a given string.
- [`text\search\divsufsort64_version`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L47)
- [`text\search\divsufsort_version`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L48)
- [`text\search\inverse_bw_transform`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L49) — Inverse BW-transforms a given BWTed string.
- [`text\search\inverse_bw_transform64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L50) — Inverse BW-transforms a given BWTed string.
- [`text\search\sufcheck`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L55) — Checks the correctness of a given suffix array.
- [`text\search\sufcheck64`](../../docs/core_catalog/catalog/text_hash_extra_libdivsufsort.lmx#L56) — Checks the correctness of a given suffix array.

[All operator groups](../operators.en.md)
