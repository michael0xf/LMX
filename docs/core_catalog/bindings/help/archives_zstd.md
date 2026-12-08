# archives:zstd — method reference

Pinned source version: `v1.6.0`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_cef05ddcb09d3baa"></a>
## `ZDICT_addEntropyTablesFromBuffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictContentSize` | `size_t` | Byte length of the existing raw dictionary content before entropy tables are added. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const_void_ptr` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const_size_t_ptr` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |

```c
ZDICT_DEPRECATED ( "use ZDICT_finalizeDictionary() instead" ) ZDICTLIB_STATIC_API size_t ZDICT_addEntropyTablesFromBuffer ( void * dictBuffer , size_t dictContentSize , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples )
```

**Native result:** `ZDICT_DEPRECATED ( "use ZDICT_finalizeDictionary() instead" ) size_t`.

**Call form `ZDICT_addEntropyTablesFromBuffer`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:53853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53853)

Source: [zdict.h:474](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L474)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_addEntropyTablesFromBuffer](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L474)


<a id="method-capi_b18c051e098d0327"></a>
## `ZDICT_finalizeDictionary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dstDictBuffer` | `@` | Destination for the completed Zstandard dictionary, including its header and entropy tables. † |
| `maxDictSize` | `size_t` | Maximum number of dictionary bytes that fit in dstDictBuffer. † |
| `dictContent` | `const_void_ptr` | Raw dictionary content to combine with learned entropy tables. † |
| `dictContentSize` | `size_t` | Length or extent of the data referenced by `dictContent`. † |
| `samplesBuffer` | `const_void_ptr` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const_size_t_ptr` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |
| `parameters` | `ZDICT_params_t` | Dictionary finalization settings including compression level, notification level, and optional dictionary ID. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_API size_t ZDICT_finalizeDictionary ( void * dstDictBuffer , size_t maxDictSize , const void * dictContent , size_t dictContentSize , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_params_t parameters )
```

Given a custom content as a basis for dictionary, and a set of samples, finalize dictionary by adding headers and statistics according to the zstd dictionary format.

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

**Native result:** `size_t`.

**Call shape [`ZDICT_finalizeDictionary`](../archive.lm2#L15706):**

```lm2
archive\zstd\ZDICT_finalizeDictionary(input_dstDictBuffer input_maxDictSize input_dictContent input_dictContentSize input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:53586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53586)

Source: [zdict.h:227](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L227) · [zdict.h:262](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L262)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_finalizeDictionary](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L262)


<a id="method-capi_6db03808d7ca41c3"></a>
## `ZDICT_getDictHeaderSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_API size_t ZDICT_getDictHeaderSize ( const void * dictBuffer , size_t dictSize )
```

returns dict header size; returns a ZSTD error code on failure

**Native result:** `size_t`.

**Call shape [`ZDICT_getDictHeaderSize`](../archive.lm2#L14214):**

```lm2
archive\zstd\ZDICT_getDictHeaderSize(input_dictBuffer input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:52833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52833)

Source: [zdict.h:270](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L270)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_getDictHeaderSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L270)


<a id="method-capi_04d3c199196dab74"></a>
## `ZDICT_getDictID`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |

**LMX result type:** `uint`.

```c
ZDICTLIB_API unsigned ZDICT_getDictID ( const void * dictBuffer , size_t dictSize )
```

< extracts dictID; @return zero if error (not a valid dictionary)

**Native result:** `unsigned`.

**Call shape [`ZDICT_getDictID`](../archive.lm2#L14226):**

```lm2
archive\zstd\ZDICT_getDictID(input_dictBuffer input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:52826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52826)

Source: [zdict.h:269](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L269)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_getDictID](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L269)


<a id="method-capi_9a6a17c6da99e008"></a>
## `ZDICT_getErrorName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `errorCode` | `size_t` | Library operation result that may encode an error instead of a successful size. † |

**LMX result type:** `const_char_ptr`.

```c
ZDICTLIB_API const char * ZDICT_getErrorName ( size_t errorCode )
```

**Native result:** `const char *`.

**Call shape [`ZDICT_getErrorName`](../archive.lm2#L16232):**

```lm2
archive\zstd\ZDICT_getErrorName(input_errorCode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:52824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52824)

Source: [zdict.h:272](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L272)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_getErrorName](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L272)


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

**Call shape [`ZDICT_isError`](../archive.lm2#L16241):**

```lm2
archive\zstd\ZDICT_isError(input_errorCode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:52822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52822)

Source: [zdict.h:271](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L271)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_isError](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L271)


<a id="method-capi_94bd8f06bee54e81"></a>
## `ZDICT_optimizeTrainFromBuffer_cover`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const_void_ptr` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const_size_t_ptr` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |
| `parameters` | `@ZDICT_cover_params_t` | Training search parameters on entry; receives the parameters of the selected best dictionary. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_optimizeTrainFromBuffer_cover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_cover_params_t * parameters )
```

The same requirements as above hold for all the parameters except `parameters`. This function tries many parameter combinations and picks the best parameters. `*parameters` is filled with the best parameters found, dictionary constructed with those parameters is stored in `dictBuffer`.

All of the parameters d, k, steps are optional.
If d is non-zero then we don't check multiple values of d, otherwise we check d = {6, 8}.
if steps is zero it defaults to its default value.
If k is non-zero then we don't check multiple values of k, otherwise we check steps values in [50, 2000].

**Native result:** `size_t`.

**Call shape [`ZDICT_optimizeTrainFromBuffer_cover`](../archive.lm2#L15590):**

```lm2
archive\zstd\ZDICT_optimizeTrainFromBuffer_cover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:49839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-49839)

Source: [zdict.h:357](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L357) · [zdict.h:374](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L374)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_optimizeTrainFromBuffer_cover](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L374)


<a id="method-capi_a95b7bf003875787"></a>
## `ZDICT_optimizeTrainFromBuffer_fastCover`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const_void_ptr` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const_size_t_ptr` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |
| `parameters` | `@ZDICT_fastCover_params_t` | Training search parameters on entry; receives the parameters of the selected best dictionary. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_optimizeTrainFromBuffer_fastCover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_fastCover_params_t * parameters )
```

The same requirements as above hold for all the parameters except `parameters`. This function tries many parameter combinations (specifically, k and d combinations) and picks the best parameters. `*parameters` is filled with the best parameters found, dictionary constructed with those parameters is stored in `dictBuffer`. All of the parameters d, k, steps, f, and accel are optional. If d is non-zero then we don't check multiple values of d, otherwise we check d = {6, 8}. if steps is zero it defaults to its default value. If k is non-zero then we don't check multiple values of k, otherwise we check steps values in [50, 2000]. If f is zero, default value of 20 is used. If accel is zero, default value of 1 is used.

**Native result:** `size_t`.

**Call shape [`ZDICT_optimizeTrainFromBuffer_fastCover`](../archive.lm2#L15614):**

```lm2
archive\zstd\ZDICT_optimizeTrainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:52573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52573)

Source: [zdict.h:400](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L400) · [zdict.h:418](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L418)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_optimizeTrainFromBuffer_fastCover](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L418)


<a id="method-capi_6b3f975322b406cf"></a>
## `ZDICT_trainFromBuffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const_void_ptr` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const_size_t_ptr` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_API size_t ZDICT_trainFromBuffer ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples )
```

Train a dictionary from an array of samples. Redirect towards ZDICT_optimizeTrainFromBuffer_fastCover() single-threaded, with d=8, steps=4, f=20, and accel=1. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`.

**Native result:** `size_t`.

**Call shape [`ZDICT_trainFromBuffer`](../archive.lm2#L15497):**

```lm2
archive\zstd\ZDICT_trainFromBuffer(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:53835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53835)

Source: [zdict.h:190](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L190) · [zdict.h:210](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L210)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_trainFromBuffer](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L210)


<a id="method-capi_ea0c70926df0a9f3"></a>
## `ZDICT_trainFromBuffer_cover`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const_void_ptr` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const_size_t_ptr` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |
| `parameters` | `ZDICT_cover_params_t` | Selected dictionary-training algorithm settings, including its search/segment choices and dictionary finalization parameters. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_cover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_cover_params_t parameters )
```

Train a dictionary from an array of samples using the COVER algorithm. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`.

**Native result:** `size_t`.

**Call shape [`ZDICT_trainFromBuffer_cover`](../archive.lm2#L15520):**

```lm2
archive\zstd\ZDICT_trainFromBuffer_cover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:49452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-49452)

Source: [zdict.h:338](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L338) · [zdict.h:352](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L352)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_trainFromBuffer_cover](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L352)


<a id="method-capi_adcd988bc86cb263"></a>
## `ZDICT_trainFromBuffer_fastCover`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const_void_ptr` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const_size_t_ptr` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |
| `parameters` | `ZDICT_fastCover_params_t` | Selected dictionary-training algorithm settings, including its search/segment choices and dictionary finalization parameters. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_fastCover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_fastCover_params_t parameters )
```

Train a dictionary from an array of samples using a modified version of COVER algorithm. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. d and k are required. All other parameters are optional, will use default values if not provided The resulting dictionary will be saved into `dictBuffer`.

**Native result:** `size_t`.

**Call shape [`ZDICT_trainFromBuffer_fastCover`](../archive.lm2#L15543):**

```lm2
archive\zstd\ZDICT_trainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:52505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52505)

Source: [zdict.h:379](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L379) · [zdict.h:395](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L395)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_trainFromBuffer_fastCover](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L395)


<a id="method-capi_6252951d0241d27c"></a>
## `ZDICT_trainFromBuffer_legacy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `@` | Dictionary data used by the Zstandard codec. † |
| `dictBufferCapacity` | `size_t` | Available capacity of the `dictBuffer` buffer. † |
| `samplesBuffer` | `const_void_ptr` | Concatenated training samples used to learn dictionary content or entropy tables. † |
| `samplesSizes` | `const_size_t_ptr` | Array of individual training-sample lengths in bytes, in samplesBuffer order. † |
| `nbSamples` | `uint` | Number of samples used to train the compression dictionary. † |
| `parameters` | `ZDICT_legacy_params_t` | Selected dictionary-training algorithm settings, including its search/segment choices and dictionary finalization parameters. † |

**LMX result type:** `size_t`.

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_legacy ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_legacy_params_t parameters )
```

Train a dictionary from an array of samples. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`. `parameters` is optional and can be provided with values set to 0 to mean "default".

**Native result:** `size_t`.

**Call shape [`ZDICT_trainFromBuffer_legacy`](../archive.lm2#L15567):**

```lm2
archive\zstd\ZDICT_trainFromBuffer_legacy(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:53812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53812)

Source: [zdict.h:428](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L428) · [zdict.h:443](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L443)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_trainFromBuffer_legacy](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L443)


<a id="method-capi_ded0f917ca2b318a"></a>
## `ZSTD_CCtxParams_getParameter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `@const_ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |
| `param` | `ZSTD_cParameter` | ZSTD_cParameter selecting the compression setting to change, query, or inspect. † |
| `value` | `@int` | Receives the current value of the setting selected by param. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_getParameter ( const ZSTD_CCtx_params * params , ZSTD_cParameter param , int * value )
```

Similar to ZSTD_CCtx_getParameter. Get the requested value of one compression parameter, selected by enum ZSTD_cParameter.

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

**Call shape [`ZSTD_CCtxParams_getParameter`](../archive.lm2#L15804):**

```lm2
archive\zstd\CCtxParams_getParameter(input_params input_param input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24611)

Source: [zstd.h:2484](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2484) · [zstd.h:2489](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2489)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtxParams_getParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2489)


<a id="method-capi_801eefdd93e7c15b"></a>
## `ZSTD_CCtxParams_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctxParams` | `@ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_init ( ZSTD_CCtx_params * cctxParams , int compressionLevel )
```

Initializes the compression parameters of cctxParams according to compression level. All other parameters are reset to their default values.

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtxParams_init`](../archive.lm2#L14692):**

```lm2
archive\zstd\CCtxParams_init(input_cctxParams input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:23941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23941)

Source: [zstd.h:2462](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2462) · [zstd.h:2466](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2466)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtxParams_init](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2466)


<a id="method-capi_69505a85fb6391d9"></a>
## `ZSTD_CCtxParams_init_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctxParams` | `@ZSTD_CCtx_params` | An existing parameter object, for example one returned by ZSTD_createCCtxParams. This call updates it; release it with ZSTD_freeCCtxParams when no longer needed. |
| `params` | `ZSTD_parameters` | A ZSTD_parameters value carrying the selected compression and frame settings, passed by value. ZSTD_getParams can produce a starting value. |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_init_advanced ( ZSTD_CCtx_params * cctxParams , ZSTD_parameters params )
```

Initialize an existing compression-parameter object from a ZSTD_parameters value. Compression parameters and frame parameters are taken from params; all other settings return to their defaults. Apply the parameter object to a compression context with ZSTD_CCtx_setParametersUsingCCtxParams before using that context for compression.

**Result:** Zero on success. A size_t error code is returned for a null parameter object or invalid compression parameters; use ZSTD_isError to classify it.

This declaration belongs to the advanced API selected by ZSTD_STATIC_LINKING_ONLY in the retained header. The native include/build profile must select that declaration.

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

Written LMX example: creates and releases its own native parameter object and checks the native status. Load the zstd binding with its advanced-API native header profile. This configures parameters only; it does not compress data. Execution: NOT_RUN.

**Call shape [`ZSTD_CCtxParams_init_advanced`](../archive.lm2#L14678):**

```lm2
archive\zstd\CCtxParams_init_advanced(input_cctxParams input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:23978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23978)

Source: [zstd.c:23978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L23978) · [zstd.h:2468](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2468) · [zstd.h:2438](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2438) · [zstd.h:2472](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2472)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtxParams_init_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2472)


<a id="method-capi_ec358fa1f7ee7801"></a>
## `ZSTD_CCtxParams_registerSequenceProducer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `@ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |
| `sequenceProducerState` | `@` | Application state passed to the external sequence producer callback. † |
| `sequenceProducer` | `ZSTD_sequenceProducer_F` | External match-finding callback that supplies literal lengths, match lengths, and offsets for compression. † |

```c
ZSTDLIB_STATIC_API void ZSTD_CCtxParams_registerSequenceProducer ( ZSTD_CCtx_params * params , void * sequenceProducerState , ZSTD_sequenceProducer_F sequenceProducer )
```

Same as ZSTD_registerSequenceProducer(), but operates on ZSTD_CCtx_params. This is used for accurate size estimation with ZSTD_estimateCCtxSize_usingCCtxParams(), which is needed when creating a ZSTD_CCtx with ZSTD_initStaticCCtx().

If you are using the external sequence producer API in a scenario where ZSTD_initStaticCCtx()
is required, then this function is for you. Otherwise, you probably don't need it.

See tests/zstreamtest.c for example usage.

**Native result:** `void`.

**Call shape [`ZSTD_CCtxParams_registerSequenceProducer`](../archive.lm2#L14708):**

```lm2
archive\zstd\CCtxParams_registerSequenceProducer(input_params input_sequenceProducerState input_sequenceProducer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:32088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32088)

Source: [zstd.h:3038](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3038) · [zstd.h:3048](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3048)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtxParams_registerSequenceProducer](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3048)


<a id="method-capi_f8f424ebeb24753e"></a>
## `ZSTD_CCtxParams_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `@ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_reset ( ZSTD_CCtx_params * params )
```

Reset params to default values.

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtxParams_reset`](../archive.lm2#L16008):**

```lm2
archive\zstd\CCtxParams_reset(input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:23936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23936)

Source: [zstd.h:2457](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2457) · [zstd.h:2460](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2460)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtxParams_reset](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2460)


<a id="method-capi_2970801b0014132e"></a>
## `ZSTD_CCtxParams_setParameter`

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

Requires v1.4.0+ Similar to ZSTD_CCtx_setParameter. Set one compression parameter, selected by enum ZSTD_cParameter. Parameters must be applied to a ZSTD_CCtx using ZSTD_CCtx_setParametersUsingCCtxParams().

**Result:** : a code representing success or failure (which can be tested with
ZSTD_isError()).

**Call shape [`ZSTD_CCtxParams_setParameter`](../archive.lm2#L14659):**

```lm2
archive\zstd\CCtxParams_setParameter(input_params input_param input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24353)

Source: [zstd.h:2474](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2474) · [zstd.h:2482](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2482)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtxParams_setParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2482)


<a id="method-capi_a84059c77d420e5f"></a>
## `ZSTD_CCtx_getParameter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@const_ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `param` | `ZSTD_cParameter` | ZSTD_cParameter selecting the compression setting to change, query, or inspect. † |
| `value` | `@int` | Receives the current value of the setting selected by param. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_getParameter ( const ZSTD_CCtx * cctx , ZSTD_cParameter param , int * value )
```

Get the requested compression parameter value, selected by enum ZSTD_cParameter, and store it into int* value.

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

**Call shape [`ZSTD_CCtx_getParameter`](../archive.lm2#L15787):**

```lm2
archive\zstd\CCtx_getParameter(input_cctx input_param input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24606)

Source: [zstd.h:2429](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2429) · [zstd.h:2434](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2434)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_getParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2434)


<a id="method-capi_3f17413822328e60"></a>
## `ZSTD_CCtx_loadDictionary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_loadDictionary ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize )
```

Requires v1.4.0+ Create an internal CDict from `dict` buffer. Decompression will have to use same dictionary.

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
Special: Loading a NULL (or 0-size) dictionary invalidates previous dictionary,
meaning "return to no-dictionary mode".
Note 1 : Dictionary is sticky, it will be used for all future compressed frames,
until parameters are reset, a new dictionary is loaded, or the dictionary
is explicitly invalidated by loading a NULL dictionary.
Note 2 : Loading a dictionary involves building tables.
It's also a CPU consuming operation, with non-negligible impact on latency.
Tables are dependent on compression parameters, and for this reason,
compression parameters can no longer be changed after loading a dictionary.
Note 3 :`dict` content will be copied internally.
Use experimental ZSTD_CCtx_loadDictionary_byReference() to reference content instead.
In such a case, dictionary buffer must outlive its users.
Note 4 : Use ZSTD_CCtx_loadDictionary_advanced()
to precisely select how dictionary content must be interpreted.
Note 5 : This method does not benefit from LDM (long distance mode).
If you want to employ LDM on some large dictionary content,
prefer employing ZSTD_CCtx_refPrefix() described below.

**Call shape [`ZSTD_CCtx_loadDictionary`](../archive.lm2#L14570):**

```lm2
archive\zstd\CCtx_loadDictionary(input_cctx input_dict input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24911)

Source: [zstd.h:1131](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1131) · [zstd.h:1153](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1153)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_loadDictionary](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1153)


<a id="method-capi_607374ecf6587de3"></a>
## `ZSTD_CCtx_loadDictionary_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_loadDictionary_advanced ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

Requires v1.6.0+ Same as ZSTD_CCtx_loadDictionary(), but gives finer control over how to load the dictionary (by copy ? by reference ?) and how to interpret it (automatic ? force raw mode ? full mode only ?)

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtx_loadDictionary_advanced`](../archive.lm2#L14642):**

```lm2
archive\zstd\CCtx_loadDictionary_advanced(input_cctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24873)

Source: [zstd.h:1166](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1166) · [zstd.h:1170](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1170)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_loadDictionary_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1170)


<a id="method-capi_a586a20ce5d40c8b"></a>
## `ZSTD_CCtx_loadDictionary_byReference`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_loadDictionary_byReference ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize )
```

Same as ZSTD_CCtx_loadDictionary(), but dictionary content is referenced, instead of being copied into CCtx. It saves some memory, but also requires that `dict` outlives its usage within `cctx`

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtx_loadDictionary_byReference`](../archive.lm2#L14579):**

```lm2
archive\zstd\CCtx_loadDictionary_byReference(input_cctx input_dict input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24904)

Source: [zstd.h:2086](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2086) · [zstd.h:2089](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2089)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_loadDictionary_byReference](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2089)


<a id="method-capi_62bb525677bb6a1d"></a>
## `ZSTD_CCtx_refCDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `cdict` | `@const_ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_refCDict ( ZSTD_CCtx * cctx , const ZSTD_CDict * cdict )
```

Requires v1.4.0+ Reference a prepared dictionary, to be used for all future compressed frames. Note that compression parameters are enforced from within CDict, and supersede any compression parameter previously set within CCtx. The parameters ignored are labelled as "superseded-by-cdict" in the ZSTD_cParameter enum docs. The ignored parameters will be used again if the CCtx is returned to no-dictionary mode. The dictionary will remain valid for future compressed frames using same CCtx.

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
Special : Referencing a NULL CDict means "return to no-dictionary mode".
Note 1 : Currently, only one dictionary can be managed.
Referencing a new dictionary effectively "discards" any previous one.
Note 2 : CDict is just referenced, its lifetime must outlive its usage within CCtx.

**Call shape [`ZSTD_CCtx_refCDict`](../archive.lm2#L14970):**

```lm2
archive\zstd\CCtx_refCDict(input_cctx input_cdict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24918)

Source: [zstd.h:1172](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1172) · [zstd.h:1184](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1184)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_refCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1184)


<a id="method-capi_f2b4d49ad6f0de55"></a>
## `ZSTD_CCtx_refPrefix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `prefix` | `const_void_ptr` | Prior uncompressed bytes referenced as the prefix dictionary for the next frame. † |
| `prefixSize` | `size_t` | Length or extent of the data referenced by `prefix`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_refPrefix ( ZSTD_CCtx * cctx , const void * prefix , size_t prefixSize )
```

Requires v1.4.0+ Reference a prefix (single-usage dictionary) for next compressed frame. A prefix is **only used once**. Tables are discarded at end of frame (ZSTD_e_end). Decompression will need same prefix to properly regenerate data. Compressing with a prefix is similar in outcome as performing a diff and compressing it, but performs much faster, especially during decompression (compression speed is tunable with compression level). This method is compatible with LDM (long distance mode).

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
Special: Adding any prefix (including NULL) invalidates any previous prefix or dictionary
Note 1 : Prefix buffer is referenced. It **must** outlive compression.
Its content must remain unmodified during compression.
Note 2 : If the intention is to diff some large src data blob with some prior version of itself,
ensure that the window size is large enough to contain the entire source.
See ZSTD_c_windowLog.
Note 3 : Referencing a prefix involves building tables, which are dependent on compression parameters.
It's a CPU consuming operation, with non-negligible impact on latency.
If there is a need to use the same prefix multiple times, consider loadDictionary instead.
Note 4 : By default, the prefix is interpreted as raw content (ZSTD_dct_rawContent).
Use experimental ZSTD_CCtx_refPrefix_advanced() to alter dictionary interpretation.

**Call shape [`ZSTD_CCtx_refPrefix`](../archive.lm2#L14604):**

```lm2
archive\zstd\CCtx_refPrefix(input_cctx input_prefix input_prefixSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24945)

Source: [zstd.h:1186](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1186) · [zstd.h:1205](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1205)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_refPrefix](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1205)


<a id="method-capi_db33a091ad0af70f"></a>
## `ZSTD_CCtx_refPrefix_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `prefix` | `const_void_ptr` | Prior uncompressed bytes referenced as the prefix dictionary for the next frame. † |
| `prefixSize` | `size_t` | Length or extent of the data referenced by `prefix`. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_refPrefix_advanced ( ZSTD_CCtx * cctx , const void * prefix , size_t prefixSize , ZSTD_dictContentType_e dictContentType )
```

Same as ZSTD_CCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?)

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtx_refPrefix_advanced`](../archive.lm2#L14622):**

```lm2
archive\zstd\CCtx_refPrefix_advanced(input_cctx input_prefix input_prefixSize input_dictContentType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24950)

Source: [zstd.h:2091](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2091) · [zstd.h:2094](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2094)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_refPrefix_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2094)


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

**Call shape [`ZSTD_CCtx_refThreadPool`](../archive.lm2#L14740):**

```lm2
archive\zstd\CCtx_refThreadPool(input_cctx input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24928)

Source: [zstd.h:1985](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1985)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_refThreadPool](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1985)


<a id="method-capi_d7bc88eb5f8d7f87"></a>
## `ZSTD_CCtx_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `reset` | `ZSTD_ResetDirective` | Selects session reset, parameter reset, or both. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_reset ( ZSTD_CCtx * cctx , ZSTD_ResetDirective reset )
```

There are 2 different things that can be reset, independently or jointly : - The session : will stop compressing current frame, and make CCtx ready to start a new one. Useful after an error, or to interrupt any ongoing compression. Any internal data not yet flushed is cancelled. With nbWorkers >= 1, it waits for the jobs already started to complete. Compression parameters and dictionary remain unchanged. They will be used to compress next frame. Resetting session never fails. - The parameters : changes all parameters back to "default". This also removes any reference to any dictionary or external sequence producer. Parameters can only be changed between 2 sessions (i.e. no compression is currently ongoing) otherwise the reset fails, and function returns an error value (which can be tested using ZSTD_isError()) - Both : similar to resetting the session, followed by resetting parameters.

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtx_reset`](../archive.lm2#L14482):**

```lm2
archive\zstd\CCtx_reset(input_cctx input_reset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24966)

Source: [zstd.h:620](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L620) · [zstd.h:635](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L635)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_reset](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L635)


<a id="method-capi_743e7d1d99721176"></a>
## `ZSTD_CCtx_setCParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `cparams` | `ZSTD_compressionParameters` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setCParams ( ZSTD_CCtx * cctx , ZSTD_compressionParameters cparams )
```

Set all parameters provided within `cparams` into the working `cctx.` Note : if modifying parameters during compression (MT mode only), note that changes to the .windowLog parameter will be ignored.

**Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).
On failure, no parameters are updated.

**Call shape [`ZSTD_CCtx_setCParams`](../archive.lm2#L14516):**

```lm2
archive\zstd\CCtx_setCParams(input_cctx input_cparams)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24775)

Source: [zstd.h:2040](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2040) · [zstd.h:2047](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_setCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2047)


<a id="method-capi_8e4e9c64711e31fd"></a>
## `ZSTD_CCtx_setFParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `fparams` | `ZSTD_frameParameters` | Frame-header settings for content-size presence, checksum, and dictionary-ID emission. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setFParams ( ZSTD_CCtx * cctx , ZSTD_frameParameters fparams )
```

Set all parameters provided within `fparams` into the working `cctx.`

**Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).

**Call shape [`ZSTD_CCtx_setFParams`](../archive.lm2#L14530):**

```lm2
archive\zstd\CCtx_setFParams(input_cctx input_fparams)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24791)

Source: [zstd.h:2049](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2049) · [zstd.h:2053](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2053)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_setFParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2053)


<a id="method-capi_93c9693e62b6a194"></a>
## `ZSTD_CCtx_setParameter`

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

Set one compression parameter, selected by enum ZSTD_cParameter. All parameters have valid bounds. Bounds can be queried using ZSTD_cParam_getBounds(). Providing a value beyond bound will either clamp it, or trigger an error (depending on parameter). Setting a parameter is generally only possible during frame initialization (before starting compression). Exception : when using multi-threading mode (nbWorkers >= 1), the following parameters can be updated _during_ compression (within same frame): => compressionLevel, hashLog, chainLog, searchLog, minMatch, targetLength and strategy. new parameters will be active for next job only (after a flush()).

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_CCtx_setParameter`](../archive.lm2#L14500):**

```lm2
archive\zstd\CCtx_setParameter(input_cctx input_param input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24291)

Source: [zstd.h:584](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L584) · [zstd.h:595](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L595) · [streaming_compression.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L43)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_setParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L595)


<a id="method-capi_6d0a56829cd2948f"></a>
## `ZSTD_CCtx_setParametersUsingCCtxParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `params` | `@const_ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setParametersUsingCCtxParams ( ZSTD_CCtx * cctx , const ZSTD_CCtx_params * params )
```

Apply a set of ZSTD_CCtx_params to the compression context. This can be done even after compression is started, if nbWorkers==0, this will have no impact until a new compression is started. if nbWorkers>=1, new parameters will be picked up at next job, with a few restrictions (windowLog, pledgedSrcSize, nbWorkers, jobSize, and overlapLog are not updated).

**Native result:** `size_t`.

**Call shape [`ZSTD_CCtx_setParametersUsingCCtxParams`](../archive.lm2#L14950):**

```lm2
archive\zstd\CCtx_setParametersUsingCCtxParams(input_cctx input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24761)

Source: [zstd.h:2491](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2491) · [zstd.h:2498](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2498)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_setParametersUsingCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2498)


<a id="method-capi_de4aab0228e56298"></a>
## `ZSTD_CCtx_setParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `params` | `ZSTD_parameters` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setParams ( ZSTD_CCtx * cctx , ZSTD_parameters params )
```

Set all parameters provided within `params` into the working `cctx.`

**Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).

**Call shape [`ZSTD_CCtx_setParams`](../archive.lm2#L14544):**

```lm2
archive\zstd\CCtx_setParams(input_cctx input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24801)

Source: [zstd.h:2055](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2055) · [zstd.h:2059](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2059)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_setParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2059)


<a id="method-capi_e32c63bc2283ddaf"></a>
## `ZSTD_CCtx_setPledgedSrcSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `pledgedSrcSize` | `ulonglong` | Total uncompressed source length promised for the frame, or the documented unknown-size sentinel. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CCtx_setPledgedSrcSize ( ZSTD_CCtx * cctx , unsigned long long pledgedSrcSize )
```

Total input data size to be compressed as a single frame. Value will be written in frame header, unless if explicitly forbidden using ZSTD_c_contentSizeFlag. This value will also be controlled at end of frame, and trigger an error if not respected.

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

**Call shape [`ZSTD_CCtx_setPledgedSrcSize`](../archive.lm2#L14991):**

```lm2
archive\zstd\CCtx_setPledgedSrcSize(input_cctx input_pledgedSrcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24813)

Source: [zstd.h:597](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L597) · [zstd.h:612](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L612)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_setPledgedSrcSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L612)


<a id="method-capi_4ae0e367a636eb2e"></a>
## `ZSTD_CStreamInSize`

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CStreamInSize ( void )
```

These buffer sizes are softly recommended. They are not required : ZSTD_compressStream*() happily accepts any buffer size, for both input and output. Respecting the recommended size just makes it a bit easier for ZSTD_compressStream*(), reducing the amount of memory shuffling and buffering, resulting in minor performance savings.

However, note that these recommendations are from the perspective of a C caller program.
If the streaming interface is invoked from some other language,
especially managed ones such as Java or Go, through a foreign function interface such as jni or cgo,
a major performance rule is to reduce crossing such interface to an absolute minimum.
It's not rare that performance ends being spent more into the interface, rather than compression itself.
In which cases, prefer using large buffers, as large as practical,
for both input and output, to reduce the nb of roundtrips.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_CStreamInSize`](../archive.lm2#L15942):**

```lm2
archive\zstd\CStreamInSize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:29544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29544)

Source: [zstd.h:859](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L859) · [zstd.h:872](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L872) · [streaming_compression.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L31)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CStreamInSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L872)


<a id="method-capi_1ba8316f8ac7e521"></a>
## `ZSTD_CStreamOutSize`

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_CStreamOutSize ( void )
```

< recommended size for output buffer. Guarantee to successfully flush at least one complete compressed block.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_CStreamOutSize`](../archive.lm2#L15948):**

```lm2
archive\zstd\CStreamOutSize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:29546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29546)

Source: [zstd.h:873](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L873) · [streaming_compression.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L33)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CStreamOutSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L873)


<a id="method-capi_61a80d3a9f791f59"></a>
## `ZSTD_DCtx_getParameter`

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

Get the requested decompression parameter value, selected by enum ZSTD_dParameter, and store it into int* value.

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

**Call shape [`ZSTD_DCtx_getParameter`](../archive.lm2#L15092):**

```lm2
archive\zstd\DCtx_getParameter(input_dctx input_param input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:45079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45079)

Source: [zstd.h:2548](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2548) · [zstd.h:2553](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2553)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_getParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2553)


<a id="method-capi_cc837f674d445e3a"></a>
## `ZSTD_DCtx_loadDictionary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_loadDictionary ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

Requires v1.4.0+ Create an internal DDict from dict buffer, to be used to decompress all future frames. The dictionary remains valid for all future frames, until explicitly invalidated, or a new dictionary is loaded.

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
Special : Adding a NULL (or 0-size) dictionary invalidates any previous dictionary,
meaning "return to no-dictionary mode".
Loading any dictionary also discards the multiple-DDict reference table,
without disabling ZSTD_d_refMultipleDDicts.
Note 1 : Loading a dictionary involves building tables,
which has a non-negligible impact on CPU usage and latency.
It's recommended to "load once, use many times", to amortize the cost
Note 2 :`dict` content will be copied internally, so `dict` can be released after loading.
Use ZSTD_DCtx_loadDictionary_byReference() to reference dictionary content instead.
Note 3 : Use ZSTD_DCtx_loadDictionary_advanced() to take control of
how dictionary content is loaded and interpreted.

**Call shape [`ZSTD_DCtx_loadDictionary`](../archive.lm2#L15116):**

```lm2
archive\zstd\DCtx_loadDictionary(input_dctx input_dict input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44918)

Source: [zstd.h:1208](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1208) · [zstd.h:1225](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1225)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_loadDictionary](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1225)


<a id="method-capi_7ce5520a8506281b"></a>
## `ZSTD_DCtx_loadDictionary_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_loadDictionary_advanced ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

Requires v1.6.0+ Same as ZSTD_DCtx_loadDictionary(), but gives direct control over how to load the dictionary (by copy ? by reference ?) and how to interpret it (automatic ? force raw mode ? full mode only ?).

**Native result:** `size_t`.

**Call shape [`ZSTD_DCtx_loadDictionary_advanced`](../archive.lm2#L15197):**

```lm2
archive\zstd\DCtx_loadDictionary_advanced(input_dctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44894)

Source: [zstd.h:1227](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1227) · [zstd.h:1232](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1232)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_loadDictionary_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1232)


<a id="method-capi_c96cee22f3ba266f"></a>
## `ZSTD_DCtx_loadDictionary_byReference`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_loadDictionary_byReference ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

Same as ZSTD_DCtx_loadDictionary(), but references `dict` content instead of copying it into `dctx`. This saves memory if `dict` remains around., However, it's imperative that `dict` remains accessible (and unmodified) while being used, so it must outlive decompression.

**Native result:** `size_t`.

**Call shape [`ZSTD_DCtx_loadDictionary_byReference`](../archive.lm2#L15126):**

```lm2
archive\zstd\DCtx_loadDictionary_byReference(input_dctx input_dict input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44913)

Source: [zstd.h:2525](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2525) · [zstd.h:2530](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2530)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_loadDictionary_byReference](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2530)


<a id="method-capi_32a0586a4f99cba0"></a>
## `ZSTD_DCtx_refDDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `ddict` | `@const_ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_refDDict ( ZSTD_DCtx * dctx , const ZSTD_DDict * ddict )
```

Requires v1.4.0+ Reference a prepared dictionary, to be used to decompress next frames. In single-DDict mode, the dictionary remains active for decompression of future frames using the same DCtx.

If called with ZSTD_d_refMultipleDDicts enabled, repeated calls of this function
will store the DDict references in a table, and the DDict used for decompression
will be determined at decompression time, as per the dict ID in the frame.
The memory for the table is allocated on the first call to refDDict.
The table is freed by ZSTD_DCtx_refDDict(dctx, NULL), by ZSTD_DCtx_reset()
with ZSTD_reset_parameters or ZSTD_reset_session_and_parameters, by any
ZSTD_DCtx_loadDictionary() or ZSTD_DCtx_refPrefix() call, by disabling
multiple-DDict mode, and by ZSTD_freeDCtx().
Disabling multiple-DDict mode releases all dictionary references from the set;
no dictionary from the set is retained for subsequent decompression.
Referencing a DDict invalidates any previously loaded dictionary or prefix.

If called with ZSTD_d_refMultipleDDicts disabled (the default), only one dictionary
will be managed, and referencing a dictionary effectively "discards" any previous one.

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
Special: referencing a NULL DDict means "return to no-dictionary mode".
Note 2 : DDict is just referenced, its lifetime must outlive its usage from DCtx.

**Call shape [`ZSTD_DCtx_refDDict`](../archive.lm2#L15319):**

```lm2
archive\zstd\DCtx_refDDict(input_dctx input_ddict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44978)

Source: [zstd.h:1234](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1234) · [zstd.h:1258](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1258)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_refDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1258)


<a id="method-capi_5756e43130beb926"></a>
## `ZSTD_DCtx_refPrefix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `prefix` | `const_void_ptr` | Prior uncompressed bytes referenced as the prefix dictionary for the next frame. † |
| `prefixSize` | `size_t` | Length or extent of the data referenced by `prefix`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_refPrefix ( ZSTD_DCtx * dctx , const void * prefix , size_t prefixSize )
```

Requires v1.4.0+ Reference a prefix (single-usage dictionary) for decompression. This is the reverse operation of ZSTD_CCtx_refPrefix(), and must use the same prefix as the one used during compression. The prefix is **only used once**: - ZSTD_decompressDCtx() uses it for exactly one call, including all frames in concatenated input. The call consumes the prefix even if the input is empty, contains only skippable frames, or produces an error. - ZSTD_decompressStream() uses it until the first frame is completely decoded and flushed, as indicated by a return value of 0. This includes empty and skippable frames, even though they produce no output. The explicit-dictionary functions ZSTD_decompress_usingDict() and ZSTD_decompress_usingDDict() use their dictionary argument instead and do not consume the prefix configured on the DCtx.

ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only) preserves an unused prefix
if streaming decompression has not started. Once streaming has started,
even with an incomplete header, a session-only reset abandons the frame
and discards the prefix. After a streaming error the DCtx may be in an
undefined state and must be reset before streaming can resume. Errors
returned before streaming starts may leave an unused prefix installed.
To unconditionally discard it, use ZSTD_reset_session_and_parameters,
or ZSTD_reset_parameters when no frame is active. The latter can fail
with ZSTD_error_stage_wrong during decompression.

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
Note 1 : Adding any prefix (including NULL or a zero-sized prefix) invalidates
any previously set prefix or dictionary,
including the multiple-DDict reference table.
Successfully loading or referencing another dictionary, or calling
ZSTD_initDStream(), also discards the prefix.
Note 2 : Prefix buffer is referenced. It **must** outlive decompression.
It must remain unmodified until the one-shot call returns, the
streaming frame completes, or the prefix is explicitly discarded.
Note 3 : By default, the prefix is treated as raw content (ZSTD_dct_rawContent).
Use ZSTD_DCtx_refPrefix_advanced() to alter dictMode (Experimental section)
Note 4 : Referencing a raw content prefix has almost no cpu nor memory cost.
A full dictionary is more costly, as it requires building tables.

**Call shape [`ZSTD_DCtx_refPrefix`](../archive.lm2#L15158):**

```lm2
archive\zstd\DCtx_refPrefix(input_dctx input_prefix input_prefixSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44930)

Source: [zstd.h:1260](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1260) · [zstd.h:1298](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1298)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_refPrefix](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1298)


<a id="method-capi_2d37a56a395a1ca0"></a>
## `ZSTD_DCtx_refPrefix_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `prefix` | `const_void_ptr` | Prior uncompressed bytes referenced as the prefix dictionary for the next frame. † |
| `prefixSize` | `size_t` | Length or extent of the data referenced by `prefix`. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_refPrefix_advanced ( ZSTD_DCtx * dctx , const void * prefix , size_t prefixSize , ZSTD_dictContentType_e dictContentType )
```

Same as ZSTD_DCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?). The prefix has the same single-use lifetime and reset behavior described by ZSTD_DCtx_refPrefix().

**Native result:** `size_t`.

**Call shape [`ZSTD_DCtx_refPrefix_advanced`](../archive.lm2#L15177):**

```lm2
archive\zstd\DCtx_refPrefix_advanced(input_dctx input_prefix input_prefixSize input_dictContentType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44923)

Source: [zstd.h:2532](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2532) · [zstd.h:2537](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2537)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_refPrefix_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2537)


<a id="method-capi_49eb19328ba53014"></a>
## `ZSTD_DCtx_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `reset` | `ZSTD_ResetDirective` | Selects session reset, parameter reset, or both. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DCtx_reset ( ZSTD_DCtx * dctx , ZSTD_ResetDirective reset )
```

Return a DCtx to clean state. Session and parameters can be reset jointly or separately. ZSTD_reset_parameters can only be used when no frame is being decompressed; otherwise it returns ZSTD_error_stage_wrong without resetting the parameters. ZSTD_reset_session_and_parameters also abandons any active frame. A successful parameter reset discards any referenced prefix or dictionary. See ZSTD_DCtx_refPrefix() for the effect of a session-only reset on a prefix.

**Result:** : 0, or an error code, which can be tested with ZSTD_isError()

**Call shape [`ZSTD_DCtx_reset`](../archive.lm2#L15058):**

```lm2
archive\zstd\DCtx_reset(input_dctx input_reset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:45155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45155)

Source: [zstd.h:714](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L714) · [zstd.h:724](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L724)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_reset](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L724)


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

Source: [zstd.h:2677](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2677)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_setFormat](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2677)


<a id="method-capi_80731b804c70b4db"></a>
## `ZSTD_DCtx_setMaxWindowSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `maxWindowSize` | `size_t` | Maximum decompression history-window size in bytes. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_setMaxWindowSize ( ZSTD_DCtx * dctx , size_t maxWindowSize )
```

Refuses allocating internal buffers for frames requiring a window size larger than provided limit. This protects a decoder context from reserving too much memory for itself (potential attack scenario). This parameter is only useful in streaming mode, since no internal buffer is allocated in single-pass mode. By default, a decompression context accepts all window sizes <= (1 << ZSTD_WINDOWLOG_LIMIT_DEFAULT)

**Result:** : 0, or an error code (which can be tested using ZSTD_isError()).

**Call shape [`ZSTD_DCtx_setMaxWindowSize`](../archive.lm2#L15341):**

```lm2
archive\zstd\DCtx_setMaxWindowSize(input_dctx input_maxWindowSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:45006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45006)

Source: [zstd.h:2539](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2539) · [zstd.h:2546](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2546)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_setMaxWindowSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2546)


<a id="method-capi_a93ca57ef335f1e9"></a>
## `ZSTD_DCtx_setParameter`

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

Set one compression parameter, selected by enum ZSTD_dParameter. All parameters have valid bounds. Bounds can be queried using ZSTD_dParam_getBounds(). Providing a value beyond bound will either clamp it, or trigger an error (depending on parameter). Setting a parameter is only possible during frame initialization (before starting decompression).

**Result:** : 0, or an error code (which can be tested using ZSTD_isError()).

**Call shape [`ZSTD_DCtx_setParameter`](../archive.lm2#L15076):**

```lm2
archive\zstd\DCtx_setParameter(input_dctx input_param input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:45108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45108)

Source: [zstd.h:705](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L705) · [zstd.h:712](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L712)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_setParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L712)


<a id="method-capi_4d8d9157edf28331"></a>
## `ZSTD_DStreamInSize`

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DStreamInSize ( void )
```

< recommended size for input buffer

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_DStreamInSize`](../archive.lm2#L15954):**

```lm2
archive\zstd\DStreamInSize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:44891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44891)

Source: [zstd.h:983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L983) · [streaming_decompression.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_decompression.c#L20)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DStreamInSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L983)


<a id="method-capi_c144a9956e42118b"></a>
## `ZSTD_DStreamOutSize`

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_DStreamOutSize ( void )
```

< recommended size for output buffer. Guarantee to successfully flush at least one complete block in all circumstances.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_DStreamOutSize`](../archive.lm2#L15961):**

```lm2
archive\zstd\DStreamOutSize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:44892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44892)

Source: [zstd.h:984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L984) · [streaming_decompression.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_decompression.c#L23)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DStreamOutSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L984)


<a id="method-capi_af69013399075e52"></a>
## `ZSTD_adjustCParams`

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

optimize params for a given `srcSize` and `dictSize`. `srcSize` can be unknown, in which case use ZSTD_CONTENTSIZE_UNKNOWN. `dictSize` must be `0` when there is no dictionary. cPar can be invalid : all parameters will be clamped within valid range in the @return struct. This function never fails (wide contract)

**Native result:** `ZSTD_compressionParameters`.

**Call shape [`ZSTD_adjustCParams`](../archive.lm2#L14158):**

```lm2
archive\zstd\adjustCParams(input_cPar input_srcSize input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:25216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25216)

Source: [zstd.h:2032](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2032) · [zstd.h:2038](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2038)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_adjustCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2038)


<a id="method-capi_0638446e33efbb21"></a>
## `ZSTD_cParam_getBounds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cParam` | `ZSTD_cParameter` | ZSTD_cParameter selecting the compression setting to change, query, or inspect. † |

**LMX result type:** `ZSTD_bounds`.

```c
ZSTDLIB_API ZSTD_bounds ZSTD_cParam_getBounds ( ZSTD_cParameter cParam )
```

All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.

**Result:** : a structure, ZSTD_bounds, which contains
- an error status field, which must be tested using ZSTD_isError()
- lower and upper bounds, both inclusive

**Call shape [`ZSTD_cParam_getBounds`](../archive.lm2#L13802):**

```lm2
archive\zstd\cParam_getBounds(input_cParam)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24002)

Source: [zstd.h:575](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L575) · [zstd.h:582](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L582)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_cParam_getBounds](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L582)


<a id="method-capi_b869fe1f5d9a625d"></a>
## `ZSTD_checkCParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `ZSTD_compressionParameters` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_checkCParams ( ZSTD_compressionParameters params )
```

Ensure param values remain within authorized range.

**Result:** 0 on success, or an error code (can be checked with ZSTD_isError())

**Call shape [`ZSTD_checkCParams`](../archive.lm2#L13838):**

```lm2
archive\zstd\checkCParams(input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:24992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24992)

Source: [zstd.h:2027](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2027) · [zstd.h:2030](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2030)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_checkCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2030)


<a id="method-capi_401975d9a2ff1e21"></a>
## `ZSTD_compress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compress ( void * dst , size_t dstCapacity , const void * src , size_t srcSize , int compressionLevel )
```

Compresses `src` content as a single zstd compressed frame into already allocated `dst`. NOTE: Providing `dstCapacity >= ZSTD_compressBound(srcSize)` guarantees that zstd will have enough space to successfully compress the data.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_compress`](../archive.lm2#L15729):**

```lm2
archive\zstd\compress(input_dst input_dstCapacity input_src input_srcSize input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29049)

Source: [zstd.h:154](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L154) · [zstd.h:160](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L160) · [simple_compression.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/simple_compression.c#L28)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compress](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L160)


<a id="method-capi_3168cdfe9fad46f0"></a>
## `ZSTD_compress2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compress2 ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

Behave the same as ZSTD_compressCCtx(), but compression parameters are set using the advanced API. (note that this entry point doesn't even expose a compression level parameter). ZSTD_compress2() always starts a new frame. Should cctx hold data from a previously unfinished frame, everything about it is forgotten. - Compression parameters are pushed into CCtx before starting compression, using ZSTD_CCtx_set*() - The function is always blocking, returns when compression is completed. NOTE: Providing `dstCapacity >= ZSTD_compressBound(srcSize)` guarantees that zstd will have enough space to successfully compress the data, though it is possible it fails for other reasons.

**Result:** : compressed size written into `dst` (<= `dstCapacity),
or an error code if it fails (which can be tested using ZSTD_isError()).

**Call shape [`ZSTD_compress2`](../archive.lm2#L14777):**

```lm2
archive\zstd\compress2(input_cctx input_dst input_dstCapacity input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:30179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-30179)

Source: [zstd.h:637](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L637) · [zstd.h:649](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L649)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compress2](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L649)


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

Source: [zstd.h:3100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3100)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressBegin](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3100)


<a id="method-capi_ed54e9830079d9da"></a>
## `ZSTD_compressBegin_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `params` | `ZSTD_parameters` | Zstandard compression settings supplied to the operation. † |
| `pledgedSrcSize` | `ulonglong` | Total uncompressed source length promised for the frame, or the documented unknown-size sentinel. † |

```c
ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_advanced ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , ZSTD_parameters params , unsigned long long pledgedSrcSize )
```

< pledgedSrcSize : If srcSize is not known at init time, use ZSTD_CONTENTSIZE_UNKNOWN

**Native result:** `ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) size_t`.

**Call form `ZSTD_compressBegin_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28857)

Source: [zstd.h:3114](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3114)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressBegin_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3114)


<a id="method-capi_bbbbd21d58448763"></a>
## `ZSTD_compressBegin_usingCDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `cdict` | `@const_ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingCDict ( ZSTD_CCtx * cctx , const ZSTD_CDict * cdict )
```

< note: fails if cdict==NULL

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form `ZSTD_compressBegin_usingCDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29471)

Source: [zstd.h:3104](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3104)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressBegin_usingCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3104)


<a id="method-capi_c233b9717fb39d2c"></a>
## `ZSTD_compressBegin_usingCDict_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx_ptr_const` | Zstandard compression context or stream state. † |
| `cdict` | `const_ZSTD_CDict_ptr_const` | Prepared Zstandard compression dictionary. † |
| `fParams` | `ZSTD_frameParameters_const` | Frame-header settings for content-size presence, checksum, and dictionary-ID emission. † |
| `pledgedSrcSize` | `const_ulonglong` | Total uncompressed source length promised for the frame, or the documented unknown-size sentinel. † |

```c
ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingCDict_advanced ( ZSTD_CCtx * const cctx , const ZSTD_CDict * const cdict , ZSTD_frameParameters const fParams , unsigned long long const pledgedSrcSize )
```

compression parameters are already set within cdict. pledgedSrcSize must be correct. If srcSize is not known, use macro ZSTD_CONTENTSIZE_UNKNOWN

**Native result:** `ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) size_t`.

**Call form `ZSTD_compressBegin_usingCDict_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29456)

Source: [zstd.h:3117](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3117)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressBegin_usingCDict_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3117)


<a id="method-capi_0186d65c5b0142f6"></a>
## `ZSTD_compressBegin_usingDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingDict ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , int compressionLevel )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form `ZSTD_compressBegin_usingDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28882)

Source: [zstd.h:3102](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3102)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressBegin_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3102)


<a id="method-capi_fa9b04f6f2324929"></a>
## `ZSTD_compressBlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBlock ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Call form `ZSTD_compressBlock`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28426)

Source: [zstd.h:3285](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3285)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressBlock](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3285)


<a id="method-capi_c8501e55fe98b393"></a>
## `ZSTD_compressBound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `srcSize` | `size_t` | Uncompressed input length in bytes used to bound output or adapt compression parameters. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compressBound ( size_t srcSize )
```

< maximum compressed size in worst case single-pass scenario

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_compressBound`](../archive.lm2#L16300):**

```lm2
archive\zstd\compressBound(input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:23641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23641)

Source: [zstd.h:272](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L272) · [simple_compression.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/simple_compression.c#L21)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressBound](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L272)


<a id="method-capi_4d2b4f8b1c29abc9"></a>
## `ZSTD_compressCCtx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compressCCtx ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , int compressionLevel )
```

Same as ZSTD_compress(), using an explicit ZSTD_CCtx. Important : in order to mirror `ZSTD_compress()` behavior, this function compresses at the requested compression level, __ignoring any other advanced parameter__ . If any advanced parameter was set using the advanced API, they will all be reset. Only @compressionLevel remains.

**Native result:** `size_t`.

**Call shape [`ZSTD_compressCCtx`](../archive.lm2#L14828):**

```lm2
archive\zstd\compressCCtx(input_cctx input_dst input_dstCapacity input_src input_srcSize input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29039)

Source: [zstd.h:306](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L306) · [zstd.h:314](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L314)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressCCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L314)


<a id="method-capi_5ce93dc50fcf0be6"></a>
## `ZSTD_compressContinue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressContinue ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form `ZSTD_compressContinue`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28395)

Source: [zstd.h:3107](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3107)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressContinue](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3107)


<a id="method-capi_f1da51615ff14a8d"></a>
## `ZSTD_compressEnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressEnd ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form `ZSTD_compressEnd`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28986)

Source: [zstd.h:3109](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3109)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressEnd](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3109)


<a id="method-capi_6f432648a70fbf44"></a>
## `ZSTD_compressSequences`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `inSeqs` | `@const_ZSTD_Sequence` | Input sequence records containing literal lengths, match lengths, offsets, and optional block delimiters. † |
| `inSeqsSize` | `size_t` | Length or extent of the data referenced by `inSeqs`. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressSequences ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const ZSTD_Sequence * inSeqs , size_t inSeqsSize , const void * src , size_t srcSize )
```

Compress an array of ZSTD_Sequence, associated with @src buffer, into dst. contains the entire input (not just the literals). If @srcSize > sum(sequence.length), the remaining bytes are considered all literals If a dictionary is included, then the cctx should reference the dict (see: ZSTD_CCtx_refCDict(), ZSTD_CCtx_loadDictionary(), etc.). The entire source is compressed into a single frame.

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
Dev Note: Once ability to ingest repcodes become available, the explicit block delims mode must respect those repcodes exactly,
and cannot emit an RLE block that disagrees with the repcode history.

**Result:** : final compressed size, or a ZSTD error code.

**Call shape [`ZSTD_compressSequences`](../archive.lm2#L14909):**

```lm2
archive\zstd\compressSequences(input_cctx input_dst input_dstCapacity input_inSeqs input_inSeqsSize input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:30679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-30679)

Source: [zstd.h:1712](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1712) · [zstd.h:1749](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1749)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressSequences](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1749)


<a id="method-capi_35a5ef2b5d261329"></a>
## `ZSTD_compressSequencesAndLiterals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `inSeqs` | `@const_ZSTD_Sequence` | Input sequence records containing literal lengths, match lengths, offsets, and optional block delimiters. † |
| `nbSequences` | `size_t` | Number of sequence records in inSeqs. † |
| `literals` | `const_void_ptr` | Contiguous bytes of all literals referenced by the input sequences. † |
| `litSize` | `size_t` | Number of literal bytes, equal to the sum of sequence literal lengths. † |
| `litBufCapacity` | `size_t` | Capacity of the literals buffer, at least eight bytes greater than litSize. † |
| `decompressedSize` | `size_t` | Exact uncompressed byte count represented by the sequences. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressSequencesAndLiterals ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const ZSTD_Sequence * inSeqs , size_t nbSequences , const void * literals , size_t litSize , size_t litBufCapacity , size_t decompressedSize )
```

This is a variant of ZSTD_compressSequences() which, instead of receiving (src,srcSize) as input parameter, receives (literals,litSize), aka all the literals, already extracted and laid out into a single continuous buffer. This can be useful if the process generating the sequences also happens to generate the buffer of literals, thus skipping an extraction + caching stage. It's a speed optimization, useful when the right conditions are met, but it also features the following limitations: - Only supports explicit delimiter mode - Currently does not support Sequences validation (so input Sequences are trusted) - Not compatible with frame checksum, which must be disabled - If any block is incompressible, will fail and return an error - @litSize must be == sum of all @.litLength fields in @inSeqs. Any discrepancy will generate an error. - @litBufCapacity is the size of the underlying buffer into which literals are written, starting at address @literals. must be at least 8 bytes larger than @litSize. - @decompressedSize must be correct, and correspond to the sum of all Sequences. Any discrepancy will generate an error. - Each block must regenerate at most ZSTD_BLOCKSIZE_MAX bytes, or less with a smaller window or ZSTD_c_maxBlockSize. A larger block will generate an error.

**Result:** : final compressed size, or a ZSTD error code.

**Call shape [`ZSTD_compressSequencesAndLiterals`](../archive.lm2#L14882):**

```lm2
archive\zstd\compressSequencesAndLiterals(input_cctx input_dst input_dstCapacity input_inSeqs input_nbSequences input_literals input_litSize input_litBufCapacity input_decompressedSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:31706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31706)

Source: [zstd.h:1755](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1755) · [zstd.h:1776](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1776)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressSequencesAndLiterals](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1776)


<a id="method-capi_3f70e5f5fba5fa85"></a>
## `ZSTD_compressStream`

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

Alternative for ZSTD_compressStream2(zcs, output, input, ZSTD_e_continue). NOTE: The return value is different. ZSTD_compressStream() returns a hint for the next read size (if non-zero and not an error). ZSTD_compressStream2() returns the minimum nb of bytes left to flush (if non-zero and not an error).

**Native result:** `size_t`.

**Call shape [`ZSTD_compressStream`](../archive.lm2#L15041):**

```lm2
archive\zstd\compressStream(input_zcs input_output input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29893)

Source: [zstd.h:893](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L893) · [zstd.h:899](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L899)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L899)


<a id="method-capi_9f378ce5eb81d8eb"></a>
## `ZSTD_compressStream2`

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

Requires v1.4.0+ Behaves about the same as ZSTD_compressStream, with additional control on end directive. - Compression parameters are pushed into CCtx before starting compression, using ZSTD_CCtx_set*() - Compression parameters cannot be changed once compression is started (save a list of exceptions in multi-threading mode) - output->pos must be <= dstCapacity, input->pos must be <= srcSize - output->pos and input->pos will be updated. They are guaranteed to remain below their respective limit. - endOp must be a valid directive - When nbWorkers==0 (default), function is blocking : it completes its job before returning to caller. - When nbWorkers>=1, function is non-blocking : it copies a portion of input, distributes jobs to internal worker threads, flush to output whatever is available, and then immediately returns, just indicating that there is some data remaining to be flushed. The function nonetheless guarantees forward progress : it will return only after it reads or write at least 1+ byte. - Exception : if the first call requests a ZSTD_e_end directive and provides enough dstCapacity, the function delegates to ZSTD_compress2() which is always blocking. - @return provides a minimum amount of data remaining to be flushed from internal buffers or an error code, which can be tested using ZSTD_isError(). if @return != 0, flush is not fully completed, there is still some data left within internal buffers. This is useful for ZSTD_e_flush, since in this case more flushes are necessary to empty all buffers. For ZSTD_e_end, @return == 0 when internal buffers are fully flushed and frame is completed. - after a ZSTD_e_end directive, if internal buffer is not fully flushed (@return != 0), only ZSTD_e_end or ZSTD_e_flush operations are allowed. Before starting a new compression job, or changing compression parameters, it is required to fully flush internal buffers. - note: if an operation ends with an error, it may leave @cctx in an undefined state. Therefore, it's UB to invoke ZSTD_compressStream2() of ZSTD_compressStream() on such a state. In order to be re-employed after an error, a state must be reset, which can be done explicitly (ZSTD_CCtx_reset()), or is sometimes implied by methods starting a new compression job (ZSTD_initCStream(), ZSTD_compressCCtx())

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_compressStream2`](../archive.lm2#L14728):**

```lm2
archive\zstd\compressStream2(input_cctx input_output input_input input_endOp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:30039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-30039)

Source: [zstd.h:826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L826) · [zstd.h:853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L853) · [streaming_compression.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L78)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressStream2](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L853)


<a id="method-capi_1324394bcea9a01a"></a>
## `ZSTD_compressStream2_simpleArgs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `dstPos` | `@size_t` | Output cursor in bytes on entry, updated after produced destination data. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `srcPos` | `@size_t` | Input cursor in bytes on entry, updated to the position after consumed source data. † |
| `endOp` | `ZSTD_EndDirective` | Continue, flush, or finish-frame directive for streaming compression. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressStream2_simpleArgs ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , size_t * dstPos , const void * src , size_t srcSize , size_t * srcPos , ZSTD_EndDirective endOp )
```

Same as ZSTD_compressStream2(), but using only integral types as arguments. This variant might be helpful for binders from dynamic languages which have troubles handling structures containing memory pointers.

**Native result:** `size_t`.

**Call shape [`ZSTD_compressStream2_simpleArgs`](../archive.lm2#L14935):**

```lm2
archive\zstd\compressStream2_simpleArgs(input_cctx input_dst input_dstCapacity input_dstPos input_src input_srcSize input_srcPos input_endOp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:30157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-30157)

Source: [zstd.h:2501](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2501) · [zstd.h:2507](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2507)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compressStream2_simpleArgs](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2507)


<a id="method-capi_c95e85baefd4e85b"></a>
## `ZSTD_compress_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `params` | `ZSTD_parameters` | Zstandard compression settings supplied to the operation. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_compress2" ) ZSTDLIB_STATIC_API size_t ZSTD_compress_advanced ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize , ZSTD_parameters params )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_compress2" ) size_t`.

**Call form `ZSTD_compress_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28993)

Source: [zstd.h:2067](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2067)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compress_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2067)


<a id="method-capi_6769cf30a5489526"></a>
## `ZSTD_compress_usingCDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `cdict` | `@const_ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compress_usingCDict ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const ZSTD_CDict * cdict )
```

Compression using a digested Dictionary. Recommended when same dictionary is used multiple times. Note : compression level is _decided at dictionary creation time_, and frame parameters are hardcoded (dictID=yes, contentSize=yes, checksum=no)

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_compress_usingCDict`](../archive.lm2#L14851):**

```lm2
archive\zstd\compress_usingCDict(input_cctx input_dst input_dstCapacity input_src input_srcSize input_cdict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29504)

Source: [zstd.h:1042](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1042) · [zstd.h:1047](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1047) · [dictionary_compression.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L55)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compress_usingCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1047)


<a id="method-capi_21ea11cd55880e80"></a>
## `ZSTD_compress_usingCDict_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `cdict` | `@const_ZSTD_CDict` | Prepared Zstandard compression dictionary. † |
| `fParams` | `ZSTD_frameParameters` | Frame-header settings for content-size presence, checksum, and dictionary-ID emission. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_compress2 with ZSTD_CCtx_loadDictionary" ) ZSTDLIB_STATIC_API size_t ZSTD_compress_usingCDict_advanced ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const ZSTD_CDict * cdict , ZSTD_frameParameters fParams )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_compress2 with ZSTD_CCtx_loadDictionary" ) size_t`.

**Call form `ZSTD_compress_usingCDict_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29491)

Source: [zstd.h:2079](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2079)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compress_usingCDict_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2079)


<a id="method-capi_7a8d2bfc173590cd"></a>
## `ZSTD_compress_usingDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_compress_usingDict ( ZSTD_CCtx * ctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize , int compressionLevel )
```

Compression at an explicit compression level using a Dictionary. A dictionary can be any arbitrary data segment (also called a prefix), or a buffer with specified information (see zdict.h). Note : This function loads the dictionary, resulting in significant startup delay. It's intended for a dictionary used only once. Note 2 : When `dict == NULL || dictSize < 8` no dictionary is used.

**Native result:** `size_t`.

**Call shape [`ZSTD_compress_usingDict`](../archive.lm2#L14805):**

```lm2
archive\zstd\compress_usingDict(input_ctx input_dst input_dstCapacity input_src input_srcSize input_dict input_dictSize input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29024)

Source: [zstd.h:990](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L990) · [zstd.h:997](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L997)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_compress_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L997)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_createCCtx`](../archive.lm2#L15894):**

```lm2
archive\zstd\createCCtx()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:23668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23668)

Source: [zstd.h:303](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L303) · [dictionary_compression.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L303)


<a id="method-capi_3dc4ec7ad278a871"></a>
## `ZSTD_createCCtxParams`

### Arguments

No arguments.

**LMX result type:** `@ZSTD_CCtx_params`.

```c
ZSTDLIB_STATIC_API ZSTD_CCtx_params * ZSTD_createCCtxParams ( void )
```

ZSTD_CCtx_params : Quick howto : - ZSTD_createCCtxParams() : Create a ZSTD_CCtx_params structure - ZSTD_CCtxParams_setParameter() : Push parameters one by one into an existing ZSTD_CCtx_params structure. This is similar to ZSTD_CCtx_setParameter(). - ZSTD_CCtx_setParametersUsingCCtxParams() : Apply parameters to an existing CCtx. These parameters will be applied to all subsequent frames. - ZSTD_compressStream2() : Do compression using the CCtx. - ZSTD_freeCCtxParams() : Free the memory, accept NULL pointer.

This can be used with ZSTD_estimateCCtxSize_advanced_usingCCtxParams()
for static allocation of CCtx for single-threaded compression.

**Native result:** `ZSTD_CCtx_params *`.

**Call shape [`ZSTD_createCCtxParams`](../archive.lm2#L15906):**

```lm2
archive\zstd\createCCtxParams()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:23924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23924)

Source: [zstd.h:2437](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2437) · [zstd.h:2454](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2454)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2454)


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

**Call shape [`ZSTD_createCCtx_advanced`](../archive.lm2#L13858):**

```lm2
archive\zstd\createCCtx_advanced(input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:23687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23687)

Source: [zstd.h:1960](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1960)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCCtx_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1960)


<a id="method-capi_06471215fc1afac5"></a>
## `ZSTD_createCDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `@ZSTD_CDict`.

```c
ZSTDLIB_API ZSTD_CDict * ZSTD_createCDict ( const void * dictBuffer , size_t dictSize , int compressionLevel )
```

When compressing multiple messages or blocks using the same dictionary, it's recommended to digest the dictionary only once, since it's a costly operation. ZSTD_createCDict() will create a state from digesting a dictionary. The resulting state can be used for future compression operations with very limited startup cost. ZSTD_CDict can be created once and shared by multiple threads concurrently, since its usage is read-only. can be released after ZSTD_CDict creation, because its content is copied within CDict. Note 1 : Consider experimental function `ZSTD_createCDict_byReference()` if you prefer to not duplicate @dictBuffer content. Note 2 : A ZSTD_CDict can be created from an empty @dictBuffer, in which case the only thing that it transports is the @compressionLevel. This can be useful in a pipeline featuring ZSTD_compress_usingCDict() exclusively, expecting a ZSTD_CDict parameter with any data, including those without a known dictionary.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_createCDict`](../archive.lm2#L14424):**

```lm2
archive\zstd\createCDict(input_dictBuffer input_dictSize input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29307)

Source: [zstd.h:1022](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1022) · [zstd.h:1034](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1034) · [dictionary_compression.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L33)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1034)


<a id="method-capi_b6bcc1abbb1b473e"></a>
## `ZSTD_createCDict_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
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

**Call shape [`ZSTD_createCDict_advanced`](../archive.lm2#L14388):**

```lm2
archive\zstd\createCDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29215)

Source: [zstd.h:1965](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1965)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCDict_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1965)


<a id="method-capi_5af12ec3d6fa4b3b"></a>
## `ZSTD_createCDict_advanced2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |
| `cctxParams` | `@const_ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |
| `customMem` | `ZSTD_customMem` | Custom allocation and release callbacks with their allocator context. † |

**LMX result type:** `@ZSTD_CDict`.

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_advanced2 ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , const ZSTD_CCtx_params * cctxParams , ZSTD_customMem customMem )
```

This API is temporary and is expected to change or disappear in the future!

**Native result:** `ZSTD_CDict *`.

**Call shape [`ZSTD_createCDict_advanced2`](../archive.lm2#L14368):**

```lm2
archive\zstd\createCDict_advanced2(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cctxParams input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29292)

Source: [zstd.h:1988](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1988) · [zstd.h:1991](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1991)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCDict_advanced2](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1991)


<a id="method-capi_64643ee7b93df014"></a>
## `ZSTD_createCDict_byReference`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `@ZSTD_CDict`.

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_byReference ( const void * dictBuffer , size_t dictSize , int compressionLevel )
```

Create a digested dictionary for compression Dictionary content is just referenced, not duplicated. As a consequence, `dictBuffer` **must** outlive CDict, and its content must remain unmodified throughout the lifetime of CDict. note: equivalent to ZSTD_createCDict_advanced(), with dictLoadMethod==ZSTD_dlm_byRef

**Native result:** `ZSTD_CDict *`.

**Call shape [`ZSTD_createCDict_byReference`](../archive.lm2#L14434):**

```lm2
archive\zstd\createCDict_byReference(input_dictBuffer input_dictSize input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29318)

Source: [zstd.h:2009](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2009) · [zstd.h:2015](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2015)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCDict_byReference](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2015)


<a id="method-capi_de49286640ae8dd7"></a>
## `ZSTD_createCStream`

### Arguments

No arguments.

**LMX result type:** `@ZSTD_CStream`.

```c
ZSTDLIB_API ZSTD_CStream * ZSTD_createCStream ( void )
```

**Native result:** `ZSTD_CStream *`.

**Call shape [`ZSTD_createCStream`](../archive.lm2#L15914):**

```lm2
archive\zstd\createCStream()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:29519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29519)

Source: [zstd.h:809](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L809)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L809)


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

**Call shape [`ZSTD_createCStream_advanced`](../archive.lm2#L13867):**

```lm2
archive\zstd\createCStream_advanced(input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29530)

Source: [zstd.h:1961](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1961)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCStream_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1961)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_createDCtx`](../archive.lm2#L15922):**

```lm2
archive\zstd\createDCtx()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:43436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43436)

Source: [zstd.h:326](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L326) · [dictionary_decompression.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L326)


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

**Call shape [`ZSTD_createDCtx_advanced`](../archive.lm2#L13876):**

```lm2
archive\zstd\createDCtx_advanced(input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43431)

Source: [zstd.h:1962](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1962)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDCtx_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1962)


<a id="method-capi_6a8ab66afd95b092"></a>
## `ZSTD_createDDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |

**LMX result type:** `@ZSTD_DDict`.

```c
ZSTDLIB_API ZSTD_DDict * ZSTD_createDDict ( const void * dictBuffer , size_t dictSize )
```

Create a digested dictionary, ready to start decompression operation without startup delay. dictBuffer can be released after DDict creation, as its content is copied inside DDict.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_createDDict`](../archive.lm2#L14193):**

```lm2
archive\zstd\createDDict(input_dictBuffer input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:42976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42976)

Source: [zstd.h:1055](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1055) · [zstd.h:1058](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1058) · [dictionary_decompression.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L24)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1058)


<a id="method-capi_d7e3c880dff31b96"></a>
## `ZSTD_createDDict_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |
| `customMem` | `ZSTD_customMem` | Custom allocation and release callbacks with their allocator context. † |

**LMX result type:** `@ZSTD_DDict`.

```c
ZSTDLIB_STATIC_API ZSTD_DDict * ZSTD_createDDict_advanced ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_customMem customMem )
```

**Native result:** `ZSTD_DDict *`.

**Call shape [`ZSTD_createDDict_advanced`](../archive.lm2#L14406):**

```lm2
archive\zstd\createDDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:42960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42960)

Source: [zstd.h:1998](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1998)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDDict_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1998)


<a id="method-capi_5b939b11f335548d"></a>
## `ZSTD_createDDict_byReference`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictBuffer` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |

**LMX result type:** `@ZSTD_DDict`.

```c
ZSTDLIB_API ZSTD_DDict * ZSTD_createDDict_byReference ( const void * dictBuffer , size_t dictSize )
```

Requires v1.6.0+ Create a digested dictionary, ready to start decompression operation without startup delay. Dictionary content is referenced, and therefore stays in dictBuffer. It is important that dictBuffer outlives DDict, it must remain read accessible throughout the lifetime of DDict

**Native result:** `ZSTD_DDict *`.

**Call shape [`ZSTD_createDDict_byReference`](../archive.lm2#L14202):**

```lm2
archive\zstd\createDDict_byReference(input_dictBuffer input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:42986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42986)

Source: [zstd.h:1060](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1060) · [zstd.h:1065](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1065)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDDict_byReference](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1065)


<a id="method-capi_27799ab343d77f2b"></a>
## `ZSTD_createDStream`

### Arguments

No arguments.

**LMX result type:** `@ZSTD_DStream`.

```c
ZSTDLIB_API ZSTD_DStream * ZSTD_createDStream ( void )
```

**Native result:** `ZSTD_DStream *`.

**Call shape [`ZSTD_createDStream`](../archive.lm2#L15930):**

```lm2
archive\zstd\createDStream()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:44867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44867)

Source: [zstd.h:941](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L941)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L941)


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

**Call shape [`ZSTD_createDStream_advanced`](../archive.lm2#L13885):**

```lm2
archive\zstd\createDStream_advanced(input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44878)

Source: [zstd.h:1963](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1963)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDStream_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1963)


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

**Call shape [`ZSTD_createThreadPool`](../archive.lm2#L16269):**

```lm2
archive\zstd\createThreadPool(input_numThreads)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:7925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-7925)

Source: [zstd.h:1983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1983)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createThreadPool](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1983)


<a id="method-capi_566072334303ae06"></a>
## `ZSTD_dParam_getBounds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dParam` | `ZSTD_dParameter` | ZSTD_dParameter selecting the decompression setting to change, query, or inspect. † |

**LMX result type:** `ZSTD_bounds`.

```c
ZSTDLIB_API ZSTD_bounds ZSTD_dParam_getBounds ( ZSTD_dParameter dParam )
```

All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.

**Result:** : a structure, ZSTD_bounds, which contains
- an error status field, which must be tested using ZSTD_isError()
- both lower and upper bounds, inclusive

**Call shape [`ZSTD_dParam_getBounds`](../archive.lm2#L13909):**

```lm2
archive\zstd\dParam_getBounds(input_dParam)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:45023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45023)

Source: [zstd.h:696](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L696) · [zstd.h:703](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L703)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_dParam_getBounds](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L703)


<a id="method-capi_2cf106090bb714d1"></a>
## `ZSTD_decodingBufferSize_min`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `windowSize` | `ulonglong` | History-window size in bytes required by the compressed frame. † |
| `frameContentSize` | `ulonglong` | Frame's uncompressed content size, or the supported unknown-size sentinel. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decodingBufferSize_min ( unsigned long long windowSize , unsigned long long frameContentSize )
```

< when frame content size is not known, pass in frameContentSize == ZSTD_CONTENTSIZE_UNKNOWN

**Native result:** `size_t`.

**Call shape [`ZSTD_decodingBufferSize_min`](../archive.lm2#L16321):**

```lm2
archive\zstd\decodingBufferSize_min(input_windowSize input_frameContentSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:45195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45195)

Source: [zstd.h:3197](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3197)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decodingBufferSize_min](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3197)


<a id="method-capi_ad16ae631e328c4a"></a>
## `ZSTD_decompress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `compressedSize` | `size_t` | Length in bytes of the supplied compressed input. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompress ( void * dst , size_t dstCapacity , const void * src , size_t compressedSize )
```

`compressedSize` : must be the _exact_ size of some number of compressed and/or skippable frames. Multiple compressed frames can be decompressed at once with this method. The result will be the concatenation of all decompressed frames, back to back. `dstCapacity` is an upper bound of originalSize to regenerate. First frame's decompressed size can be extracted using ZSTD_getFrameContentSize(). If maximum upper bound isn't known, prefer using streaming mode to decompress data.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_decompress`](../archive.lm2#L15636):**

```lm2
archive\zstd\decompress(input_dst input_dstCapacity input_src input_compressedSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44373)

Source: [zstd.h:164](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L164) · [zstd.h:173](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L173) · [simple_decompression.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/simple_decompression.c#L37)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompress](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L173)


<a id="method-capi_5274d213365784b7"></a>
## `ZSTD_decompressBegin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin ( ZSTD_DCtx * dctx )
```

Initialize the bufferless decoder to start a new frame without a dictionary. Decompression parameters must be configured before calling this function. Call this function, ZSTD_decompressBegin_usingDict(), or ZSTD_decompressBegin_usingDDict() before the first ZSTD_decompressContinue() call for each frame, including after ZSTD_DCtx_reset(). Use the dictionary-taking variants when the frame requires a dictionary.

**Native result:** `size_t`.

**Call shape [`ZSTD_decompressBegin`](../archive.lm2#L16059):**

```lm2
archive\zstd\decompressBegin(input_dctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44747)

Source: [zstd.h:3199](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3199) · [zstd.h:3206](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3206)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressBegin](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3206)


<a id="method-capi_3820e06f91e5ef2a"></a>
## `ZSTD_decompressBegin_usingDDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `ddict` | `@const_ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin_usingDDict ( ZSTD_DCtx * dctx , const ZSTD_DDict * ddict )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_decompressBegin_usingDDict`](../archive.lm2#L15325):**

```lm2
archive\zstd\decompressBegin_usingDDict(input_dctx input_ddict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44792)

Source: [zstd.h:3208](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3208)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressBegin_usingDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3208)


<a id="method-capi_a3ef8128b5314c9a"></a>
## `ZSTD_decompressBegin_usingDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin_usingDict ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_decompressBegin_usingDict`](../archive.lm2#L15133):**

```lm2
archive\zstd\decompressBegin_usingDict(input_dctx input_dict input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44776)

Source: [zstd.h:3207](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3207)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressBegin_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3207)


<a id="method-capi_bf8b1a4f34d984b4"></a>
## `ZSTD_decompressBlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_decompressBlock ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Call form `ZSTD_decompressBlock`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:47985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-47985)

Source: [zstd.h:3287](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3287)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressBlock](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3287)


<a id="method-capi_1f25ccb11bc703ff"></a>
## `ZSTD_decompressBound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `ulonglong`.

```c
ZSTDLIB_STATIC_API unsigned long long ZSTD_decompressBound ( const void * src , size_t srcSize )
```

`src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)

**Result:** : - upper-bound for the decompressed size of all data in all successive frames
- if an error occurred: ZSTD_CONTENTSIZE_ERROR

note 1  : an error can occur if `src` contains an invalid or incorrectly formatted frame,
or the bound exceeds the largest returnable value, ZSTD_CONTENTSIZE_ERROR - 1.
note 2  : the upper-bound is exact when the decompressed size field is available in every ZSTD encoded frame of `src`.
When this exact size is representable, `ZSTD_findDecompressedSize` and `ZSTD_decompressBound` return the same value.
note 3  : when the decompressed size field isn't available, the upper-bound for that frame is calculated by:
upper-bound = # blocks * min(128 KB, Window_Size)

**Call shape [`ZSTD_decompressBound`](../archive.lm2#L14316):**

```lm2
archive\zstd\decompressBound(input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43957)

Source: [zstd.h:1578](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1578) · [zstd.h:1592](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1592)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressBound](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1592)


<a id="method-capi_9c211fad7df28e49"></a>
## `ZSTD_decompressContinue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | must be the exact nb of bytes expected (see ZSTD_nextSrcSizeToDecompress()) |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressContinue ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

Decode the next part of a frame initialized with ZSTD_decompressBegin() or one of its dictionary-taking variants. This function does not initialize the decoder. After finishing a frame or resetting the session, initialize the decoder again before calling this function for a new frame.

**Native result:** `size_t`.

**Call shape [`ZSTD_decompressContinue`](../archive.lm2#L15218):**

```lm2
archive\zstd\decompressContinue(input_dctx input_dst input_dstCapacity input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44447)

Source: [zstd.h:3212](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3212) · [zstd.h:3218](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3218) · [zstd.c:44444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L44444)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressContinue](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3218)


<a id="method-capi_bfaccc708e5dbecf"></a>
## `ZSTD_decompressDCtx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompressDCtx ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

Same as ZSTD_decompress(), requires an allocated ZSTD_DCtx. Compatible with sticky parameters (see below). The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only). See ZSTD_DCtx_refPrefix() for the effect on a referenced prefix.

**Native result:** `size_t`.

**Call shape [`ZSTD_decompressDCtx`](../archive.lm2#L15230):**

```lm2
archive\zstd\decompressDCtx(input_dctx input_dst input_dstCapacity input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44358)

Source: [zstd.h:329](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L329) · [zstd.h:337](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L337)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressDCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L337)


<a id="method-capi_679d14c1ce5224b2"></a>
## `ZSTD_decompressStream`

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

Streaming decompression function. Call repetitively to consume full input updating it as necessary. Function will update both input and output `pos` fields exposing current state via these fields: - `input.pos < input.size`, some input remaining and caller should provide remaining input on the next call. - `output.pos < output.size`, decoder flushed internal output buffer. - `output.pos == output.size`, unflushed data potentially present in the internal buffers, check ZSTD_decompressStream() @return value, if > 0, invoke it again to flush remaining data to output. Note : with no additional input, amount of data flushed <= ZSTD_BLOCKSIZE_MAX.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_decompressStream`](../archive.lm2#L15367):**

```lm2
archive\zstd\decompressStream(input_zds input_output input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:45293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45293)

Source: [zstd.h:956](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L956) · [zstd.h:981](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L981) · [streaming_decompression.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_decompression.c#L56)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L981)


<a id="method-capi_de82321fd284fd28"></a>
## `ZSTD_decompressStream_simpleArgs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `dstPos` | `@size_t` | Output cursor in bytes on entry, updated after produced destination data. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `srcPos` | `@size_t` | Input cursor in bytes on entry, updated to the position after consumed source data. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressStream_simpleArgs ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , size_t * dstPos , const void * src , size_t srcSize , size_t * srcPos )
```

Same as ZSTD_decompressStream(), but using only integral types as arguments. This can be helpful for binders from dynamic languages which have troubles handling structures containing memory pointers.

**Native result:** `size_t`.

**Call shape [`ZSTD_decompressStream_simpleArgs`](../archive.lm2#L15302):**

```lm2
archive\zstd\decompressStream_simpleArgs(input_dctx input_dst input_dstCapacity input_dstPos input_src input_srcSize input_srcPos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:45621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45621)

Source: [zstd.h:2679](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2679) · [zstd.h:2685](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2685)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressStream_simpleArgs](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2685)


<a id="method-capi_9300c14320bcd1df"></a>
## `ZSTD_decompress_usingDDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `ddict` | `@const_ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompress_usingDDict ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const ZSTD_DDict * ddict )
```

Decompression using a digested Dictionary. Recommended when same dictionary is used multiple times. Uses the supplied DDict, regardless of dictionaries referenced in dctx. The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_decompress_usingDDict`](../archive.lm2#L15278):**

```lm2
archive\zstd\decompress_usingDDict(input_dctx input_dst input_dstCapacity input_src input_srcSize input_ddict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44851)

Source: [zstd.h:1072](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1072) · [zstd.h:1078](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1078) · [dictionary_decompression.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L64)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompress_usingDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1078)


<a id="method-capi_b3552a02896e9e53"></a>
## `ZSTD_decompress_usingDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_decompress_usingDict ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize )
```

Decompression using a known Dictionary. Dictionary must be identical to the one used during compression. Note : This function loads the dictionary, resulting in significant startup delay. It's intended for a dictionary used only once. Note : When `dict == NULL || dictSize < 8` no dictionary is used. Note : The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

**Native result:** `size_t`.

**Call shape [`ZSTD_decompress_usingDict`](../archive.lm2#L15255):**

```lm2
archive\zstd\decompress_usingDict(input_dctx input_dst input_dstCapacity input_src input_srcSize input_dict input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44330)

Source: [zstd.h:1003](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1003) · [zstd.h:1011](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1011)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompress_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1011)


<a id="method-capi_e6c5d428dab7e149"></a>
## `ZSTD_decompressionMargin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | The compressed frame(s) |
| `srcSize` | `size_t` | The size of the compressed frame(s) |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressionMargin ( const void * src , size_t srcSize )
```

Zstd supports in-place decompression, where the input and output buffers overlap. In this case, the output buffer must be at least (Margin + Output_Size) bytes large, and the input buffer must be at the end of the output buffer.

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

**Result:** The decompression margin or an error that can be checked with ZSTD_isError().

**Call shape [`ZSTD_decompressionMargin`](../archive.lm2#L14254):**

```lm2
archive\zstd\decompressionMargin(input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1605](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1605) · [zstd.h:1628](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1628)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_decompressionMargin](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1628)


<a id="method-capi_dfaf2482220625de"></a>
## `ZSTD_defaultCLevel`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
ZSTDLIB_API int ZSTD_defaultCLevel ( void )
```

< default compression level, specified by ZSTD_CLEVEL_DEFAULT, requires v1.5.0+

**Native result:** `int`.

**Call shape [`ZSTD_defaultCLevel`](../archive.lm2#L15865):**

```lm2
archive\zstd\defaultCLevel()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:31933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31933)

Source: [zstd.h:286](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L286)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_defaultCLevel](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L286)


<a id="method-capi_fe1d50c3f54854fe"></a>
## `ZSTD_endStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `output` | `@ZSTD_outBuffer` | Output buffer descriptor containing its address, capacity and write position. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_endStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output )
```

Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_end).

**Native result:** `size_t`.

**Call shape [`ZSTD_endStream`](../archive.lm2#L15017):**

```lm2
archive\zstd\endStream(input_zcs input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:31777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31777)

Source: [zstd.h:902](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L902) · [zstd.h:903](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L903)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_endStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L903)


<a id="method-capi_71d2b336e05d254d"></a>
## `ZSTD_estimateCCtxSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `maxCompressionLevel` | `int` | Highest compression level that the estimated context or stream must support. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCCtxSize ( int maxCompressionLevel )
```

ZSTD_estimate*() : These functions make it possible to estimate memory usage of a future {D,C}Ctx, before its creation. This is useful in combination with ZSTD_initStatic(), which makes it possible to employ a static buffer for ZSTD_CCtx* state.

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

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateCCtxSize`](../archive.lm2#L14132):**

```lm2
archive\zstd\estimateCCtxSize(input_maxCompressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:25407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25407)

Source: [zstd.h:1826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1826) · [zstd.h:1853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1853)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCCtxSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1853)


<a id="method-capi_63daf399bfb00f0a"></a>
## `ZSTD_estimateCCtxSize_usingCCtxParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `@const_ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCCtxSize_usingCCtxParams ( const ZSTD_CCtx_params * params )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateCCtxSize_usingCCtxParams`](../archive.lm2#L16143):**

```lm2
archive\zstd\estimateCCtxSize_usingCCtxParams(input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:25358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25358)

Source: [zstd.h:1855](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1855)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCCtxSize_usingCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1855)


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

**Call shape [`ZSTD_estimateCCtxSize_usingCParams`](../archive.lm2#L13822):**

```lm2
archive\zstd\estimateCCtxSize_usingCParams(input_cParams)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:25377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25377)

Source: [zstd.h:1854](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1854)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCCtxSize_usingCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1854)


<a id="method-capi_7b98909dc81e2d4a"></a>
## `ZSTD_estimateCDictSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dictSize` | `size_t` | Dictionary size in bytes used for inspection, preparation, or resource estimation. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCDictSize ( size_t dictSize , int compressionLevel )
```

ZSTD_estimate?DictSize() : ZSTD_estimateCDictSize() will bet that src size is relatively "small", and content is copied, like ZSTD_createCDict(). ZSTD_estimateCDictSize_advanced() makes it possible to control compression parameters precisely, like ZSTD_createCDict_advanced(). These estimates return an error code if dictSize is too large. Check the result with ZSTD_isError(). Note : dictionaries created by reference (`ZSTD_dlm_byRef`) are logically smaller.

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateCDictSize`](../archive.lm2#L15846):**

```lm2
archive\zstd\estimateCDictSize(input_dictSize input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29109)

Source: [zstd.h:1884](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1884) · [zstd.h:1891](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1891)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCDictSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1891)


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

**Call shape [`ZSTD_estimateCDictSize_advanced`](../archive.lm2#L15818):**

```lm2
archive\zstd\estimateCDictSize_advanced(input_dictSize input_cParams input_dictLoadMethod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29096)

Source: [zstd.h:1892](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1892)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCDictSize_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1892)


<a id="method-capi_54b1dee9d87ca3d2"></a>
## `ZSTD_estimateCStreamSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `maxCompressionLevel` | `int` | Highest compression level that the estimated context or stream must support. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCStreamSize ( int maxCompressionLevel )
```

ZSTD_estimateCStreamSize() will provide a memory budget large enough for streaming compression using any compression level up to the max specified one. It will also consider src size to be arbitrarily "large", which is a worst case scenario. If srcSize is known to always be small, ZSTD_estimateCStreamSize_usingCParams() can provide a tighter estimation. ZSTD_estimateCStreamSize_usingCParams() can be used in tandem with ZSTD_getCParams() to create cParams from compressionLevel. ZSTD_estimateCStreamSize_usingCCtxParams() can be used in tandem with ZSTD_CCtxParams_setParameter(). Only single-threaded compression is supported. This function will return an error code if ZSTD_c_nbWorkers is >= 1. Note : CStream size estimation is only correct for single-threaded compression. ZSTD_estimateCStreamSize_usingCCtxParams() will return an error code if ZSTD_c_nbWorkers is >= 1. Note 2 : ZSTD_estimateCStreamSize* functions are not compatible with the Block-Level Sequence Producer API at this time. Size estimates assume that no external sequence producer is registered.

ZSTD_DStream memory budget depends on frame's window Size.
This information can be passed manually, using ZSTD_estimateDStreamSize,
or deducted from a valid frame Header, using ZSTD_estimateDStreamSize_fromFrame();
Any frame requesting a window size larger than max specified one will be rejected.
Note : if streaming is init with function ZSTD_init?Stream_usingDict(),
an internal ?Dict will be created, which additional size is not estimated here.
In this case, get total size by adding ZSTD_estimate?DictSize

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateCStreamSize`](../archive.lm2#L14141):**

```lm2
archive\zstd\estimateCStreamSize(input_maxCompressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:25466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25466)

Source: [zstd.h:1858](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1858) · [zstd.h:1878](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1878)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCStreamSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1878)


<a id="method-capi_e17b59ec85ca081b"></a>
## `ZSTD_estimateCStreamSize_usingCCtxParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `@const_ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCStreamSize_usingCCtxParams ( const ZSTD_CCtx_params * params )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateCStreamSize_usingCCtxParams`](../archive.lm2#L16148):**

```lm2
archive\zstd\estimateCStreamSize_usingCCtxParams(input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:25419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25419)

Source: [zstd.h:1880](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1880)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCStreamSize_usingCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1880)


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

**Call shape [`ZSTD_estimateCStreamSize_usingCParams`](../archive.lm2#L13827):**

```lm2
archive\zstd\estimateCStreamSize_usingCParams(input_cParams)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:25443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25443)

Source: [zstd.h:1879](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1879)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCStreamSize_usingCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1879)


<a id="method-capi_4593046add561c9c"></a>
## `ZSTD_estimateDCtxSize`

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDCtxSize ( void )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateDCtxSize`](../archive.lm2#L15966):**

```lm2
archive\zstd\estimateDCtxSize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:43353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43353)

Source: [zstd.h:1856](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1856)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateDCtxSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1856)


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

**Call shape [`ZSTD_estimateDDictSize`](../archive.lm2#L15830):**

```lm2
archive\zstd\estimateDDictSize(input_dictSize input_dictLoadMethod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43030)

Source: [zstd.h:1893](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1893)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateDDictSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1893)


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

**Call shape [`ZSTD_estimateDStreamSize`](../archive.lm2#L16260):**

```lm2
archive\zstd\estimateDStreamSize(input_maxWindowSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:45200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45200)

Source: [zstd.h:1881](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1881)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateDStreamSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1881)


<a id="method-capi_a522d9c627454efb"></a>
## `ZSTD_estimateDStreamSize_fromFrame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | Encoded frame bytes whose header or skippable payload is inspected. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDStreamSize_fromFrame ( const void * src , size_t srcSize )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_estimateDStreamSize_fromFrame`](../archive.lm2#L14260):**

```lm2
archive\zstd\estimateDStreamSize_fromFrame(input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:45208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45208)

Source: [zstd.h:1882](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1882)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateDStreamSize_fromFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1882)


<a id="method-capi_b20cfa599edf96bd"></a>
## `ZSTD_findDecompressedSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `ulonglong`.

```c
ZSTDLIB_STATIC_API unsigned long long ZSTD_findDecompressedSize ( const void * src , size_t srcSize )
```

`src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)

**Result:** : - decompressed size of all data in all successive frames
- if the decompressed size cannot be determined: ZSTD_CONTENTSIZE_UNKNOWN
- if an error occurred: ZSTD_CONTENTSIZE_ERROR

note 1 : decompressed size is an optional field, that may not be present, especially in streaming mode.
When `return==ZSTD_CONTENTSIZE_UNKNOWN`, data to decompress could be any size.
In which case, it's necessary to use streaming mode to decompress data.
note 2 : decompressed size is always present when compression is done with ZSTD_compress()
note 3 : decompressed size can be very large (64-bits value),
potentially larger than what local system can handle as a single memory segment.
In which case, it's necessary to use streaming mode to decompress data.
note 4 : If source is untrusted, decompressed size could be wrong or intentionally modified.
Always ensure result fits within application's authorized limits.
Each application can set its own limits.
note 5 : ZSTD_findDecompressedSize handles multiple frames, and so it must traverse the input to
read each contained frame header.  This is fast as most of the data is skipped,
however it does mean that all frame data must be present and valid.

**Call shape [`ZSTD_findDecompressedSize`](../archive.lm2#L14336):**

```lm2
archive\zstd\findDecompressedSize(input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43786)

Source: [zstd.h:1555](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1555) · [zstd.h:1576](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1576)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_findDecompressedSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1576)


<a id="method-capi_aa79a7c76921c349"></a>
## `ZSTD_findFrameCompressedSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_findFrameCompressedSize ( const void * src , size_t srcSize )
```

Requires v1.4.0+ `src` should point to the start of a ZSTD frame or skippable frame. `srcSize` must be >= first frame size

**Result:** : the compressed size of the first frame starting at `src`,
suitable to pass as `srcSize` to `ZSTD_decompress` or similar,
or an error code if input is invalid
Note 1: this method is called _find*() because it's not enough to read the header,
it may have to scan through the frame's content, to reach its end.
Note 2: this method also works with Skippable Frames. In which case,
it returns the size of the complete skippable frame,
which is always equal to its content size + 8 bytes for headers.

**Call shape [`ZSTD_findFrameCompressedSize`](../archive.lm2#L14273):**

```lm2
archive\zstd\findFrameCompressedSize(input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43946)

Source: [zstd.h:216](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L216) · [zstd.h:227](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L227)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_findFrameCompressedSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L227)


<a id="method-capi_0edae9e26573f9c2"></a>
## `ZSTD_flushStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `output` | `@ZSTD_outBuffer` | Output buffer descriptor containing its address, capacity and write position. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_flushStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output )
```

Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_flush).

**Native result:** `size_t`.

**Call shape [`ZSTD_flushStream`](../archive.lm2#L15024):**

```lm2
archive\zstd\flushStream(input_zcs input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:31770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31770)

Source: [zstd.h:900](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L900) · [zstd.h:901](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L901)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_flushStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L901)


<a id="method-capi_d0600b77263e088d"></a>
## `ZSTD_frameHeaderSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | Encoded frame bytes whose header or skippable payload is inspected. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_frameHeaderSize ( const void * src , size_t srcSize )
```

srcSize must be large enough, aka >= ZSTD_FRAMEHEADERSIZE_PREFIX.

**Result:** : size of the Frame Header,
or an error code (if srcSize is too small)

**Call shape [`ZSTD_frameHeaderSize`](../archive.lm2#L14281):**

```lm2
archive\zstd\frameHeaderSize(input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43578)

Source: [zstd.h:1594](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1594) · [zstd.h:1598](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1598)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_frameHeaderSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1598)


<a id="method-capi_e3f5c3c6e141fcc6"></a>
## `ZSTD_freeCCtx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeCCtx ( ZSTD_CCtx * cctx )
```

compatible with NULL pointer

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_freeCCtx`](../archive.lm2#L15986):**

```lm2
archive\zstd\freeCCtx(input_cctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:23756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23756)

Source: [zstd.h:304](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L304) · [dictionary_compression.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L63)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeCCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L304)


<a id="method-capi_a988b594bb4a21c9"></a>
## `ZSTD_freeCCtxParams`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `params` | `@ZSTD_CCtx_params` | Zstandard compression settings supplied to the operation. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_freeCCtxParams ( ZSTD_CCtx_params * params )
```

accept NULL pointer

**Native result:** `size_t`.

**Call shape [`ZSTD_freeCCtxParams`](../archive.lm2#L16014):**

```lm2
archive\zstd\freeCCtxParams(input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:23929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23929)

Source: [zstd.h:2455](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2455)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2455)


<a id="method-capi_b8f26b19fb621e5a"></a>
## `ZSTD_freeCDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `CDict` | `@ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeCDict ( ZSTD_CDict * CDict )
```

Function frees memory allocated by ZSTD_createCDict(). If a NULL pointer is passed, no operation is performed.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_freeCDict`](../archive.lm2#L16025):**

```lm2
archive\zstd\freeCDict(input_CDict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29329)

Source: [zstd.h:1037](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1037) · [zstd.h:1040](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1040) · [dictionary_compression.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L104)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1040)


<a id="method-capi_e48f3c63ea7fe5c7"></a>
## `ZSTD_freeCStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeCStream ( ZSTD_CStream * zcs )
```

accept NULL pointer

**Native result:** `size_t`.

**Call shape [`ZSTD_freeCStream`](../archive.lm2#L16036):**

```lm2
archive\zstd\freeCStream(input_zcs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29535)

Source: [zstd.h:810](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L810)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L810)


<a id="method-capi_9519bc16376e96aa"></a>
## `ZSTD_freeDCtx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeDCtx ( ZSTD_DCtx * dctx )
```

accept NULL pointer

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_freeDCtx`](../archive.lm2#L16065):**

```lm2
archive\zstd\freeDCtx(input_dctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43476)

Source: [zstd.h:327](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L327) · [dictionary_decompression.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L72)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeDCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L327)


<a id="method-capi_8194a25f0ec8d847"></a>
## `ZSTD_freeDDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ddict` | `@ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeDDict ( ZSTD_DDict * ddict )
```

Function frees memory allocated with ZSTD_createDDict() If a NULL pointer is passed, no operation is performed.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_freeDDict`](../archive.lm2#L16081):**

```lm2
archive\zstd\freeDDict(input_ddict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43017)

Source: [zstd.h:1067](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1067) · [zstd.h:1070](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1070) · [dictionary_decompression.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L96)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1070)


<a id="method-capi_529d7b119ee8f933"></a>
## `ZSTD_freeDStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Zstandard decompression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_freeDStream ( ZSTD_DStream * zds )
```

accept NULL pointer

**Native result:** `size_t`.

**Call shape [`ZSTD_freeDStream`](../archive.lm2#L16092):**

```lm2
archive\zstd\freeDStream(input_zds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44883)

Source: [zstd.h:942](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L942)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L942)


<a id="method-capi_b625862812a3c2ab"></a>
## `ZSTD_freeThreadPool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@ZSTD_threadPool` | Worker-thread pool shared by compression contexts. † |

```c
ZSTDLIB_STATIC_API void ZSTD_freeThreadPool ( ZSTD_threadPool * pool )
```

accept NULL pointer

**Native result:** `void`.

**Call shape [`ZSTD_freeThreadPool`](../archive.lm2#L16109):**

```lm2
archive\zstd\freeThreadPool(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:8018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-8018)

Source: [zstd.h:1984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1984)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeThreadPool](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1984)


<a id="method-capi_90803b6c8419d2ee"></a>
## `ZSTD_generateSequences`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zc` | `@ZSTD_CCtx` | The compression context to be used for ZSTD_compress2(). Set any compression parameters you need on this context. |
| `outSeqs` | `@ZSTD_Sequence` | The output sequences buffer of size `outSeqsSize` |
| `outSeqsCapacity` | `size_t` | The size of the output sequences buffer. ZSTD_sequenceBound(srcSize) is an upper bound on the number of sequences that can be generated. |
| `src` | `const_void_ptr` | The source buffer to generate sequences from of size `srcSize.` |
| `srcSize` | `size_t` | The size of the source buffer. |

```c
ZSTD_DEPRECATED ( "For debugging only, will be replaced by ZSTD_extractSequences()" ) ZSTDLIB_STATIC_API size_t ZSTD_generateSequences ( ZSTD_CCtx * zc , ZSTD_Sequence * outSeqs , size_t outSeqsCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "For debugging only, will be replaced by ZSTD_extractSequences()" ) size_t`.

**Call form `ZSTD_generateSequences`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:27050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-27050)

Source: [zstd.h:1695](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1695) · [zstd.c:6089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L6089) · [zstd.c:6090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L6090) · [zstd.c:6093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L6093) · [zstd.c:6094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L6094) · [zstd.c:6087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L6087)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_generateSequences](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1695)


<a id="method-capi_6d220f0cceac8118"></a>
## `ZSTD_getBlockSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@const_ZSTD_CCtx` | Zstandard compression context or stream state. † |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_getBlockSize ( const ZSTD_CCtx * cctx )
```

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Call form `ZSTD_getBlockSize`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:28410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28410)

Source: [zstd.h:3283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3283)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getBlockSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3283)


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

**Call shape [`ZSTD_getCParams`](../archive.lm2#L14450):**

```lm2
archive\zstd\getCParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:32045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32045)

Source: [zstd.h:2017](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2017) · [zstd.h:2020](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2020)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2020)


<a id="method-capi_a30eb585b0e111be"></a>
## `ZSTD_getDecompressedSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

```c
ZSTD_DEPRECATED ( "Replaced by ZSTD_getFrameContentSize" ) ZSTDLIB_API unsigned long long ZSTD_getDecompressedSize ( const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "Replaced by ZSTD_getFrameContentSize" ) unsigned long long`.

**Call form `ZSTD_getDecompressedSize`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:43833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43833)

Source: [zstd.h:214](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L214)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getDecompressedSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L214)


<a id="method-capi_1a6f075cf11d4ffb"></a>
## `ZSTD_getDictID_fromCDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cdict` | `@const_ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromCDict ( const ZSTD_CDict * cdict )
```

Requires v1.5.0+ Provides the dictID of the dictionary loaded into `cdict`. If @return == 0, the dictionary is not conformant to Zstandard specification, or empty. Non-conformant dictionaries can still be loaded, but as content-only dictionaries.

**Native result:** `unsigned`.

**Call shape [`ZSTD_getDictID_fromCDict`](../archive.lm2#L16170):**

```lm2
archive\zstd\getDictID_fromCDict(input_cdict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29406)

Source: [zstd.h:1094](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1094) · [zstd.h:1098](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1098)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getDictID_fromCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1098)


<a id="method-capi_6ae584679becb71d"></a>
## `ZSTD_getDictID_fromDDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ddict` | `@const_ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromDDict ( const ZSTD_DDict * ddict )
```

Requires v1.4.0+ Provides the dictID of the dictionary loaded into `ddict`. If @return == 0, the dictionary is not conformant to Zstandard specification, or empty. Non-conformant dictionaries can still be loaded, but as content-only dictionaries.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_getDictID_fromDDict`](../archive.lm2#L16212):**

```lm2
archive\zstd\getDictID_fromDDict(input_ddict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43048)

Source: [zstd.h:1100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1100) · [zstd.h:1104](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1104) · [dictionary_decompression.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L50)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getDictID_fromDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1104)


<a id="method-capi_041813f41e26ad9d"></a>
## `ZSTD_getDictID_fromDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromDict ( const void * dict , size_t dictSize )
```

Requires v1.4.0+ Provides the dictID stored within dictionary. if @return == 0, the dictionary is not conformant with Zstandard specification. It can still be loaded, but as a content-only dictionary.

**Native result:** `unsigned`.

**Call shape [`ZSTD_getDictID_fromDict`](../archive.lm2#L14239):**

```lm2
archive\zstd\getDictID_fromDict(input_dict input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44819)

Source: [zstd.h:1088](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1088) · [zstd.h:1092](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1092)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getDictID_fromDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1092)


<a id="method-capi_c5e192fbf915632c"></a>
## `ZSTD_getDictID_fromFrame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | Encoded frame bytes whose header or skippable payload is inspected. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromFrame ( const void * src , size_t srcSize )
```

Requires v1.4.0+ Provides the dictID required to decompressed the frame stored within `src`. If @return == 0, the dictID could not be decoded. This could for one of the following reasons : - The frame does not require a dictionary to be decoded (most common case). - The frame was built with dictID intentionally removed. Whatever dictionary is necessary is a hidden piece of information. Note : this use case also happens when using a non-conformant dictionary. - `srcSize` is too small, and as a result, the frame header could not be decoded (only possible if `srcSize < ZSTD_FRAMEHEADERSIZE_MAX`). - This is not a Zstandard frame. When identifying the exact failure cause, it's possible to use ZSTD_getFrameHeader(), which will provide a more precise error code.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_getDictID_fromFrame`](../archive.lm2#L14296):**

```lm2
archive\zstd\getDictID_fromFrame(input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44839)

Source: [zstd.h:1106](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1106) · [zstd.h:1116](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1116) · [dictionary_decompression.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L51)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getDictID_fromFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1116)


<a id="method-capi_76814638b8f45501"></a>
## `ZSTD_getErrorCode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `functionResult` | `size_t` | Library operation result that may encode an error instead of a successful size. † |

**LMX result type:** `ZSTD_ErrorCode`.

```c
ZSTDLIB_API ZSTD_ErrorCode ZSTD_getErrorCode ( size_t functionResult )
```

convert a result into an error code, which can be compared to error enum list

**Native result:** `ZSTD_ErrorCode`.

**Call shape [`ZSTD_getErrorCode`](../archive.lm2#L16251):**

```lm2
archive\zstd\getErrorCode(input_functionResult)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:16061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16061)

Source: [zstd.h:282](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L282)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getErrorCode](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L282)


<a id="method-capi_44bbfeb8d8ce01cb"></a>
## `ZSTD_getErrorName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `size_t` | Library operation result that may encode an error instead of a successful size. † |

**LMX result type:** `const_char_ptr`.

```c
ZSTDLIB_API const char * ZSTD_getErrorName ( size_t result )
```

< provides readable string from a function result

**Native result:** `const char *`.

**Call shape [`ZSTD_getErrorName`](../archive.lm2#L16279):**

```lm2
archive\zstd\getErrorName(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:16057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16057)

Source: [zstd.h:283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L283)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getErrorName](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L283)


<a id="method-capi_58f634ae736cf2c3"></a>
## `ZSTD_getErrorString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `ZSTD_ErrorCode` | ZSTD_ErrorCode value to translate to diagnostic text. † |

**LMX result type:** `const_char_ptr`.

```c
ZSTDERRORLIB_API const char * ZSTD_getErrorString ( ZSTD_ErrorCode code )
```

< Same as ZSTD_getErrorName, but using a `ZSTD_ErrorCode` enum argument

**Native result:** `const char *`.

**Call shape [`ZSTD_getErrorString`](../archive.lm2#L13738):**

```lm2
archive\zstd\getErrorString(input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:16065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16065)

Source: [zstd_errors.h:100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd_errors.h#L100)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getErrorString](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd_errors.h#L100)


<a id="method-capi_13af5c9a3b508a69"></a>
## `ZSTD_getFrameContentSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | Pointer to the beginning of a ZSTD encoded frame. |
| `srcSize` | `size_t` | Size of the buffer pointed to by `src.` It must be at least as large as the frame header. Any value greater than or equal to `ZSTD_frameHeaderSize_max` is sufficient. |

**LMX result type:** `ulonglong`.

```c
ZSTDLIB_API unsigned long long ZSTD_getFrameContentSize ( const void * src , size_t srcSize )
```

Returns the decompressed content size stored in a ZSTD frame header.

**Result:** The decompressed size in bytes when the value is available in the frame header.
ZSTD_CONTENTSIZE_UNKNOWN The frame does not encode a decompressed size (typical for streaming).
ZSTD_CONTENTSIZE_ERROR An error occurred (e.g. invalid magic number, `srcSize` too small).

since: v1.3.0

note: The return value is not compatible with `ZSTD_isError()`.
note: A return value of 0 denotes a valid but empty frame. Skippable frames also report 0.
note: The decompressed size field is optional. When it is absent (the function returns `ZSTD_CONTENTSIZE_UNKNOWN`),
the caller must rely on streaming decompression or an application-specific upper bound. `ZSTD_decompress()`
only requires an upper bound, so applications may enforce their own block limits (for example 16 KB).
note: The decompressed size is guaranteed to be present when compression was performed with single-pass APIs such as
`ZSTD_compress()`, `ZSTD_compressCCtx()`, `ZSTD_compress_usingDict()`, or `ZSTD_compress_usingCDict()`.
note: The decompressed size is a 64-bit value and may exceed the addressable space of the system. Use streaming
decompression when the value is too large to materialize in contiguous memory.
warning: When processing untrusted input, validate the returned size against the application's limits; attackers may
forge an arbitrarily large value.
note: This function replaces `ZSTD_getDecompressedSize()`.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_getFrameContentSize`](../archive.lm2#L14347):**

```lm2
archive\zstd\getFrameContentSize(input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43712)

Source: [zstd.h:179](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L179) · [zstd.h:205](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L205) · [simple_decompression.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/simple_decompression.c#L26)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getFrameContentSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L205)


<a id="method-capi_a271e91beaeb99ec"></a>
## `ZSTD_getFrameHeader`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zfhPtr` | `@ZSTD_FrameHeader` | Receives decoded frame properties including content size, window size, dictionary ID, and checksum flag. † |
| `src` | `const_void_ptr` | Encoded frame bytes whose header or skippable payload is inspected. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_getFrameHeader ( ZSTD_FrameHeader * zfhPtr , const void * src , size_t srcSize )
```

Requires v1.6.0+ decode Frame Header into `zfhPtr`, or requires larger `srcSize`.

**Result:** : 0 => header is complete, `zfhPtr` is correctly filled,
>0 => `srcSize` is too small, @return value is the wanted `srcSize` amount, `zfhPtr` is not filled,
or an error code, which can be tested using ZSTD_isError()

**Call shape [`ZSTD_getFrameHeader`](../archive.lm2#L15384):**

```lm2
archive\zstd\getFrameHeader(input_zfhPtr input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43702)

Source: [zstd.h:244](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L244) · [zstd.h:249](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L249)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getFrameHeader](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L249)


<a id="method-capi_2346f1c391c9ea22"></a>
## `ZSTD_getFrameHeader_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zfhPtr` | `@ZSTD_FrameHeader` | Receives decoded frame properties including content size, window size, dictionary ID, and checksum flag. † |
| `src` | `const_void_ptr` | Encoded frame bytes whose header or skippable payload is inspected. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `format` | `ZSTD_format_e` | Frame format selector, including ordinary Zstandard frames or the magicless variant. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_getFrameHeader_advanced ( ZSTD_FrameHeader * zfhPtr , const void * src , size_t srcSize , ZSTD_format_e format )
```

same as ZSTD_getFrameHeader(), with added capability to select a format (like ZSTD_f_zstd1_magicless)

**Native result:** `size_t`.

**Call shape [`ZSTD_getFrameHeader_advanced`](../archive.lm2#L15401):**

```lm2
archive\zstd\getFrameHeader_advanced(input_zfhPtr input_src input_srcSize input_format)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43590)

Source: [zstd.h:1600](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1600) · [zstd.h:1603](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1603)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getFrameHeader_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1603)


<a id="method-capi_87f801e8240409ad"></a>
## `ZSTD_getFrameProgression`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@const_ZSTD_CCtx` | Zstandard compression context or stream state. † |

**LMX result type:** `ZSTD_frameProgression`.

```c
ZSTDLIB_STATIC_API ZSTD_frameProgression ZSTD_getFrameProgression ( const ZSTD_CCtx * cctx )
```

tells how much data has been ingested (read from input) consumed (input actually compressed) and produced (output) for current frame. Note : (ingested - consumed) is amount of input data buffered internally, not yet compressed. Aggregates progression inside active worker threads.

**Native result:** `ZSTD_frameProgression`.

**Call shape [`ZSTD_getFrameProgression`](../archive.lm2#L16122):**

```lm2
archive\zstd\getFrameProgression(input_cctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:25481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25481)

Source: [zstd.h:2818](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2818) · [zstd.h:2824](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2824)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getFrameProgression](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2824)


<a id="method-capi_622bc55c200ead3e"></a>
## `ZSTD_getParams`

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

same as ZSTD_getCParams(), but @return a full `ZSTD_parameters` object instead of sub-component `ZSTD_compressionParameters`. All fields of `ZSTD_frameParameters` are set to default : contentSize=1, checksum=0, noDictID=0

**Native result:** `ZSTD_parameters`.

**Call shape [`ZSTD_getParams`](../archive.lm2#L14466):**

```lm2
archive\zstd\getParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:32071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32071)

Source: [zstd.h:2022](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2022) · [zstd.h:2025](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2025)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2025)


<a id="method-capi_fe3cad5a76fe302e"></a>
## `ZSTD_initCStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_initCStream ( ZSTD_CStream * zcs , int compressionLevel )
```

Equivalent to:

ZSTD_CCtx_reset(zcs, ZSTD_reset_session_only);
ZSTD_CCtx_refCDict(zcs, NULL); // clear the dictionary (if any)
ZSTD_CCtx_setParameter(zcs, ZSTD_c_compressionLevel, compressionLevel);

Note that ZSTD_initCStream() clears any previously set dictionary. Use the new API
to compress with a dictionary.

**Native result:** `size_t`.

**Call shape [`ZSTD_initCStream`](../archive.lm2#L15004):**

```lm2
archive\zstd\initCStream(input_zcs input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29669)

Source: [zstd.h:882](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L882) · [zstd.h:892](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L892)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L892)


<a id="method-capi_36ff9e540b219002"></a>
## `ZSTD_initCStream_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `params` | `ZSTD_parameters` | Zstandard compression settings supplied to the operation. † |
| `pledgedSrcSize` | `ulonglong` | Total uncompressed source length promised for the frame, or the documented unknown-size sentinel. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_advanced ( ZSTD_CStream * zcs , const void * dict , size_t dictSize , ZSTD_parameters params , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_initCStream_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29627)

Source: [zstd.h:2750](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2750)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initCStream_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2750)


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

Source: [zstd.h:2714](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2714)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initCStream_srcSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2714)


<a id="method-capi_d73c0b39a455dd4a"></a>
## `ZSTD_initCStream_usingCDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `cdict` | `@const_ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingCDict ( ZSTD_CStream * zcs , const ZSTD_CDict * cdict )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_initCStream_usingCDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29614)

Source: [zstd.h:2765](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2765)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initCStream_usingCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2765)


<a id="method-capi_a2f606ed3fcaf549"></a>
## `ZSTD_initCStream_usingCDict_advanced`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `cdict` | `@const_ZSTD_CDict` | Prepared Zstandard compression dictionary. † |
| `fParams` | `ZSTD_frameParameters` | Frame-header settings for content-size presence, checksum, and dictionary-ID emission. † |
| `pledgedSrcSize` | `ulonglong` | Total uncompressed source length promised for the frame, or the documented unknown-size sentinel. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingCDict_advanced ( ZSTD_CStream * zcs , const ZSTD_CDict * cdict , ZSTD_frameParameters fParams , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_initCStream_usingCDict_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29600)

Source: [zstd.h:2781](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2781)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initCStream_usingCDict_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2781)


<a id="method-capi_cc19338a9fd0065e"></a>
## `ZSTD_initCStream_usingDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@ZSTD_CStream` | Zstandard compression context or stream state. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `compressionLevel` | `int` | Compression-level setting used to configure Zstandard. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingDict ( ZSTD_CStream * zcs , const void * dict , size_t dictSize , int compressionLevel )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_initCStream_usingDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:29645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29645)

Source: [zstd.h:2732](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2732)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initCStream_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2732)


<a id="method-capi_4b578587d85d89db"></a>
## `ZSTD_initDStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Zstandard decompression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_initDStream ( ZSTD_DStream * zds )
```

Initialize/reset DStream state for new decompression operation. Call before new decompression operation using same DStream.

Note : This function is redundant with the advanced API and equivalent to:
ZSTD_DCtx_reset(zds, ZSTD_reset_session_only);
ZSTD_DCtx_refDDict(zds, NULL);

**Native result:** `size_t`.

**Call shape [`ZSTD_initDStream`](../archive.lm2#L16099):**

```lm2
archive\zstd\initDStream(input_zds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44948)

Source: [zstd.h:946](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L946) · [zstd.h:954](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L954)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L954)


<a id="method-capi_db92c717ae962271"></a>
## `ZSTD_initDStream_usingDDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Zstandard decompression context or stream state. † |
| `ddict` | `@const_ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_refDDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initDStream_usingDDict ( ZSTD_DStream * zds , const ZSTD_DDict * ddict )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_refDDict, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_initDStream_usingDDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:44959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44959)

Source: [zstd.h:2864](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2864)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initDStream_usingDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2864)


<a id="method-capi_bf58228fbdd4a13d"></a>
## `ZSTD_initDStream_usingDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zds` | `@ZSTD_DStream` | Zstandard decompression context or stream state. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_loadDictionary, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initDStream_usingDict ( ZSTD_DStream * zds , const void * dict , size_t dictSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_loadDictionary, see zstd.h for detailed instructions" ) size_t`.

**Call form `ZSTD_initDStream_usingDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:44939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44939)

Source: [zstd.h:2853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2853)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initDStream_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2853)


<a id="method-capi_b674299c1eca324c"></a>
## `ZSTD_initStaticCCtx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `workspace` | `@` | The memory area to emplace the object into. |
| `workspaceSize` | `size_t` | Use ZSTD_estimate*Size() to determine |

**LMX result type:** `@ZSTD_CCtx`.

```c
ZSTDLIB_STATIC_API ZSTD_CCtx * ZSTD_initStaticCCtx ( void * workspace , size_t workspaceSize )
```

ZSTD_initStatic*() : Initialize an object using a pre-allocated fixed-size buffer. Provided pointer *must be 8-bytes aligned*. Buffer must outlive object. how large workspace must be to support target scenario.

**Result:** : pointer to object (same address as workspace, just different type),
or NULL if error (size too small, incorrect alignment, etc.)
Note : zstd will never resize nor malloc() when using a static buffer.
If the object requires more memory than available,
zstd will just error out (typically ZSTD_error_memory_allocation).
Note 2 : there is no corresponding "free" function.
Since workspace is allocated externally, it must be freed externally too.
Note 3 : cParams : use ZSTD_getCParams() to convert a compression level
into its associated cParams.
Limitation 1 : currently not compatible with internal dictionary creation, triggered by
ZSTD_CCtx_loadDictionary(), ZSTD_DCtx_loadDictionary(), ZSTD_DCtx_refPrefix(),
ZSTD_initCStream_usingDict() or ZSTD_initDStream_usingDict().
For one-shot decompression, ZSTD_decompress_usingDict() needs no allocation.
Otherwise, use ZSTD_initStaticDDict() + ZSTD_DCtx_refDDict().
Limitation 2 : static cctx currently not compatible with multi-threading.
Limitation 3 : static dctx is incompatible with legacy support.

**Call shape [`ZSTD_initStaticCCtx`](../archive.lm2#L15440):**

```lm2
archive\zstd\initStaticCCtx(input_workspace input_workspaceSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:23699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23699)

Source: [zstd.h:1895](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1895) · [zstd.h:1919](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1919)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initStaticCCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1919)


<a id="method-capi_fa5375ef900d0d39"></a>
## `ZSTD_initStaticCDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `workspace` | `@` | The memory area to emplace the dictionary into. Provided pointer must 8-bytes aligned. It must outlive dictionary usage. |
| `workspaceSize` | `size_t` | Use ZSTD_estimateCDictSize() to determine how large workspace must be. |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |
| `cParams` | `ZSTD_compressionParameters` | use ZSTD_getCParams() to transform a compression level into its relevant cParams. |

**LMX result type:** `@const_ZSTD_CDict`.

```c
ZSTDLIB_STATIC_API const ZSTD_CDict * ZSTD_initStaticCDict ( void * workspace , size_t workspaceSize , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_compressionParameters cParams )
```

**Native result:** `const ZSTD_CDict *`.

**Call shape [`ZSTD_initStaticCDict`](../archive.lm2#L15660):**

```lm2
archive\zstd\initStaticCDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29355)

Source: [zstd.h:1925](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1925) · [zstd.c:29349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L29349) · [zstd.c:29344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L29344) · [zstd.c:29347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L29347)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initStaticCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1925)


<a id="method-capi_bcd3b262c5c0ff73"></a>
## `ZSTD_initStaticCStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `workspace` | `@` | The memory area to emplace the object into. |
| `workspaceSize` | `size_t` | Use ZSTD_estimate*Size() to determine |

**LMX result type:** `@ZSTD_CStream`.

```c
ZSTDLIB_STATIC_API ZSTD_CStream * ZSTD_initStaticCStream ( void * workspace , size_t workspaceSize )
```

< same as ZSTD_initStaticCCtx()

**Native result:** `ZSTD_CStream *`.

**Call shape [`ZSTD_initStaticCStream`](../archive.lm2#L15452):**

```lm2
archive\zstd\initStaticCStream(input_workspace input_workspaceSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29525)

Source: [zstd.h:1920](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1920) · [zstd.c:29525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L29525) · [zstd.h:1895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zstd/lib/zstd.h#L1895)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initStaticCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1920)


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

**Call shape [`ZSTD_initStaticDCtx`](../archive.lm2#L15463):**

```lm2
archive\zstd\initStaticDCtx(input_workspace input_workspaceSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43408)

Source: [zstd.h:1922](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1922)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initStaticDCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1922)


<a id="method-capi_c4f5334b719e9e88"></a>
## `ZSTD_initStaticDDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `workspace` | `@` | Caller-allocated aligned workspace storing the static decompression context or dictionary. † |
| `workspaceSize` | `size_t` | Length or extent of the data referenced by `workspace`. † |
| `dict` | `const_void_ptr` | Dictionary data used by the Zstandard codec. † |
| `dictSize` | `size_t` | Length or extent of the data referenced by `dict`. † |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Selects copying dictionary bytes or retaining a reference to the caller's dictionary. † |
| `dictContentType` | `ZSTD_dictContentType_e` | Selects automatic dictionary detection, raw-content history, or a complete Zstandard dictionary. † |

**LMX result type:** `@const_ZSTD_DDict`.

```c
ZSTDLIB_STATIC_API const ZSTD_DDict * ZSTD_initStaticDDict ( void * workspace , size_t workspaceSize , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

**Native result:** `const ZSTD_DDict *`.

**Call shape [`ZSTD_initStaticDDict`](../archive.lm2#L15680):**

```lm2
archive\zstd\initStaticDDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:42993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42993)

Source: [zstd.h:1932](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1932)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initStaticDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1932)


<a id="method-capi_956e2742c7fd5dd6"></a>
## `ZSTD_initStaticDStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `workspace` | `@` | Caller-allocated aligned workspace storing the static decompression context or dictionary. † |
| `workspaceSize` | `size_t` | Length or extent of the data referenced by `workspace`. † |

**LMX result type:** `@ZSTD_DStream`.

```c
ZSTDLIB_STATIC_API ZSTD_DStream * ZSTD_initStaticDStream ( void * workspace , size_t workspaceSize )
```

< same as ZSTD_initStaticDCtx()

**Native result:** `ZSTD_DStream *`.

**Call shape [`ZSTD_initStaticDStream`](../archive.lm2#L15475):**

```lm2
archive\zstd\initStaticDStream(input_workspace input_workspaceSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44873)

Source: [zstd.h:1923](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1923)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initStaticDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1923)


<a id="method-capi_357cc420a044f45f"></a>
## `ZSTD_insertBlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@ZSTD_DCtx` | Zstandard decompression context or stream state. † |
| `blockStart` | `const_void_ptr` | Uncompressed block bytes to add to decompression history. † |
| `blockSize` | `size_t` | Number of uncompressed block bytes added to history. † |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_insertBlock ( ZSTD_DCtx * dctx , const void * blockStart , size_t blockSize )
```

< insert uncompressed block into `dctx` history. Useful for multi-blocks decompression.

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Call form `ZSTD_insertBlock`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [zstd.c:44029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44029)

Source: [zstd.h:3289](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3289)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_insertBlock](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3289)


<a id="method-capi_b631dccf97cf6f6a"></a>
## `ZSTD_isDeterministicBuild`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
ZSTDLIB_API int ZSTD_isDeterministicBuild ( void )
```

Returns 1 if the library is built using standard compilation flags, and participates in determinism guarantees with other builds of the same version. If this function returns 0, it means the library was compiled with non-standard compilation flags that change the output of the compressor. This is mainly used for Zstd's determinism test suite, which is only run when this function returns 1.

**Native result:** `int`.

**Call shape [`ZSTD_isDeterministicBuild`](../archive.lm2#L15874):**

```lm2
archive\zstd\isDeterministicBuild()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:16067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16067)

Source: [zstd.h:3226](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3226) · [zstd.h:3236](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3236)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_isDeterministicBuild](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3236)


<a id="method-capi_9dd75f33780541a0"></a>
## `ZSTD_isError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `size_t` | Library operation result that may encode an error instead of a successful size. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_isError ( size_t result )
```

Most ZSTD_* functions returning a size_t value can be tested for error, using ZSTD_isError().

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

**Call shape [`ZSTD_isError`](../archive.lm2#L16290):**

```lm2
archive\zstd\isError(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:16053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16053)

Source: [zstd.h:276](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L276) · [zstd.h:281](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L281) · [streaming_compression.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L47)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_isError](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L281)


<a id="method-capi_e42cdb55c836df41"></a>
## `ZSTD_isFrame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_void_ptr` | Beginning of the encoded data to test for a frame signature. † |
| `size` | `size_t` | Number of available bytes in the frame-signature probe. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_STATIC_API unsigned ZSTD_isFrame ( const void * buffer , size_t size )
```

Tells if the content of `buffer` starts with a valid Frame Identifier. Note : Frame Identifier is 4 bytes. If `size < 4`, @return will always be 0. Note 2 : Legacy Frame Identifiers are considered valid only if Legacy Support is enabled. Note 3 : Skippable Frame Identifiers are considered valid.

**Native result:** `unsigned`.

**Call shape [`ZSTD_isFrame`](../archive.lm2#L14173):**

```lm2
archive\zstd\isFrame(input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43528)

Source: [zstd.h:2518](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2518) · [zstd.h:2523](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2523)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_isFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2523)


<a id="method-capi_9dad9af652a2116d"></a>
## `ZSTD_isSkippableFrame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_void_ptr` | Beginning of the encoded data to test for a frame signature. † |
| `size` | `size_t` | Number of available bytes in the frame-signature probe. † |

**LMX result type:** `uint`.

```c
ZSTDLIB_STATIC_API unsigned ZSTD_isSkippableFrame ( const void * buffer , size_t size )
```

Tells if the content of `buffer` starts with a valid Frame Identifier for a skippable frame.

**Native result:** `unsigned`.

**Call shape [`ZSTD_isSkippableFrame`](../archive.lm2#L14180):**

```lm2
archive\zstd\isSkippableFrame(input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43545)

Source: [zstd.h:1815](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1815) · [zstd.h:1818](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1818)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_isSkippableFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1818)


<a id="method-capi_4e215c2c331de2c6"></a>
## `ZSTD_maxCLevel`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
ZSTDLIB_API int ZSTD_maxCLevel ( void )
```

< maximum compression level available

**Native result:** `int`.

**Call shape [`ZSTD_maxCLevel`](../archive.lm2#L15880):**

```lm2
archive\zstd\maxCLevel()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:31931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31931)

Source: [zstd.h:285](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L285)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_maxCLevel](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L285)


<a id="method-capi_78817dc0b704ec5a"></a>
## `ZSTD_mergeBlockDelimiters`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sequences` | `@ZSTD_Sequence` | Sequence array modified in place to merge block-delimiter literals into following sequences. † |
| `seqsSize` | `size_t` | Number of sequence records before block delimiters are merged. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_mergeBlockDelimiters ( ZSTD_Sequence * sequences , size_t seqsSize )
```

Given an array of ZSTD_Sequence, remove all sequences that represent block delimiters/last literals by merging them into the literals of the next sequence.

As such, the final generated result has no explicit representation of block boundaries,
and the final last literals segment is not represented in the sequences.

The output of this function can be fed into ZSTD_compressSequences() with CCtx
setting of ZSTD_c_blockDelimiters as ZSTD_sf_noBlockDelimiters

**Result:** : number of sequences left after merging

**Call shape [`ZSTD_mergeBlockDelimiters`](../archive.lm2#L15416):**

```lm2
archive\zstd\mergeBlockDelimiters(input_sequences input_seqsSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:27085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-27085)

Source: [zstd.h:1699](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1699) · [zstd.h:1710](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1710)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_mergeBlockDelimiters](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1710)


<a id="method-capi_97ca6b7d954da259"></a>
## `ZSTD_minCLevel`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
ZSTDLIB_API int ZSTD_minCLevel ( void )
```

< minimum negative compression level allowed, requires v1.4.0+

**Native result:** `int`.

**Call shape [`ZSTD_minCLevel`](../archive.lm2#L15886):**

```lm2
archive\zstd\minCLevel()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:31932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-31932)

Source: [zstd.h:284](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L284)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_minCLevel](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L284)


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

**Call shape [`ZSTD_nextInputType`](../archive.lm2#L16046):**

```lm2
archive\zstd\nextInputType(input_dctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44414)

Source: [zstd.h:3222](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3222)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_nextInputType](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3222)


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

**Call shape [`ZSTD_nextSrcSizeToDecompress`](../archive.lm2#L16070):**

```lm2
archive\zstd\nextSrcSizeToDecompress(input_dctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:44394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44394)

Source: [zstd.h:3210](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3210)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_nextSrcSizeToDecompress](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3210)


<a id="method-capi_c2bf796aa3e0957d"></a>
## `ZSTD_readSkippableFrame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `magicVariant` | `@uint` | will receive the magicVariant that was supplied when the frame was written, i.e. magicNumber - ZSTD_MAGIC_SKIPPABLE_START. This can be NULL if the caller is not interested in the magicVariant. |
| `src` | `const_void_ptr` | Encoded frame bytes whose header or skippable payload is inspected. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_readSkippableFrame ( void * dst , size_t dstCapacity , unsigned * magicVariant , const void * src , size_t srcSize )
```

Retrieves the content of a zstd skippable frame starting at @src, and writes it to @dst buffer.

The parameter @magicVariant will receive the magicVariant that was supplied when the frame was written,
i.e. magicNumber - ZSTD_MAGIC_SKIPPABLE_START.
This can be NULL if the caller is not interested in the magicVariant.

Returns an error if destination buffer is not large enough, or if the frame is not skippable.

**Result:** : number of bytes written or a ZSTD error.

**Call shape [`ZSTD_readSkippableFrame`](../archive.lm2#L15771):**

```lm2
archive\zstd\readSkippableFrame(input_dst input_dstCapacity input_magicVariant input_src input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43757)

Source: [zstd.h:1800](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1800) · [zstd.h:1811](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1811) · [zstd.c:43749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L43749)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_readSkippableFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1811)


<a id="method-capi_0204a01127fc15e3"></a>
## `ZSTD_registerSequenceProducer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |
| `sequenceProducerState` | `@` | Application state passed to the external sequence producer callback. † |
| `sequenceProducer` | `ZSTD_sequenceProducer_F` | External match-finding callback that supplies literal lengths, match lengths, and offsets for compression. † |

```c
ZSTDLIB_STATIC_API void ZSTD_registerSequenceProducer ( ZSTD_CCtx * cctx , void * sequenceProducerState , ZSTD_sequenceProducer_F sequenceProducer )
```

Instruct zstd to use a block-level external sequence producer function.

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

**Native result:** `void`.

**Call shape [`ZSTD_registerSequenceProducer`](../archive.lm2#L14754):**

```lm2
archive\zstd\registerSequenceProducer(input_cctx input_sequenceProducerState input_sequenceProducer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:32077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32077)

Source: [zstd.h:3012](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3012) · [zstd.h:3032](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3032)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_registerSequenceProducer](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3032)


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

Source: [zstd.h:2806](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2806)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_resetCStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2806)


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

Source: [zstd.h:2874](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2874)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_resetDStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2874)


<a id="method-capi_7dbefc9b47df67de"></a>
## `ZSTD_sequenceBound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `srcSize` | `size_t` | Uncompressed input length in bytes used to bound output or adapt compression parameters. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_sequenceBound ( size_t srcSize )
```

`srcSize` : size of the input buffer

**Result:** : upper-bound for the number of sequences that can be generated
from a buffer of srcSize bytes

note : returns number of sequences - to get bytes, multiply by sizeof(ZSTD_Sequence).

**Call shape [`ZSTD_sequenceBound`](../archive.lm2#L16308):**

```lm2
archive\zstd\sequenceBound(input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:27044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-27044)

Source: [zstd.h:1656](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1656) · [zstd.h:1663](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1663)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_sequenceBound](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1663)


<a id="method-capi_94accdbfaea32920"></a>
## `ZSTD_sizeof_CCtx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@const_ZSTD_CCtx` | Zstandard compression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_CCtx ( const ZSTD_CCtx * cctx )
```

ZSTD_sizeof_*() : Requires v1.4.0+ These functions give the _current_ memory usage of selected object. Note that object memory usage can evolve (increase or decrease) over time.

**Native result:** `size_t`.

**Call shape [`ZSTD_sizeof_CCtx`](../archive.lm2#L16133):**

```lm2
archive\zstd\sizeof_CCtx(input_cctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:23781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23781)

Source: [zstd.h:1303](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1303) · [zstd.h:1306](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1306)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_sizeof_CCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1306)


<a id="method-capi_8fe3f13389cb8466"></a>
## `ZSTD_sizeof_CDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cdict` | `@const_ZSTD_CDict` | Prepared Zstandard compression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_CDict ( const ZSTD_CDict * cdict )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_sizeof_CDict`](../archive.lm2#L16158):**

```lm2
archive\zstd\sizeof_CDict(input_cdict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:29115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29115)

Source: [zstd.h:1310](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1310)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_sizeof_CDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1310)


<a id="method-capi_ca2a92c5df8c382a"></a>
## `ZSTD_sizeof_CStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zcs` | `@const_ZSTD_CStream` | Zstandard compression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_CStream ( const ZSTD_CStream * zcs )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_sizeof_CStream`](../archive.lm2#L16180):**

```lm2
archive\zstd\sizeof_CStream(input_zcs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:23791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23791)

Source: [zstd.h:1308](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1308)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_sizeof_CStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1308)


<a id="method-capi_0831aef15fc5b10a"></a>
## `ZSTD_sizeof_DCtx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dctx` | `@const_ZSTD_DCtx` | Zstandard decompression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_DCtx ( const ZSTD_DCtx * dctx )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_sizeof_DCtx`](../archive.lm2#L16190):**

```lm2
archive\zstd\sizeof_DCtx(input_dctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43345)

Source: [zstd.h:1307](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1307)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_sizeof_DCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1307)


<a id="method-capi_072bdc2ab5be510c"></a>
## `ZSTD_sizeof_DDict`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ddict` | `@const_ZSTD_DDict` | Prepared Zstandard decompression dictionary. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_DDict ( const ZSTD_DDict * ddict )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_sizeof_DDict`](../archive.lm2#L16200):**

```lm2
archive\zstd\sizeof_DDict(input_ddict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:43038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43038)

Source: [zstd.h:1311](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1311)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_sizeof_DDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1311)


<a id="method-capi_df7c54bc0fbf57d6"></a>
## `ZSTD_sizeof_DStream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `zds` | `@const_ZSTD_DStream` | Zstandard decompression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_API size_t ZSTD_sizeof_DStream ( const ZSTD_DStream * zds )
```

**Native result:** `size_t`.

**Call shape [`ZSTD_sizeof_DStream`](../archive.lm2#L16222):**

```lm2
archive\zstd\sizeof_DStream(input_zds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:45172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45172)

Source: [zstd.h:1309](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1309)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_sizeof_DStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1309)


<a id="method-capi_4838977939ca9de9"></a>
## `ZSTD_toFlushNow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cctx` | `@ZSTD_CCtx` | Zstandard compression context or stream state. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_toFlushNow ( ZSTD_CCtx * cctx )
```

Tell how many bytes are ready to be flushed immediately. Useful for multithreading scenarios (nbWorkers >= 1). Probe the oldest active job, defined as oldest job not yet entirely flushed, and check its output buffer.

**Result:** : amount of data stored in oldest job and ready to be flushed immediately.
if @return == 0, it means either :
+ there is no active job (could be checked with ZSTD_frameProgression()), or
+ oldest job is still actively compressing data,
but everything it has produced has also been flushed so far,
therefore flush speed is limited by production speed of oldest job
irrespective of the speed of concurrent (and newer) jobs.

**Call shape [`ZSTD_toFlushNow`](../archive.lm2#L15997):**

```lm2
archive\zstd\toFlushNow(input_cctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:25505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25505)

Source: [zstd.h:2826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2826) · [zstd.h:2839](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2839)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_toFlushNow](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2839)


<a id="method-capi_4ff949c990ba23b6"></a>
## `ZSTD_versionNumber`

### Arguments

No arguments.

**LMX result type:** `uint`.

```c
ZSTDLIB_API unsigned ZSTD_versionNumber ( void )
```

Return runtime library version, the value is (MAJOR*100*100 + MINOR*100 + RELEASE).

**Native result:** `unsigned`.

**LMX example:**

```lm2
archive\zstd\versionNumber()
```

Source-grounded example from the component help. Expected result: 10600. Execution: NOT_RUN.

**Call shape [`ZSTD_versionNumber`](../archive.lm2#L15975):**

```lm2
archive\zstd\versionNumber()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:16041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16041)

Source: [zstd.h:117](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L117) · [zstd.h:119](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L119)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_versionNumber](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L119)


<a id="method-capi_fb3d37ab8d5de945"></a>
## `ZSTD_versionString`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
ZSTDLIB_API const char * ZSTD_versionString ( void )
```

Return runtime library version, like "1.4.5". Requires v1.3.0+.

**Native result:** `const char *`.

**Call shape [`ZSTD_versionString`](../archive.lm2#L15856):**

```lm2
archive\zstd\versionString()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [zstd.c:16043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-16043)

Source: [zstd.h:126](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L126) · [zstd.h:128](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L128)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_versionString](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L128)


<a id="method-capi_8e7ef085db6d9595"></a>
## `ZSTD_writeSkippableFrame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `dstCapacity` | `size_t` | Available capacity of the `dst` buffer. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `srcSize` | `size_t` | Length or extent of the data referenced by `src`. † |
| `magicVariant` | `uint` | Skippable-frame magic variant from 0 through 15 added to ZSTD_MAGIC_SKIPPABLE_START. † |

**LMX result type:** `size_t`.

```c
ZSTDLIB_STATIC_API size_t ZSTD_writeSkippableFrame ( void * dst , size_t dstCapacity , const void * src , size_t srcSize , unsigned magicVariant )
```

Generates a zstd skippable frame containing data given by src, and writes it to dst buffer.

Skippable frames begin with a 4-byte magic number. There are 16 possible choices of magic number,
ranging from ZSTD_MAGIC_SKIPPABLE_START to ZSTD_MAGIC_SKIPPABLE_START+15.
As such, the parameter magicVariant controls the exact skippable frame magic number variant used,
so the magic number used will be ZSTD_MAGIC_SKIPPABLE_START + magicVariant.

Returns an error if destination buffer is not large enough, if the source size is not representable
with a 4-byte unsigned int, or if the parameter magicVariant is greater than 15 (and therefore invalid).

**Result:** : number of bytes written or a ZSTD error.

**Call shape [`ZSTD_writeSkippableFrame`](../archive.lm2#L15749):**

```lm2
archive\zstd\writeSkippableFrame(input_dst input_dstCapacity input_src input_srcSize input_magicVariant)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [zstd.c:28284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28284)

Source: [zstd.h:1783](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1783) · [zstd.h:1796](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1796)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_writeSkippableFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1796)
