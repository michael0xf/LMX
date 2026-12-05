# Text search

Text search — the Apache APR-util and libdivsufsort libraries.

[All operator groups](../operators.en.md)

Group: `text\search`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| libdivsufsort | [Help](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.lm3) | Suffix-array construction and search expose exact index arrays for byte strings. |

## Contents

- [Search pattern preparation](#purpose-patterns)
- [Match searching](#purpose-search)
- [Results and resources](#purpose-resources)

<a id="purpose-patterns"></a>
## Search pattern preparation

Repeated searches can reuse a precompiled pattern. APR stores the prepared representation in a supplied pool and applies it to different input ranges.

- `text\search\apr_strmatch_precompile` — Precompile a pattern for matching using the Boyer-Moore-Horspool algorithm

<a id="purpose-search"></a>
## Match searching

Suffix-array searching uses a prebuilt index of the source string. Results identify the matching range in that index; APR's simpler matching operates directly on a text range.

- `text\search\apr_strmatch` — Search for a precompiled pattern within a string
- `text\search\sa_search` — Search for the pattern P in the string T.
- `text\search\sa_search64` — Search for the pattern P in the string T.
- `text\search\sa_simplesearch` — Search for the character c in the string T.
- `text\search\sa_simplesearch64` — Search for the character c in the string T.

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

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx#L71) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_libdivsufsort.help.lmx#L93)

<a id="purpose-resources"></a>
## Results and resources

A suffix array orders suffix starting positions. The Burrows–Wheeler transform and its inverse use related indexes; 64 variants support 64-bit positions.

- `text\search\bw_transform` — Constructs the burrows-wheeler transformed string of a given string and suffix array.
- `text\search\bw_transform64` — Constructs the burrows-wheeler transformed string of a given string and suffix array.
- `text\search\divbwt` — Constructs the burrows-wheeler transformed string of a given string.
- `text\search\divbwt64` — Constructs the burrows-wheeler transformed string of a given string.
- `text\search\divsufsort` — Constructs the suffix array of a given string.
- `text\search\divsufsort64` — Constructs the suffix array of a given string.
- `text\search\divsufsort64_version`
- `text\search\divsufsort_version`
- `text\search\inverse_bw_transform` — Inverse BW-transforms a given BWTed string.
- `text\search\inverse_bw_transform64` — Inverse BW-transforms a given BWTed string.
- `text\search\sufcheck` — Checks the correctness of a given suffix array.
- `text\search\sufcheck64` — Checks the correctness of a given suffix array.

[All operator groups](../operators.en.md)
