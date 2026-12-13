# archives:zstd — method reference

Pinned source version: `v1.6.0`. License: BSD-3-Clause.

<a id="example"></a>
## LMX example · `ZSTD_versionNumber`

Check for Zstandard 1.6.0 or later. The version number combines the major part times 10,000, the minor part times 100 and the patch number.

```lm2
HasZstd16:
    return: int
    run:
        uint: version := archive\zstd\versionNumber()
        return: version >= 10600
```

Version 1.6.0 gives 10600. A single numeric comparison covers all three parts.

[`ZSTD_versionNumber`](#method-capi_4ff949c990ba23b6)

## Practical examples

- [Read the decoded size from a Zstandard frame](#scenario-zstd-frame-size)
- [Reuse one context for different messages](#scenario-zstd-reuse-context)

## Function examples

[`ZDICT_getDictHeaderSize`](#worked-capi_6db03808d7ca41c3) · [`ZSTD_DStreamInSize`](#worked-capi_4d8d9157edf28331) · [`ZSTD_findFrameCompressedSize`](#worked-capi_aa79a7c76921c349) · [`ZSTD_frameHeaderSize`](#worked-capi_d0600b77263e088d)

[`ZSTD_sizeof_CDict`](#worked-capi_8fe3f13389cb8466)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_cef05ddcb09d3baa"></a>
## `ZDICT_addEntropyTablesFromBuffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictContentSize` | `size_t` | Byte length of the existing raw dictionary content before entropy tables are added. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const: @` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const: @size_t` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |

```c
ZDICT_DEPRECATED ( "use ZDICT_finalizeDictionary() instead" ) ZDICTLIB_STATIC_API size_t ZDICT_addEntropyTablesFromBuffer ( void * dictBuffer , size_t dictContentSize , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples )
```

**Native result:** `ZDICT_DEPRECATED ( "use ZDICT_finalizeDictionary() instead" ) size_t`.

**Call form `ZDICT_addEntropyTablesFromBuffer`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:53853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53853)

Source: [zdict.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-474) · [LMX description: archives_zstd.lmx:57](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-57)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:474 (zstd: ZDICT_addEntropyTablesFromBuffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-474) · [LMX description: archives_zstd.lmx:57](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-57)


<a id="method-capi_b18c051e098d0327"></a>
## `ZDICT_finalizeDictionary`

Given a custom content as a basis for dictionary, and a set of samples, finalize dictionary by adding headers and statistics according to the zstd dictionary format.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dstDictBuffer` | `@` | Destination for the completed Zstandard dictionary, including its header and entropy tables. † |
| `maxDictSize` | `size_t` | Maximum number of dictionary bytes that fit in dstDictBuffer. † |
| `dictContent` | `const: @` | Raw dictionary content to combine with learned entropy tables. † |
| `dictContentSize` | `size_t` | Length or extent of the data referenced by `dictContent`. † |
| `samplesBuffer` | `const: @` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const: @size_t` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |
| `parameters` | `ZDICT_params_t` | Dictionary finalization settings including compression level, notification level, and optional dictionary ID. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_API size_t ZDICT_finalizeDictionary ( void * dstDictBuffer , size_t maxDictSize , const void * dictContent , size_t dictContentSize , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_params_t parameters )
```

**Native result:** `size_t`.

**Call shape [`ZDICT_finalizeDictionary`](../archive.lm2#L16014):**

```lm2
archive\zstd\ZDICT_finalizeDictionary(input_dstDictBuffer input_maxDictSize input_dictContent input_dictContentSize input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

<details>
<summary>Details from the library documentation</summary>

Samples must be stored concatenated in a flat buffer `samplesBuffer`,
supplied with an array of sizes `samplesSizes`, providing the size of each
sample in order. The samples are used to construct the statistics, so they
should be representative of what you will compress with this dictionary.

The compression level can be set in `parameters`. You should pass the
compression level you expect to use in production. The statistics for each
compression level differ, so tuning the dictionary for the compression level
can help quite a bit.

You can set an explicit dictionary ID in `parameters`, or allow us to pick
a random dictionary ID for you, but we can't guarantee no collisions.

The dstDictBuffer and the dictContent may overlap, and the content will be
appended to the end of the header. If the header + the content doesn't fit in
maxDictSize the beginning of the content is truncated to make room, since it
is presumed that the most profitable content is at the end of the dictionary,
since that is the cheapest to reference.

`maxDictSize` must be >= max(dictContentSize, ZDICT_DICTSIZE_MIN).

</details>

**C implementation:** [zstd.c:53586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53586)

Source: [zdict.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-227) · [LMX adapter: archive.lm2:15990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15990) · [zdict.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-262) · [LMX adapter: archive.lm2:15990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15990)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:262 (zstd: ZDICT_finalizeDictionary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-262) · [LMX adapter: archive.lm2:15990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15990)


<a id="method-capi_6db03808d7ca41c3"></a>
## `ZDICT_getDictHeaderSize`

returns dict header size; returns a ZSTD error code on failure

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_API size_t ZDICT_getDictHeaderSize ( const void * dictBuffer , size_t dictSize )
```

**Native result:** `size_t`.

**Call shape [`ZDICT_getDictHeaderSize`](../archive.lm2#L14483):**

```lm2
archive\zstd\ZDICT_getDictHeaderSize(input_dictBuffer input_dictSize)
```

<a id="worked-capi_6db03808d7ca41c3"></a>
**LMX example · `ZDICT_getDictHeaderSize`**

A Zstandard dictionary stores a header before its content. Compute the length of the data after that header.

```lm2
size_t: headerBytes := archive\zstd\ZDICT_getDictHeaderSize(dictionary dictionaryBytes)
uint: failed := archive\zstd\ZDICT_isError(headerBytes)
if: failed = 0
    size_t: contentBytes := dictionaryBytes - headerBytes
```

Subtract the header length only after checking the result. For example, a 4,096-byte dictionary with a 128-byte header has 3,968 bytes left.

**C implementation:** [zstd.c:52833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52833)

Source: [zdict.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-270) · [LMX adapter: archive.lm2:14475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14475)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:270 (zstd: ZDICT_getDictHeaderSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-270) · [LMX adapter: archive.lm2:14475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14475)


<a id="method-capi_04d3c199196dab74"></a>
## `ZDICT_getDictID`

< extracts dictID; @return zero if error (not a valid dictionary)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |

**LMX result type:** `uint`.

```c
ZDICTLIB_API unsigned ZDICT_getDictID ( const void * dictBuffer , size_t dictSize )
```

**Native result:** `unsigned`.

**Call shape [`ZDICT_getDictID`](../archive.lm2#L14495):**

```lm2
archive\zstd\ZDICT_getDictID(input_dictBuffer input_dictSize)
```

**C implementation:** [zstd.c:52826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52826)

Source: [zdict.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-269) · [LMX adapter: archive.lm2:14487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14487)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:269 (zstd: ZDICT_getDictID)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-269) · [LMX adapter: archive.lm2:14487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14487)


<a id="method-capi_9a6a17c6da99e008"></a>
## `ZDICT_getErrorName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `errorCode` | `size_t` | Library operation result that may encode an error instead of a successful size. † |

**LMX result type:** `const: @char`.

```c
ZDICTLIB_API const char * ZDICT_getErrorName ( size_t errorCode )
```

**Native result:** `const char *`.

**Call shape [`ZDICT_getErrorName`](../archive.lm2#L16542):**

```lm2
archive\zstd\ZDICT_getErrorName(input_errorCode)
```

**C implementation:** [zstd.c:52824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52824)

Source: [zdict.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-272) · [LMX adapter: archive.lm2:16537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16537)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:272 (zstd: ZDICT_getErrorName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-272) · [LMX adapter: archive.lm2:16537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16537)


<a id="method-capi_b3a9cb40516483b6"></a>
## `ZDICT_isError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `errorCode` | `size_t` | Library operation result that may encode an error instead of a successful size. † |

**LMX result type:** `uint`.

```c
ZDICTLIB_API unsigned ZDICT_isError ( size_t errorCode )
```

**Native result:** `unsigned`.

**Call shape [`ZDICT_isError`](../archive.lm2#L16551):**

```lm2
archive\zstd\ZDICT_isError(input_errorCode)
```

**C implementation:** [zstd.c:52822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52822)

Source: [zdict.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-271) · [LMX adapter: archive.lm2:16546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16546)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:271 (zstd: ZDICT_isError)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-271) · [LMX adapter: archive.lm2:16546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16546)


<a id="method-capi_94bd8f06bee54e81"></a>
## `ZDICT_optimizeTrainFromBuffer_cover`

The same requirements as above hold for all the parameters except `parameters`. This function tries many parameter combinations and picks the best parameters. `*parameters` is filled with the best parameters found, dictionary constructed with those parameters is stored in `dictBuffer`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const: @` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const: @size_t` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |
| `parameters` | `@ZDICT_cover_params_t` | Training search parameters on entry; receives the parameters of the selected best dictionary. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_optimizeTrainFromBuffer_cover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_cover_params_t * parameters )
```

**Native result:** `size_t`.

**Call shape [`ZDICT_optimizeTrainFromBuffer_cover`](../archive.lm2#L15889):**

```lm2
archive\zstd\ZDICT_optimizeTrainFromBuffer_cover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

<details>
<summary>Details from the library documentation</summary>

All of the parameters d, k, steps are optional.
If d is non-zero then we don't check multiple values of d, otherwise we check d = {6, 8}.
if steps is zero it defaults to its default value.
If k is non-zero then we don't check multiple values of k, otherwise we check steps values in [50, 2000].

</details>

**C implementation:** [zstd.c:49839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-49839)

Source: [zdict.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-357) · [LMX adapter: archive.lm2:15869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15869) · [zdict.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-374) · [LMX adapter: archive.lm2:15869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15869)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:374 (zstd: ZDICT_optimizeTrainFromBuffer_cover)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-374) · [LMX adapter: archive.lm2:15869](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15869)


<a id="method-capi_a95b7bf003875787"></a>
## `ZDICT_optimizeTrainFromBuffer_fastCover`

The same requirements as above hold for all the parameters except `parameters`. This function tries many parameter combinations (specifically, k and d combinations) and picks the best parameters. `*parameters` is filled with the best parameters found, dictionary constructed with those parameters is stored in `dictBuffer`. All of the parameters d, k, steps, f, and accel are optional.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const: @` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const: @size_t` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |
| `parameters` | `@ZDICT_fastCover_params_t` | Training search parameters on entry; receives the parameters of the selected best dictionary. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_optimizeTrainFromBuffer_fastCover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_fastCover_params_t * parameters )
```

**Native result:** `size_t`.

**Call shape [`ZDICT_optimizeTrainFromBuffer_fastCover`](../archive.lm2#L15915):**

```lm2
archive\zstd\ZDICT_optimizeTrainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

<details>
<summary>Details from the library documentation</summary>

The same requirements as above hold for all the parameters except `parameters`. This function tries many parameter combinations (specifically, k and d combinations) and picks the best parameters. `*parameters` is filled with the best parameters found, dictionary constructed with those parameters is stored in `dictBuffer`. All of the parameters d, k, steps, f, and accel are optional.

If d is non-zero then we don't check multiple values of d, otherwise we check d = {6, 8}. if steps is zero it defaults to its default value. If k is non-zero then we don't check multiple values of k, otherwise we check steps values in [50, 2000]. If f is zero, default value of 20 is used.

If accel is zero, default value of 1 is used.

</details>

**C implementation:** [zstd.c:52573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52573)

Source: [zdict.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-400) · [LMX adapter: archive.lm2:15894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15894) · [zdict.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-418) · [LMX adapter: archive.lm2:15894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15894)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:418 (zstd: ZDICT_optimizeTrainFromBuffer_fastCover)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-418) · [LMX adapter: archive.lm2:15894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15894)


<a id="method-capi_6b3f975322b406cf"></a>
## `ZDICT_trainFromBuffer`

Train a dictionary from an array of samples. Redirect towards ZDICT_optimizeTrainFromBuffer_fastCover() single-threaded, with d=8, steps=4, f=20, and accel=1. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const: @` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const: @size_t` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_API size_t ZDICT_trainFromBuffer ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples )
```

**Native result:** `size_t`.

**Call shape [`ZDICT_trainFromBuffer`](../archive.lm2#L15788):**

```lm2
archive\zstd\ZDICT_trainFromBuffer(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples)
```

**C implementation:** [zstd.c:53835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53835)

Source: [zdict.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-190) · [LMX adapter: archive.lm2:15770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15770) · [zdict.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-210) · [LMX adapter: archive.lm2:15770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15770)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:210 (zstd: ZDICT_trainFromBuffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-210) · [LMX adapter: archive.lm2:15770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15770)


<a id="method-capi_ea0c70926df0a9f3"></a>
## `ZDICT_trainFromBuffer_cover`

Train a dictionary from an array of samples using the COVER algorithm. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const: @` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const: @size_t` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |
| `parameters` | `ZDICT_cover_params_t` | Selected dictionary-training algorithm settings, including its search/segment choices and dictionary finalization parameters. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_cover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_cover_params_t parameters )
```

**Native result:** `size_t`.

**Call shape [`ZDICT_trainFromBuffer_cover`](../archive.lm2#L15813):**

```lm2
archive\zstd\ZDICT_trainFromBuffer_cover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

**C implementation:** [zstd.c:49452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-49452)

Source: [zdict.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-338) · [LMX adapter: archive.lm2:15793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15793) · [zdict.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-352) · [LMX adapter: archive.lm2:15793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15793)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:352 (zstd: ZDICT_trainFromBuffer_cover)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-352) · [LMX adapter: archive.lm2:15793](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15793)


<a id="method-capi_adcd988bc86cb263"></a>
## `ZDICT_trainFromBuffer_fastCover`

Train a dictionary from an array of samples using a modified version of COVER algorithm. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. d and k are required. All other parameters are optional, will use default values if not provided The resulting dictionary will be saved into `dictBuffer`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const: @` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const: @size_t` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |
| `parameters` | `ZDICT_fastCover_params_t` | Selected dictionary-training algorithm settings, including its search/segment choices and dictionary finalization parameters. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_fastCover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_fastCover_params_t parameters )
```

**Native result:** `size_t`.

**Call shape [`ZDICT_trainFromBuffer_fastCover`](../archive.lm2#L15838):**

```lm2
archive\zstd\ZDICT_trainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

**C implementation:** [zstd.c:52505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52505)

Source: [zdict.h:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-379) · [LMX adapter: archive.lm2:15818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15818) · [zdict.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-395) · [LMX adapter: archive.lm2:15818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15818)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:395 (zstd: ZDICT_trainFromBuffer_fastCover)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-395) · [LMX adapter: archive.lm2:15818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15818)


<a id="method-capi_6252951d0241d27c"></a>
## `ZDICT_trainFromBuffer_legacy`

Train a dictionary from an array of samples. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`. `parameters` is optional and can be provided with values set to 0 to mean "default".

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const: @` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const: @size_t` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |
| `parameters` | `ZDICT_legacy_params_t` | Selected dictionary-training algorithm settings, including its search/segment choices and dictionary finalization parameters. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_legacy ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_legacy_params_t parameters )
```

**Native result:** `size_t`.

**Call shape [`ZDICT_trainFromBuffer_legacy`](../archive.lm2#L15864):**

```lm2
archive\zstd\ZDICT_trainFromBuffer_legacy(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

**C implementation:** [zstd.c:53812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53812)

Source: [zdict.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-428) · [LMX adapter: archive.lm2:15843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15843) · [zdict.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-443) · [LMX adapter: archive.lm2:15843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15843)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:443 (zstd: ZDICT_trainFromBuffer_legacy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-443) · [LMX adapter: archive.lm2:15843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15843)


<a id="method-capi_ded0f917ca2b318a"></a>
## `ZSTD_CCtxParams_getParameter`

Similar to ZSTD_CCtx_getParameter. Get the requested value of one compression parameter, selected by enum ZSTD_cParameter.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `const: @ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |
| `param` | `ZSTD_cParameter` | ZSTD_cParameter selecting the compression setting to change, query, or inspect. † |
| `value` | `@int` | Receives the current value of the setting selected by param. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_getParameter ( const ZSTD_CCtx_params * params , ZSTD_cParameter param , int * value )
```

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

**Call shape [`ZSTD_CCtxParams_getParameter`](../archive.lm2#L16112):**

```lm2
archive\zstd\CCtxParams_getParameter(input_params input_param input_value)
```

**C implementation:** [zstd.c:24611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24611)

Source: [zstd.h:2484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2484) · [LMX adapter: archive.lm2:16100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16100) · [zstd.h:2489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2489) · [LMX adapter: archive.lm2:16100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16100)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2489 (zstd: ZSTD_CCtxParams_getParameter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2489) · [LMX adapter: archive.lm2:16100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16100)


<a id="method-capi_801eefdd93e7c15b"></a>
## `ZSTD_CCtxParams_init`

Initializes the compression parameters of cctxParams according to compression level. All other parameters are reset to their default values.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctxParams` | `@ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_init ( ZSTD_CCtx_params * cctxParams , int compressionLevel )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtxParams_init`](../archive.lm2#L14973):**

```lm2
archive\zstd\CCtxParams_init(input_cctxParams input_compressionLevel)
```

**C implementation:** [zstd.c:23941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23941)

Source: [zstd.h:2462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2462) · [LMX adapter: archive.lm2:14964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14964) · [zstd.h:2466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2466) · [LMX adapter: archive.lm2:14964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14964)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2466 (zstd: ZSTD_CCtxParams_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2466) · [LMX adapter: archive.lm2:14964](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14964)


<a id="method-capi_69505a85fb6391d9"></a>
## `ZSTD_CCtxParams_init_advanced`

Initialize an existing compression-parameter object from a ZSTD_parameters value. Compression parameters and frame parameters are taken from params; all other settings return to their defaults. Apply the parameter object to a compression context with ZSTD_CCtx_setParametersUsingCCtxParams before using that context for compression.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctxParams` | `@ZSTD_CCtx_params` | An existing parameter object, for example one returned by ZSTD_createCCtxParams. This call updates it; release it with ZSTD_freeCCtxParams when no longer needed. |
| `params` | `ZSTD_parameters` | A ZSTD_parameters value carrying the selected compression and frame settings, passed by value. ZSTD_getParams can produce a starting value. |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_init_advanced ( ZSTD_CCtx_params * cctxParams , ZSTD_parameters params )
```

**Result:** Zero on success. A size_t error code is returned for a null parameter object or invalid compression parameters; use ZSTD_isError to classify it.

**LMX example:**

```lm2
Example:
    return: int
    run:
        @archive\zstd\ZSTD_CCtx_params: options c.ZSTD_createCCtxParams()
        if: options = 0
            return: 0
        archive\zstd\ZSTD_parameters: parameters c.ZSTD_getParams(3 0U 0U)
        size_t: status archive\zstd\CCtxParams_init_advanced(options parameters)
        c.ZSTD_freeCCtxParams(options)
        return: c.ZSTD_isError(status) = 0
```

Enable the advanced Zstandard interface. The method creates a parameter set, checks the status and releases the set. Compression is a separate step.

**Call shape [`ZSTD_CCtxParams_init_advanced`](../archive.lm2#L14959):**

```lm2
archive\zstd\CCtxParams_init_advanced(input_cctxParams input_params)
```

<details>
<summary>Details from the library documentation</summary>

This declaration belongs to the advanced API selected by ZSTD_STATIC_LINKING_ONLY in the retained header. The native include/build profile must select that declaration.

</details>

**C implementation:** [zstd.c:23978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23978)

Source: [zstd.c:23978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23978) · [zstd.h:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2468) · [LMX adapter: archive.lm2:14945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14945) · [zstd.h:2438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2438) · [LMX adapter: archive.lm2:14945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14945) · [zstd.h:2472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2472) · [LMX adapter: archive.lm2:14945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14945)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2472 (zstd: ZSTD_CCtxParams_init_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2472) · [LMX adapter: archive.lm2:14945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14945)


<a id="method-capi_ec358fa1f7ee7801"></a>
## `ZSTD_CCtxParams_registerSequenceProducer`

Same as ZSTD_registerSequenceProducer(), but operates on ZSTD_CCtx_params. This is used for accurate size estimation with ZSTD_estimateCCtxSize_usingCCtxParams(), which is needed when creating a ZSTD_CCtx with ZSTD_initStaticCCtx().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `@ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |
| `sequenceProducerState` | `@` | Application state passed to the external sequence producer callback. † |
| `sequenceProducer` | `ZSTD_sequenceProducer_F` | External match-finding callback that supplies literal lengths, match lengths, and offsets for compression. † |

```c
ZSTDLIB_STATIC_API void ZSTD_CCtxParams_registerSequenceProducer ( ZSTD_CCtx_params * params , void * sequenceProducerState , ZSTD_sequenceProducer_F sequenceProducer )
```

**Native result:** `void`.

**Call shape [`ZSTD_CCtxParams_registerSequenceProducer`](../archive.lm2#L14990):**

```lm2
archive\zstd\CCtxParams_registerSequenceProducer(input_params input_sequenceProducerState input_sequenceProducer)
```

<details>
<summary>Details from the library documentation</summary>

If you are using the external sequence producer API in a scenario where ZSTD_initStaticCCtx()
is required, then this function is for you. Otherwise, you probably don't need it.

See tests/zstreamtest.c for example usage.

</details>

**C implementation:** [zstd.c:32088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32088)

Source: [zstd.h:3038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3038) · [LMX adapter: archive.lm2:14978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14978) · [zstd.h:3048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3048) · [LMX adapter: archive.lm2:14978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14978)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3048 (zstd: ZSTD_CCtxParams_registerSequenceProducer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3048) · [LMX adapter: archive.lm2:14978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14978)


<a id="method-capi_f8f424ebeb24753e"></a>
## `ZSTD_CCtxParams_reset`

Reset params to default values.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `@ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_reset ( ZSTD_CCtx_params * params )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtxParams_reset`](../archive.lm2#L16318):**

```lm2
archive\zstd\CCtxParams_reset(input_params)
```

**C implementation:** [zstd.c:23936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23936)

Source: [zstd.h:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2457) · [LMX adapter: archive.lm2:16312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16312) · [zstd.h:2460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2460) · [LMX adapter: archive.lm2:16312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16312)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2460 (zstd: ZSTD_CCtxParams_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2460) · [LMX adapter: archive.lm2:16312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16312)


<a id="method-capi_2970801b0014132e"></a>
## `ZSTD_CCtxParams_setParameter`

Requires v1.4.0+ Similar to ZSTD_CCtx_setParameter. Set one compression parameter, selected by enum ZSTD_cParameter. Parameters must be applied to a ZSTD_CCtx using ZSTD_CCtx_setParametersUsingCCtxParams().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `@ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |
| `param` | `ZSTD_cParameter` | ZSTD_cParameter selecting the compression setting to change, query, or inspect. † |
| `value` | `int` | New value of the setting selected by param. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_setParameter ( ZSTD_CCtx_params * params , ZSTD_cParameter param , int value )
```

**Result:** : a code representing success or failure (which can be tested with
ZSTD_isError()).

**Call shape [`ZSTD_CCtxParams_setParameter`](../archive.lm2#L14940):**

```lm2
archive\zstd\CCtxParams_setParameter(input_params input_param input_value)
```

**C implementation:** [zstd.c:24353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24353)

Source: [zstd.h:2474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2474) · [LMX adapter: archive.lm2:14928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14928) · [zstd.h:2482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2482) · [LMX adapter: archive.lm2:14928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14928)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2482 (zstd: ZSTD_CCtxParams_setParameter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2482) · [LMX adapter: archive.lm2:14928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14928)


<a id="method-capi_a84059c77d420e5f"></a>
## `ZSTD_CCtx_getParameter`

Get the requested compression parameter value, selected by enum ZSTD_cParameter, and store it into int* value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `const: @ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `param` | `ZSTD_cParameter` | ZSTD_cParameter selecting the compression setting to change, query, or inspect. † |
| `value` | `@int` | Receives the current value of the setting selected by param. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_getParameter ( const ZSTD_CCtx * cctx , ZSTD_cParameter param , int * value )
```

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

**Call shape [`ZSTD_CCtx_getParameter`](../archive.lm2#L16095):**

```lm2
archive\zstd\CCtx_getParameter(input_cctx input_param input_value)
```

**C implementation:** [zstd.c:24606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24606)

Source: [zstd.h:2429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2429) · [LMX adapter: archive.lm2:16084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16084) · [zstd.h:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2434) · [LMX adapter: archive.lm2:16084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16084)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2434 (zstd: ZSTD_CCtx_getParameter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2434) · [LMX adapter: archive.lm2:16084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16084)


<a id="method-capi_3f17413822328e60"></a>
## `ZSTD_CCtx_loadDictionary`

Requires v1.4.0+ Create an internal CDict from `dict` buffer. Decompression will have to use same dictionary.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_loadDictionary ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize )
```

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()). Special: Loading a NULL (or 0-size) dictionary invalidates previous dictionary,
meaning "return to no-dictionary mode". Note 1 : Dictionary is sticky, it will be used for all future compressed frames,
until parameters are reset, a new dictionary is loaded, or the dictionary
is explicitly invalidated by loading a NULL dictionary.

Note 2 : Loading a dictionary involves building tables. It's also a CPU consuming operation, with non-negligible impact on latency. Tables are dependent on compression parameters, and for this reason,
compression parameters can no longer be changed after loading a dictionary.

Note 3 :`dict` content will be copied internally. Use experimental ZSTD_CCtx_loadDictionary_byReference() to reference content instead. In such a case, dictionary buffer must outlive its users.

Note 4 : Use ZSTD_CCtx_loadDictionary_advanced()
to precisely select how dictionary content must be interpreted. Note 5 : This method does not benefit from LDM (long distance mode). If you want to employ LDM on some large dictionary content,
prefer employing ZSTD_CCtx_refPrefix() described below.

**Call shape [`ZSTD_CCtx_loadDictionary`](../archive.lm2#L14848):**

```lm2
archive\zstd\CCtx_loadDictionary(input_cctx input_dict input_dictSize)
```

**C implementation:** [zstd.c:24911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24911)

Source: [zstd.h:1131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1131) · [LMX adapter: archive.lm2:14827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14827) · [zstd.h:1153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1153) · [LMX adapter: archive.lm2:14827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14827)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1153 (zstd: ZSTD_CCtx_loadDictionary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1153) · [LMX adapter: archive.lm2:14827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14827)


<a id="method-capi_607374ecf6587de3"></a>
## `ZSTD_CCtx_loadDictionary_advanced`

Requires v1.6.0+ Same as ZSTD_CCtx_loadDictionary(), but gives finer control over how to load the dictionary (by copy ? by reference ?) and how to interpret it (automatic ? force raw mode ? full mode only ?)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_loadDictionary_advanced ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtx_loadDictionary_advanced`](../archive.lm2#L14923):**

```lm2
archive\zstd\CCtx_loadDictionary_advanced(input_cctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
```

**C implementation:** [zstd.c:24873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24873)

Source: [zstd.h:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1166) · [LMX adapter: archive.lm2:14906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14906) · [zstd.h:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1170) · [LMX adapter: archive.lm2:14906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14906)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1170 (zstd: ZSTD_CCtx_loadDictionary_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1170) · [LMX adapter: archive.lm2:14906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14906)


<a id="method-capi_a586a20ce5d40c8b"></a>
## `ZSTD_CCtx_loadDictionary_byReference`

Same as ZSTD_CCtx_loadDictionary(), but dictionary content is referenced, instead of being copied into CCtx. It saves some memory, but also requires that `dict` outlives its usage within `cctx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_loadDictionary_byReference ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtx_loadDictionary_byReference`](../archive.lm2#L14857):**

```lm2
archive\zstd\CCtx_loadDictionary_byReference(input_cctx input_dict input_dictSize)
```

**C implementation:** [zstd.c:24904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24904)

Source: [zstd.h:2086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2086) · [LMX adapter: archive.lm2:14827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14827) · [zstd.h:2089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2089) · [LMX adapter: archive.lm2:14827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14827)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2089 (zstd: ZSTD_CCtx_loadDictionary_byReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2089) · [LMX adapter: archive.lm2:14827](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14827)


<a id="method-capi_62bb525677bb6a1d"></a>
## `ZSTD_CCtx_refCDict`

Requires v1.4.0+ Reference a prepared dictionary, to be used for all future compressed frames. Note that compression parameters are enforced from within CDict, and supersede any compression parameter previously set within CCtx. The parameters ignored are labelled as "superseded-by-cdict" in the ZSTD_cParameter enum docs. The ignored parameters will be used again if the CCtx is returned to no-dictionary mode. The dictionary will remain valid for future compressed frames using same CCtx.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `cdict` | `const: @ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_refCDict ( ZSTD_CCtx * cctx , const ZSTD_CDict * cdict )
```

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
Special : Referencing a NULL CDict means "return to no-dictionary mode".
Note 1 : Currently, only one dictionary can be managed.
Referencing a new dictionary effectively "discards" any previous one.
Note 2 : CDict is just referenced, its lifetime must outlive its usage within CCtx.

**Call shape [`ZSTD_CCtx_refCDict`](../archive.lm2#L15253):**

```lm2
archive\zstd\CCtx_refCDict(input_cctx input_cdict)
```

**C implementation:** [zstd.c:24918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24918)

Source: [zstd.h:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1172) · [LMX adapter: archive.lm2:15238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15238) · [zstd.h:1184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1184) · [LMX adapter: archive.lm2:15238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15238)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1184 (zstd: ZSTD_CCtx_refCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1184) · [LMX adapter: archive.lm2:15238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15238)


<a id="method-capi_f2b4d49ad6f0de55"></a>
## `ZSTD_CCtx_refPrefix`

Requires v1.4.0+ Reference a prefix (single-usage dictionary) for next compressed frame. A prefix is **only used once**. Tables are discarded at end of frame (ZSTD_e_end). Decompression will need same prefix to properly regenerate data. Compressing with a prefix is similar in outcome as performing a diff and compressing it, but performs much faster, especially during decompression (compression speed is tunable with compression level). This method is compatible with LDM (long distance mode).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `prefix` | `const: @` | Prior uncompressed bytes referenced as the prefix dictionary for the next frame. † |
| `prefixSize` | `size_t` | Length or extent of the data referenced by `prefix`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_refPrefix ( ZSTD_CCtx * cctx , const void * prefix , size_t prefixSize )
```

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()). Special: Adding any prefix (including NULL) invalidates any previous prefix or dictionary
Note 1 : Prefix buffer is referenced. It **must** outlive compression.

Its content must remain unmodified during compression. Note 2 : If the intention is to diff some large src data blob with some prior version of itself,
ensure that the window size is large enough to contain the entire source. See ZSTD_c_windowLog.

Note 3 : Referencing a prefix involves building tables, which are dependent on compression parameters. It's a CPU consuming operation, with non-negligible impact on latency. If there is a need to use the same prefix multiple times, consider loadDictionary instead.

Note 4 : By default, the prefix is interpreted as raw content (ZSTD_dct_rawContent). Use experimental ZSTD_CCtx_refPrefix_advanced() to alter dictionary interpretation.

**Call shape [`ZSTD_CCtx_refPrefix`](../archive.lm2#L14882):**

```lm2
archive\zstd\CCtx_refPrefix(input_cctx input_prefix input_prefixSize)
```

**C implementation:** [zstd.c:24945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24945)

Source: [zstd.h:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1186) · [LMX adapter: archive.lm2:14861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14861) · [zstd.h:1205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1205) · [LMX adapter: archive.lm2:14861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14861)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1205 (zstd: ZSTD_CCtx_refPrefix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1205) · [LMX adapter: archive.lm2:14861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14861)


<a id="method-capi_db33a091ad0af70f"></a>
## `ZSTD_CCtx_refPrefix_advanced`

Same as ZSTD_CCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `prefix` | `const: @` | Prior uncompressed bytes referenced as the prefix dictionary for the next frame. † |
| `prefixSize` | `size_t` | Length or extent of the data referenced by `prefix`. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_refPrefix_advanced ( ZSTD_CCtx * cctx , const void * prefix , size_t prefixSize , ZSTD_dictContentType_e dictContentType )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtx_refPrefix_advanced`](../archive.lm2#L14901):**

```lm2
archive\zstd\CCtx_refPrefix_advanced(input_cctx input_prefix input_prefixSize input_dictContentType)
```

**C implementation:** [zstd.c:24950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24950)

Source: [zstd.h:2091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2091) · [LMX adapter: archive.lm2:14887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14887) · [zstd.h:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2094) · [LMX adapter: archive.lm2:14887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14887)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2094 (zstd: ZSTD_CCtx_refPrefix_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2094) · [LMX adapter: archive.lm2:14887](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14887)


<a id="method-capi_7e3f469b101f525b"></a>
## `ZSTD_CCtx_refThreadPool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `pool` | `@ZSTD_threadPool` | Worker-thread pool shared by compression contexts. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_refThreadPool ( ZSTD_CCtx * cctx , ZSTD_threadPool * pool )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtx_refThreadPool`](../archive.lm2#L15022):**

```lm2
archive\zstd\CCtx_refThreadPool(input_cctx input_pool)
```

**C implementation:** [zstd.c:24928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24928)

Source: [zstd.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1985) · [LMX adapter: archive.lm2:15015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15015)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1985 (zstd: ZSTD_CCtx_refThreadPool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1985) · [LMX adapter: archive.lm2:15015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15015)


<a id="method-capi_d7bc88eb5f8d7f87"></a>
## `ZSTD_CCtx_reset`

There are 2 different things that can be reset, independently or jointly : - The session : will stop compressing current frame, and make CCtx ready to start a new one. Useful after an error, or to interrupt any ongoing compression. Any internal data not yet flushed is cancelled.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `reset` | `ZSTD_ResetDirective` | Selects session reset, parameter reset, or both. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_reset ( ZSTD_CCtx * cctx , ZSTD_ResetDirective reset )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtx_reset`](../archive.lm2#L14759):**

```lm2
archive\zstd\CCtx_reset(input_cctx input_reset)
```

<details>
<summary>Details from the library documentation</summary>

There are 2 different things that can be reset, independently or jointly : - The session : will stop compressing current frame, and make CCtx ready to start a new one. Useful after an error, or to interrupt any ongoing compression. Any internal data not yet flushed is cancelled.

With nbWorkers >= 1, it waits for the jobs already started to complete. Compression parameters and dictionary remain unchanged. They will be used to compress next frame.

Resetting session never fails. - The parameters : changes all parameters back to "default". This also removes any reference to any dictionary or external sequence producer. Parameters can only be changed between 2 sessions (i.e. no compression is currently ongoing) otherwise the reset fails, and function returns an error value (which can be tested using ZSTD_isError()) - Both : similar to resetting the session, followed by resetting parameters.

</details>

**C implementation:** [zstd.c:24966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24966)

Source: [zstd.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-620) · [LMX adapter: archive.lm2:14748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14748) · [zstd.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-635) · [LMX adapter: archive.lm2:14748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14748)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:635 (zstd: ZSTD_CCtx_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-635) · [LMX adapter: archive.lm2:14748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14748)


<a id="method-capi_743e7d1d99721176"></a>
## `ZSTD_CCtx_setCParams`

Set all parameters provided within `cparams` into the working `cctx.` Note : if modifying parameters during compression (MT mode only), note that changes to the .windowLog parameter will be ignored.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `cparams` | `ZSTD_compressionParameters` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setCParams ( ZSTD_CCtx * cctx , ZSTD_compressionParameters cparams )
```

**Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).
On failure, no parameters are updated.

**Call shape [`ZSTD_CCtx_setCParams`](../archive.lm2#L14793):**

```lm2
archive\zstd\CCtx_setCParams(input_cctx input_cparams)
```

**C implementation:** [zstd.c:24775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24775)

Source: [zstd.h:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2040) · [LMX adapter: archive.lm2:14782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14782) · [zstd.h:2047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2047) · [LMX adapter: archive.lm2:14782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14782)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2047 (zstd: ZSTD_CCtx_setCParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2047) · [LMX adapter: archive.lm2:14782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14782)


<a id="method-capi_8e4e9c64711e31fd"></a>
## `ZSTD_CCtx_setFParams`

Set all parameters provided within `fparams` into the working `cctx.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `fparams` | `ZSTD_frameParameters` | Frame-header settings for content-size presence, checksum, and dictionary-ID emission. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setFParams ( ZSTD_CCtx * cctx , ZSTD_frameParameters fparams )
```

**Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).

**Call shape [`ZSTD_CCtx_setFParams`](../archive.lm2#L14808):**

```lm2
archive\zstd\CCtx_setFParams(input_cctx input_fparams)
```

**C implementation:** [zstd.c:24791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24791)

Source: [zstd.h:2049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2049) · [LMX adapter: archive.lm2:14798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14798) · [zstd.h:2053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2053) · [LMX adapter: archive.lm2:14798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14798)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2053 (zstd: ZSTD_CCtx_setFParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2053) · [LMX adapter: archive.lm2:14798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14798)


<a id="method-capi_93c9693e62b6a194"></a>
## `ZSTD_CCtx_setParameter`

Set one compression parameter, selected by enum ZSTD_cParameter.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `param` | `ZSTD_cParameter` | ZSTD_cParameter selecting the compression setting to change, query, or inspect. † |
| `value` | `int` | New value of the setting selected by param. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_setParameter ( ZSTD_CCtx * cctx , ZSTD_cParameter param , int value )
```

**Result:** : an error code (which can be tested using ZSTD_isError()).

**Upstream usage excerpt:**

```c
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");

/* Set any parameters you want.
 * Here we set the compression level, and enable the checksum.
 */
CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_compressionLevel, cLevel) );
CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_checksumFlag, 1) );
if (nbThreads > 1) {
    size_t const r = ZSTD_CCtx_setParameter(cctx, ZSTD_c_nbWorkers, nbThreads);
    if (ZSTD_isError(r)) {
        fprintf (stderr, "Note: the linked libzstd library doesn't support multithreading. "
                         "Reverting to single-thread mode. \n");
    }
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_CCtx_setParameter`](../archive.lm2#L14777):**

```lm2
archive\zstd\CCtx_setParameter(input_cctx input_param input_value)
```

<details>
<summary>Details from the library documentation</summary>

Set one compression parameter, selected by enum ZSTD_cParameter. All parameters have valid bounds. Bounds can be queried using ZSTD_cParam_getBounds(). Providing a value beyond bound will either clamp it, or trigger an error (depending on parameter). Setting a parameter is generally only possible during frame initialization (before starting compression). Exception : when using multi-threading mode (nbWorkers >= 1), the following parameters can be updated _during_ compression (within same frame): => compressionLevel, hashLog, chainLog, searchLog, minMatch, targetLength and strategy. new parameters will be active for next job only (after a flush()).

</details>

**C implementation:** [zstd.c:24291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24291)

Source: [zstd.h:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-584) · [LMX adapter: archive.lm2:14764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14764) · [zstd.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-595) · [LMX adapter: archive.lm2:14764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14764) · [streaming_compression.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_compression.c&lang=en#line-43)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:595 (zstd: ZSTD_CCtx_setParameter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-595) · [LMX adapter: archive.lm2:14764](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14764)


<a id="method-capi_6d0a56829cd2948f"></a>
## `ZSTD_CCtx_setParametersUsingCCtxParams`

Apply a set of ZSTD_CCtx_params to the compression context. This can be done even after compression is started, if nbWorkers==0, this will have no impact until a new compression is started. if nbWorkers>=1, new parameters will be picked up at next job, with a few restrictions (windowLog, pledgedSrcSize, nbWorkers, jobSize, and overlapLog are not updated).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `params` | `const: @ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setParametersUsingCCtxParams ( ZSTD_CCtx * cctx , const ZSTD_CCtx_params * params )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtx_setParametersUsingCCtxParams`](../archive.lm2#L15233):**

```lm2
archive\zstd\CCtx_setParametersUsingCCtxParams(input_cctx input_params)
```

**C implementation:** [zstd.c:24761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24761)

Source: [zstd.h:2491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2491) · [LMX adapter: archive.lm2:15223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15223) · [zstd.h:2498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2498) · [LMX adapter: archive.lm2:15223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15223)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2498 (zstd: ZSTD_CCtx_setParametersUsingCCtxParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2498) · [LMX adapter: archive.lm2:15223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15223)


<a id="method-capi_de4aab0228e56298"></a>
## `ZSTD_CCtx_setParams`

Set all parameters provided within `params` into the working `cctx.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `params` | `ZSTD_parameters` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setParams ( ZSTD_CCtx * cctx , ZSTD_parameters params )
```

**Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).

**Call shape [`ZSTD_CCtx_setParams`](../archive.lm2#L14822):**

```lm2
archive\zstd\CCtx_setParams(input_cctx input_params)
```

**C implementation:** [zstd.c:24801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24801)

Source: [zstd.h:2055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2055) · [LMX adapter: archive.lm2:14813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14813) · [zstd.h:2059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2059) · [LMX adapter: archive.lm2:14813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14813)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2059 (zstd: ZSTD_CCtx_setParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2059) · [LMX adapter: archive.lm2:14813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14813)


<a id="method-capi_e32c63bc2283ddaf"></a>
## `ZSTD_CCtx_setPledgedSrcSize`

Total input data size to be compressed as a single frame. Value will be written in frame header, unless if explicitly forbidden using ZSTD_c_contentSizeFlag. This value will also be controlled at end of frame, and trigger an error if not respected.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `pledgedSrcSize` | `ulonglong` | Total uncompressed source length promised for the frame, or the documented unknown-size sentinel. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_setPledgedSrcSize ( ZSTD_CCtx * cctx , unsigned long long pledgedSrcSize )
```

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
Note 1 : pledgedSrcSize==0 actually means zero, aka an empty frame.
In order to mean "unknown content size", pass constant ZSTD_CONTENTSIZE_UNKNOWN.
ZSTD_CONTENTSIZE_UNKNOWN is default value for any new frame.
Note 2 : pledgedSrcSize is only valid once, for the next frame.
It's discarded at the end of the frame, and replaced by ZSTD_CONTENTSIZE_UNKNOWN.
Note 3 : Whenever all input data is provided and consumed in a single round,
for example with ZSTD_compress2(),
or invoking immediately ZSTD_compressStream2(,,,ZSTD_e_end),
this value is automatically overridden by srcSize instead.

**Call shape [`ZSTD_CCtx_setPledgedSrcSize`](../archive.lm2#L15275):**

```lm2
archive\zstd\CCtx_setPledgedSrcSize(input_cctx input_pledgedSrcSize)
```

**C implementation:** [zstd.c:24813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24813)

Source: [zstd.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-597) · [LMX adapter: archive.lm2:15258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15258) · [zstd.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-612) · [LMX adapter: archive.lm2:15258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15258)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:612 (zstd: ZSTD_CCtx_setPledgedSrcSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-612) · [LMX adapter: archive.lm2:15258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15258)


<a id="method-capi_4ae0e367a636eb2e"></a>
## `ZSTD_CStreamInSize`

These buffer sizes are softly recommended. They are not required : ZSTD_compressStream*() happily accepts any buffer size, for both input and output. Respecting the recommended size just makes it a bit easier for ZSTD_compressStream*(), reducing the amount of memory shuffling and buffering, resulting in minor performance savings.

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CStreamInSize ( void )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c
FILE* const fout = fopen_orDie(outName, "wb");
/* Create the input and output buffers.
 * They may be any size, but we recommend using these functions to size them.
 * Performance will only suffer significantly for very tiny buffers.
 */
size_t const buffInSize = ZSTD_CStreamInSize();
void*  const buffIn  = malloc_orDie(buffInSize);
size_t const buffOutSize = ZSTD_CStreamOutSize();
void*  const buffOut = malloc_orDie(buffOutSize);

/* Create the context. */
ZSTD_CCtx* const cctx = ZSTD_createCCtx();
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_CStreamInSize`](../archive.lm2#L16252):**

```lm2
archive\zstd\CStreamInSize()
```

<details>
<summary>Details from the library documentation</summary>

However, note that these recommendations are from the perspective of a C caller program.
If the streaming interface is invoked from some other language,
especially managed ones such as Java or Go, through a foreign function interface such as jni or cgo,
a major performance rule is to reduce crossing such interface to an absolute minimum.
It's not rare that performance ends being spent more into the interface, rather than compression itself.
In which cases, prefer using large buffers, as large as practical,
for both input and output, to reduce the nb of roundtrips.

</details>

**C implementation:** [zstd.c:29544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29544)

Source: [zstd.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-859) · [LMX adapter: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16243) · [zstd.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-872) · [LMX adapter: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16243) · [streaming_compression.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_compression.c&lang=en#line-31)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:872 (zstd: ZSTD_CStreamInSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-872) · [LMX adapter: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16243)


<a id="method-capi_1ba8316f8ac7e521"></a>
## `ZSTD_CStreamOutSize`

< recommended size for output buffer. Guarantee to successfully flush at least one complete compressed block.

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CStreamOutSize ( void )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c
 * They may be any size, but we recommend using these functions to size them.
 * Performance will only suffer significantly for very tiny buffers.
 */
size_t const buffInSize = ZSTD_CStreamInSize();
void*  const buffIn  = malloc_orDie(buffInSize);
size_t const buffOutSize = ZSTD_CStreamOutSize();
void*  const buffOut = malloc_orDie(buffOutSize);

/* Create the context. */
ZSTD_CCtx* const cctx = ZSTD_createCCtx();
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");

/* Set any parameters you want.
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_CStreamOutSize`](../archive.lm2#L16258):**

```lm2
archive\zstd\CStreamOutSize()
```

**C implementation:** [zstd.c:29546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29546)

Source: [zstd.h:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-873) · [LMX adapter: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16243) · [streaming_compression.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_compression.c&lang=en#line-33)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:873 (zstd: ZSTD_CStreamOutSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-873) · [LMX adapter: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16243)


<a id="method-capi_61a80d3a9f791f59"></a>
## `ZSTD_DCtx_getParameter`

Get the requested decompression parameter value, selected by enum ZSTD_dParameter, and store it into int* value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `param` | `ZSTD_dParameter` | ZSTD_dParameter selecting the decompression setting to change, query, or inspect. † |
| `value` | `@int` | Receives the current value of the setting selected by param. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_getParameter ( ZSTD_DCtx * dctx , ZSTD_dParameter param , int * value )
```

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

**Call shape [`ZSTD_DCtx_getParameter`](../archive.lm2#L15376):**

```lm2
archive\zstd\DCtx_getParameter(input_dctx input_param input_value)
```

**C implementation:** [zstd.c:45079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45079)

Source: [zstd.h:2548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2548) · [LMX adapter: archive.lm2:15365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15365) · [zstd.h:2553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2553) · [LMX adapter: archive.lm2:15365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15365)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2553 (zstd: ZSTD_DCtx_getParameter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2553) · [LMX adapter: archive.lm2:15365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15365)


<a id="method-capi_cc837f674d445e3a"></a>
## `ZSTD_DCtx_loadDictionary`

Requires v1.4.0+ Create an internal DDict from dict buffer, to be used to decompress all future frames. The dictionary remains valid for all future frames, until explicitly invalidated, or a new dictionary is loaded.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_loadDictionary ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()). Special : Adding a NULL (or 0-size) dictionary invalidates any previous dictionary,
meaning "return to no-dictionary mode". Loading any dictionary also discards the multiple-DDict reference table,
without disabling ZSTD_d_refMultipleDDicts.

Note 1 : Loading a dictionary involves building tables,
which has a non-negligible impact on CPU usage and latency. It's recommended to "load once, use many times", to amortize the cost
Note 2 :`dict` content will be copied internally, so `dict` can be released after loading. Use ZSTD_DCtx_loadDictionary_byReference() to reference dictionary content instead.

Note 3 : Use ZSTD_DCtx_loadDictionary_advanced() to take control of
how dictionary content is loaded and interpreted.

**Call shape [`ZSTD_DCtx_loadDictionary`](../archive.lm2#L15400):**

```lm2
archive\zstd\DCtx_loadDictionary(input_dctx input_dict input_dictSize)
```

**C implementation:** [zstd.c:44918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44918)

Source: [zstd.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1208) · [LMX adapter: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381) · [zstd.h:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1225) · [LMX adapter: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1225 (zstd: ZSTD_DCtx_loadDictionary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1225) · [LMX adapter: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381)


<a id="method-capi_7ce5520a8506281b"></a>
## `ZSTD_DCtx_loadDictionary_advanced`

Requires v1.6.0+ Same as ZSTD_DCtx_loadDictionary(), but gives direct control over how to load the dictionary (by copy ? by reference ?) and how to interpret it (automatic ? force raw mode ? full mode only ?).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_loadDictionary_advanced ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_DCtx_loadDictionary_advanced`](../archive.lm2#L15484):**

```lm2
archive\zstd\DCtx_loadDictionary_advanced(input_dctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
```

**C implementation:** [zstd.c:44894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44894)

Source: [zstd.h:1227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1227) · [LMX adapter: archive.lm2:15467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15467) · [zstd.h:1232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1232) · [LMX adapter: archive.lm2:15467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15467)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1232 (zstd: ZSTD_DCtx_loadDictionary_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1232) · [LMX adapter: archive.lm2:15467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15467)


<a id="method-capi_c96cee22f3ba266f"></a>
## `ZSTD_DCtx_loadDictionary_byReference`

Same as ZSTD_DCtx_loadDictionary(), but references `dict` content instead of copying it into `dctx`. This saves memory if `dict` remains around., However, it's imperative that `dict` remains accessible (and unmodified) while being used, so it must outlive decompression.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_loadDictionary_byReference ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_DCtx_loadDictionary_byReference`](../archive.lm2#L15410):**

```lm2
archive\zstd\DCtx_loadDictionary_byReference(input_dctx input_dict input_dictSize)
```

**C implementation:** [zstd.c:44913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44913)

Source: [zstd.h:2525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2525) · [LMX adapter: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381) · [zstd.h:2530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2530) · [LMX adapter: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2530 (zstd: ZSTD_DCtx_loadDictionary_byReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2530) · [LMX adapter: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381)


<a id="method-capi_32a0586a4f99cba0"></a>
## `ZSTD_DCtx_refDDict`

Requires v1.4.0+ Reference a prepared dictionary, to be used to decompress next frames. In single-DDict mode, the dictionary remains active for decompression of future frames using the same DCtx.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `ddict` | `const: @ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_refDDict ( ZSTD_DCtx * dctx , const ZSTD_DDict * ddict )
```

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
Special: referencing a NULL DDict means "return to no-dictionary mode".
Note 2 : DDict is just referenced, its lifetime must outlive its usage from DCtx.

**Call shape [`ZSTD_DCtx_refDDict`](../archive.lm2#L15606):**

```lm2
archive\zstd\DCtx_refDDict(input_dctx input_ddict)
```

<details>
<summary>Details from the library documentation</summary>

If called with ZSTD_d_refMultipleDDicts enabled, repeated calls of this function
will store the DDict references in a table, and the DDict used for decompression
will be determined at decompression time, as per the dict ID in the frame. The memory for the table is allocated on the first call to refDDict. The table is freed by ZSTD_DCtx_refDDict(dctx, NULL), by ZSTD_DCtx_reset()
with ZSTD_reset_parameters or ZSTD_reset_session_and_parameters, by any
ZSTD_DCtx_loadDictionary() or ZSTD_DCtx_refPrefix() call, by disabling
multiple-DDict mode, and by ZSTD_freeDCtx().

Disabling multiple-DDict mode releases all dictionary references from the set;
no dictionary from the set is retained for subsequent decompression. Referencing a DDict invalidates any previously loaded dictionary or prefix.

If called with ZSTD_d_refMultipleDDicts disabled (the default), only one dictionary
will be managed, and referencing a dictionary effectively "discards" any previous one.

</details>

**C implementation:** [zstd.c:44978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44978)

Source: [zstd.h:1234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1234) · [LMX adapter: archive.lm2:15594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15594) · [zstd.h:1258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1258) · [LMX adapter: archive.lm2:15594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15594)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1258 (zstd: ZSTD_DCtx_refDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1258) · [LMX adapter: archive.lm2:15594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15594)


<a id="method-capi_5756e43130beb926"></a>
## `ZSTD_DCtx_refPrefix`

Requires v1.4.0+ Reference a prefix (single-usage dictionary) for decompression. This is the reverse operation of ZSTD_CCtx_refPrefix(), and must use the same prefix as the one used during compression. The prefix is **only used once**: - ZSTD_decompressDCtx() uses it for exactly one call, including all frames in concatenated input.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `prefix` | `const: @` | Prior uncompressed bytes referenced as the prefix dictionary for the next frame. † |
| `prefixSize` | `size_t` | Length or extent of the data referenced by `prefix`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_refPrefix ( ZSTD_DCtx * dctx , const void * prefix , size_t prefixSize )
```

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()). Note 1 : Adding any prefix (including NULL or a zero-sized prefix) invalidates
any previously set prefix or dictionary,
including the multiple-DDict reference table. Successfully loading or referencing another dictionary, or calling
ZSTD_initDStream(), also discards the prefix.

Note 2 : Prefix buffer is referenced. It **must** outlive decompression. It must remain unmodified until the one-shot call returns, the
streaming frame completes, or the prefix is explicitly discarded.

Note 3 : By default, the prefix is treated as raw content (ZSTD_dct_rawContent). Use ZSTD_DCtx_refPrefix_advanced() to alter dictMode (Experimental section)
Note 4 : Referencing a raw content prefix has almost no cpu nor memory cost. A full dictionary is more costly, as it requires building tables.

**Call shape [`ZSTD_DCtx_refPrefix`](../archive.lm2#L15442):**

```lm2
archive\zstd\DCtx_refPrefix(input_dctx input_prefix input_prefixSize)
```

<details>
<summary>Details from the library documentation</summary>

Requires v1.4.0+ Reference a prefix (single-usage dictionary) for decompression. This is the reverse operation of ZSTD_CCtx_refPrefix(), and must use the same prefix as the one used during compression. The prefix is **only used once**: - ZSTD_decompressDCtx() uses it for exactly one call, including all frames in concatenated input.

The call consumes the prefix even if the input is empty, contains only skippable frames, or produces an error. - ZSTD_decompressStream() uses it until the first frame is completely decoded and flushed, as indicated by a return value of 0. This includes empty and skippable frames, even though they produce no output. The explicit-dictionary functions ZSTD_decompress_usingDict() and ZSTD_decompress_usingDDict() use their dictionary argument instead and do not consume the prefix configured on the DCtx.

ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only) preserves an unused prefix
if streaming decompression has not started. Once streaming has started,
even with an incomplete header, a session-only reset abandons the frame
and discards the prefix. After a streaming error the DCtx may be in an
undefined state and must be reset before streaming can resume. Errors
returned before streaming starts may leave an unused prefix installed.
To unconditionally discard it, use ZSTD_reset_session_and_parameters,
or ZSTD_reset_parameters when no frame is active. The latter can fail
with ZSTD_error_stage_wrong during decompression.

</details>

**C implementation:** [zstd.c:44930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44930)

Source: [zstd.h:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1260) · [LMX adapter: archive.lm2:15421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15421) · [zstd.h:1298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1298) · [LMX adapter: archive.lm2:15421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15421)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1298 (zstd: ZSTD_DCtx_refPrefix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1298) · [LMX adapter: archive.lm2:15421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15421)


<a id="method-capi_2d37a56a395a1ca0"></a>
## `ZSTD_DCtx_refPrefix_advanced`

Same as ZSTD_DCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?). The prefix has the same single-use lifetime and reset behavior described by ZSTD_DCtx_refPrefix().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `prefix` | `const: @` | Prior uncompressed bytes referenced as the prefix dictionary for the next frame. † |
| `prefixSize` | `size_t` | Length or extent of the data referenced by `prefix`. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_refPrefix_advanced ( ZSTD_DCtx * dctx , const void * prefix , size_t prefixSize , ZSTD_dictContentType_e dictContentType )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_DCtx_refPrefix_advanced`](../archive.lm2#L15462):**

```lm2
archive\zstd\DCtx_refPrefix_advanced(input_dctx input_prefix input_prefixSize input_dictContentType)
```

**C implementation:** [zstd.c:44923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44923)

Source: [zstd.h:2532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2532) · [LMX adapter: archive.lm2:15447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15447) · [zstd.h:2537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2537) · [LMX adapter: archive.lm2:15447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15447)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2537 (zstd: ZSTD_DCtx_refPrefix_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2537) · [LMX adapter: archive.lm2:15447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15447)


<a id="method-capi_49eb19328ba53014"></a>
## `ZSTD_DCtx_reset`

Return a DCtx to clean state. Session and parameters can be reset jointly or separately. ZSTD_reset_parameters can only be used when no frame is being decompressed; otherwise it returns ZSTD_error_stage_wrong without resetting the parameters. ZSTD_reset_session_and_parameters also abandons any active frame. A successful parameter reset discards any referenced prefix or dictionary. See ZSTD_DCtx_refPrefix() for the effect of a session-only reset on a prefix.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `reset` | `ZSTD_ResetDirective` | Selects session reset, parameter reset, or both. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_reset ( ZSTD_DCtx * dctx , ZSTD_ResetDirective reset )
```

**Result:** : 0, or an error code, which can be tested with ZSTD_isError()

**Call shape [`ZSTD_DCtx_reset`](../archive.lm2#L15342):**

```lm2
archive\zstd\DCtx_reset(input_dctx input_reset)
```

**C implementation:** [zstd.c:45155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45155)

Source: [zstd.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-714) · [LMX adapter: archive.lm2:15330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15330) · [zstd.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-724) · [LMX adapter: archive.lm2:15330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15330)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:724 (zstd: ZSTD_DCtx_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-724) · [LMX adapter: archive.lm2:15330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15330)


<a id="method-capi_d3c29a0d00eaf687"></a>
## `ZSTD_DCtx_setFormat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `format` | `ZSTD_format_e` | Frame format selector, including ordinary Zstandard frames or the magicless variant. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_setParameter() instead" ) ZSTDLIB_STATIC_API size_t ZSTD_DCtx_setFormat ( ZSTD_DCtx * dctx , ZSTD_format_e format )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_setParameter() instead" ) size_t`.

**Call form `ZSTD_DCtx_setFormat`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:45018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45018)

Source: [zstd.h:2677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2677) · [LMX description: archives_zstd.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-101)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2677 (zstd: ZSTD_DCtx_setFormat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2677) · [LMX description: archives_zstd.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-101)


<a id="method-capi_80731b804c70b4db"></a>
## `ZSTD_DCtx_setMaxWindowSize`

Refuses allocating internal buffers for frames requiring a window size larger than provided limit. This protects a decoder context from reserving too much memory for itself (potential attack scenario). This parameter is only useful in streaming mode, since no internal buffer is allocated in single-pass mode. By default, a decompression context accepts all window sizes <= (1 << ZSTD_WINDOWLOG_LIMIT_DEFAULT)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `maxWindowSize` | `size_t` | Maximum decompression history-window size in bytes. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_setMaxWindowSize ( ZSTD_DCtx * dctx , size_t maxWindowSize )
```

**Result:** : 0, or an error code (which can be tested using ZSTD_isError()).

**Call shape [`ZSTD_DCtx_setMaxWindowSize`](../archive.lm2#L15628):**

```lm2
archive\zstd\DCtx_setMaxWindowSize(input_dctx input_maxWindowSize)
```

**C implementation:** [zstd.c:45006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45006)

Source: [zstd.h:2539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2539) · [LMX adapter: archive.lm2:15617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15617) · [zstd.h:2546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2546) · [LMX adapter: archive.lm2:15617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15617)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2546 (zstd: ZSTD_DCtx_setMaxWindowSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2546) · [LMX adapter: archive.lm2:15617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15617)


<a id="method-capi_a93ca57ef335f1e9"></a>
## `ZSTD_DCtx_setParameter`

Set one compression parameter, selected by enum ZSTD_dParameter. All parameters have valid bounds. Bounds can be queried using ZSTD_dParam_getBounds(). Providing a value beyond bound will either clamp it, or trigger an error (depending on parameter). Setting a parameter is only possible during frame initialization (before starting decompression).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `param` | `ZSTD_dParameter` | ZSTD_dParameter selecting the decompression setting to change, query, or inspect. † |
| `value` | `int` | New value of the setting selected by param. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_setParameter ( ZSTD_DCtx * dctx , ZSTD_dParameter param , int value )
```

**Result:** : 0, or an error code (which can be tested using ZSTD_isError()).

**Call shape [`ZSTD_DCtx_setParameter`](../archive.lm2#L15360):**

```lm2
archive\zstd\DCtx_setParameter(input_dctx input_param input_value)
```

**C implementation:** [zstd.c:45108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45108)

Source: [zstd.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-705) · [LMX adapter: archive.lm2:15347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15347) · [zstd.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-712) · [LMX adapter: archive.lm2:15347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15347)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:712 (zstd: ZSTD_DCtx_setParameter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-712) · [LMX adapter: archive.lm2:15347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15347)


<a id="method-capi_4d8d9157edf28331"></a>
## `ZSTD_DStreamInSize`

< recommended size for input buffer

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DStreamInSize ( void )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c
#include "common.h"    // Helper functions, CHECK(), and CHECK_ZSTD()

static void decompressFile_orDie(const char* fname)
{
    FILE* const fin  = fopen_orDie(fname, "rb");
    size_t const buffInSize = ZSTD_DStreamInSize();
    void*  const buffIn  = malloc_orDie(buffInSize);
    FILE* const fout = stdout;
    size_t const buffOutSize = ZSTD_DStreamOutSize();  /* Guarantee to successfully flush at least one complete compressed block in all circumstances. */
    void*  const buffOut = malloc_orDie(buffOutSize);

    ZSTD_DCtx* const dctx = ZSTD_createDCtx();
    CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_DStreamInSize`](../archive.lm2#L16264):**

```lm2
archive\zstd\DStreamInSize()
```

<a id="worked-capi_4d8d9157edf28331"></a>
**LMX example · `ZSTD_DStreamInSize`**

Compare the result of `DStreamInSize` with a threshold of 16, including the boundary.

```lm2
size_t: measured := archive\zstd\DStreamInSize()
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [zstd.c:44891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44891)

Source: [zstd.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-983) · [LMX adapter: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16243) · [streaming_decompression.c:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_decompression.c&lang=en#line-20)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:983 (zstd: ZSTD_DStreamInSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-983) · [LMX adapter: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16243)


<a id="method-capi_c144a9956e42118b"></a>
## `ZSTD_DStreamOutSize`

< recommended size for output buffer. Guarantee to successfully flush at least one complete block in all circumstances.

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DStreamOutSize ( void )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c
{
    FILE* const fin  = fopen_orDie(fname, "rb");
    size_t const buffInSize = ZSTD_DStreamInSize();
    void*  const buffIn  = malloc_orDie(buffInSize);
    FILE* const fout = stdout;
    size_t const buffOutSize = ZSTD_DStreamOutSize();  /* Guarantee to successfully flush at least one complete compressed block in all circumstances. */
    void*  const buffOut = malloc_orDie(buffOutSize);

    ZSTD_DCtx* const dctx = ZSTD_createDCtx();
    CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");

    /* This loop assumes that the input file is one or more concatenated zstd
     * streams. This example won't work if there is trailing non-zstd data at
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_DStreamOutSize`](../archive.lm2#L16271):**

```lm2
archive\zstd\DStreamOutSize()
```

**C implementation:** [zstd.c:44892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44892)

Source: [zstd.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-984) · [LMX adapter: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16243) · [streaming_decompression.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_decompression.c&lang=en#line-23)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:984 (zstd: ZSTD_DStreamOutSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-984) · [LMX adapter: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16243)


<a id="method-capi_af69013399075e52"></a>
## `ZSTD_adjustCParams`

optimize params for a given `srcSize` and `dictSize`. `srcSize` can be unknown, in which case use ZSTD_CONTENTSIZE_UNKNOWN. `dictSize` must be `0` when there is no dictionary. cPar can be invalid : all parameters will be clamped within valid range in the @return struct. This function never fails (wide contract)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cPar` | `ZSTD_compressionParameters` | Zstandard compression settings supplied to the operation. † |
| `srcSize` | `ulonglong` | Uncompressed input length in bytes used to bound output or adapt compression parameters. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |

**LMX result type:** `ZSTD_compressionParameters`.

```c
ZSTDLIB_STATIC_API ZSTD_compressionParameters ZSTD_adjustCParams ( ZSTD_compressionParameters cPar , unsigned long long srcSize , size_t dictSize )
```

**Native result:** `ZSTD_compressionParameters`.

**Call shape [`ZSTD_adjustCParams`](../archive.lm2#L14427):**

```lm2
archive\zstd\adjustCParams(input_cPar input_srcSize input_dictSize)
```

**C implementation:** [zstd.c:25216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25216)

Source: [zstd.h:2032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2032) · [LMX adapter: archive.lm2:14414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14414) · [zstd.h:2038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2038) · [LMX adapter: archive.lm2:14414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14414)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2038 (zstd: ZSTD_adjustCParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2038) · [LMX adapter: archive.lm2:14414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14414)


<a id="method-capi_0638446e33efbb21"></a>
## `ZSTD_cParam_getBounds`

All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cParam` | `ZSTD_cParameter` | ZSTD_cParameter selecting the compression setting to change, query, or inspect. † |

**LMX result type:** `ZSTD_bounds`.

```c
ZSTDLIB_API ZSTD_bounds ZSTD_cParam_getBounds ( ZSTD_cParameter cParam )
```

**Result:** : a structure, ZSTD_bounds, which contains
- an error status field, which must be tested using ZSTD_isError()
- lower and upper bounds, both inclusive

**Call shape [`ZSTD_cParam_getBounds`](../archive.lm2#L14142):**

```lm2
archive\zstd\cParam_getBounds(input_cParam)
```

**C implementation:** [zstd.c:24002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24002)

Source: [zstd.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-575) · [LMX adapter: archive.lm2:14133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14133) · [zstd.h:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-582) · [LMX adapter: archive.lm2:14133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14133)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:582 (zstd: ZSTD_cParam_getBounds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-582) · [LMX adapter: archive.lm2:14133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14133)


<a id="method-capi_b869fe1f5d9a625d"></a>
## `ZSTD_checkCParams`

Ensure param values remain within authorized range.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `ZSTD_compressionParameters` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_checkCParams ( ZSTD_compressionParameters params )
```

**Result:** 0 on success, or an error code (can be checked with ZSTD_isError())

**Call shape [`ZSTD_checkCParams`](../archive.lm2#L14180):**

```lm2
archive\zstd\checkCParams(input_params)
```

**C implementation:** [zstd.c:24992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24992)

Source: [zstd.h:2027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2027) · [LMX adapter: archive.lm2:14173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14173) · [zstd.h:2030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2030) · [LMX adapter: archive.lm2:14173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14173)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2030 (zstd: ZSTD_checkCParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2030) · [LMX adapter: archive.lm2:14173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14173)


<a id="method-capi_401975d9a2ff1e21"></a>
## `ZSTD_compress`

Compresses `src` content as a single zstd compressed frame into already allocated `dst`. NOTE: Providing `dstCapacity >= ZSTD_compressBound(srcSize)` guarantees that zstd will have enough space to successfully compress the data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compress ( void * dst , size_t dstCapacity , const void * src , size_t srcSize , int compressionLevel )
```

**Result:** : compressed size written into `dst` (<= `dstCapacity),
or an error code if it fails (which can be tested using ZSTD_isError()).

**Upstream usage excerpt:**

```c

/* Compress.
 * If you are doing many compressions, you may want to reuse the context.
 * See the multiple_simple_compression.c example.
 */
size_t const cSize = ZSTD_compress(cBuff, cBuffSize, fBuff, fSize, 1);
CHECK_ZSTD(cSize);

saveFile_orDie(oname, cBuff, cSize);

/* success */
printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_compress`](../archive.lm2#L16037):**

```lm2
archive\zstd\compress(input_dst input_dstCapacity input_src input_srcSize input_compressionLevel)
```

**C implementation:** [zstd.c:29049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29049)

Source: [zstd.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-154) · [LMX adapter: archive.lm2:16019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16019) · [zstd.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-160) · [LMX adapter: archive.lm2:16019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16019) · [simple_compression.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fsimple_compression.c&lang=en#line-28)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:160 (zstd: ZSTD_compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-160) · [LMX adapter: archive.lm2:16019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16019)


<a id="method-capi_3168cdfe9fad46f0"></a>
## `ZSTD_compress2`

Behave the same as ZSTD_compressCCtx(), but compression parameters are set using the advanced API. (note that this entry point doesn't even expose a compression level parameter).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compress2 ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Result:** : compressed size written into `dst` (<= `dstCapacity),
or an error code if it fails (which can be tested using ZSTD_isError()).

**Call shape [`ZSTD_compress2`](../archive.lm2#L15060):**

```lm2
archive\zstd\compress2(input_cctx input_dst input_dstCapacity input_src input_srcSize)
```

<details>
<summary>Details from the library documentation</summary>

Behave the same as ZSTD_compressCCtx(), but compression parameters are set using the advanced API. (note that this entry point doesn't even expose a compression level parameter). ZSTD_compress2() always starts a new frame. Should cctx hold data from a previously unfinished frame, everything about it is forgotten. - Compression parameters are pushed into CCtx before starting compression, using ZSTD_CCtx_set*() - The function is always blocking, returns when compression is completed. NOTE: Providing `dstCapacity >= ZSTD_compressBound(srcSize)` guarantees that zstd will have enough space to successfully compress the data, though it is possible it fails for other reasons.

</details>

**C implementation:** [zstd.c:30179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-30179)

Source: [zstd.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-637) · [LMX adapter: archive.lm2:15042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15042) · [zstd.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-649) · [LMX adapter: archive.lm2:15042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15042)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:649 (zstd: ZSTD_compress2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-649) · [LMX adapter: archive.lm2:15042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15042)


<a id="method-capi_e7c80db3af5ed6a9"></a>
## `ZSTD_compressBegin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin ( ZSTD_CCtx * cctx , int compressionLevel )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form `ZSTD_compressBegin`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28887)

Source: [zstd.h:3100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3100) · [LMX description: archives_zstd.lmx:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-118)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3100 (zstd: ZSTD_compressBegin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3100) · [LMX description: archives_zstd.lmx:118](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-118)


<a id="method-capi_ed54e9830079d9da"></a>
## `ZSTD_compressBegin_advanced`

< pledgedSrcSize : If srcSize is not known at init time, use ZSTD_CONTENTSIZE_UNKNOWN

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `params` | `ZSTD_parameters` | Zstandard compression settings supplied to the operation. † |
| `pledgedSrcSize` | `ulonglong` | Total uncompressed source length promised for the frame, or the documented unknown-size sentinel. † |

```c
ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_advanced ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , ZSTD_parameters params , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) size_t`.

**Call form `ZSTD_compressBegin_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28857)

Source: [zstd.h:3114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3114) · [LMX description: archives_zstd.lmx:119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-119)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3114 (zstd: ZSTD_compressBegin_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3114) · [LMX description: archives_zstd.lmx:119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-119)


<a id="method-capi_bbbbd21d58448763"></a>
## `ZSTD_compressBegin_usingCDict`

< note: fails if cdict==NULL

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `cdict` | `const: @ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingCDict ( ZSTD_CCtx * cctx , const ZSTD_CDict * cdict )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form `ZSTD_compressBegin_usingCDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29471)

Source: [zstd.h:3104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3104) · [LMX description: archives_zstd.lmx:120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-120)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3104 (zstd: ZSTD_compressBegin_usingCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3104) · [LMX description: archives_zstd.lmx:120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-120)


<a id="method-capi_c233b9717fb39d2c"></a>
## `ZSTD_compressBegin_usingCDict_advanced`

compression parameters are already set within cdict. pledgedSrcSize must be correct. If srcSize is not known, use macro ZSTD_CONTENTSIZE_UNKNOWN

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `const: @ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `cdict` | `const: @ZSTD_CDict` | Prepared Zstandard compression dictionary. † |
| `fParams` | `const: ZSTD_frameParameters` | Frame-header settings for content-size presence, checksum, and dictionary-ID emission. † |
| `pledgedSrcSize` | `const: ulonglong` | Total uncompressed source length promised for the frame, or the documented unknown-size sentinel. † |

```c
ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingCDict_advanced ( ZSTD_CCtx * const cctx , const ZSTD_CDict * const cdict , ZSTD_frameParameters const fParams , unsigned long long const pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) size_t`.

**Call form `ZSTD_compressBegin_usingCDict_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29456)

Source: [zstd.h:3117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3117) · [LMX description: archives_zstd.lmx:121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-121)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3117 (zstd: ZSTD_compressBegin_usingCDict_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3117) · [LMX description: archives_zstd.lmx:121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-121)


<a id="method-capi_0186d65c5b0142f6"></a>
## `ZSTD_compressBegin_usingDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingDict ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , int compressionLevel )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form `ZSTD_compressBegin_usingDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28882)

Source: [zstd.h:3102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3102) · [LMX description: archives_zstd.lmx:122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-122)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3102 (zstd: ZSTD_compressBegin_usingDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3102) · [LMX description: archives_zstd.lmx:122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-122)


<a id="method-capi_fa9b04f6f2324929"></a>
## `ZSTD_compressBlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBlock ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Call form `ZSTD_compressBlock`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28426)

Source: [zstd.h:3285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3285) · [LMX description: archives_zstd.lmx:123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-123)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3285 (zstd: ZSTD_compressBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3285) · [LMX description: archives_zstd.lmx:123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-123)


<a id="method-capi_c8501e55fe98b393"></a>
## `ZSTD_compressBound`

< maximum compressed size in worst case single-pass scenario

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `srcSize` | `size_t` | Uncompressed input length in bytes used to bound output or adapt compression parameters. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compressBound ( size_t srcSize )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c

static void compress_orDie(const char* fname, const char* oname)
{
    size_t fSize;
    void* const fBuff = mallocAndLoadFile_orDie(fname, &fSize);
    size_t const cBuffSize = ZSTD_compressBound(fSize);
    void* const cBuff = malloc_orDie(cBuffSize);

    /* Compress.
     * If you are doing many compressions, you may want to reuse the context.
     * See the multiple_simple_compression.c example.
     */
    size_t const cSize = ZSTD_compress(cBuff, cBuffSize, fBuff, fSize, 1);
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_compressBound`](../archive.lm2#L16610):**

```lm2
archive\zstd\compressBound(input_srcSize)
```

**C implementation:** [zstd.c:23641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23641)

Source: [zstd.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-272) · [LMX adapter: archive.lm2:16604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16604) · [simple_compression.c:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fsimple_compression.c&lang=en#line-21)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:272 (zstd: ZSTD_compressBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-272) · [LMX adapter: archive.lm2:16604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16604)


<a id="method-capi_4d2b4f8b1c29abc9"></a>
## `ZSTD_compressCCtx`

Same as ZSTD_compress(), using an explicit ZSTD_CCtx. Important : in order to mirror `ZSTD_compress()` behavior, this function compresses at the requested compression level, __ignoring any other advanced parameter__ . If any advanced parameter was set using the advanced API, they will all be reset. Only @compressionLevel remains.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compressCCtx ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , int compressionLevel )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_compressCCtx`](../archive.lm2#L15111):**

```lm2
archive\zstd\compressCCtx(input_cctx input_dst input_dstCapacity input_src input_srcSize input_compressionLevel)
```

**C implementation:** [zstd.c:29039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29039)

Source: [zstd.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-306) · [LMX adapter: archive.lm2:15093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15093) · [zstd.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-314) · [LMX adapter: archive.lm2:15093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15093)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:314 (zstd: ZSTD_compressCCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-314) · [LMX adapter: archive.lm2:15093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15093)

<a id="scenario-zstd-reuse-context"></a>
**Reuse one context for different messages**

Create one compression context and process two messages of different lengths, changing the compression level for the second.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/archive.lm2"

ZstdReuseContext:
    return: int
    run:
        []char:
            first := "first packet"
            second := "second packet: longer and independent"
        @archive\zstd\ZSTD_CCtx: context := archive\createCCtx()
        if: context = 0
            return: 1
        [128]uchar: packed
        [64]uchar: restored
        int:
            failed := 0
            i := 0
        while: i < 2
            @char: message := @first[0]
            size_t: messageSize := length(first)
            if: i = 1
                message := @second[0]
                messageSize := length(second)
            size_t: count := archive\compressCCtx(context @packed[0] 128 message messageSize (1 + i * 4))
            if: archive\isError(count) != 0
                failed := 1
                break
            size_t: decoded := archive\decompress(@restored[0] 64 @packed[0] count)
            if: archive\isError(decoded) != 0 || decoded != messageSize
                failed := 1
                break
            if: Standard\memcmp(@restored[0] message messageSize) != 0
                failed := 1
                break
            i += 1
        if: archive\isError(archive\freeCCtx(context)) != 0 || failed != 0
            return: 1
        Standard\puts("zstd-reuse-context: ok")
        return: 0
```

Each resulting frame can be decoded independently. The context is released after both operations; the output buffers remain caller-owned.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-reuse-context.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-reuse-context.lm3&lang=en&ref=main#line-1)


<a id="method-capi_5ce93dc50fcf0be6"></a>
## `ZSTD_compressContinue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressContinue ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form `ZSTD_compressContinue`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28395)

Source: [zstd.h:3107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3107) · [LMX description: archives_zstd.lmx:126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-126)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3107 (zstd: ZSTD_compressContinue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3107) · [LMX description: archives_zstd.lmx:126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-126)


<a id="method-capi_f1da51615ff14a8d"></a>
## `ZSTD_compressEnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressEnd ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form `ZSTD_compressEnd`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28986)

Source: [zstd.h:3109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3109) · [LMX description: archives_zstd.lmx:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-127)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3109 (zstd: ZSTD_compressEnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3109) · [LMX description: archives_zstd.lmx:127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-127)


<a id="method-capi_6f432648a70fbf44"></a>
## `ZSTD_compressSequences`

Compress an array of ZSTD_Sequence, associated with @src buffer, into dst. contains the entire input (not just the literals). If @srcSize > sum(sequence.length), the remaining bytes are considered all literals If a dictionary is included, then the cctx should reference the dict (see: ZSTD_CCtx_refCDict(), ZSTD_CCtx_loadDictionary(), etc.). The entire source is compressed into a single frame.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `inSeqs` | `const: @ZSTD_Sequence` | Input sequence records containing literal lengths, match lengths, offsets, and optional block delimiters. † |
| `inSeqsSize` | `size_t` | Length or extent of the data referenced by `inSeqs`. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressSequences ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const ZSTD_Sequence * inSeqs , size_t inSeqsSize , const void * src , size_t srcSize )
```

**Result:** : final compressed size, or a ZSTD error code.

**Call shape [`ZSTD_compressSequences`](../archive.lm2#L15192):**

```lm2
archive\zstd\compressSequences(input_cctx input_dst input_dstCapacity input_inSeqs input_inSeqsSize input_src input_srcSize)
```

<details>
<summary>Details from the library documentation</summary>

The compression behavior changes based on cctx params. In particular:
If ZSTD_c_blockDelimiters == ZSTD_sf_noBlockDelimiters, the array of ZSTD_Sequence is expected to contain
no block delimiters (defined in ZSTD_Sequence). Block boundaries are roughly determined based on
the block size derived from the cctx, and sequences may be split. This is the default setting.

If ZSTD_c_blockDelimiters == ZSTD_sf_explicitBlockDelimiters, the array of ZSTD_Sequence is expected to contain
valid block delimiters (defined in ZSTD_Sequence). Behavior is undefined if no block delimiters are provided.

When ZSTD_c_blockDelimiters == ZSTD_sf_explicitBlockDelimiters, it's possible to decide generating repcodes
using the advanced parameter ZSTD_c_repcodeResolution. Repcodes will improve compression ratio, though the benefit
can vary greatly depending on Sequences. On the other hand, repcode resolution is an expensive operation.
By default, it's disabled at low (<10) compression levels, and enabled above the threshold (>=10).
ZSTD_c_repcodeResolution makes it possible to directly manage this processing in either direction.

If ZSTD_c_validateSequences == 0, this function blindly accepts the Sequences provided. Invalid Sequences cause undefined
behavior. If ZSTD_c_validateSequences == 1, then the function will detect invalid Sequences (see doc/zstd_compression_format.md for
specifics regarding offset/matchlength requirements) and then bail out and return an error.

In addition to the two adjustable experimental params, there are other important cctx params.
- ZSTD_c_minMatch MUST be set as less than or equal to the smallest match generated by the match finder. It has a minimum value of ZSTD_MINMATCH_MIN.
- ZSTD_c_compressionLevel accordingly adjusts the strength of the entropy coder, as it would in typical compression.
- ZSTD_c_windowLog affects offset validation: this function will return an error at higher debug levels if a provided offset
is larger than what the spec allows for a given window log and dictionary (if present). See: doc/zstd_compression_format.md

Note: Repcodes are, as of now, always re-calculated within this function, ZSTD_Sequence.rep is effectively unused.
Dev

Note: Once ability to ingest repcodes become available, the explicit block delims mode must respect those repcodes exactly,
and cannot emit an RLE block that disagrees with the repcode history.

</details>

**C implementation:** [zstd.c:30679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-30679)

Source: [zstd.h:1712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1712) · [LMX adapter: archive.lm2:15169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15169) · [zstd.h:1749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1749) · [LMX adapter: archive.lm2:15169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15169)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1749 (zstd: ZSTD_compressSequences)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1749) · [LMX adapter: archive.lm2:15169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15169)


<a id="method-capi_35a5ef2b5d261329"></a>
## `ZSTD_compressSequencesAndLiterals`

This is a variant of ZSTD_compressSequences() which, instead of receiving (src,srcSize) as input parameter, receives (literals,litSize), aka all the literals, already extracted and laid out into a single continuous buffer. This can be useful if the process generating the sequences also happens to generate the buffer of literals, thus skipping an extraction + caching stage.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `inSeqs` | `const: @ZSTD_Sequence` | Input sequence records containing literal lengths, match lengths, offsets, and optional block delimiters. † |
| `nbSequences` | `size_t` | Number of sequence records in inSeqs. † |
| `literals` | `const: @` | Contiguous bytes of all literals referenced by the input sequences. † |
| `litSize` | `size_t` | Number of literal bytes, equal to the sum of sequence literal lengths. † |
| `litBufCapacity` | `size_t` | Capacity of the literals buffer, at least eight bytes greater than litSize. † |
| `decompressedSize` | `size_t` | Exact uncompressed byte count represented by the sequences. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressSequencesAndLiterals ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const ZSTD_Sequence * inSeqs , size_t nbSequences , const void * literals , size_t litSize , size_t litBufCapacity , size_t decompressedSize )
```

**Result:** : final compressed size, or a ZSTD error code.

**Call shape [`ZSTD_compressSequencesAndLiterals`](../archive.lm2#L15164):**

```lm2
archive\zstd\compressSequencesAndLiterals(input_cctx input_dst input_dstCapacity input_inSeqs input_nbSequences input_literals input_litSize input_litBufCapacity input_decompressedSize)
```

<details>
<summary>Details from the library documentation</summary>

This is a variant of ZSTD_compressSequences() which, instead of receiving (src,srcSize) as input parameter, receives (literals,litSize), aka all the literals, already extracted and laid out into a single continuous buffer. This can be useful if the process generating the sequences also happens to generate the buffer of literals, thus skipping an extraction + caching stage.

It's a speed optimization, useful when the right conditions are met, but it also features the following limitations: - Only supports explicit delimiter mode - Currently does not support Sequences validation (so input Sequences are trusted) - Not compatible with frame checksum, which must be disabled - If any block is incompressible, will fail and return an error - @litSize must be == sum of all @.litLength fields in @inSeqs.

Any discrepancy will generate an error. - @litBufCapacity is the size of the underlying buffer into which literals are written, starting at address @literals. must be at least 8 bytes larger than @litSize. - @decompressedSize must be correct, and correspond to the sum of all Sequences. Any discrepancy will generate an error. - Each block must regenerate at most ZSTD_BLOCKSIZE_MAX bytes, or less with a smaller window or ZSTD_c_maxBlockSize. A larger block will generate an error.

</details>

**C implementation:** [zstd.c:31706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31706)

Source: [zstd.h:1755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1755) · [LMX adapter: archive.lm2:15139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15139) · [zstd.h:1776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1776) · [LMX adapter: archive.lm2:15139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15139)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1776 (zstd: ZSTD_compressSequencesAndLiterals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1776) · [LMX adapter: archive.lm2:15139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15139)


<a id="method-capi_3f70e5f5fba5fa85"></a>
## `ZSTD_compressStream`

Alternative for ZSTD_compressStream2(zcs, output, input, ZSTD_e_continue). NOTE: The return value is different. ZSTD_compressStream() returns a hint for the next read size (if non-zero and not an error). ZSTD_compressStream2() returns the minimum nb of bytes left to flush (if non-zero and not an error).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `output` | `@ZSTD_outBuffer` | Output buffer descriptor containing its address, capacity and write position. † |
| `input` | `@ZSTD_inBuffer` | Input buffer descriptor containing its address, size and consumption position. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compressStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output , ZSTD_inBuffer * input )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_compressStream`](../archive.lm2#L15325):**

```lm2
archive\zstd\compressStream(input_zcs input_output input_input)
```

**C implementation:** [zstd.c:29893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29893)

Source: [zstd.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-893) · [LMX adapter: archive.lm2:15313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15313) · [zstd.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-899) · [LMX adapter: archive.lm2:15313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15313)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:899 (zstd: ZSTD_compressStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-899) · [LMX adapter: archive.lm2:15313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15313)


<a id="method-capi_9f378ce5eb81d8eb"></a>
## `ZSTD_compressStream2`

Requires v1.4.0+ Behaves about the same as ZSTD_compressStream, with additional control on end directive. - Compression parameters are pushed into CCtx before starting compression, using ZSTD_CCtx_set*() - Compression parameters cannot be changed once compression is started (save a list of exceptions in multi-threading mode) - output->pos must be <= dstCapacity, input->pos must be <= srcSize - output->pos and input->pos will be updated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `output` | `@ZSTD_outBuffer` | Output buffer descriptor containing its address, capacity and write position. † |
| `input` | `@ZSTD_inBuffer` | Input buffer descriptor containing its address, size and consumption position. † |
| `endOp` | `ZSTD_EndDirective` | Continue, flush, or finish-frame directive for streaming compression. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compressStream2 ( ZSTD_CCtx * cctx , ZSTD_outBuffer * output , ZSTD_inBuffer * input , ZSTD_EndDirective endOp )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c
do {
    /* Compress into the output buffer and write all of the output to
     * the file so we can reuse the buffer next iteration.
     */
    ZSTD_outBuffer output = { buffOut, buffOutSize, 0 };
    size_t const remaining = ZSTD_compressStream2(cctx, &output , &input, mode);
    CHECK_ZSTD(remaining);
    fwrite_orDie(buffOut, output.pos, fout);
    /* If we're on the last chunk we're finished when zstd returns 0,
     * which means its consumed all the input AND finished the frame.
     * Otherwise, we're finished when we've consumed all the input.
     */
    finished = lastChunk ? (remaining == 0) : (input.pos == input.size);
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_compressStream2`](../archive.lm2#L15010):**

```lm2
archive\zstd\compressStream2(input_cctx input_output input_input input_endOp)
```

<details>
<summary>Details from the library documentation</summary>

Requires v1.4.0+ Behaves about the same as ZSTD_compressStream, with additional control on end directive. - Compression parameters are pushed into CCtx before starting compression, using ZSTD_CCtx_set*() - Compression parameters cannot be changed once compression is started (save a list of exceptions in multi-threading mode) - output->pos must be <= dstCapacity, input->pos must be <= srcSize - output->pos and input->pos will be updated.

They are guaranteed to remain below their respective limit. - endOp must be a valid directive - When nbWorkers==0 (default), function is blocking : it completes its job before returning to caller. - When nbWorkers>=1, function is non-blocking : it copies a portion of input, distributes jobs to internal worker threads, flush to output whatever is available, and then immediately returns, just indicating that there is some data remaining to be flushed.

The function nonetheless guarantees forward progress : it will return only after it reads or write at least 1+ byte. - Exception : if the first call requests a ZSTD_e_end directive and provides enough dstCapacity, the function delegates to ZSTD_compress2() which is always blocking. - @return provides a minimum amount of data remaining to be flushed from internal buffers or an error code, which can be tested using ZSTD_isError(). if @return != 0, flush is not fully completed, there is still some data left within internal buffers.

This is useful for ZSTD_e_flush, since in this case more flushes are necessary to empty all buffers. For ZSTD_e_end, @return == 0 when internal buffers are fully flushed and frame is completed. - after a ZSTD_e_end directive, if internal buffer is not fully flushed (@return != 0), only ZSTD_e_end or ZSTD_e_flush operations are allowed. Before starting a new compression job, or changing compression parameters, it is required to fully flush internal buffers. - note: if an operation ends with an error, it may leave @cctx in an undefined state.

Therefore, it's UB to invoke ZSTD_compressStream2() of ZSTD_compressStream() on such a state. In order to be re-employed after an error, a state must be reset, which can be done explicitly (ZSTD_CCtx_reset()), or is sometimes implied by methods starting a new compression job (ZSTD_initCStream(), ZSTD_compressCCtx())

</details>

**C implementation:** [zstd.c:30039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-30039)

Source: [zstd.h:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-826) · [LMX adapter: archive.lm2:14995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14995) · [zstd.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-853) · [LMX adapter: archive.lm2:14995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14995) · [streaming_compression.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_compression.c&lang=en#line-78)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:853 (zstd: ZSTD_compressStream2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-853) · [LMX adapter: archive.lm2:14995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14995)


<a id="method-capi_1324394bcea9a01a"></a>
## `ZSTD_compressStream2_simpleArgs`

Same as ZSTD_compressStream2(), but using only integral types as arguments. This variant might be helpful for binders from dynamic languages which have troubles handling structures containing memory pointers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `dstPos` | `@size_t` | Output cursor in bytes on entry, updated after produced destination data. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `srcPos` | `@size_t` | Input cursor in bytes on entry, updated to the position after consumed source data. † |
| `endOp` | `ZSTD_EndDirective` | Continue, flush, or finish-frame directive for streaming compression. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressStream2_simpleArgs ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , size_t * dstPos , const void * src , size_t srcSize , size_t * srcPos , ZSTD_EndDirective endOp )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_compressStream2_simpleArgs`](../archive.lm2#L15218):**

```lm2
archive\zstd\compressStream2_simpleArgs(input_cctx input_dst input_dstCapacity input_dstPos input_src input_srcSize input_srcPos input_endOp)
```

**C implementation:** [zstd.c:30157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-30157)

Source: [zstd.h:2501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2501) · [LMX adapter: archive.lm2:15197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15197) · [zstd.h:2507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2507) · [LMX adapter: archive.lm2:15197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15197)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2507 (zstd: ZSTD_compressStream2_simpleArgs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2507) · [LMX adapter: archive.lm2:15197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15197)


<a id="method-capi_c95e85baefd4e85b"></a>
## `ZSTD_compress_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `params` | `ZSTD_parameters` | Zstandard compression settings supplied to the operation. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_compress2" ) ZSTDLIB_STATIC_API size_t ZSTD_compress_advanced ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize , ZSTD_parameters params )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_compress2" ) size_t`.

**Call form `ZSTD_compress_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28993)

Source: [zstd.h:2067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2067) · [LMX description: archives_zstd.lmx:133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-133)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2067 (zstd: ZSTD_compress_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2067) · [LMX description: archives_zstd.lmx:133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-133)


<a id="method-capi_6769cf30a5489526"></a>
## `ZSTD_compress_usingCDict`

Compression using a digested Dictionary. Recommended when same dictionary is used multiple times. Note : compression level is _decided at dictionary creation time_, and frame parameters are hardcoded (dictID=yes, contentSize=yes, checksum=no)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `cdict` | `const: @ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compress_usingCDict ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const ZSTD_CDict * cdict )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c
 * advanced API: ZSTD_CCtx_setParameter(), ZSTD_CCtx_refCDict(),
 * and ZSTD_compress2().
 */
ZSTD_CCtx* const cctx = ZSTD_createCCtx();
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
size_t const cSize = ZSTD_compress_usingCDict(cctx, cBuff, cBuffSize, fBuff, fSize, cdict);
CHECK_ZSTD(cSize);

saveFile_orDie(oname, cBuff, cSize);

/* success */
printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_compress_usingCDict`](../archive.lm2#L15134):**

```lm2
archive\zstd\compress_usingCDict(input_cctx input_dst input_dstCapacity input_src input_srcSize input_cdict)
```

**C implementation:** [zstd.c:29504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29504)

Source: [zstd.h:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1042) · [LMX adapter: archive.lm2:15116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15116) · [zstd.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1047) · [LMX adapter: archive.lm2:15116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15116) · [dictionary_compression.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=en#line-55)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1047 (zstd: ZSTD_compress_usingCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1047) · [LMX adapter: archive.lm2:15116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15116)


<a id="method-capi_21ea11cd55880e80"></a>
## `ZSTD_compress_usingCDict_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `cdict` | `const: @ZSTD_CDict` | Prepared Zstandard compression dictionary. † |
| `fParams` | `ZSTD_frameParameters` | Frame-header settings for content-size presence, checksum, and dictionary-ID emission. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_compress2 with ZSTD_CCtx_loadDictionary" ) ZSTDLIB_STATIC_API size_t ZSTD_compress_usingCDict_advanced ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const ZSTD_CDict * cdict , ZSTD_frameParameters fParams )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_compress2 with ZSTD_CCtx_loadDictionary" ) size_t`.

**Call form `ZSTD_compress_usingCDict_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29491)

Source: [zstd.h:2079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2079) · [LMX description: archives_zstd.lmx:135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-135)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2079 (zstd: ZSTD_compress_usingCDict_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2079) · [LMX description: archives_zstd.lmx:135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-135)


<a id="method-capi_7a8d2bfc173590cd"></a>
## `ZSTD_compress_usingDict`

Compression at an explicit compression level using a Dictionary. A dictionary can be any arbitrary data segment (also called a prefix), or a buffer with specified information (see zdict.h). Note : This function loads the dictionary, resulting in significant startup delay. It's intended for a dictionary used only once. Note 2 : When `dict == NULL || dictSize < 8` no dictionary is used.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compress_usingDict ( ZSTD_CCtx * ctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize , int compressionLevel )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_compress_usingDict`](../archive.lm2#L15088):**

```lm2
archive\zstd\compress_usingDict(input_ctx input_dst input_dstCapacity input_src input_srcSize input_dict input_dictSize input_compressionLevel)
```

**C implementation:** [zstd.c:29024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29024)

Source: [zstd.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-990) · [LMX adapter: archive.lm2:15065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15065) · [zstd.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-997) · [LMX adapter: archive.lm2:15065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15065)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:997 (zstd: ZSTD_compress_usingDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-997) · [LMX adapter: archive.lm2:15065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15065)


<a id="method-capi_48a996bd5f8619db"></a>
## `ZSTD_createCCtx`

### Arguments

No arguments.

**LMX result type:** `@ZSTD_CCtx`.

```c
ZSTDLIB_API ZSTD_CCtx * ZSTD_createCCtx ( void )
```

**Native result:** `ZSTD_CCtx *`.

**Upstream usage excerpt:**

```c
 * This function writes the dictionary id, and content size into the header.
 * But, it doesn't use a checksum. You can control these options using the
 * advanced API: ZSTD_CCtx_setParameter(), ZSTD_CCtx_refCDict(),
 * and ZSTD_compress2().
 */
ZSTD_CCtx* const cctx = ZSTD_createCCtx();
CHECK(cctx != NULL, "ZSTD_createCCtx() failed!");
size_t const cSize = ZSTD_compress_usingCDict(cctx, cBuff, cBuffSize, fBuff, fSize, cdict);
CHECK_ZSTD(cSize);

saveFile_orDie(oname, cBuff, cSize);

/* success */
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_createCCtx`](../archive.lm2#L16204):**

```lm2
archive\zstd\createCCtx()
```

**C implementation:** [zstd.c:23668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23668)

Source: [zstd.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-303) · [LMX adapter: archive.lm2:16199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16199) · [dictionary_compression.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=en#line-53)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:303 (zstd: ZSTD_createCCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-303) · [LMX adapter: archive.lm2:16199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16199)


<a id="method-capi_3dc4ec7ad278a871"></a>
## `ZSTD_createCCtxParams`

ZSTD_CCtx_params : Quick howto : - ZSTD_createCCtxParams() : Create a ZSTD_CCtx_params structure - ZSTD_CCtxParams_setParameter() : Push parameters one by one into an existing ZSTD_CCtx_params structure. This is similar to ZSTD_CCtx_setParameter(). - ZSTD_CCtx_setParametersUsingCCtxParams() : Apply parameters to an existing CCtx. These parameters will be applied to all subsequent frames. - ZSTD_compressStream2() : Do compression using the CCtx. - ZSTD_freeCCtxParams() : Free the memory, accept NULL pointer.

### Arguments

No arguments.

**LMX result type:** `@ZSTD_CCtx_params`.

```c
ZSTDLIB_STATIC_API ZSTD_CCtx_params * ZSTD_createCCtxParams ( void )
```

**Native result:** `ZSTD_CCtx_params *`.

**Call shape [`ZSTD_createCCtxParams`](../archive.lm2#L16216):**

```lm2
archive\zstd\createCCtxParams()
```

<details>
<summary>Details from the library documentation</summary>

This can be used with ZSTD_estimateCCtxSize_advanced_usingCCtxParams()
for static allocation of CCtx for single-threaded compression.

</details>

**C implementation:** [zstd.c:23924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23924)

Source: [zstd.h:2437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2437) · [LMX adapter: archive.lm2:16207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16207) · [zstd.h:2454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2454) · [LMX adapter: archive.lm2:16207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16207)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2454 (zstd: ZSTD_createCCtxParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2454) · [LMX adapter: archive.lm2:16207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16207)


<a id="method-capi_2ef482ee099ffa8e"></a>
## `ZSTD_createCCtx_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Custom allocation and release callbacks with their allocator context. † |

**LMX result type:** `@ZSTD_CCtx`.

```c
ZSTDLIB_STATIC_API ZSTD_CCtx * ZSTD_createCCtx_advanced ( ZSTD_customMem customMem )
```

**Native result:** `ZSTD_CCtx *`.

**Call shape [`ZSTD_createCCtx_advanced`](../archive.lm2#L14202):**

```lm2
archive\zstd\createCCtx_advanced(input_customMem)
```

**C implementation:** [zstd.c:23687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23687)

Source: [zstd.h:1960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1960) · [LMX adapter: archive.lm2:14197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14197)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1960 (zstd: ZSTD_createCCtx_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1960) · [LMX adapter: archive.lm2:14197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14197)


<a id="method-capi_06471215fc1afac5"></a>
## `ZSTD_createCDict`

When compressing multiple messages or blocks using the same dictionary, it's recommended to digest the dictionary only once, since it's a costly operation. ZSTD_createCDict() will create a state from digesting a dictionary. The resulting state can be used for future compression operations with very limited startup cost.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `@ZSTD_CDict`.

```c
ZSTDLIB_API ZSTD_CDict * ZSTD_createCDict ( const void * dictBuffer , size_t dictSize , int compressionLevel )
```

**Native result:** `ZSTD_CDict *`.

**Upstream usage excerpt:**

```c
static ZSTD_CDict* createCDict_orDie(const char* dictFileName, int cLevel)
{
    size_t dictSize;
    printf("loading dictionary %s \n", dictFileName);
    void* const dictBuffer = mallocAndLoadFile_orDie(dictFileName, &dictSize);
    ZSTD_CDict* const cdict = ZSTD_createCDict(dictBuffer, dictSize, cLevel);
    CHECK(cdict != NULL, "ZSTD_createCDict() failed!");
    free(dictBuffer);
    return cdict;
}


static void compress(const char* fname, const char* oname, const ZSTD_CDict* cdict)
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_createCDict`](../archive.lm2#L14699):**

```lm2
archive\zstd\createCDict(input_dictBuffer input_dictSize input_compressionLevel)
```

<details>
<summary>Details from the library documentation</summary>

When compressing multiple messages or blocks using the same dictionary, it's recommended to digest the dictionary only once, since it's a costly operation. ZSTD_createCDict() will create a state from digesting a dictionary. The resulting state can be used for future compression operations with very limited startup cost.

ZSTD_CDict can be created once and shared by multiple threads concurrently, since its usage is read-only. can be released after ZSTD_CDict creation, because its content is copied within CDict. Note 1 : Consider experimental function `ZSTD_createCDict_byReference()` if you prefer to not duplicate @dictBuffer content. Note 2 : A ZSTD_CDict can be created from an empty @dictBuffer, in which case the only thing that it transports is the @compressionLevel.

This can be useful in a pipeline featuring ZSTD_compress_usingCDict() exclusively, expecting a ZSTD_CDict parameter with any data, including those without a known dictionary.

</details>

**C implementation:** [zstd.c:29307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29307)

Source: [zstd.h:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1022) · [LMX adapter: archive.lm2:14686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14686) · [zstd.h:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1034) · [LMX adapter: archive.lm2:14686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14686) · [dictionary_compression.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=en#line-33)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1034 (zstd: ZSTD_createCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1034) · [LMX adapter: archive.lm2:14686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14686)


<a id="method-capi_b6bcc1abbb1b473e"></a>
## `ZSTD_createCDict_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |
| `cParams` | `ZSTD_compressionParameters` | Zstandard compression settings supplied to the operation. † |
| `customMem` | `ZSTD_customMem` | Custom allocation and release callbacks with their allocator context. † |

**LMX result type:** `@ZSTD_CDict`.

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_advanced ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_compressionParameters cParams , ZSTD_customMem customMem )
```

**Native result:** `ZSTD_CDict *`.

**Call shape [`ZSTD_createCDict_advanced`](../archive.lm2#L14661):**

```lm2
archive\zstd\createCDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams input_customMem)
```

**C implementation:** [zstd.c:29215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29215)

Source: [zstd.h:1965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1965) · [LMX adapter: archive.lm2:14644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14644)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1965 (zstd: ZSTD_createCDict_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1965) · [LMX adapter: archive.lm2:14644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14644)


<a id="method-capi_5af12ec3d6fa4b3b"></a>
## `ZSTD_createCDict_advanced2`

This API is temporary and is expected to change or disappear in the future!

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |
| `cctxParams` | `const: @ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |
| `customMem` | `ZSTD_customMem` | Custom allocation and release callbacks with their allocator context. † |

**LMX result type:** `@ZSTD_CDict`.

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_advanced2 ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , const ZSTD_CCtx_params * cctxParams , ZSTD_customMem customMem )
```

**Native result:** `ZSTD_CDict *`.

**Call shape [`ZSTD_createCDict_advanced2`](../archive.lm2#L14639):**

```lm2
archive\zstd\createCDict_advanced2(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cctxParams input_customMem)
```

**C implementation:** [zstd.c:29292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29292)

Source: [zstd.h:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1988) · [LMX adapter: archive.lm2:14621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14621) · [zstd.h:1991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1991) · [LMX adapter: archive.lm2:14621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14621)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1991 (zstd: ZSTD_createCDict_advanced2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1991) · [LMX adapter: archive.lm2:14621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14621)


<a id="method-capi_64643ee7b93df014"></a>
## `ZSTD_createCDict_byReference`

Create a digested dictionary for compression Dictionary content is just referenced, not duplicated. As a consequence, `dictBuffer` **must** outlive CDict, and its content must remain unmodified throughout the lifetime of CDict. note: equivalent to ZSTD_createCDict_advanced(), with dictLoadMethod==ZSTD_dlm_byRef

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `@ZSTD_CDict`.

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_byReference ( const void * dictBuffer , size_t dictSize , int compressionLevel )
```

**Native result:** `ZSTD_CDict *`.

**Call shape [`ZSTD_createCDict_byReference`](../archive.lm2#L14709):**

```lm2
archive\zstd\createCDict_byReference(input_dictBuffer input_dictSize input_compressionLevel)
```

**C implementation:** [zstd.c:29318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29318)

Source: [zstd.h:2009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2009) · [LMX adapter: archive.lm2:14686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14686) · [zstd.h:2015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2015) · [LMX adapter: archive.lm2:14686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14686)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2015 (zstd: ZSTD_createCDict_byReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2015) · [LMX adapter: archive.lm2:14686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14686)


<a id="method-capi_de49286640ae8dd7"></a>
## `ZSTD_createCStream`

### Arguments

No arguments.

**LMX result type:** `@ZSTD_CStream`.

```c
ZSTDLIB_API ZSTD_CStream * ZSTD_createCStream ( void )
```

**Native result:** `ZSTD_CStream *`.

**Call shape [`ZSTD_createCStream`](../archive.lm2#L16224):**

```lm2
archive\zstd\createCStream()
```

**C implementation:** [zstd.c:29519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29519)

Source: [zstd.h:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-809) · [LMX adapter: archive.lm2:16219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16219)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:809 (zstd: ZSTD_createCStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-809) · [LMX adapter: archive.lm2:16219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16219)


<a id="method-capi_0c816f0d0bef0ce0"></a>
## `ZSTD_createCStream_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Custom allocation and release callbacks with their allocator context. † |

**LMX result type:** `@ZSTD_CStream`.

```c
ZSTDLIB_STATIC_API ZSTD_CStream * ZSTD_createCStream_advanced ( ZSTD_customMem customMem )
```

**Native result:** `ZSTD_CStream *`.

**Call shape [`ZSTD_createCStream_advanced`](../archive.lm2#L14211):**

```lm2
archive\zstd\createCStream_advanced(input_customMem)
```

**C implementation:** [zstd.c:29530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29530)

Source: [zstd.h:1961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1961) · [LMX adapter: archive.lm2:14206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14206)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1961 (zstd: ZSTD_createCStream_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1961) · [LMX adapter: archive.lm2:14206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14206)


<a id="method-capi_9717a8c1ea09e8b2"></a>
## `ZSTD_createDCtx`

### Arguments

No arguments.

**LMX result type:** `@ZSTD_DCtx`.

```c
ZSTDLIB_API ZSTD_DCtx * ZSTD_createDCtx ( void )
```

**Native result:** `ZSTD_DCtx *`.

**Upstream usage excerpt:**

```c
/* Decompress using the dictionary.
 * If you need to control the decompression parameters, then use the
 * advanced API: ZSTD_DCtx_setParameter(), ZSTD_DCtx_refDDict(), and
 * ZSTD_decompressDCtx().
 */
ZSTD_DCtx* const dctx = ZSTD_createDCtx();
CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");
size_t const dSize = ZSTD_decompress_usingDDict(dctx, rBuff, rSize, cBuff, cSize, ddict);
CHECK_ZSTD(dSize);
/* When zstd knows the content size, it will error if it doesn't match. */
CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

/* success */
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_createDCtx`](../archive.lm2#L16232):**

```lm2
archive\zstd\createDCtx()
```

**C implementation:** [zstd.c:43436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43436)

Source: [zstd.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-326) · [LMX adapter: archive.lm2:16227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16227) · [dictionary_decompression.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=en#line-62)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:326 (zstd: ZSTD_createDCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-326) · [LMX adapter: archive.lm2:16227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16227)


<a id="method-capi_b0b8b0ddbe49a107"></a>
## `ZSTD_createDCtx_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Custom allocation and release callbacks with their allocator context. † |

**LMX result type:** `@ZSTD_DCtx`.

```c
ZSTDLIB_STATIC_API ZSTD_DCtx * ZSTD_createDCtx_advanced ( ZSTD_customMem customMem )
```

**Native result:** `ZSTD_DCtx *`.

**Call shape [`ZSTD_createDCtx_advanced`](../archive.lm2#L14220):**

```lm2
archive\zstd\createDCtx_advanced(input_customMem)
```

**C implementation:** [zstd.c:43431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43431)

Source: [zstd.h:1962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1962) · [LMX adapter: archive.lm2:14215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14215)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1962 (zstd: ZSTD_createDCtx_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1962) · [LMX adapter: archive.lm2:14215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14215)


<a id="method-capi_6a8ab66afd95b092"></a>
## `ZSTD_createDDict`

Create a digested dictionary, ready to start decompression operation without startup delay. dictBuffer can be released after DDict creation, as its content is copied inside DDict.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |

**LMX result type:** `@ZSTD_DDict`.

```c
ZSTDLIB_API ZSTD_DDict * ZSTD_createDDict ( const void * dictBuffer , size_t dictSize )
```

**Native result:** `ZSTD_DDict *`.

**Upstream usage excerpt:**

```c
static ZSTD_DDict* createDict_orDie(const char* dictFileName)
{
    size_t dictSize;
    printf("loading dictionary %s \n", dictFileName);
    void* const dictBuffer = mallocAndLoadFile_orDie(dictFileName, &dictSize);
    ZSTD_DDict* const ddict = ZSTD_createDDict(dictBuffer, dictSize);
    CHECK(ddict != NULL, "ZSTD_createDDict() failed!");
    free(dictBuffer);
    return ddict;
}

static void decompress(const char* fname, const ZSTD_DDict* ddict)
{
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_createDDict`](../archive.lm2#L14462):**

```lm2
archive\zstd\createDDict(input_dictBuffer input_dictSize)
```

**C implementation:** [zstd.c:42976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42976)

Source: [zstd.h:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1055) · [LMX adapter: archive.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14453) · [zstd.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1058) · [LMX adapter: archive.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14453) · [dictionary_decompression.c:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=en#line-24)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1058 (zstd: ZSTD_createDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1058) · [LMX adapter: archive.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14453)


<a id="method-capi_d7e3c880dff31b96"></a>
## `ZSTD_createDDict_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |
| `customMem` | `ZSTD_customMem` | Custom allocation and release callbacks with their allocator context. † |

**LMX result type:** `@ZSTD_DDict`.

```c
ZSTDLIB_STATIC_API ZSTD_DDict * ZSTD_createDDict_advanced ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_customMem customMem )
```

**Native result:** `ZSTD_DDict *`.

**Call shape [`ZSTD_createDDict_advanced`](../archive.lm2#L14681):**

```lm2
archive\zstd\createDDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_customMem)
```

**C implementation:** [zstd.c:42960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42960)

Source: [zstd.h:1998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1998) · [LMX adapter: archive.lm2:14666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14666)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1998 (zstd: ZSTD_createDDict_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1998) · [LMX adapter: archive.lm2:14666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14666)


<a id="method-capi_5b939b11f335548d"></a>
## `ZSTD_createDDict_byReference`

Requires v1.6.0+ Create a digested dictionary, ready to start decompression operation without startup delay. Dictionary content is referenced, and therefore stays in dictBuffer. It is important that dictBuffer outlives DDict, it must remain read accessible throughout the lifetime of DDict

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |

**LMX result type:** `@ZSTD_DDict`.

```c
ZSTDLIB_API ZSTD_DDict * ZSTD_createDDict_byReference ( const void * dictBuffer , size_t dictSize )
```

**Native result:** `ZSTD_DDict *`.

**Call shape [`ZSTD_createDDict_byReference`](../archive.lm2#L14471):**

```lm2
archive\zstd\createDDict_byReference(input_dictBuffer input_dictSize)
```

**C implementation:** [zstd.c:42986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42986)

Source: [zstd.h:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1060) · [LMX adapter: archive.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14453) · [zstd.h:1065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1065) · [LMX adapter: archive.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14453)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1065 (zstd: ZSTD_createDDict_byReference)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1065) · [LMX adapter: archive.lm2:14453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14453)


<a id="method-capi_27799ab343d77f2b"></a>
## `ZSTD_createDStream`

### Arguments

No arguments.

**LMX result type:** `@ZSTD_DStream`.

```c
ZSTDLIB_API ZSTD_DStream * ZSTD_createDStream ( void )
```

**Native result:** `ZSTD_DStream *`.

**Call shape [`ZSTD_createDStream`](../archive.lm2#L16240):**

```lm2
archive\zstd\createDStream()
```

**C implementation:** [zstd.c:44867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44867)

Source: [zstd.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-941) · [LMX adapter: archive.lm2:16235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16235)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:941 (zstd: ZSTD_createDStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-941) · [LMX adapter: archive.lm2:16235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16235)


<a id="method-capi_23d5343fcde9726c"></a>
## `ZSTD_createDStream_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Custom allocation and release callbacks with their allocator context. † |

**LMX result type:** `@ZSTD_DStream`.

```c
ZSTDLIB_STATIC_API ZSTD_DStream * ZSTD_createDStream_advanced ( ZSTD_customMem customMem )
```

**Native result:** `ZSTD_DStream *`.

**Call shape [`ZSTD_createDStream_advanced`](../archive.lm2#L14229):**

```lm2
archive\zstd\createDStream_advanced(input_customMem)
```

**C implementation:** [zstd.c:44878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44878)

Source: [zstd.h:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1963) · [LMX adapter: archive.lm2:14224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14224)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1963 (zstd: ZSTD_createDStream_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1963) · [LMX adapter: archive.lm2:14224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14224)


<a id="method-capi_90a57ad6d60eae0c"></a>
## `ZSTD_createThreadPool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `numThreads` | `size_t` | Number of worker threads in the compression pool. † |

**LMX result type:** `@ZSTD_threadPool`.

```c
ZSTDLIB_STATIC_API ZSTD_threadPool * ZSTD_createThreadPool ( size_t numThreads )
```

**Native result:** `ZSTD_threadPool *`.

**Call shape [`ZSTD_createThreadPool`](../archive.lm2#L16579):**

```lm2
archive\zstd\createThreadPool(input_numThreads)
```

**C implementation:** [zstd.c:7925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-7925)

Source: [zstd.h:1983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1983) · [LMX adapter: archive.lm2:16574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16574)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1983 (zstd: ZSTD_createThreadPool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1983) · [LMX adapter: archive.lm2:16574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16574)


<a id="method-capi_566072334303ae06"></a>
## `ZSTD_dParam_getBounds`

All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dParam` | `ZSTD_dParameter` | ZSTD_dParameter selecting the decompression setting to change, query, or inspect. † |

**LMX result type:** `ZSTD_bounds`.

```c
ZSTDLIB_API ZSTD_bounds ZSTD_dParam_getBounds ( ZSTD_dParameter dParam )
```

**Result:** : a structure, ZSTD_bounds, which contains
- an error status field, which must be tested using ZSTD_isError()
- both lower and upper bounds, inclusive

**Call shape [`ZSTD_dParam_getBounds`](../archive.lm2#L14255):**

```lm2
archive\zstd\dParam_getBounds(input_dParam)
```

**C implementation:** [zstd.c:45023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45023)

Source: [zstd.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-696) · [LMX adapter: archive.lm2:14246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14246) · [zstd.h:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-703) · [LMX adapter: archive.lm2:14246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14246)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:703 (zstd: ZSTD_dParam_getBounds)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-703) · [LMX adapter: archive.lm2:14246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14246)


<a id="method-capi_2cf106090bb714d1"></a>
## `ZSTD_decodingBufferSize_min`

< when frame content size is not known, pass in frameContentSize == ZSTD_CONTENTSIZE_UNKNOWN

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `windowSize` | `ulonglong` | History-window size in bytes required by the compressed frame. † |
| `frameContentSize` | `ulonglong` | Frame's uncompressed content size, or the supported unknown-size sentinel. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decodingBufferSize_min ( unsigned long long windowSize , unsigned long long frameContentSize )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_decodingBufferSize_min`](../archive.lm2#L16631):**

```lm2
archive\zstd\decodingBufferSize_min(input_windowSize input_frameContentSize)
```

**C implementation:** [zstd.c:45195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45195)

Source: [zstd.h:3197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3197) · [LMX adapter: archive.lm2:16623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16623)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3197 (zstd: ZSTD_decodingBufferSize_min)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3197) · [LMX adapter: archive.lm2:16623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16623)


<a id="method-capi_ad16ae631e328c4a"></a>
## `ZSTD_decompress`

`compressedSize` : must be the _exact_ size of some number of compressed and/or skippable frames. Multiple compressed frames can be decompressed at once with this method. The result will be the concatenation of all decompressed frames, back to back. `dstCapacity` is an upper bound of originalSize to regenerate. First frame's decompressed size can be extracted using ZSTD_getFrameContentSize(). If maximum upper bound isn't known, prefer using streaming mode to decompress data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `compressedSize` | `size_t` | Length in bytes of the supplied compressed input. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompress ( void * dst , size_t dstCapacity , const void * src , size_t compressedSize )
```

**Result:** : the number of bytes decompressed into `dst` (<= `dstCapacity`),
or an errorCode if it fails (which can be tested using ZSTD_isError()).

**Upstream usage excerpt:**

```c
/* Decompress.
 * If you are doing many decompressions, you may want to reuse the context
 * and use ZSTD_decompressDCtx(). If you want to set advanced parameters,
 * use ZSTD_DCtx_setParameter().
 */
size_t const dSize = ZSTD_decompress(rBuff, rSize, cBuff, cSize);
CHECK_ZSTD(dSize);
/* When zstd knows the content size, it will error if it doesn't match. */
CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

/* success */
printf("%25s : %6u -> %7u \n", fname, (unsigned)cSize, (unsigned)rSize);

```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_decompress`](../archive.lm2#L15937):**

```lm2
archive\zstd\decompress(input_dst input_dstCapacity input_src input_compressedSize)
```

**C implementation:** [zstd.c:44373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44373)

Source: [zstd.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-164) · [LMX adapter: archive.lm2:15920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15920) · [zstd.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-173) · [LMX adapter: archive.lm2:15920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15920) · [simple_decompression.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fsimple_decompression.c&lang=en#line-37)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:173 (zstd: ZSTD_decompress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-173) · [LMX adapter: archive.lm2:15920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15920)


<a id="method-capi_5274d213365784b7"></a>
## `ZSTD_decompressBegin`

Initialize the bufferless decoder to start a new frame without a dictionary. Decompression parameters must be configured before calling this function. Call this function, ZSTD_decompressBegin_usingDict(), or ZSTD_decompressBegin_usingDDict() before the first ZSTD_decompressContinue() call for each frame, including after ZSTD_DCtx_reset(). Use the dictionary-taking variants when the frame requires a dictionary.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin ( ZSTD_DCtx * dctx )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_decompressBegin`](../archive.lm2#L16369):**

```lm2
archive\zstd\decompressBegin(input_dctx)
```

**C implementation:** [zstd.c:44747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44747)

Source: [zstd.h:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3199) · [LMX adapter: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16360) · [zstd.h:3206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3206) · [LMX adapter: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16360)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3206 (zstd: ZSTD_decompressBegin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3206) · [LMX adapter: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16360)


<a id="method-capi_3820e06f91e5ef2a"></a>
## `ZSTD_decompressBegin_usingDDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `ddict` | `const: @ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin_usingDDict ( ZSTD_DCtx * dctx , const ZSTD_DDict * ddict )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_decompressBegin_usingDDict`](../archive.lm2#L15612):**

```lm2
archive\zstd\decompressBegin_usingDDict(input_dctx input_ddict)
```

**C implementation:** [zstd.c:44792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44792)

Source: [zstd.h:3208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3208) · [LMX adapter: archive.lm2:15594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15594)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3208 (zstd: ZSTD_decompressBegin_usingDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3208) · [LMX adapter: archive.lm2:15594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15594)


<a id="method-capi_a3ef8128b5314c9a"></a>
## `ZSTD_decompressBegin_usingDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin_usingDict ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_decompressBegin_usingDict`](../archive.lm2#L15417):**

```lm2
archive\zstd\decompressBegin_usingDict(input_dctx input_dict input_dictSize)
```

**C implementation:** [zstd.c:44776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44776)

Source: [zstd.h:3207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3207) · [LMX adapter: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3207 (zstd: ZSTD_decompressBegin_usingDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3207) · [LMX adapter: archive.lm2:15381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381)


<a id="method-capi_bf8b1a4f34d984b4"></a>
## `ZSTD_decompressBlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_decompressBlock ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Call form `ZSTD_decompressBlock`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:47985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-47985)

Source: [zstd.h:3287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3287) · [LMX description: archives_zstd.lmx:160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-160)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3287 (zstd: ZSTD_decompressBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3287) · [LMX description: archives_zstd.lmx:160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-160)


<a id="method-capi_1f25ccb11bc703ff"></a>
## `ZSTD_decompressBound`

`src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `ulonglong`.

```c
ZSTDLIB_STATIC_API unsigned long long ZSTD_decompressBound ( const void * src , size_t srcSize )
```

**Result:** : - upper-bound for the decompressed size of all data in all successive frames
- if an error occurred: ZSTD_CONTENTSIZE_ERROR

note 1  : an error can occur if `src` contains an invalid or incorrectly formatted frame,
or the bound exceeds the largest returnable value, ZSTD_CONTENTSIZE_ERROR - 1.
note 2  : the upper-bound is exact when the decompressed size field is available in every ZSTD encoded frame of `src`.
When this exact size is representable, `ZSTD_findDecompressedSize` and `ZSTD_decompressBound` return the same value.
note 3  : when the decompressed size field isn't available, the upper-bound for that frame is calculated by:
upper-bound = # blocks * min(128 KB, Window_Size)

**Call shape [`ZSTD_decompressBound`](../archive.lm2#L14585):**

```lm2
archive\zstd\decompressBound(input_src input_srcSize)
```

**C implementation:** [zstd.c:43957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43957)

Source: [zstd.h:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1578) · [LMX adapter: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569) · [zstd.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1592) · [LMX adapter: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1592 (zstd: ZSTD_decompressBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1592) · [LMX adapter: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569)


<a id="method-capi_9c211fad7df28e49"></a>
## `ZSTD_decompressContinue`

Decode the next part of a frame initialized with ZSTD_decompressBegin() or one of its dictionary-taking variants. This function does not initialize the decoder. After finishing a frame or resetting the session, initialize the decoder again before calling this function for a new frame.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | must be the exact nb of bytes expected (see ZSTD_nextSrcSizeToDecompress()) |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressContinue ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_decompressContinue`](../archive.lm2#L15505):**

```lm2
archive\zstd\decompressContinue(input_dctx input_dst input_dstCapacity input_src input_srcSize)
```

**C implementation:** [zstd.c:44447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44447)

Source: [zstd.h:3212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3212) · [LMX adapter: archive.lm2:15489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15489) · [zstd.h:3218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3218) · [LMX adapter: archive.lm2:15489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15489) · [zstd.c:44444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44444)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3218 (zstd: ZSTD_decompressContinue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3218) · [LMX adapter: archive.lm2:15489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15489)


<a id="method-capi_bfaccc708e5dbecf"></a>
## `ZSTD_decompressDCtx`

Same as ZSTD_decompress(), requires an allocated ZSTD_DCtx. Compatible with sticky parameters (see below). The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only). See ZSTD_DCtx_refPrefix() for the effect on a referenced prefix.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompressDCtx ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_decompressDCtx`](../archive.lm2#L15517):**

```lm2
archive\zstd\decompressDCtx(input_dctx input_dst input_dstCapacity input_src input_srcSize)
```

**C implementation:** [zstd.c:44358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44358)

Source: [zstd.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-329) · [LMX adapter: archive.lm2:15489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15489) · [zstd.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-337) · [LMX adapter: archive.lm2:15489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15489)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:337 (zstd: ZSTD_decompressDCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-337) · [LMX adapter: archive.lm2:15489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15489)


<a id="method-capi_679d14c1ce5224b2"></a>
## `ZSTD_decompressStream`

Streaming decompression function.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Zstandard decompression context or stream state. † |
| `output` | `@ZSTD_outBuffer` | Output buffer descriptor containing its address, capacity and write position. † |
| `input` | `@ZSTD_inBuffer` | Input buffer descriptor containing its address, size and consumption position. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompressStream ( ZSTD_DStream * zds , ZSTD_outBuffer * output , ZSTD_inBuffer * input )
```

**Result:** : 0 when a frame is completely decoded and fully flushed,
or an error code, which can be tested using ZSTD_isError(),
or any other value > 0, which means there is some decoding or flushing to do to complete current frame.

Note: when an operation returns with an error code, the @zds state may be left in undefined state.
It's UB to invoke `ZSTD_decompressStream()` on such a state.
In order to re-use such a state, it must be first reset,
which can be done explicitly (`ZSTD_DCtx_reset(zds, ZSTD_reset_session_only)`),
or is implied for operations starting some new decompression job
(`ZSTD_initDStream()`, `ZSTD_decompressDCtx()`, `ZSTD_decompress_usingDict()`, `ZSTD_decompress_usingDDict()`).
The single-shot functions also leave the session clean:
streaming can start a new frame afterwards without an explicit reset.

**Upstream usage excerpt:**

```c
         * reset the context when a frame is complete. Still, calling
         * ZSTD_DCtx_reset() can be useful to reset the context to a clean
         * state, for instance if the last decompression call returned an
         * error.
         */
        size_t const ret = ZSTD_decompressStream(dctx, &output , &input);
        CHECK_ZSTD(ret);
        fwrite_orDie(buffOut, output.pos, fout);
        lastRet = ret;
    }
}

if (isEmpty) {
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_decompressStream`](../archive.lm2#L15654):**

```lm2
archive\zstd\decompressStream(input_zds input_output input_input)
```

<details>
<summary>Details from the library documentation</summary>

Streaming decompression function. Call repetitively to consume full input updating it as necessary. Function will update both input and output `pos` fields exposing current state via these fields: - `input.pos < input.size`, some input remaining and caller should provide remaining input on the next call. - `output.pos < output.size`, decoder flushed internal output buffer. - `output.pos == output.size`, unflushed data potentially present in the internal buffers, check ZSTD_decompressStream() @return value, if > 0, invoke it again to flush remaining data to output. Note : with no additional input, amount of data flushed <= ZSTD_BLOCKSIZE_MAX.

</details>

**C implementation:** [zstd.c:45293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45293)

Source: [zstd.h:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-956) · [LMX adapter: archive.lm2:15633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15633) · [zstd.h:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-981) · [LMX adapter: archive.lm2:15633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15633) · [streaming_decompression.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_decompression.c&lang=en#line-56)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:981 (zstd: ZSTD_decompressStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-981) · [LMX adapter: archive.lm2:15633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15633)


<a id="method-capi_de82321fd284fd28"></a>
## `ZSTD_decompressStream_simpleArgs`

Same as ZSTD_decompressStream(), but using only integral types as arguments. This can be helpful for binders from dynamic languages which have troubles handling structures containing memory pointers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `dstPos` | `@size_t` | Output cursor in bytes on entry, updated after produced destination data. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `srcPos` | `@size_t` | Input cursor in bytes on entry, updated to the position after consumed source data. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressStream_simpleArgs ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , size_t * dstPos , const void * src , size_t srcSize , size_t * srcPos )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_decompressStream_simpleArgs`](../archive.lm2#L15589):**

```lm2
archive\zstd\decompressStream_simpleArgs(input_dctx input_dst input_dstCapacity input_dstPos input_src input_srcSize input_srcPos)
```

**C implementation:** [zstd.c:45621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45621)

Source: [zstd.h:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2679) · [LMX adapter: archive.lm2:15570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15570) · [zstd.h:2685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2685) · [LMX adapter: archive.lm2:15570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15570)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2685 (zstd: ZSTD_decompressStream_simpleArgs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2685) · [LMX adapter: archive.lm2:15570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15570)


<a id="method-capi_9300c14320bcd1df"></a>
## `ZSTD_decompress_usingDDict`

Decompression using a digested Dictionary. Recommended when same dictionary is used multiple times. Uses the supplied DDict, regardless of dictionaries referenced in dctx. The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `ddict` | `const: @ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompress_usingDDict ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const ZSTD_DDict * ddict )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c
 * advanced API: ZSTD_DCtx_setParameter(), ZSTD_DCtx_refDDict(), and
 * ZSTD_decompressDCtx().
 */
ZSTD_DCtx* const dctx = ZSTD_createDCtx();
CHECK(dctx != NULL, "ZSTD_createDCtx() failed!");
size_t const dSize = ZSTD_decompress_usingDDict(dctx, rBuff, rSize, cBuff, cSize, ddict);
CHECK_ZSTD(dSize);
/* When zstd knows the content size, it will error if it doesn't match. */
CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

/* success */
printf("%25s : %6u -> %7u \n", fname, (unsigned)cSize, (unsigned)rSize);

```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_decompress_usingDDict`](../archive.lm2#L15565):**

```lm2
archive\zstd\decompress_usingDDict(input_dctx input_dst input_dstCapacity input_src input_srcSize input_ddict)
```

**C implementation:** [zstd.c:44851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44851)

Source: [zstd.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1072) · [LMX adapter: archive.lm2:15547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15547) · [zstd.h:1078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1078) · [LMX adapter: archive.lm2:15547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15547) · [dictionary_decompression.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=en#line-64)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1078 (zstd: ZSTD_decompress_usingDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1078) · [LMX adapter: archive.lm2:15547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15547)


<a id="method-capi_b3552a02896e9e53"></a>
## `ZSTD_decompress_usingDict`

Decompression using a known Dictionary. Dictionary must be identical to the one used during compression. Note : This function loads the dictionary, resulting in significant startup delay. It's intended for a dictionary used only once. Note : When `dict == NULL || dictSize < 8` no dictionary is used. Note : The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompress_usingDict ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_decompress_usingDict`](../archive.lm2#L15542):**

```lm2
archive\zstd\decompress_usingDict(input_dctx input_dst input_dstCapacity input_src input_srcSize input_dict input_dictSize)
```

**C implementation:** [zstd.c:44330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44330)

Source: [zstd.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1003) · [LMX adapter: archive.lm2:15522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15522) · [zstd.h:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1011) · [LMX adapter: archive.lm2:15522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15522)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1011 (zstd: ZSTD_decompress_usingDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1011) · [LMX adapter: archive.lm2:15522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15522)


<a id="method-capi_e6c5d428dab7e149"></a>
## `ZSTD_decompressionMargin`

Zstd supports in-place decompression, where the input and output buffers overlap. In this case, the output buffer must be at least (Margin + Output_Size) bytes large, and the input buffer must be at the end of the output buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | The compressed frame(s) |
| `srcSize` | `size_t` | The size of the compressed frame(s) |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressionMargin ( const void * src , size_t srcSize )
```

**Result:** The decompression margin or an error that can be checked with ZSTD_isError().

**Call shape [`ZSTD_decompressionMargin`](../archive.lm2#L14523):**

```lm2
archive\zstd\decompressionMargin(input_src input_srcSize)
```

<details>
<summary>Details from the library documentation</summary>

_______________________ Output Buffer ________________________
|                                                              |
|                                        ____ Input Buffer ____|
|                                       |                      |
v                                       v                      v
|---------------------------------------|-----------|----------|
^                                                   ^          ^
|___________________ Output_Size ___________________|_ Margin _|

NOTE: See also ZSTD_DECOMPRESSION_MARGIN().
NOTE: This applies only to single-pass decompression through ZSTD_decompress() or
ZSTD_decompressDCtx().
NOTE: This function supports multi-frame input.

</details>

Source: [zstd.h:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1605) · [LMX adapter: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512) · [zstd.h:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1628) · [LMX adapter: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1628 (zstd: ZSTD_decompressionMargin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1628) · [LMX adapter: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)


<a id="method-capi_dfaf2482220625de"></a>
## `ZSTD_defaultCLevel`

< default compression level, specified by ZSTD_CLEVEL_DEFAULT, requires v1.5.0+

### Arguments

No arguments.

**LMX result type:** `int`.

```c
ZSTDLIB_API int ZSTD_defaultCLevel ( void )
```

**Native result:** `int`.

**Call shape [`ZSTD_defaultCLevel`](../archive.lm2#L16175):**

```lm2
archive\zstd\defaultCLevel()
```

**C implementation:** [zstd.c:31933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31933)

Source: [zstd.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-286) · [LMX adapter: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16169)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:286 (zstd: ZSTD_defaultCLevel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-286) · [LMX adapter: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16169)


<a id="method-capi_fe1d50c3f54854fe"></a>
## `ZSTD_endStream`

Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_end).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `output` | `@ZSTD_outBuffer` | Output buffer descriptor containing its address, capacity and write position. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_endStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_endStream`](../archive.lm2#L15301):**

```lm2
archive\zstd\endStream(input_zcs input_output)
```

**C implementation:** [zstd.c:31777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31777)

Source: [zstd.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-902) · [LMX adapter: archive.lm2:15293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15293) · [zstd.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-903) · [LMX adapter: archive.lm2:15293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15293)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:903 (zstd: ZSTD_endStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-903) · [LMX adapter: archive.lm2:15293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15293)


<a id="method-capi_71d2b336e05d254d"></a>
## `ZSTD_estimateCCtxSize`

ZSTD_estimate*() : These functions make it possible to estimate memory usage of a future {D,C}Ctx, before its creation. This is useful in combination with ZSTD_initStatic(), which makes it possible to employ a static buffer for ZSTD_CCtx* state.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `maxCompressionLevel` | `int` | Highest compression level that the estimated context or stream must support. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCCtxSize ( int maxCompressionLevel )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateCCtxSize`](../archive.lm2#L14400):**

```lm2
archive\zstd\estimateCCtxSize(input_maxCompressionLevel)
```

<details>
<summary>Details from the library documentation</summary>

ZSTD_estimateCCtxSize() will provide a memory budget large enough
to compress data of any size using one-shot compression ZSTD_compressCCtx() or ZSTD_compress2()
associated with any compression level up to max specified one.
The estimate will assume the input may be arbitrarily large,
which is the worst case.

Note that the size estimation is specific for one-shot compression,
it is not valid for streaming (see ZSTD_estimateCStreamSize*())
nor other potential ways of using a ZSTD_CCtx* state.

When srcSize can be bound by a known and rather "small" value,
this knowledge can be used to provide a tighter budget estimation
because the ZSTD_CCtx* state will need less memory for small inputs.
This tighter estimation can be provided by employing more advanced functions
ZSTD_estimateCCtxSize_usingCParams(), which can be used in tandem with ZSTD_getCParams(),
and ZSTD_estimateCCtxSize_usingCCtxParams(), which can be used in tandem with ZSTD_CCtxParams_setParameter().
Both can be used to estimate memory using custom compression parameters and arbitrary srcSize limits.

Note : only single-threaded compression is supported.
ZSTD_estimateCCtxSize_usingCCtxParams() will return an error code if ZSTD_c_nbWorkers is >= 1.

</details>

**C implementation:** [zstd.c:25407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25407)

Source: [zstd.h:1826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1826) · [LMX adapter: archive.lm2:14392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14392) · [zstd.h:1853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1853) · [LMX adapter: archive.lm2:14392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14392)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1853 (zstd: ZSTD_estimateCCtxSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1853) · [LMX adapter: archive.lm2:14392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14392)


<a id="method-capi_63daf399bfb00f0a"></a>
## `ZSTD_estimateCCtxSize_usingCCtxParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `const: @ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCCtxSize_usingCCtxParams ( const ZSTD_CCtx_params * params )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateCCtxSize_usingCCtxParams`](../archive.lm2#L16453):**

```lm2
archive\zstd\estimateCCtxSize_usingCCtxParams(input_params)
```

**C implementation:** [zstd.c:25358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25358)

Source: [zstd.h:1855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1855) · [LMX adapter: archive.lm2:16448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16448)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1855 (zstd: ZSTD_estimateCCtxSize_usingCCtxParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1855) · [LMX adapter: archive.lm2:16448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16448)


<a id="method-capi_d7d6a878e04b7eca"></a>
## `ZSTD_estimateCCtxSize_usingCParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cParams` | `ZSTD_compressionParameters` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCCtxSize_usingCParams ( ZSTD_compressionParameters cParams )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateCCtxSize_usingCParams`](../archive.lm2#L14164):**

```lm2
archive\zstd\estimateCCtxSize_usingCParams(input_cParams)
```

**C implementation:** [zstd.c:25377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25377)

Source: [zstd.h:1854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1854) · [LMX adapter: archive.lm2:14159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14159)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1854 (zstd: ZSTD_estimateCCtxSize_usingCParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1854) · [LMX adapter: archive.lm2:14159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14159)


<a id="method-capi_7b98909dc81e2d4a"></a>
## `ZSTD_estimateCDictSize`

ZSTD_estimate?DictSize() : ZSTD_estimateCDictSize() will bet that src size is relatively "small", and content is copied, like ZSTD_createCDict(). ZSTD_estimateCDictSize_advanced() makes it possible to control compression parameters precisely, like ZSTD_createCDict_advanced(). These estimates return an error code if dictSize is too large. Check the result with ZSTD_isError(). Note : dictionaries created by reference (`ZSTD_dlm_byRef`) are logically smaller.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCDictSize ( size_t dictSize , int compressionLevel )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateCDictSize`](../archive.lm2#L16156):**

```lm2
archive\zstd\estimateCDictSize(input_dictSize input_compressionLevel)
```

**C implementation:** [zstd.c:29109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29109)

Source: [zstd.h:1884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1884) · [LMX adapter: archive.lm2:16145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16145) · [zstd.h:1891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1891) · [LMX adapter: archive.lm2:16145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16145)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1891 (zstd: ZSTD_estimateCDictSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1891) · [LMX adapter: archive.lm2:16145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16145)


<a id="method-capi_5af7d6123f171e3b"></a>
## `ZSTD_estimateCDictSize_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |
| `cParams` | `ZSTD_compressionParameters` | Zstandard compression settings supplied to the operation. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCDictSize_advanced ( size_t dictSize , ZSTD_compressionParameters cParams , ZSTD_dictLoadMethod_e dictLoadMethod )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateCDictSize_advanced`](../archive.lm2#L16127):**

```lm2
archive\zstd\estimateCDictSize_advanced(input_dictSize input_cParams input_dictLoadMethod)
```

**C implementation:** [zstd.c:29096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29096)

Source: [zstd.h:1892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1892) · [LMX adapter: archive.lm2:16117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16117)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1892 (zstd: ZSTD_estimateCDictSize_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1892) · [LMX adapter: archive.lm2:16117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16117)


<a id="method-capi_54b1dee9d87ca3d2"></a>
## `ZSTD_estimateCStreamSize`

ZSTD_estimateCStreamSize() will provide a memory budget large enough for streaming compression using any compression level up to the max specified one. It will also consider src size to be arbitrarily "large", which is a worst case scenario. If srcSize is known to always be small, ZSTD_estimateCStreamSize_usingCParams() can provide a tighter estimation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `maxCompressionLevel` | `int` | Highest compression level that the estimated context or stream must support. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCStreamSize ( int maxCompressionLevel )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateCStreamSize`](../archive.lm2#L14409):**

```lm2
archive\zstd\estimateCStreamSize(input_maxCompressionLevel)
```

<details>
<summary>Details from the library documentation</summary>

ZSTD_estimateCStreamSize() will provide a memory budget large enough for streaming compression using any compression level up to the max specified one. It will also consider src size to be arbitrarily "large", which is a worst case scenario. If srcSize is known to always be small, ZSTD_estimateCStreamSize_usingCParams() can provide a tighter estimation.

ZSTD_estimateCStreamSize_usingCParams() can be used in tandem with ZSTD_getCParams() to create cParams from compressionLevel. ZSTD_estimateCStreamSize_usingCCtxParams() can be used in tandem with ZSTD_CCtxParams_setParameter(). Only single-threaded compression is supported.

This function will return an error code if ZSTD_c_nbWorkers is >= 1. Note : CStream size estimation is only correct for single-threaded compression. ZSTD_estimateCStreamSize_usingCCtxParams() will return an error code if ZSTD_c_nbWorkers is >= 1.

Note 2 : ZSTD_estimateCStreamSize* functions are not compatible with the Block-Level Sequence Producer API at this time. Size estimates assume that no external sequence producer is registered.

ZSTD_DStream memory budget depends on frame's window Size.
This information can be passed manually, using ZSTD_estimateDStreamSize,
or deducted from a valid frame Header, using ZSTD_estimateDStreamSize_fromFrame();
Any frame requesting a window size larger than max specified one will be rejected.
Note : if streaming is init with function ZSTD_init?Stream_usingDict(),
an internal ?Dict will be created, which additional size is not estimated here.
In this case, get total size by adding ZSTD_estimate?DictSize

</details>

**C implementation:** [zstd.c:25466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25466)

Source: [zstd.h:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1858) · [LMX adapter: archive.lm2:14392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14392) · [zstd.h:1878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1878) · [LMX adapter: archive.lm2:14392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14392)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1878 (zstd: ZSTD_estimateCStreamSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1878) · [LMX adapter: archive.lm2:14392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14392)


<a id="method-capi_e17b59ec85ca081b"></a>
## `ZSTD_estimateCStreamSize_usingCCtxParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `const: @ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCStreamSize_usingCCtxParams ( const ZSTD_CCtx_params * params )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateCStreamSize_usingCCtxParams`](../archive.lm2#L16458):**

```lm2
archive\zstd\estimateCStreamSize_usingCCtxParams(input_params)
```

**C implementation:** [zstd.c:25419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25419)

Source: [zstd.h:1880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1880) · [LMX adapter: archive.lm2:16448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16448)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1880 (zstd: ZSTD_estimateCStreamSize_usingCCtxParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1880) · [LMX adapter: archive.lm2:16448](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16448)


<a id="method-capi_af004c4456b31fea"></a>
## `ZSTD_estimateCStreamSize_usingCParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cParams` | `ZSTD_compressionParameters` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCStreamSize_usingCParams ( ZSTD_compressionParameters cParams )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateCStreamSize_usingCParams`](../archive.lm2#L14169):**

```lm2
archive\zstd\estimateCStreamSize_usingCParams(input_cParams)
```

**C implementation:** [zstd.c:25443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25443)

Source: [zstd.h:1879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1879) · [LMX adapter: archive.lm2:14159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14159)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1879 (zstd: ZSTD_estimateCStreamSize_usingCParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1879) · [LMX adapter: archive.lm2:14159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14159)


<a id="method-capi_4593046add561c9c"></a>
## `ZSTD_estimateDCtxSize`

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDCtxSize ( void )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateDCtxSize`](../archive.lm2#L16276):**

```lm2
archive\zstd\estimateDCtxSize()
```

**C implementation:** [zstd.c:43353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43353)

Source: [zstd.h:1856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1856) · [LMX adapter: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16243)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1856 (zstd: ZSTD_estimateDCtxSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1856) · [LMX adapter: archive.lm2:16243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16243)


<a id="method-capi_e774c65661fac9f3"></a>
## `ZSTD_estimateDDictSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDDictSize ( size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateDDictSize`](../archive.lm2#L16140):**

```lm2
archive\zstd\estimateDDictSize(input_dictSize input_dictLoadMethod)
```

**C implementation:** [zstd.c:43030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43030)

Source: [zstd.h:1893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1893) · [LMX adapter: archive.lm2:16132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16132)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1893 (zstd: ZSTD_estimateDDictSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1893) · [LMX adapter: archive.lm2:16132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16132)


<a id="method-capi_b12d9dc9727f1800"></a>
## `ZSTD_estimateDStreamSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `maxWindowSize` | `size_t` | Maximum decompression history-window size in bytes. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDStreamSize ( size_t maxWindowSize )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateDStreamSize`](../archive.lm2#L16570):**

```lm2
archive\zstd\estimateDStreamSize(input_maxWindowSize)
```

**C implementation:** [zstd.c:45200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45200)

Source: [zstd.h:1881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1881) · [LMX adapter: archive.lm2:16565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16565)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1881 (zstd: ZSTD_estimateDStreamSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1881) · [LMX adapter: archive.lm2:16565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16565)


<a id="method-capi_a522d9c627454efb"></a>
## `ZSTD_estimateDStreamSize_fromFrame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | Encoded frame bytes whose header or skippable payload is inspected. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDStreamSize_fromFrame ( const void * src , size_t srcSize )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateDStreamSize_fromFrame`](../archive.lm2#L14529):**

```lm2
archive\zstd\estimateDStreamSize_fromFrame(input_src input_srcSize)
```

**C implementation:** [zstd.c:45208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45208)

Source: [zstd.h:1882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1882) · [LMX adapter: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1882 (zstd: ZSTD_estimateDStreamSize_fromFrame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1882) · [LMX adapter: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)


<a id="method-capi_b20cfa599edf96bd"></a>
## `ZSTD_findDecompressedSize`

`src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `ulonglong`.

```c
ZSTDLIB_STATIC_API unsigned long long ZSTD_findDecompressedSize ( const void * src , size_t srcSize )
```

**Result:** : - decompressed size of all data in all successive frames
- if the decompressed size cannot be determined: ZSTD_CONTENTSIZE_UNKNOWN
- if an error occurred: ZSTD_CONTENTSIZE_ERROR

note 1 : decompressed size is an optional field, that may not be present, especially in streaming mode. When `return==ZSTD_CONTENTSIZE_UNKNOWN`, data to decompress could be any size. In which case, it's necessary to use streaming mode to decompress data.
note 2 : decompressed size is always present when compression is done with ZSTD_compress()
note 3 : decompressed size can be very large (64-bits value),
potentially larger than what local system can handle as a single memory segment.

In which case, it's necessary to use streaming mode to decompress data.
note 4 : If source is untrusted, decompressed size could be wrong or intentionally modified. Always ensure result fits within application's authorized limits. Each application can set its own limits.
note 5 : ZSTD_findDecompressedSize handles multiple frames, and so it must traverse the input to
read each contained frame header.

This is fast as most of the data is skipped,
however it does mean that all frame data must be present and valid.

**Call shape [`ZSTD_findDecompressedSize`](../archive.lm2#L14605):**

```lm2
archive\zstd\findDecompressedSize(input_src input_srcSize)
```

**C implementation:** [zstd.c:43786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43786)

Source: [zstd.h:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1555) · [LMX adapter: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569) · [zstd.h:1576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1576) · [LMX adapter: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1576 (zstd: ZSTD_findDecompressedSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1576) · [LMX adapter: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569)


<a id="method-capi_aa79a7c76921c349"></a>
## `ZSTD_findFrameCompressedSize`

Requires v1.4.0+ `src` should point to the start of a ZSTD frame or skippable frame. `srcSize` must be >= first frame size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_findFrameCompressedSize ( const void * src , size_t srcSize )
```

**Result:** : the compressed size of the first frame starting at `src`,
suitable to pass as `srcSize` to `ZSTD_decompress` or similar,
or an error code if input is invalid
Note 1: this method is called _find*() because it's not enough to read the header,
it may have to scan through the frame's content, to reach its end.
Note 2: this method also works with Skippable Frames. In which case,
it returns the size of the complete skippable frame,
which is always equal to its content size + 8 bytes for headers.

**Call shape [`ZSTD_findFrameCompressedSize`](../archive.lm2#L14542):**

```lm2
archive\zstd\findFrameCompressedSize(input_src input_srcSize)
```

<a id="worked-capi_aa79a7c76921c349"></a>
**LMX example · `ZSTD_findFrameCompressedSize`**

Compare the result of `findFrameCompressedSize` with a reference value `expected` of the same type.

```lm2
size_t: observed := archive\zstd\findFrameCompressedSize(src srcSize)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [zstd.c:43946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43946)

Source: [zstd.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-216) · [LMX adapter: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512) · [zstd.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-227) · [LMX adapter: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:227 (zstd: ZSTD_findFrameCompressedSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-227) · [LMX adapter: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)


<a id="method-capi_0edae9e26573f9c2"></a>
## `ZSTD_flushStream`

Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_flush).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `output` | `@ZSTD_outBuffer` | Output buffer descriptor containing its address, capacity and write position. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_flushStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_flushStream`](../archive.lm2#L15308):**

```lm2
archive\zstd\flushStream(input_zcs input_output)
```

**C implementation:** [zstd.c:31770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31770)

Source: [zstd.h:900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-900) · [LMX adapter: archive.lm2:15293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15293) · [zstd.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-901) · [LMX adapter: archive.lm2:15293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15293)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:901 (zstd: ZSTD_flushStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-901) · [LMX adapter: archive.lm2:15293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15293)


<a id="method-capi_d0600b77263e088d"></a>
## `ZSTD_frameHeaderSize`

srcSize must be large enough, aka >= ZSTD_FRAMEHEADERSIZE_PREFIX.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | Encoded frame bytes whose header or skippable payload is inspected. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_frameHeaderSize ( const void * src , size_t srcSize )
```

**Result:** : size of the Frame Header,
or an error code (if srcSize is too small)

**Call shape [`ZSTD_frameHeaderSize`](../archive.lm2#L14550):**

```lm2
archive\zstd\frameHeaderSize(input_src input_srcSize)
```

<a id="worked-capi_d0600b77263e088d"></a>
**LMX example · `ZSTD_frameHeaderSize`**

Locate the byte after the Zstandard frame header before reading the first block.

```lm2
size_t: headerBytes := archive\zstd\frameHeaderSize(source sourceBytes)
uint: failed := archive\zstd\isError(headerBytes)
if: failed = 0
    size_t: firstBlockOffset := headerBytes
```

The offset is relative to the frame start. Too few input bytes yield an error code that cannot serve as an offset.

**C implementation:** [zstd.c:43578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43578)

Source: [zstd.h:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1594) · [LMX adapter: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512) · [zstd.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1598) · [LMX adapter: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1598 (zstd: ZSTD_frameHeaderSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1598) · [LMX adapter: archive.lm2:14512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)


<a id="method-capi_e3f5c3c6e141fcc6"></a>
## `ZSTD_freeCCtx`

compatible with NULL pointer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeCCtx ( ZSTD_CCtx * cctx )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c
    saveFile_orDie(oname, cBuff, cSize);

    /* success */
    printf("%25s : %6u -> %7u - %s \n", fname, (unsigned)fSize, (unsigned)cSize, oname);

    ZSTD_freeCCtx(cctx);   /* never fails */
    free(fBuff);
    free(cBuff);
}


static char* createOutFilename_orDie(const char* filename)
{
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_freeCCtx`](../archive.lm2#L16296):**

```lm2
archive\zstd\freeCCtx(input_cctx)
```

**C implementation:** [zstd.c:23756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23756)

Source: [zstd.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-304) · [LMX adapter: archive.lm2:16290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16290) · [dictionary_compression.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=en#line-63)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:304 (zstd: ZSTD_freeCCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-304) · [LMX adapter: archive.lm2:16290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16290)


<a id="method-capi_a988b594bb4a21c9"></a>
## `ZSTD_freeCCtxParams`

accept NULL pointer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `@ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_freeCCtxParams ( ZSTD_CCtx_params * params )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_freeCCtxParams`](../archive.lm2#L16324):**

```lm2
archive\zstd\freeCCtxParams(input_params)
```

**C implementation:** [zstd.c:23929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23929)

Source: [zstd.h:2455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2455) · [LMX adapter: archive.lm2:16312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16312)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2455 (zstd: ZSTD_freeCCtxParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2455) · [LMX adapter: archive.lm2:16312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16312)


<a id="method-capi_b8f26b19fb621e5a"></a>
## `ZSTD_freeCDict`

Function frees memory allocated by ZSTD_createCDict(). If a NULL pointer is passed, no operation is performed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `CDict` | `@ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeCDict ( ZSTD_CDict * CDict )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c
        char* const outFilename = createOutFilename_orDie(inFilename);
        compress(inFilename, outFilename, dictPtr);
        free(outFilename);
    }

    ZSTD_freeCDict(dictPtr);
    printf("All %u files compressed. \n", argc-2);
    return 0;
}
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_freeCDict`](../archive.lm2#L16335):**

```lm2
archive\zstd\freeCDict(input_CDict)
```

**C implementation:** [zstd.c:29329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29329)

Source: [zstd.h:1037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1037) · [LMX adapter: archive.lm2:16329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16329) · [zstd.h:1040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1040) · [LMX adapter: archive.lm2:16329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16329) · [dictionary_compression.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_compression.c&lang=en#line-104)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1040 (zstd: ZSTD_freeCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1040) · [LMX adapter: archive.lm2:16329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16329)


<a id="method-capi_e48f3c63ea7fe5c7"></a>
## `ZSTD_freeCStream`

accept NULL pointer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeCStream ( ZSTD_CStream * zcs )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_freeCStream`](../archive.lm2#L16346):**

```lm2
archive\zstd\freeCStream(input_zcs)
```

**C implementation:** [zstd.c:29535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29535)

Source: [zstd.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-810) · [LMX adapter: archive.lm2:16340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16340)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:810 (zstd: ZSTD_freeCStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-810) · [LMX adapter: archive.lm2:16340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16340)


<a id="method-capi_9519bc16376e96aa"></a>
## `ZSTD_freeDCtx`

accept NULL pointer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeDCtx ( ZSTD_DCtx * dctx )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c
    CHECK(dSize == rSize, "Impossible because zstd will check this condition!");

    /* success */
    printf("%25s : %6u -> %7u \n", fname, (unsigned)cSize, (unsigned)rSize);

    ZSTD_freeDCtx(dctx);
    free(rBuff);
    free(cBuff);
}


int main(int argc, const char** argv)
{
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_freeDCtx`](../archive.lm2#L16375):**

```lm2
archive\zstd\freeDCtx(input_dctx)
```

**C implementation:** [zstd.c:43476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43476)

Source: [zstd.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-327) · [LMX adapter: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16360) · [dictionary_decompression.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=en#line-72)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:327 (zstd: ZSTD_freeDCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-327) · [LMX adapter: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16360)


<a id="method-capi_8194a25f0ec8d847"></a>
## `ZSTD_freeDDict`

Function frees memory allocated with ZSTD_createDDict() If a NULL pointer is passed, no operation is performed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ddict` | `@ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeDDict ( ZSTD_DDict * ddict )
```

**Native result:** `size_t`.

**Upstream usage excerpt:**

```c
    ZSTD_DDict* const dictPtr = createDict_orDie(dictName);

    int u;
    for (u=1; u<argc-1; u++) decompress(argv[u], dictPtr);

    ZSTD_freeDDict(dictPtr);
    printf("All %u files correctly decoded (in memory) \n", argc-2);
    return 0;
}
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_freeDDict`](../archive.lm2#L16391):**

```lm2
archive\zstd\freeDDict(input_ddict)
```

**C implementation:** [zstd.c:43017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43017)

Source: [zstd.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1067) · [LMX adapter: archive.lm2:16385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16385) · [zstd.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1070) · [LMX adapter: archive.lm2:16385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16385) · [dictionary_decompression.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=en#line-96)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1070 (zstd: ZSTD_freeDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1070) · [LMX adapter: archive.lm2:16385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16385)


<a id="method-capi_529d7b119ee8f933"></a>
## `ZSTD_freeDStream`

accept NULL pointer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Zstandard decompression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeDStream ( ZSTD_DStream * zds )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_freeDStream`](../archive.lm2#L16402):**

```lm2
archive\zstd\freeDStream(input_zds)
```

**C implementation:** [zstd.c:44883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44883)

Source: [zstd.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-942) · [LMX adapter: archive.lm2:16396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16396)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:942 (zstd: ZSTD_freeDStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-942) · [LMX adapter: archive.lm2:16396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16396)


<a id="method-capi_b625862812a3c2ab"></a>
## `ZSTD_freeThreadPool`

accept NULL pointer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@ZSTD_threadPool` | Worker-thread pool shared by compression contexts. † |

```c
ZSTDLIB_STATIC_API void ZSTD_freeThreadPool ( ZSTD_threadPool * pool )
```

**Native result:** `void`.

**Call shape [`ZSTD_freeThreadPool`](../archive.lm2#L16419):**

```lm2
archive\zstd\freeThreadPool(input_pool)
```

**C implementation:** [zstd.c:8018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-8018)

Source: [zstd.h:1984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1984) · [LMX adapter: archive.lm2:16414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16414)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1984 (zstd: ZSTD_freeThreadPool)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1984) · [LMX adapter: archive.lm2:16414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16414)


<a id="method-capi_90803b6c8419d2ee"></a>
## `ZSTD_generateSequences`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zc` | `@ZSTD_CCtx` | The compression context to be used for ZSTD_compress2(). Set any compression parameters you need on this context. |
| `outSeqs` | `@ZSTD_Sequence` | The output sequences buffer of size `outSeqsSize` |
| `outSeqsCapacity` | `size_t` | The size of the output sequences buffer. ZSTD_sequenceBound(srcSize) is an upper bound on the number of sequences that can be generated. |
| `src` | `const: @` | The source buffer to generate sequences from of size `srcSize.` |
| `srcSize` | `size_t` | The size of the source buffer. |

```c
ZSTD_DEPRECATED ( "For debugging only, will be replaced by ZSTD_extractSequences()" ) ZSTDLIB_STATIC_API size_t ZSTD_generateSequences ( ZSTD_CCtx * zc , ZSTD_Sequence * outSeqs , size_t outSeqsCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "For debugging only, will be replaced by ZSTD_extractSequences()" ) size_t`.

**Call form `ZSTD_generateSequences`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:27050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-27050)

Source: [zstd.h:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1695) · [LMX description: archives_zstd.lmx:196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-196) · [zstd.c:6089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-6089) · [zstd.c:6090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-6090) · [zstd.c:6093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-6093) · [zstd.c:6094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-6094) · [zstd.c:6087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-6087)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1695 (zstd: ZSTD_generateSequences)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1695) · [LMX description: archives_zstd.lmx:196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-196)


<a id="method-capi_6d220f0cceac8118"></a>
## `ZSTD_getBlockSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `const: @ZSTD_CCtx` | Zstandard compression context or stream state. † |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_getBlockSize ( const ZSTD_CCtx * cctx )
```

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Call form `ZSTD_getBlockSize`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28410)

Source: [zstd.h:3283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3283) · [LMX description: archives_zstd.lmx:197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-197)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3283 (zstd: ZSTD_getBlockSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3283) · [LMX description: archives_zstd.lmx:197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-197)


<a id="method-capi_a3addaaba370fde2"></a>
## `ZSTD_getCParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |
| `estimatedSrcSize` | `ulonglong` | Estimated uncompressed input length used to select compression parameters. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |

**LMX result type:** `ZSTD_compressionParameters`.

```c
ZSTDLIB_STATIC_API ZSTD_compressionParameters ZSTD_getCParams ( int compressionLevel , unsigned long long estimatedSrcSize , size_t dictSize )
```

**Result:** ZSTD_compressionParameters structure for a selected compression level and estimated srcSize.
`estimatedSrcSize` value is optional, select 0 if not known

**Call shape [`ZSTD_getCParams`](../archive.lm2#L14726):**

```lm2
archive\zstd\getCParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
```

**C implementation:** [zstd.c:32045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32045)

Source: [zstd.h:2017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2017) · [LMX adapter: archive.lm2:14714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14714) · [zstd.h:2020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2020) · [LMX adapter: archive.lm2:14714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14714)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2020 (zstd: ZSTD_getCParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2020) · [LMX adapter: archive.lm2:14714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14714)


<a id="method-capi_a30eb585b0e111be"></a>
## `ZSTD_getDecompressedSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

```c
ZSTD_DEPRECATED ( "Replaced by ZSTD_getFrameContentSize" ) ZSTDLIB_API unsigned long long ZSTD_getDecompressedSize ( const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "Replaced by ZSTD_getFrameContentSize" ) unsigned long long`.

**Call form `ZSTD_getDecompressedSize`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:43833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43833)

Source: [zstd.h:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-214) · [LMX description: archives_zstd.lmx:199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-199)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:214 (zstd: ZSTD_getDecompressedSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-214) · [LMX description: archives_zstd.lmx:199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-199)


<a id="method-capi_1a6f075cf11d4ffb"></a>
## `ZSTD_getDictID_fromCDict`

Requires v1.5.0+ Provides the dictID of the dictionary loaded into `cdict`. If @return == 0, the dictionary is not conformant to Zstandard specification, or empty. Non-conformant dictionaries can still be loaded, but as content-only dictionaries.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cdict` | `const: @ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromCDict ( const ZSTD_CDict * cdict )
```

**Native result:** `unsigned`.

**Call shape [`ZSTD_getDictID_fromCDict`](../archive.lm2#L16480):**

```lm2
archive\zstd\getDictID_fromCDict(input_cdict)
```

**C implementation:** [zstd.c:29406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29406)

Source: [zstd.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1094) · [LMX adapter: archive.lm2:16472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16472) · [zstd.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1098) · [LMX adapter: archive.lm2:16472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16472)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1098 (zstd: ZSTD_getDictID_fromCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1098) · [LMX adapter: archive.lm2:16472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16472)


<a id="method-capi_6ae584679becb71d"></a>
## `ZSTD_getDictID_fromDDict`

Requires v1.4.0+ Provides the dictID of the dictionary loaded into `ddict`. If @return == 0, the dictionary is not conformant to Zstandard specification, or empty. Non-conformant dictionaries can still be loaded, but as content-only dictionaries.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ddict` | `const: @ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromDDict ( const ZSTD_DDict * ddict )
```

**Native result:** `unsigned`.

**Upstream usage excerpt:**

```c
/* Check that the dictionary ID matches.
 * If a non-zstd dictionary is used, then both will be zero.
 * By default zstd always writes the dictionary ID into the frame.
 * Zstd will check if there is a dictionary ID mismatch as well.
 */
unsigned const expectedDictID = ZSTD_getDictID_fromDDict(ddict);
unsigned const actualDictID = ZSTD_getDictID_fromFrame(cBuff, cSize);
CHECK(actualDictID == expectedDictID,
      "DictID mismatch: expected %u got %u",
      expectedDictID,
      actualDictID);

/* Decompress using the dictionary.
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_getDictID_fromDDict`](../archive.lm2#L16522):**

```lm2
archive\zstd\getDictID_fromDDict(input_ddict)
```

**C implementation:** [zstd.c:43048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43048)

Source: [zstd.h:1100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1100) · [LMX adapter: archive.lm2:16514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16514) · [zstd.h:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1104) · [LMX adapter: archive.lm2:16514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16514) · [dictionary_decompression.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=en#line-50)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1104 (zstd: ZSTD_getDictID_fromDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1104) · [LMX adapter: archive.lm2:16514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16514)


<a id="method-capi_041813f41e26ad9d"></a>
## `ZSTD_getDictID_fromDict`

Requires v1.4.0+ Provides the dictID stored within dictionary. if @return == 0, the dictionary is not conformant with Zstandard specification. It can still be loaded, but as a content-only dictionary.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromDict ( const void * dict , size_t dictSize )
```

**Native result:** `unsigned`.

**Call shape [`ZSTD_getDictID_fromDict`](../archive.lm2#L14508):**

```lm2
archive\zstd\getDictID_fromDict(input_dict input_dictSize)
```

**C implementation:** [zstd.c:44819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44819)

Source: [zstd.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1088) · [LMX adapter: archive.lm2:14499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14499) · [zstd.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1092) · [LMX adapter: archive.lm2:14499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14499)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1092 (zstd: ZSTD_getDictID_fromDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1092) · [LMX adapter: archive.lm2:14499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14499)


<a id="method-capi_c5e192fbf915632c"></a>
## `ZSTD_getDictID_fromFrame`

Requires v1.4.0+ Provides the dictID required to decompressed the frame stored within `src`. If @return == 0, the dictID could not be decoded. This could for one of the following reasons : - The frame does not require a dictionary to be decoded (most common case). - The frame was built with dictID intentionally removed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | Encoded frame bytes whose header or skippable payload is inspected. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromFrame ( const void * src , size_t srcSize )
```

**Native result:** `unsigned`.

**Upstream usage excerpt:**

```c
 * If a non-zstd dictionary is used, then both will be zero.
 * By default zstd always writes the dictionary ID into the frame.
 * Zstd will check if there is a dictionary ID mismatch as well.
 */
unsigned const expectedDictID = ZSTD_getDictID_fromDDict(ddict);
unsigned const actualDictID = ZSTD_getDictID_fromFrame(cBuff, cSize);
CHECK(actualDictID == expectedDictID,
      "DictID mismatch: expected %u got %u",
      expectedDictID,
      actualDictID);

/* Decompress using the dictionary.
 * If you need to control the decompression parameters, then use the
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_getDictID_fromFrame`](../archive.lm2#L14565):**

```lm2
archive\zstd\getDictID_fromFrame(input_src input_srcSize)
```

<details>
<summary>Details from the library documentation</summary>

Requires v1.4.0+ Provides the dictID required to decompressed the frame stored within `src`. If @return == 0, the dictID could not be decoded. This could for one of the following reasons : - The frame does not require a dictionary to be decoded (most common case). - The frame was built with dictID intentionally removed.

Whatever dictionary is necessary is a hidden piece of information. Note : this use case also happens when using a non-conformant dictionary. - `srcSize` is too small, and as a result, the frame header could not be decoded (only possible if `srcSize < ZSTD_FRAMEHEADERSIZE_MAX`). - This is not a Zstandard frame. When identifying the exact failure cause, it's possible to use ZSTD_getFrameHeader(), which will provide a more precise error code.

</details>

**C implementation:** [zstd.c:44839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44839)

Source: [zstd.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1106) · [LMX adapter: archive.lm2:14554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14554) · [zstd.h:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1116) · [LMX adapter: archive.lm2:14554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14554) · [dictionary_decompression.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fdictionary_decompression.c&lang=en#line-51)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1116 (zstd: ZSTD_getDictID_fromFrame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1116) · [LMX adapter: archive.lm2:14554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14554)


<a id="method-capi_76814638b8f45501"></a>
## `ZSTD_getErrorCode`

convert a result into an error code, which can be compared to error enum list

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `functionResult` | `size_t` | Library operation result that may encode an error instead of a successful size. † |

**LMX result type:** `ZSTD_ErrorCode`.

```c
ZSTDLIB_API ZSTD_ErrorCode ZSTD_getErrorCode ( size_t functionResult )
```

**Native result:** `ZSTD_ErrorCode`.

**Call shape [`ZSTD_getErrorCode`](../archive.lm2#L16561):**

```lm2
archive\zstd\getErrorCode(input_functionResult)
```

**C implementation:** [zstd.c:16061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16061)

Source: [zstd.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-282) · [LMX adapter: archive.lm2:16555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16555)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:282 (zstd: ZSTD_getErrorCode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-282) · [LMX adapter: archive.lm2:16555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16555)


<a id="method-capi_44bbfeb8d8ce01cb"></a>
## `ZSTD_getErrorName`

< provides readable string from a function result

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `size_t` | Library operation result that may encode an error instead of a successful size. † |

**LMX result type:** `const: @char`.

```c
ZSTDLIB_API const char * ZSTD_getErrorName ( size_t result )
```

**Native result:** `const char *`.

**Call shape [`ZSTD_getErrorName`](../archive.lm2#L16589):**

```lm2
archive\zstd\getErrorName(input_result)
```

**C implementation:** [zstd.c:16057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16057)

Source: [zstd.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-283) · [LMX adapter: archive.lm2:16583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16583)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:283 (zstd: ZSTD_getErrorName)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-283) · [LMX adapter: archive.lm2:16583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16583)


<a id="method-capi_58f634ae736cf2c3"></a>
## `ZSTD_getErrorString`

< Same as ZSTD_getErrorName, but using a `ZSTD_ErrorCode` enum argument

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `ZSTD_ErrorCode` | ZSTD_ErrorCode value to translate to diagnostic text. † |

**LMX result type:** `const: @char`.

```c
ZSTDERRORLIB_API const char * ZSTD_getErrorString ( ZSTD_ErrorCode code )
```

**Native result:** `const char *`.

**Call shape [`ZSTD_getErrorString`](../archive.lm2#L14068):**

```lm2
archive\zstd\getErrorString(input_code)
```

**C implementation:** [zstd.c:16065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16065)

Source: [zstd_errors.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd_errors.h&lang=en#line-100) · [LMX adapter: archive.lm2:14062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14062)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd_errors.h:100 (zstd: ZSTD_getErrorString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd_errors.h&lang=en#line-100) · [LMX adapter: archive.lm2:14062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14062)


<a id="method-capi_13af5c9a3b508a69"></a>
## `ZSTD_getFrameContentSize`

Returns the decompressed content size stored in a ZSTD frame header.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | Pointer to the beginning of a ZSTD encoded frame. |
| `srcSize` | `size_t` | Size of the buffer pointed to by `src.` It must be at least as large as the frame header. Any value greater than or equal to `ZSTD_frameHeaderSize_max` is sufficient. |

**LMX result type:** `ulonglong`.

```c
ZSTDLIB_API unsigned long long ZSTD_getFrameContentSize ( const void * src , size_t srcSize )
```

**Result:** The decompressed size in bytes when the value is available in the frame header.
ZSTD_CONTENTSIZE_UNKNOWN The frame does not encode a decompressed size (typical for streaming).
ZSTD_CONTENTSIZE_ERROR An error occurred (e.g. invalid magic number, `srcSize` too small).

**Upstream usage excerpt:**

```c
 * that it is always present. By default, zstd will write the content size
 * in the header when it is known. If you can't guarantee that the frame
 * content size is always written into the header, either use streaming
 * decompression, or ZSTD_decompressBound().
 */
unsigned long long const rSize = ZSTD_getFrameContentSize(cBuff, cSize);
CHECK(rSize != ZSTD_CONTENTSIZE_ERROR, "%s: not compressed by zstd!", fname);
CHECK(rSize != ZSTD_CONTENTSIZE_UNKNOWN, "%s: original size unknown!", fname);

void* const rBuff = malloc_orDie((size_t)rSize);

/* Decompress.
 * If you are doing many decompressions, you may want to reuse the context
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_getFrameContentSize`](../archive.lm2#L14616):**

```lm2
archive\zstd\getFrameContentSize(input_src input_srcSize)
```

<details>
<summary>Details from the library documentation</summary>

since: v1.3.0

note: The return value is not compatible with `ZSTD_isError()`.
note: A return value of 0 denotes a valid but empty frame. Skippable frames also report 0.
note: The decompressed size field is optional.

When it is absent (the function returns `ZSTD_CONTENTSIZE_UNKNOWN`),
the caller must rely on streaming decompression or an application-specific upper bound. `ZSTD_decompress()`
only requires an upper bound, so applications may enforce their own block limits (for example 16 KB).
note: The decompressed size is guaranteed to be present when compression was performed with single-pass APIs such as
`ZSTD_compress()`, `ZSTD_compressCCtx()`, `ZSTD_compress_usingDict()`, or `ZSTD_compress_usingCDict()`.
note: The decompressed size is a 64-bit value and may exceed the addressable space of the system.

Use streaming
decompression when the value is too large to materialize in contiguous memory.
warning: When processing untrusted input, validate the returned size against the application's limits; attackers may
forge an arbitrarily large value.
note: This function replaces `ZSTD_getDecompressedSize()`.

</details>

**C implementation:** [zstd.c:43712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43712)

Source: [zstd.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-179) · [LMX adapter: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569) · [zstd.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-205) · [LMX adapter: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569) · [simple_decompression.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fsimple_decompression.c&lang=en#line-26)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:205 (zstd: ZSTD_getFrameContentSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-205) · [LMX adapter: archive.lm2:14569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569)

<a id="scenario-zstd-frame-size"></a>
**Read the decoded size from a Zstandard frame**

Compress 512 bytes into a frame that records the original size, then read that size before decompression.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/archive.lm2"
include: "../bindings/extensions/zstd.lm2"

ZstdFrameSize:
    return: int
    run:
        [512]uchar: input
        [600]uchar: packed
        [512]uchar: restored
        size_t: i := 0
        while: i < 512
            input[i] := i % 17
            i += 1
        size_t: count := archive\zstd\compress(@packed[0] 600 @input[0] 512 3)
        if: archive\isError(count) != 0
            return: 1
        if: archive\getFrameContentSize(@packed[0] count) != 512
            return: 1
        if: archive\getFrameContentSize(@packed[0] 3) != ZstdNative\ZSTD_CONTENTSIZE_ERROR()
            return: 1
        size_t: decoded := archive\decompress(@restored[0] 512 @packed[0] count)
        if: archive\isError(decoded) != 0 || decoded != 512
            return: 1
        if: Standard\memcmp(@input[0] @restored[0] 512) != 0
            return: 1
        Standard\puts("zstd-frame-size: ok")
        return: 0
```

The header reports 512 bytes and the decoded block matches the input. A truncated header is reported as an error rather than a zero-length payload.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-frame-size.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-frame-size.lm3&lang=en&ref=main#line-1)


<a id="method-capi_a271e91beaeb99ec"></a>
## `ZSTD_getFrameHeader`

Requires v1.6.0+ decode Frame Header into `zfhPtr`, or requires larger `srcSize`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zfhPtr` | `@ZSTD_FrameHeader` | Receives decoded frame properties including content size, window size, dictionary ID, and checksum flag. † |
| `src` | `const: @` | Encoded frame bytes whose header or skippable payload is inspected. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_getFrameHeader ( ZSTD_FrameHeader * zfhPtr , const void * src , size_t srcSize )
```

**Result:** : 0 => header is complete, `zfhPtr` is correctly filled,
>0 => `srcSize` is too small, @return value is the wanted `srcSize` amount, `zfhPtr` is not filled,
or an error code, which can be tested using ZSTD_isError()

**Call shape [`ZSTD_getFrameHeader`](../archive.lm2#L15672):**

```lm2
archive\zstd\getFrameHeader(input_zfhPtr input_src input_srcSize)
```

**C implementation:** [zstd.c:43702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43702)

Source: [zstd.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-244) · [LMX adapter: archive.lm2:15659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15659) · [zstd.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-249) · [LMX adapter: archive.lm2:15659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15659)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:249 (zstd: ZSTD_getFrameHeader)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-249) · [LMX adapter: archive.lm2:15659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15659)


<a id="method-capi_2346f1c391c9ea22"></a>
## `ZSTD_getFrameHeader_advanced`

same as ZSTD_getFrameHeader(), with added capability to select a format (like ZSTD_f_zstd1_magicless)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zfhPtr` | `@ZSTD_FrameHeader` | Receives decoded frame properties including content size, window size, dictionary ID, and checksum flag. † |
| `src` | `const: @` | Encoded frame bytes whose header or skippable payload is inspected. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `format` | `ZSTD_format_e` | Frame format selector, including ordinary Zstandard frames or the magicless variant. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_getFrameHeader_advanced ( ZSTD_FrameHeader * zfhPtr , const void * src , size_t srcSize , ZSTD_format_e format )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_getFrameHeader_advanced`](../archive.lm2#L15690):**

```lm2
archive\zstd\getFrameHeader_advanced(input_zfhPtr input_src input_srcSize input_format)
```

**C implementation:** [zstd.c:43590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43590)

Source: [zstd.h:1600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1600) · [LMX adapter: archive.lm2:15677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15677) · [zstd.h:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1603) · [LMX adapter: archive.lm2:15677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15677)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1603 (zstd: ZSTD_getFrameHeader_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1603) · [LMX adapter: archive.lm2:15677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15677)


<a id="method-capi_87f801e8240409ad"></a>
## `ZSTD_getFrameProgression`

tells how much data has been ingested (read from input) consumed (input actually compressed) and produced (output) for current frame. Note : (ingested - consumed) is amount of input data buffered internally, not yet compressed. Aggregates progression inside active worker threads.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `const: @ZSTD_CCtx` | Zstandard compression context or stream state. † |

**LMX result type:** `ZSTD_frameProgression`.

```c
ZSTDLIB_STATIC_API ZSTD_frameProgression ZSTD_getFrameProgression ( const ZSTD_CCtx * cctx )
```

**Native result:** `ZSTD_frameProgression`.

**Call shape [`ZSTD_getFrameProgression`](../archive.lm2#L16432):**

```lm2
archive\zstd\getFrameProgression(input_cctx)
```

**C implementation:** [zstd.c:25481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25481)

Source: [zstd.h:2818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2818) · [LMX adapter: archive.lm2:16424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16424) · [zstd.h:2824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2824) · [LMX adapter: archive.lm2:16424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16424)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2824 (zstd: ZSTD_getFrameProgression)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2824) · [LMX adapter: archive.lm2:16424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16424)


<a id="method-capi_622bc55c200ead3e"></a>
## `ZSTD_getParams`

same as ZSTD_getCParams(), but @return a full `ZSTD_parameters` object instead of sub-component `ZSTD_compressionParameters`. All fields of `ZSTD_frameParameters` are set to default : contentSize=1, checksum=0, noDictID=0

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |
| `estimatedSrcSize` | `ulonglong` | Estimated uncompressed input length used to select compression parameters. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |

**LMX result type:** `ZSTD_parameters`.

```c
ZSTDLIB_STATIC_API ZSTD_parameters ZSTD_getParams ( int compressionLevel , unsigned long long estimatedSrcSize , size_t dictSize )
```

**Native result:** `ZSTD_parameters`.

**Call shape [`ZSTD_getParams`](../archive.lm2#L14743):**

```lm2
archive\zstd\getParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
```

**C implementation:** [zstd.c:32071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32071)

Source: [zstd.h:2022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2022) · [LMX adapter: archive.lm2:14730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14730) · [zstd.h:2025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2025) · [LMX adapter: archive.lm2:14730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14730)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2025 (zstd: ZSTD_getParams)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2025) · [LMX adapter: archive.lm2:14730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14730)


<a id="method-capi_fe3cad5a76fe302e"></a>
## `ZSTD_initCStream`

Equivalent to:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_initCStream ( ZSTD_CStream * zcs , int compressionLevel )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_initCStream`](../archive.lm2#L15288):**

```lm2
archive\zstd\initCStream(input_zcs input_compressionLevel)
```

<details>
<summary>Details from the library documentation</summary>

ZSTD_CCtx_reset(zcs, ZSTD_reset_session_only);
ZSTD_CCtx_refCDict(zcs, NULL); // clear the dictionary (if any)
ZSTD_CCtx_setParameter(zcs, ZSTD_c_compressionLevel, compressionLevel);

Note that ZSTD_initCStream() clears any previously set dictionary. Use the new API
to compress with a dictionary.

</details>

**C implementation:** [zstd.c:29669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29669)

Source: [zstd.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-882) · [LMX adapter: archive.lm2:15280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15280) · [zstd.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-892) · [LMX adapter: archive.lm2:15280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15280)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:892 (zstd: ZSTD_initCStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-892) · [LMX adapter: archive.lm2:15280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15280)


<a id="method-capi_36ff9e540b219002"></a>
## `ZSTD_initCStream_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `params` | `ZSTD_parameters` | Zstandard compression settings supplied to the operation. † |
| `pledgedSrcSize` | `ulonglong` | Total uncompressed source length promised for the frame, or the documented unknown-size sentinel. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_advanced ( ZSTD_CStream * zcs , const void * dict , size_t dictSize , ZSTD_parameters params , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_initCStream_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29627)

Source: [zstd.h:2750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2750) · [LMX description: archives_zstd.lmx:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-213)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2750 (zstd: ZSTD_initCStream_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2750) · [LMX description: archives_zstd.lmx:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-213)


<a id="method-capi_e78c155bac5860e5"></a>
## `ZSTD_initCStream_srcSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |
| `pledgedSrcSize` | `ulonglong` | Total uncompressed source length promised for the frame, or the documented unknown-size sentinel. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_srcSize ( ZSTD_CStream * zcs , int compressionLevel , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_initCStream_srcSize`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29654)

Source: [zstd.h:2714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2714) · [LMX description: archives_zstd.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-214)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2714 (zstd: ZSTD_initCStream_srcSize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2714) · [LMX description: archives_zstd.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-214)


<a id="method-capi_d73c0b39a455dd4a"></a>
## `ZSTD_initCStream_usingCDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `cdict` | `const: @ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingCDict ( ZSTD_CStream * zcs , const ZSTD_CDict * cdict )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_initCStream_usingCDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29614)

Source: [zstd.h:2765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2765) · [LMX description: archives_zstd.lmx:215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-215)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2765 (zstd: ZSTD_initCStream_usingCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2765) · [LMX description: archives_zstd.lmx:215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-215)


<a id="method-capi_a2f606ed3fcaf549"></a>
## `ZSTD_initCStream_usingCDict_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `cdict` | `const: @ZSTD_CDict` | Prepared Zstandard compression dictionary. † |
| `fParams` | `ZSTD_frameParameters` | Frame-header settings for content-size presence, checksum, and dictionary-ID emission. † |
| `pledgedSrcSize` | `ulonglong` | Total uncompressed source length promised for the frame, or the documented unknown-size sentinel. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingCDict_advanced ( ZSTD_CStream * zcs , const ZSTD_CDict * cdict , ZSTD_frameParameters fParams , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_initCStream_usingCDict_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29600)

Source: [zstd.h:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2781) · [LMX description: archives_zstd.lmx:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-216)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2781 (zstd: ZSTD_initCStream_usingCDict_advanced)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2781) · [LMX description: archives_zstd.lmx:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-216)


<a id="method-capi_cc19338a9fd0065e"></a>
## `ZSTD_initCStream_usingDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingDict ( ZSTD_CStream * zcs , const void * dict , size_t dictSize , int compressionLevel )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_initCStream_usingDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29645)

Source: [zstd.h:2732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2732) · [LMX description: archives_zstd.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-217)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2732 (zstd: ZSTD_initCStream_usingDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2732) · [LMX description: archives_zstd.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-217)


<a id="method-capi_4b578587d85d89db"></a>
## `ZSTD_initDStream`

Initialize/reset DStream state for new decompression operation. Call before new decompression operation using same DStream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Zstandard decompression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_initDStream ( ZSTD_DStream * zds )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_initDStream`](../archive.lm2#L16409):**

```lm2
archive\zstd\initDStream(input_zds)
```

<details>
<summary>Details from the library documentation</summary>

Note : This function is redundant with the advanced API and equivalent to:
ZSTD_DCtx_reset(zds, ZSTD_reset_session_only);
ZSTD_DCtx_refDDict(zds, NULL);

</details>

**C implementation:** [zstd.c:44948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44948)

Source: [zstd.h:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-946) · [LMX adapter: archive.lm2:16396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16396) · [zstd.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-954) · [LMX adapter: archive.lm2:16396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16396)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:954 (zstd: ZSTD_initDStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-954) · [LMX adapter: archive.lm2:16396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16396)


<a id="method-capi_db92c717ae962271"></a>
## `ZSTD_initDStream_usingDDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Zstandard decompression context or stream state. † |
| `ddict` | `const: @ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_refDDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initDStream_usingDDict ( ZSTD_DStream * zds , const ZSTD_DDict * ddict )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_refDDict, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_initDStream_usingDDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:44959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44959)

Source: [zstd.h:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2864) · [LMX description: archives_zstd.lmx:219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-219)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2864 (zstd: ZSTD_initDStream_usingDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2864) · [LMX description: archives_zstd.lmx:219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-219)


<a id="method-capi_bf58228fbdd4a13d"></a>
## `ZSTD_initDStream_usingDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Zstandard decompression context or stream state. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_loadDictionary, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initDStream_usingDict ( ZSTD_DStream * zds , const void * dict , size_t dictSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_loadDictionary, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_initDStream_usingDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:44939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44939)

Source: [zstd.h:2853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2853) · [LMX description: archives_zstd.lmx:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-220)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2853 (zstd: ZSTD_initDStream_usingDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2853) · [LMX description: archives_zstd.lmx:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-220)


<a id="method-capi_b674299c1eca324c"></a>
## `ZSTD_initStaticCCtx`

ZSTD_initStatic*() : Initialize an object using a pre-allocated fixed-size buffer. Provided pointer *must be 8-bytes aligned*. Buffer must outlive object. how large workspace must be to support target scenario.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `workspace` | `@` | The memory area to emplace the object into. |
| `workspaceSize` | `size_t` | Use ZSTD_estimate*Size() to determine |

**LMX result type:** `@ZSTD_CCtx`.

```c
ZSTDLIB_STATIC_API ZSTD_CCtx * ZSTD_initStaticCCtx ( void * workspace , size_t workspaceSize )
```

**Result:** : pointer to object (same address as workspace, just different type),
or NULL if error (size too small, incorrect alignment, etc.)
Note : zstd will never resize nor malloc() when using a static buffer. If the object requires more memory than available,
zstd will just error out (typically ZSTD_error_memory_allocation). Note 2 : there is no corresponding "free" function.

Since workspace is allocated externally, it must be freed externally too. Note 3 : cParams : use ZSTD_getCParams() to convert a compression level
into its associated cParams. Limitation 1 : currently not compatible with internal dictionary creation, triggered by
ZSTD_CCtx_loadDictionary(), ZSTD_DCtx_loadDictionary(), ZSTD_DCtx_refPrefix(),
ZSTD_initCStream_usingDict() or ZSTD_initDStream_usingDict().

For one-shot decompression, ZSTD_decompress_usingDict() needs no allocation. Otherwise, use ZSTD_initStaticDDict() + ZSTD_DCtx_refDDict(). Limitation 2 : static cctx currently not compatible with multi-threading.

Limitation 3 : static dctx is incompatible with legacy support.

**Call shape [`ZSTD_initStaticCCtx`](../archive.lm2#L15730):**

```lm2
archive\zstd\initStaticCCtx(input_workspace input_workspaceSize)
```

**C implementation:** [zstd.c:23699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23699)

Source: [zstd.h:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1895) · [LMX adapter: archive.lm2:15711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15711) · [zstd.h:1919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1919) · [LMX adapter: archive.lm2:15711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15711)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1919 (zstd: ZSTD_initStaticCCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1919) · [LMX adapter: archive.lm2:15711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15711)


<a id="method-capi_fa5375ef900d0d39"></a>
## `ZSTD_initStaticCDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `workspace` | `@` | The memory area to emplace the dictionary into. Provided pointer must 8-bytes aligned. It must outlive dictionary usage. |
| `workspaceSize` | `size_t` | Use ZSTD_estimateCDictSize() to determine how large workspace must be. |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |
| `cParams` | `ZSTD_compressionParameters` | use ZSTD_getCParams() to transform a compression level into its relevant cParams. |

**LMX result type:** `const: @ZSTD_CDict`.

```c
ZSTDLIB_STATIC_API const ZSTD_CDict * ZSTD_initStaticCDict ( void * workspace , size_t workspaceSize , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_compressionParameters cParams )
```

**Native result:** `const ZSTD_CDict *`.

**Call shape [`ZSTD_initStaticCDict`](../archive.lm2#L15963):**

```lm2
archive\zstd\initStaticCDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams)
```

**C implementation:** [zstd.c:29355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29355)

Source: [zstd.h:1925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1925) · [LMX adapter: archive.lm2:15942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15942) · [zstd.c:29349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29349) · [zstd.c:29344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29344) · [zstd.c:29347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29347)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1925 (zstd: ZSTD_initStaticCDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1925) · [LMX adapter: archive.lm2:15942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15942)


<a id="method-capi_bcd3b262c5c0ff73"></a>
## `ZSTD_initStaticCStream`

< same as ZSTD_initStaticCCtx()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `workspace` | `@` | The memory area to emplace the object into. |
| `workspaceSize` | `size_t` | Use ZSTD_estimate*Size() to determine |

**LMX result type:** `@ZSTD_CStream`.

```c
ZSTDLIB_STATIC_API ZSTD_CStream * ZSTD_initStaticCStream ( void * workspace , size_t workspaceSize )
```

**Native result:** `ZSTD_CStream *`.

**Call shape [`ZSTD_initStaticCStream`](../archive.lm2#L15742):**

```lm2
archive\zstd\initStaticCStream(input_workspace input_workspaceSize)
```

**C implementation:** [zstd.c:29525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29525)

Source: [zstd.h:1920](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1920) · [LMX adapter: archive.lm2:15734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15734) · [zstd.c:29525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29525) · [zstd.h:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1895) · [LMX adapter: archive.lm2:15734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15734)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1920 (zstd: ZSTD_initStaticCStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1920) · [LMX adapter: archive.lm2:15734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15734)


<a id="method-capi_eb12b2fe87c7e12e"></a>
## `ZSTD_initStaticDCtx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `workspace` | `@` | Caller-allocated aligned workspace storing the static decompression context or dictionary. † |
| `workspaceSize` | `size_t` | Length or extent of the data referenced by `workspace`. † |

**LMX result type:** `@ZSTD_DCtx`.

```c
ZSTDLIB_STATIC_API ZSTD_DCtx * ZSTD_initStaticDCtx ( void * workspace , size_t workspaceSize )
```

**Native result:** `ZSTD_DCtx *`.

**Call shape [`ZSTD_initStaticDCtx`](../archive.lm2#L15753):**

```lm2
archive\zstd\initStaticDCtx(input_workspace input_workspaceSize)
```

**C implementation:** [zstd.c:43408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43408)

Source: [zstd.h:1922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1922) · [LMX adapter: archive.lm2:15746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15746)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1922 (zstd: ZSTD_initStaticDCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1922) · [LMX adapter: archive.lm2:15746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15746)


<a id="method-capi_c4f5334b719e9e88"></a>
## `ZSTD_initStaticDDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `workspace` | `@` | Caller-allocated aligned workspace storing the static decompression context or dictionary. † |
| `workspaceSize` | `size_t` | Length or extent of the data referenced by `workspace`. † |
| `dict` | `const: @` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |

**LMX result type:** `const: @ZSTD_DDict`.

```c
ZSTDLIB_STATIC_API const ZSTD_DDict * ZSTD_initStaticDDict ( void * workspace , size_t workspaceSize , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

**Native result:** `const ZSTD_DDict *`.

**Call shape [`ZSTD_initStaticDDict`](../archive.lm2#L15985):**

```lm2
archive\zstd\initStaticDDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType)
```

**C implementation:** [zstd.c:42993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42993)

Source: [zstd.h:1932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1932) · [LMX adapter: archive.lm2:15968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15968)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1932 (zstd: ZSTD_initStaticDDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1932) · [LMX adapter: archive.lm2:15968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15968)


<a id="method-capi_956e2742c7fd5dd6"></a>
## `ZSTD_initStaticDStream`

< same as ZSTD_initStaticDCtx()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `workspace` | `@` | Caller-allocated aligned workspace storing the static decompression context or dictionary. † |
| `workspaceSize` | `size_t` | Length or extent of the data referenced by `workspace`. † |

**LMX result type:** `@ZSTD_DStream`.

```c
ZSTDLIB_STATIC_API ZSTD_DStream * ZSTD_initStaticDStream ( void * workspace , size_t workspaceSize )
```

**Native result:** `ZSTD_DStream *`.

**Call shape [`ZSTD_initStaticDStream`](../archive.lm2#L15765):**

```lm2
archive\zstd\initStaticDStream(input_workspace input_workspaceSize)
```

**C implementation:** [zstd.c:44873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44873)

Source: [zstd.h:1923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1923) · [LMX adapter: archive.lm2:15757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15757)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1923 (zstd: ZSTD_initStaticDStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1923) · [LMX adapter: archive.lm2:15757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15757)


<a id="method-capi_357cc420a044f45f"></a>
## `ZSTD_insertBlock`

< insert uncompressed block into `dctx` history. Useful for multi-blocks decompression.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `blockStart` | `const: @` | Uncompressed block bytes to add to decompression history. † |
| `blockSize` | `size_t` | Number of uncompressed block bytes added to history. † |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_insertBlock ( ZSTD_DCtx * dctx , const void * blockStart , size_t blockSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Call form `ZSTD_insertBlock`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:44029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44029)

Source: [zstd.h:3289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3289) · [LMX description: archives_zstd.lmx:227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-227)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3289 (zstd: ZSTD_insertBlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3289) · [LMX description: archives_zstd.lmx:227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-227)


<a id="method-capi_b631dccf97cf6f6a"></a>
## `ZSTD_isDeterministicBuild`

Returns 1 if the library is built using standard compilation flags, and participates in determinism guarantees with other builds of the same version. If this function returns 0, it means the library was compiled with non-standard compilation flags that change the output of the compressor. This is mainly used for Zstd's determinism test suite, which is only run when this function returns 1.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
ZSTDLIB_API int ZSTD_isDeterministicBuild ( void )
```

**Native result:** `int`.

**Call shape [`ZSTD_isDeterministicBuild`](../archive.lm2#L16184):**

```lm2
archive\zstd\isDeterministicBuild()
```

**C implementation:** [zstd.c:16067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16067)

Source: [zstd.h:3226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3226) · [LMX adapter: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16169) · [zstd.h:3236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3236) · [LMX adapter: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16169)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3236 (zstd: ZSTD_isDeterministicBuild)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3236) · [LMX adapter: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16169)


<a id="method-capi_9dd75f33780541a0"></a>
## `ZSTD_isError`

Most ZSTD_* functions returning a size_t value can be tested for error, using ZSTD_isError().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `size_t` | Library operation result that may encode an error instead of a successful size. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_isError ( size_t result )
```

**Result:** 1 if error, 0 otherwise

**Upstream usage excerpt:**

```c
 */
CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_compressionLevel, cLevel) );
CHECK_ZSTD( ZSTD_CCtx_setParameter(cctx, ZSTD_c_checksumFlag, 1) );
if (nbThreads > 1) {
    size_t const r = ZSTD_CCtx_setParameter(cctx, ZSTD_c_nbWorkers, nbThreads);
    if (ZSTD_isError(r)) {
        fprintf (stderr, "Note: the linked libzstd library doesn't support multithreading. "
                         "Reverting to single-thread mode. \n");
    }
}

/* This loop read from the input file, compresses that entire chunk,
 * and writes all output produced to the output file.
```

Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

**Call shape [`ZSTD_isError`](../archive.lm2#L16600):**

```lm2
archive\zstd\isError(input_result)
```

**C implementation:** [zstd.c:16053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16053)

Source: [zstd.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-276) · [LMX adapter: archive.lm2:16593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16593) · [zstd.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-281) · [LMX adapter: archive.lm2:16593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16593) · [streaming_compression.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fzstd%2Fexamples%2Fstreaming_compression.c&lang=en#line-47)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:281 (zstd: ZSTD_isError)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-281) · [LMX adapter: archive.lm2:16593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16593)


<a id="method-capi_e42cdb55c836df41"></a>
## `ZSTD_isFrame`

Tells if the content of `buffer` starts with a valid Frame Identifier. Note : Frame Identifier is 4 bytes. If `size < 4`, @return will always be 0. Note 2 : Legacy Frame Identifiers are considered valid only if Legacy Support is enabled. Note 3 : Skippable Frame Identifiers are considered valid.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @` | Beginning of the encoded data to test for a frame signature. † |
| `size` | `size_t` | Number of available bytes in the frame-signature probe. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_STATIC_API unsigned ZSTD_isFrame ( const void * buffer , size_t size )
```

**Native result:** `unsigned`.

**Call shape [`ZSTD_isFrame`](../archive.lm2#L14442):**

```lm2
archive\zstd\isFrame(input_buffer input_size)
```

**C implementation:** [zstd.c:43528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43528)

Source: [zstd.h:2518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2518) · [LMX adapter: archive.lm2:14432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14432) · [zstd.h:2523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2523) · [LMX adapter: archive.lm2:14432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14432)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2523 (zstd: ZSTD_isFrame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2523) · [LMX adapter: archive.lm2:14432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14432)


<a id="method-capi_9dad9af652a2116d"></a>
## `ZSTD_isSkippableFrame`

Tells if the content of `buffer` starts with a valid Frame Identifier for a skippable frame.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @` | Beginning of the encoded data to test for a frame signature. † |
| `size` | `size_t` | Number of available bytes in the frame-signature probe. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_STATIC_API unsigned ZSTD_isSkippableFrame ( const void * buffer , size_t size )
```

**Native result:** `unsigned`.

**Call shape [`ZSTD_isSkippableFrame`](../archive.lm2#L14449):**

```lm2
archive\zstd\isSkippableFrame(input_buffer input_size)
```

**C implementation:** [zstd.c:43545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43545)

Source: [zstd.h:1815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1815) · [LMX adapter: archive.lm2:14432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14432) · [zstd.h:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1818) · [LMX adapter: archive.lm2:14432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14432)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1818 (zstd: ZSTD_isSkippableFrame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1818) · [LMX adapter: archive.lm2:14432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14432)


<a id="method-capi_4e215c2c331de2c6"></a>
## `ZSTD_maxCLevel`

< maximum compression level available

### Arguments

No arguments.

**LMX result type:** `int`.

```c
ZSTDLIB_API int ZSTD_maxCLevel ( void )
```

**Native result:** `int`.

**Call shape [`ZSTD_maxCLevel`](../archive.lm2#L16190):**

```lm2
archive\zstd\maxCLevel()
```

**C implementation:** [zstd.c:31931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31931)

Source: [zstd.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-285) · [LMX adapter: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16169)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:285 (zstd: ZSTD_maxCLevel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-285) · [LMX adapter: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16169)


<a id="method-capi_78817dc0b704ec5a"></a>
## `ZSTD_mergeBlockDelimiters`

Given an array of ZSTD_Sequence, remove all sequences that represent block delimiters/last literals by merging them into the literals of the next sequence.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sequences` | `@ZSTD_Sequence` | Sequence array modified in place to merge block-delimiter literals into following sequences. † |
| `seqsSize` | `size_t` | Number of sequence records before block delimiters are merged. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_mergeBlockDelimiters ( ZSTD_Sequence * sequences , size_t seqsSize )
```

**Result:** : number of sequences left after merging

**Call shape [`ZSTD_mergeBlockDelimiters`](../archive.lm2#L15706):**

```lm2
archive\zstd\mergeBlockDelimiters(input_sequences input_seqsSize)
```

<details>
<summary>Details from the library documentation</summary>

As such, the final generated result has no explicit representation of block boundaries,
and the final last literals segment is not represented in the sequences.

The output of this function can be fed into ZSTD_compressSequences() with CCtx
setting of ZSTD_c_blockDelimiters as ZSTD_sf_noBlockDelimiters

</details>

**C implementation:** [zstd.c:27085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-27085)

Source: [zstd.h:1699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1699) · [LMX adapter: archive.lm2:15695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15695) · [zstd.h:1710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1710) · [LMX adapter: archive.lm2:15695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15695)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1710 (zstd: ZSTD_mergeBlockDelimiters)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1710) · [LMX adapter: archive.lm2:15695](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15695)


<a id="method-capi_97ca6b7d954da259"></a>
## `ZSTD_minCLevel`

< minimum negative compression level allowed, requires v1.4.0+

### Arguments

No arguments.

**LMX result type:** `int`.

```c
ZSTDLIB_API int ZSTD_minCLevel ( void )
```

**Native result:** `int`.

**Call shape [`ZSTD_minCLevel`](../archive.lm2#L16196):**

```lm2
archive\zstd\minCLevel()
```

**C implementation:** [zstd.c:31932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31932)

Source: [zstd.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-284) · [LMX adapter: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16169)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:284 (zstd: ZSTD_minCLevel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-284) · [LMX adapter: archive.lm2:16169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16169)


<a id="method-capi_43befd72b02b80f0"></a>
## `ZSTD_nextInputType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |

**LMX result type:** `ZSTD_nextInputType_e`.

```c
ZSTDLIB_STATIC_API ZSTD_nextInputType_e ZSTD_nextInputType ( ZSTD_DCtx * dctx )
```

**Native result:** `ZSTD_nextInputType_e`.

**Call shape [`ZSTD_nextInputType`](../archive.lm2#L16356):**

```lm2
archive\zstd\nextInputType(input_dctx)
```

**C implementation:** [zstd.c:44414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44414)

Source: [zstd.h:3222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3222) · [LMX adapter: archive.lm2:16351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16351)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3222 (zstd: ZSTD_nextInputType)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3222) · [LMX adapter: archive.lm2:16351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16351)


<a id="method-capi_4704d1af4174d333"></a>
## `ZSTD_nextSrcSizeToDecompress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_nextSrcSizeToDecompress ( ZSTD_DCtx * dctx )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_nextSrcSizeToDecompress`](../archive.lm2#L16380):**

```lm2
archive\zstd\nextSrcSizeToDecompress(input_dctx)
```

**C implementation:** [zstd.c:44394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44394)

Source: [zstd.h:3210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3210) · [LMX adapter: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16360)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3210 (zstd: ZSTD_nextSrcSizeToDecompress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3210) · [LMX adapter: archive.lm2:16360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16360)


<a id="method-capi_c2bf796aa3e0957d"></a>
## `ZSTD_readSkippableFrame`

Retrieves the content of a zstd skippable frame starting at @src, and writes it to @dst buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `magicVariant` | `@uint` | will receive the magicVariant that was supplied when the frame was written, i.e. magicNumber - ZSTD_MAGIC_SKIPPABLE_START. This can be NULL if the caller is not interested in the magicVariant. |
| `src` | `const: @` | Encoded frame bytes whose header or skippable payload is inspected. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_readSkippableFrame ( void * dst , size_t dstCapacity , unsigned * magicVariant , const void * src , size_t srcSize )
```

**Result:** : number of bytes written or a ZSTD error.

**Call shape [`ZSTD_readSkippableFrame`](../archive.lm2#L16079):**

```lm2
archive\zstd\readSkippableFrame(input_dst input_dstCapacity input_magicVariant input_src input_srcSize)
```

<details>
<summary>Details from the library documentation</summary>

The parameter @magicVariant will receive the magicVariant that was supplied when the frame was written,
i.e. magicNumber - ZSTD_MAGIC_SKIPPABLE_START.
This can be NULL if the caller is not interested in the magicVariant.

Returns an error if destination buffer is not large enough, or if the frame is not skippable.

</details>

**C implementation:** [zstd.c:43757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43757)

Source: [zstd.h:1800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1800) · [LMX adapter: archive.lm2:16062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16062) · [zstd.h:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1811) · [LMX adapter: archive.lm2:16062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16062) · [zstd.c:43749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43749)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1811 (zstd: ZSTD_readSkippableFrame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1811) · [LMX adapter: archive.lm2:16062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16062)


<a id="method-capi_0204a01127fc15e3"></a>
## `ZSTD_registerSequenceProducer`

Instruct zstd to use a block-level external sequence producer function.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `sequenceProducerState` | `@` | Application state passed to the external sequence producer callback. † |
| `sequenceProducer` | `ZSTD_sequenceProducer_F` | External match-finding callback that supplies literal lengths, match lengths, and offsets for compression. † |

```c
ZSTDLIB_STATIC_API void ZSTD_registerSequenceProducer ( ZSTD_CCtx * cctx , void * sequenceProducerState , ZSTD_sequenceProducer_F sequenceProducer )
```

**Native result:** `void`.

**Call shape [`ZSTD_registerSequenceProducer`](../archive.lm2#L15037):**

```lm2
archive\zstd\registerSequenceProducer(input_cctx input_sequenceProducerState input_sequenceProducer)
```

<details>
<summary>Details from the library documentation</summary>

The sequenceProducerState must be initialized by the caller, and the caller is
responsible for managing its lifetime. This parameter is sticky across
compressions. It will remain set until the user explicitly resets compression
parameters.

Sequence producer registration is considered to be an "advanced parameter",
part of the "advanced API". This means it will only have an effect on compression
APIs which respect advanced parameters, such as compress2() and compressStream2().
Older compression APIs such as compressCCtx(), which predate the introduction of
"advanced parameters", will ignore any external sequence producer setting.

The sequence producer can be "cleared" by registering a NULL function pointer. This
removes all limitations described above in the "LIMITATIONS" section of the API docs.

The user is strongly encouraged to read the full API documentation (above) before
calling this function.

</details>

**C implementation:** [zstd.c:32077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32077)

Source: [zstd.h:3012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3012) · [LMX adapter: archive.lm2:15027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15027) · [zstd.h:3032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3032) · [LMX adapter: archive.lm2:15027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15027)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3032 (zstd: ZSTD_registerSequenceProducer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3032) · [LMX adapter: archive.lm2:15027](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15027)


<a id="method-capi_29cc3122c194a213"></a>
## `ZSTD_resetCStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `pledgedSrcSize` | `ulonglong` | Total uncompressed source length promised for the frame, or the documented unknown-size sentinel. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_resetCStream ( ZSTD_CStream * zcs , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_resetCStream`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29561)

Source: [zstd.h:2806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2806) · [LMX description: archives_zstd.lmx:239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-239)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2806 (zstd: ZSTD_resetCStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2806) · [LMX description: archives_zstd.lmx:239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-239)


<a id="method-capi_8a854b1a8d75c682"></a>
## `ZSTD_resetDStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Zstandard decompression context or stream state. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_resetDStream ( ZSTD_DStream * zds )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_resetDStream`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:44970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44970)

Source: [zstd.h:2874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2874) · [LMX description: archives_zstd.lmx:240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-240)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2874 (zstd: ZSTD_resetDStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2874) · [LMX description: archives_zstd.lmx:240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-240)


<a id="method-capi_7dbefc9b47df67de"></a>
## `ZSTD_sequenceBound`

`srcSize` : size of the input buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `srcSize` | `size_t` | Uncompressed input length in bytes used to bound output or adapt compression parameters. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_sequenceBound ( size_t srcSize )
```

**Result:** : upper-bound for the number of sequences that can be generated
from a buffer of srcSize bytes

note : returns number of sequences - to get bytes, multiply by sizeof(ZSTD_Sequence).

**Call shape [`ZSTD_sequenceBound`](../archive.lm2#L16618):**

```lm2
archive\zstd\sequenceBound(input_srcSize)
```

**C implementation:** [zstd.c:27044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-27044)

Source: [zstd.h:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1656) · [LMX adapter: archive.lm2:16604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16604) · [zstd.h:1663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1663) · [LMX adapter: archive.lm2:16604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16604)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1663 (zstd: ZSTD_sequenceBound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1663) · [LMX adapter: archive.lm2:16604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16604)


<a id="method-capi_94accdbfaea32920"></a>
## `ZSTD_sizeof_CCtx`

ZSTD_sizeof_*() : Requires v1.4.0+ These functions give the _current_ memory usage of selected object. Note that object memory usage can evolve (increase or decrease) over time.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `const: @ZSTD_CCtx` | Zstandard compression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_CCtx ( const ZSTD_CCtx * cctx )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_sizeof_CCtx`](../archive.lm2#L16443):**

```lm2
archive\zstd\sizeof_CCtx(input_cctx)
```

**C implementation:** [zstd.c:23781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23781)

Source: [zstd.h:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1303) · [LMX adapter: archive.lm2:16436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16436) · [zstd.h:1306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1306) · [LMX adapter: archive.lm2:16436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16436)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1306 (zstd: ZSTD_sizeof_CCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1306) · [LMX adapter: archive.lm2:16436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16436)


<a id="method-capi_8fe3f13389cb8466"></a>
## `ZSTD_sizeof_CDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cdict` | `const: @ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_CDict ( const ZSTD_CDict * cdict )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_sizeof_CDict`](../archive.lm2#L16468):**

```lm2
archive\zstd\sizeof_CDict(input_cdict)
```

<a id="worked-capi_8fe3f13389cb8466"></a>
**LMX example · `ZSTD_sizeof_CDict`**

Compare the result of `sizeof_CDict` with a threshold of 16, including the boundary.

```lm2
size_t: measured := archive\zstd\sizeof_CDict(cdict)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [zstd.c:29115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29115)

Source: [zstd.h:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1310) · [LMX adapter: archive.lm2:16463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16463)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1310 (zstd: ZSTD_sizeof_CDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1310) · [LMX adapter: archive.lm2:16463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16463)


<a id="method-capi_ca2a92c5df8c382a"></a>
## `ZSTD_sizeof_CStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `const: @ZSTD_CStream` | Zstandard compression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_CStream ( const ZSTD_CStream * zcs )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_sizeof_CStream`](../archive.lm2#L16490):**

```lm2
archive\zstd\sizeof_CStream(input_zcs)
```

**C implementation:** [zstd.c:23791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23791)

Source: [zstd.h:1308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1308) · [LMX adapter: archive.lm2:16485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16485)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1308 (zstd: ZSTD_sizeof_CStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1308) · [LMX adapter: archive.lm2:16485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16485)


<a id="method-capi_0831aef15fc5b10a"></a>
## `ZSTD_sizeof_DCtx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `const: @ZSTD_DCtx` | Zstandard decompression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_DCtx ( const ZSTD_DCtx * dctx )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_sizeof_DCtx`](../archive.lm2#L16500):**

```lm2
archive\zstd\sizeof_DCtx(input_dctx)
```

**C implementation:** [zstd.c:43345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43345)

Source: [zstd.h:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1307) · [LMX adapter: archive.lm2:16495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16495)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1307 (zstd: ZSTD_sizeof_DCtx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1307) · [LMX adapter: archive.lm2:16495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16495)


<a id="method-capi_072bdc2ab5be510c"></a>
## `ZSTD_sizeof_DDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ddict` | `const: @ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_DDict ( const ZSTD_DDict * ddict )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_sizeof_DDict`](../archive.lm2#L16510):**

```lm2
archive\zstd\sizeof_DDict(input_ddict)
```

**C implementation:** [zstd.c:43038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43038)

Source: [zstd.h:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1311) · [LMX adapter: archive.lm2:16505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16505)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1311 (zstd: ZSTD_sizeof_DDict)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1311) · [LMX adapter: archive.lm2:16505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16505)


<a id="method-capi_df7c54bc0fbf57d6"></a>
## `ZSTD_sizeof_DStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zds` | `const: @ZSTD_DStream` | Zstandard decompression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_DStream ( const ZSTD_DStream * zds )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_sizeof_DStream`](../archive.lm2#L16532):**

```lm2
archive\zstd\sizeof_DStream(input_zds)
```

**C implementation:** [zstd.c:45172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45172)

Source: [zstd.h:1309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1309) · [LMX adapter: archive.lm2:16527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16527)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1309 (zstd: ZSTD_sizeof_DStream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1309) · [LMX adapter: archive.lm2:16527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16527)


<a id="method-capi_4838977939ca9de9"></a>
## `ZSTD_toFlushNow`

Tell how many bytes are ready to be flushed immediately. Useful for multithreading scenarios (nbWorkers >= 1). Probe the oldest active job, defined as oldest job not yet entirely flushed, and check its output buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_toFlushNow ( ZSTD_CCtx * cctx )
```

**Result:** : amount of data stored in oldest job and ready to be flushed immediately.
if @return == 0, it means either :
+ there is no active job (could be checked with ZSTD_frameProgression()), or
+ oldest job is still actively compressing data,
but everything it has produced has also been flushed so far,
therefore flush speed is limited by production speed of oldest job
irrespective of the speed of concurrent (and newer) jobs.

**Call shape [`ZSTD_toFlushNow`](../archive.lm2#L16307):**

```lm2
archive\zstd\toFlushNow(input_cctx)
```

**C implementation:** [zstd.c:25505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25505)

Source: [zstd.h:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2826) · [LMX adapter: archive.lm2:16290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16290) · [zstd.h:2839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2839) · [LMX adapter: archive.lm2:16290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16290)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2839 (zstd: ZSTD_toFlushNow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2839) · [LMX adapter: archive.lm2:16290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16290)


<a id="method-capi_4ff949c990ba23b6"></a>
## `ZSTD_versionNumber`

Return runtime library version, the value is (MAJOR*100*100 + MINOR*100 + RELEASE).

### Arguments

No arguments.

**LMX result type:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_versionNumber ( void )
```

**Native result:** `unsigned`.

**LMX example:**

```lm2
archive\zstd\versionNumber()
```

Expected result — `10600`.

**Call shape [`ZSTD_versionNumber`](../archive.lm2#L16285):**

```lm2
archive\zstd\versionNumber()
```

**C implementation:** [zstd.c:16041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16041)

Source: [zstd.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-117) · [LMX adapter: archive.lm2:16279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16279) · [zstd.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-119) · [LMX adapter: archive.lm2:16279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16279)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:119 (zstd: ZSTD_versionNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-119) · [LMX adapter: archive.lm2:16279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16279)


<a id="method-capi_fb3d37ab8d5de945"></a>
## `ZSTD_versionString`

Return runtime library version, like "1.4.5". Requires v1.3.0+.

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
ZSTDLIB_API const char * ZSTD_versionString ( void )
```

**Native result:** `const char *`.

**Call shape [`ZSTD_versionString`](../archive.lm2#L16166):**

```lm2
archive\zstd\versionString()
```

**C implementation:** [zstd.c:16043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16043)

Source: [zstd.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-126) · [LMX adapter: archive.lm2:16160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16160) · [zstd.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-128) · [LMX adapter: archive.lm2:16160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16160)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:128 (zstd: ZSTD_versionString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-128) · [LMX adapter: archive.lm2:16160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16160)


<a id="method-capi_8e7ef085db6d9595"></a>
## `ZSTD_writeSkippableFrame`

Generates a zstd skippable frame containing data given by src, and writes it to dst buffer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const: @` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `magicVariant` | `uint` | Skippable-frame magic variant from 0 through 15 added to ZSTD_MAGIC_SKIPPABLE_START. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_writeSkippableFrame ( void * dst , size_t dstCapacity , const void * src , size_t srcSize , unsigned magicVariant )
```

**Result:** : number of bytes written or a ZSTD error.

**Call shape [`ZSTD_writeSkippableFrame`](../archive.lm2#L16057):**

```lm2
archive\zstd\writeSkippableFrame(input_dst input_dstCapacity input_src input_srcSize input_magicVariant)
```

<details>
<summary>Details from the library documentation</summary>

Skippable frames begin with a 4-byte magic number. There are 16 possible choices of magic number,
ranging from ZSTD_MAGIC_SKIPPABLE_START to ZSTD_MAGIC_SKIPPABLE_START+15.
As such, the parameter magicVariant controls the exact skippable frame magic number variant used,
so the magic number used will be ZSTD_MAGIC_SKIPPABLE_START + magicVariant.

Returns an error if destination buffer is not large enough, if the source size is not representable
with a 4-byte unsigned int, or if the parameter magicVariant is greater than 15 (and therefore invalid).

</details>

**C implementation:** [zstd.c:28284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28284)

Source: [zstd.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1783) · [LMX adapter: archive.lm2:16042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16042) · [zstd.h:1796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1796) · [LMX adapter: archive.lm2:16042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16042)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1796 (zstd: ZSTD_writeSkippableFrame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1796) · [LMX adapter: archive.lm2:16042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16042)
