# archives:zstd — method reference

Pinned source version: `v1.6.0`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_cef05ddcb09d3baa"></a>
## `ZDICT_addEntropyTablesFromBuffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `void *` | Parameter of the source C declaration. |
| `dictContentSize` | `size_t` | Parameter of the source C declaration. |
| `dictBufferCapacity` | `size_t` | Parameter of the source C declaration. |
| `samplesBuffer` | `const void *` | Parameter of the source C declaration. |
| `samplesSizes` | `const size_t *` | Parameter of the source C declaration. |
| `nbSamples` | `unsigned` | Parameter of the source C declaration. |

```c
ZDICT_DEPRECATED ( "use ZDICT_finalizeDictionary() instead" ) ZDICTLIB_STATIC_API size_t ZDICT_addEntropyTablesFromBuffer ( void * dictBuffer , size_t dictContentSize , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples )
```

**Native result:** `ZDICT_DEPRECATED ( "use ZDICT_finalizeDictionary() instead" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zdict.h:474](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L474)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b18c051e098d0327"></a>
## `ZDICT_finalizeDictionary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dstDictBuffer` | `void *` | Parameter of the source C declaration. |
| `maxDictSize` | `size_t` | Parameter of the source C declaration. |
| `dictContent` | `const void *` | Parameter of the source C declaration. |
| `dictContentSize` | `size_t` | Parameter of the source C declaration. |
| `samplesBuffer` | `const void *` | Parameter of the source C declaration. |
| `samplesSizes` | `const size_t *` | Parameter of the source C declaration. |
| `nbSamples` | `unsigned` | Parameter of the source C declaration. |
| `parameters` | `ZDICT_params_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\ZDICT_finalizeDictionary(dstDictBuffer := input_dstDictBuffer; maxDictSize := input_maxDictSize; dictContent := input_dictContent; dictContentSize := input_dictContentSize; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples; parameters := input_parameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zdict.h:227](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L227) · [zdict.h:262](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L262)


<a id="method-capi_6db03808d7ca41c3"></a>
## `ZDICT_getDictHeaderSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
ZDICTLIB_API size_t ZDICT_getDictHeaderSize ( const void * dictBuffer , size_t dictSize )
```

returns dict header size; returns a ZSTD error code on failure

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\ZDICT_getDictHeaderSize(dictBuffer := input_dictBuffer; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zdict.h:270](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L270) · [zdict.h:270](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L270)


<a id="method-capi_04d3c199196dab74"></a>
## `ZDICT_getDictID`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
ZDICTLIB_API unsigned ZDICT_getDictID ( const void * dictBuffer , size_t dictSize )
```

< extracts dictID; @return zero if error (not a valid dictionary)

**Native result:** `unsigned`.

**Call shape:**

```lm2
archive\zstd\ZDICT_getDictID(dictBuffer := input_dictBuffer; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zdict.h:269](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L269) · [zdict.h:269](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L269)


<a id="method-capi_9a6a17c6da99e008"></a>
## `ZDICT_getErrorName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `errorCode` | `size_t` | Parameter of the source C declaration. |

```c
ZDICTLIB_API const char * ZDICT_getErrorName ( size_t errorCode )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
archive\zstd\ZDICT_getErrorName(errorCode := input_errorCode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zdict.h:272](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L272)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b3a9cb40516483b6"></a>
## `ZDICT_isError`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `errorCode` | `size_t` | Parameter of the source C declaration. |

```c
ZDICTLIB_API unsigned ZDICT_isError ( size_t errorCode )
```

**Native result:** `unsigned`.

**Call shape:**

```lm2
archive\zstd\ZDICT_isError(errorCode := input_errorCode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zdict.h:271](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L271)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_94bd8f06bee54e81"></a>
## `ZDICT_optimizeTrainFromBuffer_cover`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `void *` | Parameter of the source C declaration. |
| `dictBufferCapacity` | `size_t` | Parameter of the source C declaration. |
| `samplesBuffer` | `const void *` | Parameter of the source C declaration. |
| `samplesSizes` | `const size_t *` | Parameter of the source C declaration. |
| `nbSamples` | `unsigned` | Parameter of the source C declaration. |
| `parameters` | `ZDICT_cover_params_t *` | Parameter of the source C declaration. |

```c
ZDICTLIB_STATIC_API size_t ZDICT_optimizeTrainFromBuffer_cover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_cover_params_t * parameters )
```

The same requirements as above hold for all the parameters except `parameters`. This function tries many parameter combinations and picks the best parameters. `*parameters` is filled with the best parameters found, dictionary constructed with those parameters is stored in `dictBuffer`.

All of the parameters d, k, steps are optional.
If d is non-zero then we don't check multiple values of d, otherwise we check d = {6, 8}.
if steps is zero it defaults to its default value.
If k is non-zero then we don't check multiple values of k, otherwise we check steps values in [50, 2000].

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\ZDICT_optimizeTrainFromBuffer_cover(dictBuffer := input_dictBuffer; dictBufferCapacity := input_dictBufferCapacity; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples; parameters := input_parameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zdict.h:357](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L357) · [zdict.h:374](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L374)


<a id="method-capi_a95b7bf003875787"></a>
## `ZDICT_optimizeTrainFromBuffer_fastCover`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `void *` | Parameter of the source C declaration. |
| `dictBufferCapacity` | `size_t` | Parameter of the source C declaration. |
| `samplesBuffer` | `const void *` | Parameter of the source C declaration. |
| `samplesSizes` | `const size_t *` | Parameter of the source C declaration. |
| `nbSamples` | `unsigned` | Parameter of the source C declaration. |
| `parameters` | `ZDICT_fastCover_params_t *` | Parameter of the source C declaration. |

```c
ZDICTLIB_STATIC_API size_t ZDICT_optimizeTrainFromBuffer_fastCover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_fastCover_params_t * parameters )
```

The same requirements as above hold for all the parameters except `parameters`. This function tries many parameter combinations (specifically, k and d combinations) and picks the best parameters. `*parameters` is filled with the best parameters found, dictionary constructed with those parameters is stored in `dictBuffer`. All of the parameters d, k, steps, f, and accel are optional. If d is non-zero then we don't check multiple values of d, otherwise we check d = {6, 8}. if steps is zero it defaults to its default value. If k is non-zero then we don't check multiple values of k, otherwise we check steps values in [50, 2000]. If f is zero, default value of 20 is used. If accel is zero, default value of 1 is used.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\ZDICT_optimizeTrainFromBuffer_fastCover(dictBuffer := input_dictBuffer; dictBufferCapacity := input_dictBufferCapacity; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples; parameters := input_parameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zdict.h:400](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L400) · [zdict.h:418](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L418)


<a id="method-capi_6b3f975322b406cf"></a>
## `ZDICT_trainFromBuffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `void *` | Parameter of the source C declaration. |
| `dictBufferCapacity` | `size_t` | Parameter of the source C declaration. |
| `samplesBuffer` | `const void *` | Parameter of the source C declaration. |
| `samplesSizes` | `const size_t *` | Parameter of the source C declaration. |
| `nbSamples` | `unsigned` | Parameter of the source C declaration. |

```c
ZDICTLIB_API size_t ZDICT_trainFromBuffer ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples )
```

Train a dictionary from an array of samples. Redirect towards ZDICT_optimizeTrainFromBuffer_fastCover() single-threaded, with d=8, steps=4, f=20, and accel=1. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\ZDICT_trainFromBuffer(dictBuffer := input_dictBuffer; dictBufferCapacity := input_dictBufferCapacity; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zdict.h:190](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L190) · [zdict.h:210](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L210)


<a id="method-capi_ea0c70926df0a9f3"></a>
## `ZDICT_trainFromBuffer_cover`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `void *` | Parameter of the source C declaration. |
| `dictBufferCapacity` | `size_t` | Parameter of the source C declaration. |
| `samplesBuffer` | `const void *` | Parameter of the source C declaration. |
| `samplesSizes` | `const size_t *` | Parameter of the source C declaration. |
| `nbSamples` | `unsigned` | Parameter of the source C declaration. |
| `parameters` | `ZDICT_cover_params_t` | Parameter of the source C declaration. |

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_cover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_cover_params_t parameters )
```

Train a dictionary from an array of samples using the COVER algorithm. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\ZDICT_trainFromBuffer_cover(dictBuffer := input_dictBuffer; dictBufferCapacity := input_dictBufferCapacity; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples; parameters := input_parameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zdict.h:338](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L338) · [zdict.h:352](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L352)


<a id="method-capi_adcd988bc86cb263"></a>
## `ZDICT_trainFromBuffer_fastCover`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `void *` | Parameter of the source C declaration. |
| `dictBufferCapacity` | `size_t` | Parameter of the source C declaration. |
| `samplesBuffer` | `const void *` | Parameter of the source C declaration. |
| `samplesSizes` | `const size_t *` | Parameter of the source C declaration. |
| `nbSamples` | `unsigned` | Parameter of the source C declaration. |
| `parameters` | `ZDICT_fastCover_params_t` | Parameter of the source C declaration. |

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_fastCover ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_fastCover_params_t parameters )
```

Train a dictionary from an array of samples using a modified version of COVER algorithm. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. d and k are required. All other parameters are optional, will use default values if not provided The resulting dictionary will be saved into `dictBuffer`.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\ZDICT_trainFromBuffer_fastCover(dictBuffer := input_dictBuffer; dictBufferCapacity := input_dictBufferCapacity; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples; parameters := input_parameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zdict.h:379](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L379) · [zdict.h:395](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L395)


<a id="method-capi_6252951d0241d27c"></a>
## `ZDICT_trainFromBuffer_legacy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `void *` | Parameter of the source C declaration. |
| `dictBufferCapacity` | `size_t` | Parameter of the source C declaration. |
| `samplesBuffer` | `const void *` | Parameter of the source C declaration. |
| `samplesSizes` | `const size_t *` | Parameter of the source C declaration. |
| `nbSamples` | `unsigned` | Parameter of the source C declaration. |
| `parameters` | `ZDICT_legacy_params_t` | Parameter of the source C declaration. |

```c
ZDICTLIB_STATIC_API size_t ZDICT_trainFromBuffer_legacy ( void * dictBuffer , size_t dictBufferCapacity , const void * samplesBuffer , const size_t * samplesSizes , unsigned nbSamples , ZDICT_legacy_params_t parameters )
```

Train a dictionary from an array of samples. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`. `parameters` is optional and can be provided with values set to 0 to mean "default".

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\ZDICT_trainFromBuffer_legacy(dictBuffer := input_dictBuffer; dictBufferCapacity := input_dictBufferCapacity; samplesBuffer := input_samplesBuffer; samplesSizes := input_samplesSizes; nbSamples := input_nbSamples; parameters := input_parameters)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zdict.h:428](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L428) · [zdict.h:443](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L443)


<a id="method-capi_ded0f917ca2b318a"></a>
## `ZSTD_CCtxParams_getParameter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `params` | `const ZSTD_CCtx_params *` | Parameter of the source C declaration. |
| `param` | `ZSTD_cParameter` | Parameter of the source C declaration. |
| `value` | `int *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_getParameter ( const ZSTD_CCtx_params * params , ZSTD_cParameter param , int * value )
```

Similar to ZSTD_CCtx_getParameter. Get the requested value of one compression parameter, selected by enum ZSTD_cParameter.

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

**Call shape:**

```lm2
archive\zstd\CCtxParams_getParameter(params := input_params; param := input_param; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2484](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2484) · [zstd.h:2489](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2489)


<a id="method-capi_801eefdd93e7c15b"></a>
## `ZSTD_CCtxParams_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctxParams` | `ZSTD_CCtx_params *` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_init ( ZSTD_CCtx_params * cctxParams , int compressionLevel )
```

Initializes the compression parameters of cctxParams according to compression level. All other parameters are reset to their default values.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\CCtxParams_init(cctxParams := input_cctxParams; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2462](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2462) · [zstd.h:2466](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2466)


<a id="method-capi_69505a85fb6391d9"></a>
## `ZSTD_CCtxParams_init_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctxParams` | `ZSTD_CCtx_params *` | An existing parameter object, for example one returned by ZSTD_createCCtxParams. This call updates it; release it with ZSTD_freeCCtxParams when no longer needed. |
| `params` | `ZSTD_parameters` | A ZSTD_parameters value carrying the selected compression and frame settings, passed by value. ZSTD_getParams can produce a starting value. |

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
        @c.ZSTD_CCtx_params: options c.ZSTD_createCCtxParams()
        if: options = 0
            return: 0
        c.ZSTD_parameters: parameters c.ZSTD_getParams(3; 0U; 0U)
        size_t: status archive\zstd\CCtxParams_init_advanced(options; parameters)
        c.ZSTD_freeCCtxParams(options)
        return: c.ZSTD_isError(status) = 0
```

Written LMX example: creates and releases its own native parameter object and checks the native status. Load the zstd binding with its advanced-API native header profile. This configures parameters only; it does not compress data. Execution: NOT_RUN.

**Call shape:**

```lm2
archive\zstd\CCtxParams_init_advanced(cctxParams := input_cctxParams; params := input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.c:23978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L23978) · [zstd.h:2468](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2468) · [zstd.h:2438](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2438) · [zstd.h:2468](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2468) · [zstd.h:2472](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2472)


<a id="method-capi_ec358fa1f7ee7801"></a>
## `ZSTD_CCtxParams_registerSequenceProducer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `params` | `ZSTD_CCtx_params *` | Parameter of the source C declaration. |
| `sequenceProducerState` | `void *` | Parameter of the source C declaration. |
| `sequenceProducer` | `ZSTD_sequenceProducer_F` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API void ZSTD_CCtxParams_registerSequenceProducer ( ZSTD_CCtx_params * params , void * sequenceProducerState , ZSTD_sequenceProducer_F sequenceProducer )
```

Same as ZSTD_registerSequenceProducer(), but operates on ZSTD_CCtx_params. This is used for accurate size estimation with ZSTD_estimateCCtxSize_usingCCtxParams(), which is needed when creating a ZSTD_CCtx with ZSTD_initStaticCCtx().

If you are using the external sequence producer API in a scenario where ZSTD_initStaticCCtx()
is required, then this function is for you. Otherwise, you probably don't need it.

See tests/zstreamtest.c for example usage.

**Native result:** `void`.

**Call shape:**

```lm2
archive\zstd\CCtxParams_registerSequenceProducer(params := input_params; sequenceProducerState := input_sequenceProducerState; sequenceProducer := input_sequenceProducer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:3038](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3038) · [zstd.h:3048](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3048)


<a id="method-capi_f8f424ebeb24753e"></a>
## `ZSTD_CCtxParams_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `params` | `ZSTD_CCtx_params *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_reset ( ZSTD_CCtx_params * params )
```

Reset params to default values.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\CCtxParams_reset(params := input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2457](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2457) · [zstd.h:2460](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2460)


<a id="method-capi_2970801b0014132e"></a>
## `ZSTD_CCtxParams_setParameter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `params` | `ZSTD_CCtx_params *` | Parameter of the source C declaration. |
| `param` | `ZSTD_cParameter` | Parameter of the source C declaration. |
| `value` | `int` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtxParams_setParameter ( ZSTD_CCtx_params * params , ZSTD_cParameter param , int value )
```

Requires v1.4.0+ Similar to ZSTD_CCtx_setParameter. Set one compression parameter, selected by enum ZSTD_cParameter. Parameters must be applied to a ZSTD_CCtx using ZSTD_CCtx_setParametersUsingCCtxParams().

**Result:** : a code representing success or failure (which can be tested with
ZSTD_isError()).

**Call shape:**

```lm2
archive\zstd\CCtxParams_setParameter(params := input_params; param := input_param; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2474](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2474) · [zstd.h:2482](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2482)


<a id="method-capi_a84059c77d420e5f"></a>
## `ZSTD_CCtx_getParameter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `const ZSTD_CCtx *` | Parameter of the source C declaration. |
| `param` | `ZSTD_cParameter` | Parameter of the source C declaration. |
| `value` | `int *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_getParameter ( const ZSTD_CCtx * cctx , ZSTD_cParameter param , int * value )
```

Get the requested compression parameter value, selected by enum ZSTD_cParameter, and store it into int* value.

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

**Call shape:**

```lm2
archive\zstd\CCtx_getParameter(cctx := input_cctx; param := input_param; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2429](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2429) · [zstd.h:2434](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2434)


<a id="method-capi_3f17413822328e60"></a>
## `ZSTD_CCtx_loadDictionary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\CCtx_loadDictionary(cctx := input_cctx; dict := input_dict; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1131](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1131) · [zstd.h:1153](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1153)


<a id="method-capi_607374ecf6587de3"></a>
## `ZSTD_CCtx_loadDictionary_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Parameter of the source C declaration. |
| `dictContentType` | `ZSTD_dictContentType_e` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_CCtx_loadDictionary_advanced ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

Requires v1.6.0+ Same as ZSTD_CCtx_loadDictionary(), but gives finer control over how to load the dictionary (by copy ? by reference ?) and how to interpret it (automatic ? force raw mode ? full mode only ?)

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\CCtx_loadDictionary_advanced(cctx := input_cctx; dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1166](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1166) · [zstd.h:1170](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1170)


<a id="method-capi_a586a20ce5d40c8b"></a>
## `ZSTD_CCtx_loadDictionary_byReference`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_loadDictionary_byReference ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize )
```

Same as ZSTD_CCtx_loadDictionary(), but dictionary content is referenced, instead of being copied into CCtx. It saves some memory, but also requires that `dict` outlives its usage within `cctx`

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\CCtx_loadDictionary_byReference(cctx := input_cctx; dict := input_dict; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2086](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2086) · [zstd.h:2089](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2089)


<a id="method-capi_62bb525677bb6a1d"></a>
## `ZSTD_CCtx_refCDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `cdict` | `const ZSTD_CDict *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_CCtx_refCDict ( ZSTD_CCtx * cctx , const ZSTD_CDict * cdict )
```

Requires v1.4.0+ Reference a prepared dictionary, to be used for all future compressed frames. Note that compression parameters are enforced from within CDict, and supersede any compression parameter previously set within CCtx. The parameters ignored are labelled as "superseded-by-cdict" in the ZSTD_cParameter enum docs. The ignored parameters will be used again if the CCtx is returned to no-dictionary mode. The dictionary will remain valid for future compressed frames using same CCtx.

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
Special : Referencing a NULL CDict means "return to no-dictionary mode".
Note 1 : Currently, only one dictionary can be managed.
Referencing a new dictionary effectively "discards" any previous one.
Note 2 : CDict is just referenced, its lifetime must outlive its usage within CCtx.

**Call shape:**

```lm2
archive\zstd\CCtx_refCDict(cctx := input_cctx; cdict := input_cdict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1172](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1172) · [zstd.h:1184](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1184)


<a id="method-capi_f2b4d49ad6f0de55"></a>
## `ZSTD_CCtx_refPrefix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `prefix` | `const void *` | Parameter of the source C declaration. |
| `prefixSize` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\CCtx_refPrefix(cctx := input_cctx; prefix := input_prefix; prefixSize := input_prefixSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1186](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1186) · [zstd.h:1205](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1205)


<a id="method-capi_db33a091ad0af70f"></a>
## `ZSTD_CCtx_refPrefix_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `prefix` | `const void *` | Parameter of the source C declaration. |
| `prefixSize` | `size_t` | Parameter of the source C declaration. |
| `dictContentType` | `ZSTD_dictContentType_e` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_refPrefix_advanced ( ZSTD_CCtx * cctx , const void * prefix , size_t prefixSize , ZSTD_dictContentType_e dictContentType )
```

Same as ZSTD_CCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?)

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\CCtx_refPrefix_advanced(cctx := input_cctx; prefix := input_prefix; prefixSize := input_prefixSize; dictContentType := input_dictContentType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2091](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2091) · [zstd.h:2094](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2094)


<a id="method-capi_7e3f469b101f525b"></a>
## `ZSTD_CCtx_refThreadPool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `pool` | `ZSTD_threadPool *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_refThreadPool ( ZSTD_CCtx * cctx , ZSTD_threadPool * pool )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\CCtx_refThreadPool(cctx := input_cctx; pool := input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1985](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1985)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d7bc88eb5f8d7f87"></a>
## `ZSTD_CCtx_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `reset` | `ZSTD_ResetDirective` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_CCtx_reset ( ZSTD_CCtx * cctx , ZSTD_ResetDirective reset )
```

There are 2 different things that can be reset, independently or jointly : - The session : will stop compressing current frame, and make CCtx ready to start a new one. Useful after an error, or to interrupt any ongoing compression. Any internal data not yet flushed is cancelled. With nbWorkers >= 1, it waits for the jobs already started to complete. Compression parameters and dictionary remain unchanged. They will be used to compress next frame. Resetting session never fails. - The parameters : changes all parameters back to "default". This also removes any reference to any dictionary or external sequence producer. Parameters can only be changed between 2 sessions (i.e. no compression is currently ongoing) otherwise the reset fails, and function returns an error value (which can be tested using ZSTD_isError()) - Both : similar to resetting the session, followed by resetting parameters.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\CCtx_reset(cctx := input_cctx; reset := input_reset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:620](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L620) · [zstd.h:635](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L635)


<a id="method-capi_743e7d1d99721176"></a>
## `ZSTD_CCtx_setCParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `cparams` | `ZSTD_compressionParameters` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setCParams ( ZSTD_CCtx * cctx , ZSTD_compressionParameters cparams )
```

Set all parameters provided within `cparams` into the working `cctx.` Note : if modifying parameters during compression (MT mode only), note that changes to the .windowLog parameter will be ignored.

**Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).
On failure, no parameters are updated.

**Call shape:**

```lm2
archive\zstd\CCtx_setCParams(cctx := input_cctx; cparams := input_cparams)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2040](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2040) · [zstd.h:2047](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2047)


<a id="method-capi_8e4e9c64711e31fd"></a>
## `ZSTD_CCtx_setFParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `fparams` | `ZSTD_frameParameters` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setFParams ( ZSTD_CCtx * cctx , ZSTD_frameParameters fparams )
```

Set all parameters provided within `fparams` into the working `cctx.`

**Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).

**Call shape:**

```lm2
archive\zstd\CCtx_setFParams(cctx := input_cctx; fparams := input_fparams)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2049](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2049) · [zstd.h:2053](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2053)


<a id="method-capi_93c9693e62b6a194"></a>
## `ZSTD_CCtx_setParameter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `param` | `ZSTD_cParameter` | Parameter of the source C declaration. |
| `value` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\CCtx_setParameter(cctx := input_cctx; param := input_param; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:584](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L584) · [zstd.h:595](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L595) · [streaming_compression.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L43)


<a id="method-capi_6d0a56829cd2948f"></a>
## `ZSTD_CCtx_setParametersUsingCCtxParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `params` | `const ZSTD_CCtx_params *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setParametersUsingCCtxParams ( ZSTD_CCtx * cctx , const ZSTD_CCtx_params * params )
```

Apply a set of ZSTD_CCtx_params to the compression context. This can be done even after compression is started, if nbWorkers==0, this will have no impact until a new compression is started. if nbWorkers>=1, new parameters will be picked up at next job, with a few restrictions (windowLog, pledgedSrcSize, nbWorkers, jobSize, and overlapLog are not updated).

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\CCtx_setParametersUsingCCtxParams(cctx := input_cctx; params := input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2491](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2491) · [zstd.h:2498](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2498)


<a id="method-capi_de4aab0228e56298"></a>
## `ZSTD_CCtx_setParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `params` | `ZSTD_parameters` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_CCtx_setParams ( ZSTD_CCtx * cctx , ZSTD_parameters params )
```

Set all parameters provided within `params` into the working `cctx.`

**Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).

**Call shape:**

```lm2
archive\zstd\CCtx_setParams(cctx := input_cctx; params := input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2055](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2055) · [zstd.h:2059](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2059)


<a id="method-capi_e32c63bc2283ddaf"></a>
## `ZSTD_CCtx_setPledgedSrcSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `pledgedSrcSize` | `unsigned long long` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\CCtx_setPledgedSrcSize(cctx := input_cctx; pledgedSrcSize := input_pledgedSrcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:597](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L597) · [zstd.h:612](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L612)


<a id="method-capi_4ae0e367a636eb2e"></a>
## `ZSTD_CStreamInSize`

### Arguments

No arguments.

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

**Call shape:**

```lm2
archive\zstd\CStreamInSize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:859](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L859) · [zstd.h:872](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L872) · [streaming_compression.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L31)


<a id="method-capi_1ba8316f8ac7e521"></a>
## `ZSTD_CStreamOutSize`

### Arguments

No arguments.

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

**Call shape:**

```lm2
archive\zstd\CStreamOutSize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:873](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L873) · [zstd.h:873](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L873) · [streaming_compression.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L33)


<a id="method-capi_61a80d3a9f791f59"></a>
## `ZSTD_DCtx_getParameter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `param` | `ZSTD_dParameter` | Parameter of the source C declaration. |
| `value` | `int *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_getParameter ( ZSTD_DCtx * dctx , ZSTD_dParameter param , int * value )
```

Get the requested decompression parameter value, selected by enum ZSTD_dParameter, and store it into int* value.

**Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

**Call shape:**

```lm2
archive\zstd\DCtx_getParameter(dctx := input_dctx; param := input_param; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2548](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2548) · [zstd.h:2553](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2553)


<a id="method-capi_cc837f674d445e3a"></a>
## `ZSTD_DCtx_loadDictionary`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\DCtx_loadDictionary(dctx := input_dctx; dict := input_dict; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1208](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1208) · [zstd.h:1225](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1225)


<a id="method-capi_7ce5520a8506281b"></a>
## `ZSTD_DCtx_loadDictionary_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Parameter of the source C declaration. |
| `dictContentType` | `ZSTD_dictContentType_e` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_DCtx_loadDictionary_advanced ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

Requires v1.6.0+ Same as ZSTD_DCtx_loadDictionary(), but gives direct control over how to load the dictionary (by copy ? by reference ?) and how to interpret it (automatic ? force raw mode ? full mode only ?).

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\DCtx_loadDictionary_advanced(dctx := input_dctx; dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1227](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1227) · [zstd.h:1232](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1232)


<a id="method-capi_c96cee22f3ba266f"></a>
## `ZSTD_DCtx_loadDictionary_byReference`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_loadDictionary_byReference ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

Same as ZSTD_DCtx_loadDictionary(), but references `dict` content instead of copying it into `dctx`. This saves memory if `dict` remains around., However, it's imperative that `dict` remains accessible (and unmodified) while being used, so it must outlive decompression.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\DCtx_loadDictionary_byReference(dctx := input_dctx; dict := input_dict; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2525](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2525) · [zstd.h:2530](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2530)


<a id="method-capi_32a0586a4f99cba0"></a>
## `ZSTD_DCtx_refDDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `ddict` | `const ZSTD_DDict *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\DCtx_refDDict(dctx := input_dctx; ddict := input_ddict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1234](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1234) · [zstd.h:1258](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1258)


<a id="method-capi_5756e43130beb926"></a>
## `ZSTD_DCtx_refPrefix`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `prefix` | `const void *` | Parameter of the source C declaration. |
| `prefixSize` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\DCtx_refPrefix(dctx := input_dctx; prefix := input_prefix; prefixSize := input_prefixSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1260](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1260) · [zstd.h:1298](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1298)


<a id="method-capi_2d37a56a395a1ca0"></a>
## `ZSTD_DCtx_refPrefix_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `prefix` | `const void *` | Parameter of the source C declaration. |
| `prefixSize` | `size_t` | Parameter of the source C declaration. |
| `dictContentType` | `ZSTD_dictContentType_e` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_refPrefix_advanced ( ZSTD_DCtx * dctx , const void * prefix , size_t prefixSize , ZSTD_dictContentType_e dictContentType )
```

Same as ZSTD_DCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?). The prefix has the same single-use lifetime and reset behavior described by ZSTD_DCtx_refPrefix().

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\DCtx_refPrefix_advanced(dctx := input_dctx; prefix := input_prefix; prefixSize := input_prefixSize; dictContentType := input_dictContentType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2532](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2532) · [zstd.h:2537](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2537)


<a id="method-capi_49eb19328ba53014"></a>
## `ZSTD_DCtx_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `reset` | `ZSTD_ResetDirective` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_DCtx_reset ( ZSTD_DCtx * dctx , ZSTD_ResetDirective reset )
```

Return a DCtx to clean state. Session and parameters can be reset jointly or separately. ZSTD_reset_parameters can only be used when no frame is being decompressed; otherwise it returns ZSTD_error_stage_wrong without resetting the parameters. ZSTD_reset_session_and_parameters also abandons any active frame. A successful parameter reset discards any referenced prefix or dictionary. See ZSTD_DCtx_refPrefix() for the effect of a session-only reset on a prefix.

**Result:** : 0, or an error code, which can be tested with ZSTD_isError()

**Call shape:**

```lm2
archive\zstd\DCtx_reset(dctx := input_dctx; reset := input_reset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:714](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L714) · [zstd.h:724](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L724)


<a id="method-capi_d3c29a0d00eaf687"></a>
## `ZSTD_DCtx_setFormat`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `format` | `ZSTD_format_e` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_setParameter() instead" ) ZSTDLIB_STATIC_API size_t ZSTD_DCtx_setFormat ( ZSTD_DCtx * dctx , ZSTD_format_e format )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_setParameter() instead" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:2677](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2677)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_80731b804c70b4db"></a>
## `ZSTD_DCtx_setMaxWindowSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `maxWindowSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_DCtx_setMaxWindowSize ( ZSTD_DCtx * dctx , size_t maxWindowSize )
```

Refuses allocating internal buffers for frames requiring a window size larger than provided limit. This protects a decoder context from reserving too much memory for itself (potential attack scenario). This parameter is only useful in streaming mode, since no internal buffer is allocated in single-pass mode. By default, a decompression context accepts all window sizes <= (1 << ZSTD_WINDOWLOG_LIMIT_DEFAULT)

**Result:** : 0, or an error code (which can be tested using ZSTD_isError()).

**Call shape:**

```lm2
archive\zstd\DCtx_setMaxWindowSize(dctx := input_dctx; maxWindowSize := input_maxWindowSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2539](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2539) · [zstd.h:2546](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2546)


<a id="method-capi_a93ca57ef335f1e9"></a>
## `ZSTD_DCtx_setParameter`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `param` | `ZSTD_dParameter` | Parameter of the source C declaration. |
| `value` | `int` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_DCtx_setParameter ( ZSTD_DCtx * dctx , ZSTD_dParameter param , int value )
```

Set one compression parameter, selected by enum ZSTD_dParameter. All parameters have valid bounds. Bounds can be queried using ZSTD_dParam_getBounds(). Providing a value beyond bound will either clamp it, or trigger an error (depending on parameter). Setting a parameter is only possible during frame initialization (before starting decompression).

**Result:** : 0, or an error code (which can be tested using ZSTD_isError()).

**Call shape:**

```lm2
archive\zstd\DCtx_setParameter(dctx := input_dctx; param := input_param; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:705](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L705) · [zstd.h:712](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L712)


<a id="method-capi_4d8d9157edf28331"></a>
## `ZSTD_DStreamInSize`

### Arguments

No arguments.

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

**Call shape:**

```lm2
archive\zstd\DStreamInSize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L983) · [zstd.h:983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L983) · [streaming_decompression.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_decompression.c#L20)


<a id="method-capi_c144a9956e42118b"></a>
## `ZSTD_DStreamOutSize`

### Arguments

No arguments.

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

**Call shape:**

```lm2
archive\zstd\DStreamOutSize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L984) · [zstd.h:984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L984) · [streaming_decompression.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_decompression.c#L23)


<a id="method-capi_af69013399075e52"></a>
## `ZSTD_adjustCParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cPar` | `ZSTD_compressionParameters` | Parameter of the source C declaration. |
| `srcSize` | `unsigned long long` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_compressionParameters ZSTD_adjustCParams ( ZSTD_compressionParameters cPar , unsigned long long srcSize , size_t dictSize )
```

optimize params for a given `srcSize` and `dictSize`. `srcSize` can be unknown, in which case use ZSTD_CONTENTSIZE_UNKNOWN. `dictSize` must be `0` when there is no dictionary. cPar can be invalid : all parameters will be clamped within valid range in the @return struct. This function never fails (wide contract)

**Native result:** `ZSTD_compressionParameters`.

**Call shape:**

```lm2
archive\zstd\adjustCParams(cPar := input_cPar; srcSize := input_srcSize; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2032](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2032) · [zstd.h:2038](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2038)


<a id="method-capi_0638446e33efbb21"></a>
## `ZSTD_cParam_getBounds`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cParam` | `ZSTD_cParameter` | Parameter of the source C declaration. |

```c
ZSTDLIB_API ZSTD_bounds ZSTD_cParam_getBounds ( ZSTD_cParameter cParam )
```

All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.

**Result:** : a structure, ZSTD_bounds, which contains
- an error status field, which must be tested using ZSTD_isError()
- lower and upper bounds, both inclusive

**Call shape:**

```lm2
archive\zstd\cParam_getBounds(cParam := input_cParam)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:575](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L575) · [zstd.h:582](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L582)


<a id="method-capi_b869fe1f5d9a625d"></a>
## `ZSTD_checkCParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `params` | `ZSTD_compressionParameters` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_checkCParams ( ZSTD_compressionParameters params )
```

Ensure param values remain within authorized range.

**Result:** 0 on success, or an error code (can be checked with ZSTD_isError())

**Call shape:**

```lm2
archive\zstd\checkCParams(params := input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2027](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2027) · [zstd.h:2030](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2030)


<a id="method-capi_401975d9a2ff1e21"></a>
## `ZSTD_compress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\compress(dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:154](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L154) · [zstd.h:160](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L160) · [simple_compression.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/simple_compression.c#L28)


<a id="method-capi_3168cdfe9fad46f0"></a>
## `ZSTD_compress2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_compress2 ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

Behave the same as ZSTD_compressCCtx(), but compression parameters are set using the advanced API. (note that this entry point doesn't even expose a compression level parameter). ZSTD_compress2() always starts a new frame. Should cctx hold data from a previously unfinished frame, everything about it is forgotten. - Compression parameters are pushed into CCtx before starting compression, using ZSTD_CCtx_set*() - The function is always blocking, returns when compression is completed. NOTE: Providing `dstCapacity >= ZSTD_compressBound(srcSize)` guarantees that zstd will have enough space to successfully compress the data, though it is possible it fails for other reasons.

**Result:** : compressed size written into `dst` (<= `dstCapacity),
or an error code if it fails (which can be tested using ZSTD_isError()).

**Call shape:**

```lm2
archive\zstd\compress2(cctx := input_cctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:637](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L637) · [zstd.h:649](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L649)


<a id="method-capi_e7c80db3af5ed6a9"></a>
## `ZSTD_compressBegin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin ( ZSTD_CCtx * cctx , int compressionLevel )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:3100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ed54e9830079d9da"></a>
## `ZSTD_compressBegin_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `params` | `ZSTD_parameters` | Parameter of the source C declaration. |
| `pledgedSrcSize` | `unsigned long long` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_advanced ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , ZSTD_parameters params , unsigned long long pledgedSrcSize )
```

< pledgedSrcSize : If srcSize is not known at init time, use ZSTD_CONTENTSIZE_UNKNOWN

**Native result:** `ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:3114](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3114) · [zstd.h:3114](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3114)


<a id="method-capi_bbbbd21d58448763"></a>
## `ZSTD_compressBegin_usingCDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `cdict` | `const ZSTD_CDict *` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingCDict ( ZSTD_CCtx * cctx , const ZSTD_CDict * cdict )
```

< note: fails if cdict==NULL

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:3104](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3104) · [zstd.h:3104](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3104)


<a id="method-capi_c233b9717fb39d2c"></a>
## `ZSTD_compressBegin_usingCDict_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx * const` | Parameter of the source C declaration. |
| `cdict` | `const ZSTD_CDict * const` | Parameter of the source C declaration. |
| `fParams` | `ZSTD_frameParameters const` | Parameter of the source C declaration. |
| `pledgedSrcSize` | `unsigned long long const` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingCDict_advanced ( ZSTD_CCtx * const cctx , const ZSTD_CDict * const cdict , ZSTD_frameParameters const fParams , unsigned long long const pledgedSrcSize )
```

compression parameters are already set within cdict. pledgedSrcSize must be correct. If srcSize is not known, use macro ZSTD_CONTENTSIZE_UNKNOWN

**Native result:** `ZSTD_DEPRECATED ( "use advanced API to access custom parameters" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:3117](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3117) · [zstd.h:3117](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3117)


<a id="method-capi_0186d65c5b0142f6"></a>
## `ZSTD_compressBegin_usingDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBegin_usingDict ( ZSTD_CCtx * cctx , const void * dict , size_t dictSize , int compressionLevel )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:3102](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3102)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fa9b04f6f2324929"></a>
## `ZSTD_compressBlock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressBlock ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:3285](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3285)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c8501e55fe98b393"></a>
## `ZSTD_compressBound`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `srcSize` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\compressBound(srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:272](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L272) · [zstd.h:272](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L272) · [simple_compression.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/simple_compression.c#L21)


<a id="method-capi_4d2b4f8b1c29abc9"></a>
## `ZSTD_compressCCtx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_compressCCtx ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , int compressionLevel )
```

Same as ZSTD_compress(), using an explicit ZSTD_CCtx. Important : in order to mirror `ZSTD_compress()` behavior, this function compresses at the requested compression level, __ignoring any other advanced parameter__ . If any advanced parameter was set using the advanced API, they will all be reset. Only @compressionLevel remains.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\compressCCtx(cctx := input_cctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:306](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L306) · [zstd.h:314](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L314)


<a id="method-capi_5ce93dc50fcf0be6"></a>
## `ZSTD_compressContinue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressContinue ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:3107](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f1da51615ff14a8d"></a>
## `ZSTD_compressEnd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_compressEnd ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The buffer-less API is deprecated in favor of the normal streaming API. See docs." ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:3109](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3109)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6f432648a70fbf44"></a>
## `ZSTD_compressSequences`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `inSeqs` | `const ZSTD_Sequence *` | Parameter of the source C declaration. |
| `inSeqsSize` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\compressSequences(cctx := input_cctx; dst := input_dst; dstCapacity := input_dstCapacity; inSeqs := input_inSeqs; inSeqsSize := input_inSeqsSize; src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1712](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1712) · [zstd.h:1749](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1749)


<a id="method-capi_35a5ef2b5d261329"></a>
## `ZSTD_compressSequencesAndLiterals`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `inSeqs` | `const ZSTD_Sequence *` | Parameter of the source C declaration. |
| `nbSequences` | `size_t` | Parameter of the source C declaration. |
| `literals` | `const void *` | Parameter of the source C declaration. |
| `litSize` | `size_t` | Parameter of the source C declaration. |
| `litBufCapacity` | `size_t` | Parameter of the source C declaration. |
| `decompressedSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressSequencesAndLiterals ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const ZSTD_Sequence * inSeqs , size_t nbSequences , const void * literals , size_t litSize , size_t litBufCapacity , size_t decompressedSize )
```

This is a variant of ZSTD_compressSequences() which, instead of receiving (src,srcSize) as input parameter, receives (literals,litSize), aka all the literals, already extracted and laid out into a single continuous buffer. This can be useful if the process generating the sequences also happens to generate the buffer of literals, thus skipping an extraction + caching stage. It's a speed optimization, useful when the right conditions are met, but it also features the following limitations: - Only supports explicit delimiter mode - Currently does not support Sequences validation (so input Sequences are trusted) - Not compatible with frame checksum, which must be disabled - If any block is incompressible, will fail and return an error - @litSize must be == sum of all @.litLength fields in @inSeqs. Any discrepancy will generate an error. - @litBufCapacity is the size of the underlying buffer into which literals are written, starting at address @literals. must be at least 8 bytes larger than @litSize. - @decompressedSize must be correct, and correspond to the sum of all Sequences. Any discrepancy will generate an error. - Each block must regenerate at most ZSTD_BLOCKSIZE_MAX bytes, or less with a smaller window or ZSTD_c_maxBlockSize. A larger block will generate an error.

**Result:** : final compressed size, or a ZSTD error code.

**Call shape:**

```lm2
archive\zstd\compressSequencesAndLiterals(cctx := input_cctx; dst := input_dst; dstCapacity := input_dstCapacity; inSeqs := input_inSeqs; nbSequences := input_nbSequences; literals := input_literals; litSize := input_litSize; litBufCapacity := input_litBufCapacity; decompressedSize := input_decompressedSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1755](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1755) · [zstd.h:1776](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1776)


<a id="method-capi_3f70e5f5fba5fa85"></a>
## `ZSTD_compressStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Parameter of the source C declaration. |
| `output` | `ZSTD_outBuffer *` | Parameter of the source C declaration. |
| `input` | `ZSTD_inBuffer *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_compressStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output , ZSTD_inBuffer * input )
```

Alternative for ZSTD_compressStream2(zcs, output, input, ZSTD_e_continue). NOTE: The return value is different. ZSTD_compressStream() returns a hint for the next read size (if non-zero and not an error). ZSTD_compressStream2() returns the minimum nb of bytes left to flush (if non-zero and not an error).

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\compressStream(zcs := input_zcs; output := input_output; input := input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:893](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L893) · [zstd.h:899](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L899)


<a id="method-capi_9f378ce5eb81d8eb"></a>
## `ZSTD_compressStream2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `output` | `ZSTD_outBuffer *` | Parameter of the source C declaration. |
| `input` | `ZSTD_inBuffer *` | Parameter of the source C declaration. |
| `endOp` | `ZSTD_EndDirective` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\compressStream2(cctx := input_cctx; output := input_output; input := input_input; endOp := input_endOp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L826) · [zstd.h:853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L853) · [streaming_compression.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L78)


<a id="method-capi_1324394bcea9a01a"></a>
## `ZSTD_compressStream2_simpleArgs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `dstPos` | `size_t *` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `srcPos` | `size_t *` | Parameter of the source C declaration. |
| `endOp` | `ZSTD_EndDirective` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_compressStream2_simpleArgs ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , size_t * dstPos , const void * src , size_t srcSize , size_t * srcPos , ZSTD_EndDirective endOp )
```

Same as ZSTD_compressStream2(), but using only integral types as arguments. This variant might be helpful for binders from dynamic languages which have troubles handling structures containing memory pointers.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\compressStream2_simpleArgs(cctx := input_cctx; dst := input_dst; dstCapacity := input_dstCapacity; dstPos := input_dstPos; src := input_src; srcSize := input_srcSize; srcPos := input_srcPos; endOp := input_endOp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2501](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2501) · [zstd.h:2507](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2507)


<a id="method-capi_c95e85baefd4e85b"></a>
## `ZSTD_compress_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `params` | `ZSTD_parameters` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use ZSTD_compress2" ) ZSTDLIB_STATIC_API size_t ZSTD_compress_advanced ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize , ZSTD_parameters params )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_compress2" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:2067](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2067)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6769cf30a5489526"></a>
## `ZSTD_compress_usingCDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `cdict` | `const ZSTD_CDict *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\compress_usingCDict(cctx := input_cctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; cdict := input_cdict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1042](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1042) · [zstd.h:1047](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1047) · [dictionary_compression.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L55)


<a id="method-capi_21ea11cd55880e80"></a>
## `ZSTD_compress_usingCDict_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `cdict` | `const ZSTD_CDict *` | Parameter of the source C declaration. |
| `fParams` | `ZSTD_frameParameters` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use ZSTD_compress2 with ZSTD_CCtx_loadDictionary" ) ZSTDLIB_STATIC_API size_t ZSTD_compress_usingCDict_advanced ( ZSTD_CCtx * cctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const ZSTD_CDict * cdict , ZSTD_frameParameters fParams )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_compress2 with ZSTD_CCtx_loadDictionary" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:2079](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2079)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a8d2bfc173590cd"></a>
## `ZSTD_compress_usingDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_compress_usingDict ( ZSTD_CCtx * ctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize , int compressionLevel )
```

Compression at an explicit compression level using a Dictionary. A dictionary can be any arbitrary data segment (also called a prefix), or a buffer with specified information (see zdict.h). Note : This function loads the dictionary, resulting in significant startup delay. It's intended for a dictionary used only once. Note 2 : When `dict == NULL || dictSize < 8` no dictionary is used.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\compress_usingDict(ctx := input_ctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; dict := input_dict; dictSize := input_dictSize; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:990](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L990) · [zstd.h:997](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L997)


<a id="method-capi_48a996bd5f8619db"></a>
## `ZSTD_createCCtx`

### Arguments

No arguments.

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

**Call shape:**

```lm2
archive\zstd\createCCtx()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:303](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L303) · [dictionary_compression.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3dc4ec7ad278a871"></a>
## `ZSTD_createCCtxParams`

### Arguments

No arguments.

```c
ZSTDLIB_STATIC_API ZSTD_CCtx_params * ZSTD_createCCtxParams ( void )
```

ZSTD_CCtx_params : Quick howto : - ZSTD_createCCtxParams() : Create a ZSTD_CCtx_params structure - ZSTD_CCtxParams_setParameter() : Push parameters one by one into an existing ZSTD_CCtx_params structure. This is similar to ZSTD_CCtx_setParameter(). - ZSTD_CCtx_setParametersUsingCCtxParams() : Apply parameters to an existing CCtx. These parameters will be applied to all subsequent frames. - ZSTD_compressStream2() : Do compression using the CCtx. - ZSTD_freeCCtxParams() : Free the memory, accept NULL pointer.

This can be used with ZSTD_estimateCCtxSize_advanced_usingCCtxParams()
for static allocation of CCtx for single-threaded compression.

**Native result:** `ZSTD_CCtx_params *`.

**Call shape:**

```lm2
archive\zstd\createCCtxParams()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:2437](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2437) · [zstd.h:2454](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2454)


<a id="method-capi_2ef482ee099ffa8e"></a>
## `ZSTD_createCCtx_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_CCtx * ZSTD_createCCtx_advanced ( ZSTD_customMem customMem )
```

**Native result:** `ZSTD_CCtx *`.

**Call shape:**

```lm2
archive\zstd\createCCtx_advanced(customMem := input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1960](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1960)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_06471215fc1afac5"></a>
## `ZSTD_createCDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\createCDict(dictBuffer := input_dictBuffer; dictSize := input_dictSize; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1022](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1022) · [zstd.h:1034](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1034) · [dictionary_compression.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L33)


<a id="method-capi_b6bcc1abbb1b473e"></a>
## `ZSTD_createCDict_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Parameter of the source C declaration. |
| `dictContentType` | `ZSTD_dictContentType_e` | Parameter of the source C declaration. |
| `cParams` | `ZSTD_compressionParameters` | Parameter of the source C declaration. |
| `customMem` | `ZSTD_customMem` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_advanced ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_compressionParameters cParams , ZSTD_customMem customMem )
```

**Native result:** `ZSTD_CDict *`.

**Call shape:**

```lm2
archive\zstd\createCDict_advanced(dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType; cParams := input_cParams; customMem := input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1965](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1965)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5af12ec3d6fa4b3b"></a>
## `ZSTD_createCDict_advanced2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Parameter of the source C declaration. |
| `dictContentType` | `ZSTD_dictContentType_e` | Parameter of the source C declaration. |
| `cctxParams` | `const ZSTD_CCtx_params *` | Parameter of the source C declaration. |
| `customMem` | `ZSTD_customMem` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_advanced2 ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , const ZSTD_CCtx_params * cctxParams , ZSTD_customMem customMem )
```

This API is temporary and is expected to change or disappear in the future!

**Native result:** `ZSTD_CDict *`.

**Call shape:**

```lm2
archive\zstd\createCDict_advanced2(dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType; cctxParams := input_cctxParams; customMem := input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1988](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1988) · [zstd.h:1991](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1991)


<a id="method-capi_64643ee7b93df014"></a>
## `ZSTD_createCDict_byReference`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_CDict * ZSTD_createCDict_byReference ( const void * dictBuffer , size_t dictSize , int compressionLevel )
```

Create a digested dictionary for compression Dictionary content is just referenced, not duplicated. As a consequence, `dictBuffer` **must** outlive CDict, and its content must remain unmodified throughout the lifetime of CDict. note: equivalent to ZSTD_createCDict_advanced(), with dictLoadMethod==ZSTD_dlm_byRef

**Native result:** `ZSTD_CDict *`.

**Call shape:**

```lm2
archive\zstd\createCDict_byReference(dictBuffer := input_dictBuffer; dictSize := input_dictSize; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2009](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2009) · [zstd.h:2015](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2015)


<a id="method-capi_de49286640ae8dd7"></a>
## `ZSTD_createCStream`

### Arguments

No arguments.

```c
ZSTDLIB_API ZSTD_CStream * ZSTD_createCStream ( void )
```

**Native result:** `ZSTD_CStream *`.

**Call shape:**

```lm2
archive\zstd\createCStream()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:809](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L809)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c816f0d0bef0ce0"></a>
## `ZSTD_createCStream_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_CStream * ZSTD_createCStream_advanced ( ZSTD_customMem customMem )
```

**Native result:** `ZSTD_CStream *`.

**Call shape:**

```lm2
archive\zstd\createCStream_advanced(customMem := input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1961](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1961)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9717a8c1ea09e8b2"></a>
## `ZSTD_createDCtx`

### Arguments

No arguments.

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

**Call shape:**

```lm2
archive\zstd\createDCtx()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:326](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L326) · [dictionary_decompression.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b0b8b0ddbe49a107"></a>
## `ZSTD_createDCtx_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_DCtx * ZSTD_createDCtx_advanced ( ZSTD_customMem customMem )
```

**Native result:** `ZSTD_DCtx *`.

**Call shape:**

```lm2
archive\zstd\createDCtx_advanced(customMem := input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1962](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1962)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6a8ab66afd95b092"></a>
## `ZSTD_createDDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\createDDict(dictBuffer := input_dictBuffer; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1055](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1055) · [zstd.h:1058](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1058) · [dictionary_decompression.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L24)


<a id="method-capi_d7e3c880dff31b96"></a>
## `ZSTD_createDDict_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Parameter of the source C declaration. |
| `dictContentType` | `ZSTD_dictContentType_e` | Parameter of the source C declaration. |
| `customMem` | `ZSTD_customMem` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_DDict * ZSTD_createDDict_advanced ( const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_customMem customMem )
```

**Native result:** `ZSTD_DDict *`.

**Call shape:**

```lm2
archive\zstd\createDDict_advanced(dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType; customMem := input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1998](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1998)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5b939b11f335548d"></a>
## `ZSTD_createDDict_byReference`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictBuffer` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_API ZSTD_DDict * ZSTD_createDDict_byReference ( const void * dictBuffer , size_t dictSize )
```

Requires v1.6.0+ Create a digested dictionary, ready to start decompression operation without startup delay. Dictionary content is referenced, and therefore stays in dictBuffer. It is important that dictBuffer outlives DDict, it must remain read accessible throughout the lifetime of DDict

**Native result:** `ZSTD_DDict *`.

**Call shape:**

```lm2
archive\zstd\createDDict_byReference(dictBuffer := input_dictBuffer; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1060](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1060) · [zstd.h:1065](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1065)


<a id="method-capi_27799ab343d77f2b"></a>
## `ZSTD_createDStream`

### Arguments

No arguments.

```c
ZSTDLIB_API ZSTD_DStream * ZSTD_createDStream ( void )
```

**Native result:** `ZSTD_DStream *`.

**Call shape:**

```lm2
archive\zstd\createDStream()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:941](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L941)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_23d5343fcde9726c"></a>
## `ZSTD_createDStream_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `customMem` | `ZSTD_customMem` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_DStream * ZSTD_createDStream_advanced ( ZSTD_customMem customMem )
```

**Native result:** `ZSTD_DStream *`.

**Call shape:**

```lm2
archive\zstd\createDStream_advanced(customMem := input_customMem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1963](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1963)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_90a57ad6d60eae0c"></a>
## `ZSTD_createThreadPool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `numThreads` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_threadPool * ZSTD_createThreadPool ( size_t numThreads )
```

**Native result:** `ZSTD_threadPool *`.

**Call shape:**

```lm2
archive\zstd\createThreadPool(numThreads := input_numThreads)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1983](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1983)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_566072334303ae06"></a>
## `ZSTD_dParam_getBounds`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dParam` | `ZSTD_dParameter` | Parameter of the source C declaration. |

```c
ZSTDLIB_API ZSTD_bounds ZSTD_dParam_getBounds ( ZSTD_dParameter dParam )
```

All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.

**Result:** : a structure, ZSTD_bounds, which contains
- an error status field, which must be tested using ZSTD_isError()
- both lower and upper bounds, inclusive

**Call shape:**

```lm2
archive\zstd\dParam_getBounds(dParam := input_dParam)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:696](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L696) · [zstd.h:703](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L703)


<a id="method-capi_2cf106090bb714d1"></a>
## `ZSTD_decodingBufferSize_min`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `windowSize` | `unsigned long long` | Parameter of the source C declaration. |
| `frameContentSize` | `unsigned long long` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_decodingBufferSize_min ( unsigned long long windowSize , unsigned long long frameContentSize )
```

< when frame content size is not known, pass in frameContentSize == ZSTD_CONTENTSIZE_UNKNOWN

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\decodingBufferSize_min(windowSize := input_windowSize; frameContentSize := input_frameContentSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:3197](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3197) · [zstd.h:3197](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3197)


<a id="method-capi_ad16ae631e328c4a"></a>
## `ZSTD_decompress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `compressedSize` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\decompress(dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; compressedSize := input_compressedSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:164](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L164) · [zstd.h:173](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L173) · [simple_decompression.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/simple_decompression.c#L37)


<a id="method-capi_5274d213365784b7"></a>
## `ZSTD_decompressBegin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin ( ZSTD_DCtx * dctx )
```

Initialize the bufferless decoder to start a new frame without a dictionary. Decompression parameters must be configured before calling this function. Call this function, ZSTD_decompressBegin_usingDict(), or ZSTD_decompressBegin_usingDDict() before the first ZSTD_decompressContinue() call for each frame, including after ZSTD_DCtx_reset(). Use the dictionary-taking variants when the frame requires a dictionary.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\decompressBegin(dctx := input_dctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:3199](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3199) · [zstd.h:3206](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3206)


<a id="method-capi_3820e06f91e5ef2a"></a>
## `ZSTD_decompressBegin_usingDDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `ddict` | `const ZSTD_DDict *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin_usingDDict ( ZSTD_DCtx * dctx , const ZSTD_DDict * ddict )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\decompressBegin_usingDDict(dctx := input_dctx; ddict := input_ddict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:3208](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3208)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3ef8128b5314c9a"></a>
## `ZSTD_decompressBegin_usingDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressBegin_usingDict ( ZSTD_DCtx * dctx , const void * dict , size_t dictSize )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\decompressBegin_usingDict(dctx := input_dctx; dict := input_dict; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:3207](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3207)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf8b1a4f34d984b4"></a>
## `ZSTD_decompressBlock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_decompressBlock ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:3287](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3287)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f25ccb11bc703ff"></a>
## `ZSTD_decompressBound`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\decompressBound(src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1578](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1578) · [zstd.h:1592](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1592)


<a id="method-capi_9c211fad7df28e49"></a>
## `ZSTD_decompressContinue`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressContinue ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

Decode the next part of a frame initialized with ZSTD_decompressBegin() or one of its dictionary-taking variants. This function does not initialize the decoder. After finishing a frame or resetting the session, initialize the decoder again before calling this function for a new frame.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\decompressContinue(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:3212](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3212) · [zstd.h:3218](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3218)


<a id="method-capi_bfaccc708e5dbecf"></a>
## `ZSTD_decompressDCtx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_decompressDCtx ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize )
```

Same as ZSTD_decompress(), requires an allocated ZSTD_DCtx. Compatible with sticky parameters (see below). The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only). See ZSTD_DCtx_refPrefix() for the effect on a referenced prefix.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\decompressDCtx(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:329](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L329) · [zstd.h:337](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L337)


<a id="method-capi_679d14c1ce5224b2"></a>
## `ZSTD_decompressStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zds` | `ZSTD_DStream *` | Parameter of the source C declaration. |
| `output` | `ZSTD_outBuffer *` | Parameter of the source C declaration. |
| `input` | `ZSTD_inBuffer *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\decompressStream(zds := input_zds; output := input_output; input := input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:956](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L956) · [zstd.h:981](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L981) · [streaming_decompression.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_decompression.c#L56)


<a id="method-capi_de82321fd284fd28"></a>
## `ZSTD_decompressStream_simpleArgs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `dstPos` | `size_t *` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `srcPos` | `size_t *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_decompressStream_simpleArgs ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , size_t * dstPos , const void * src , size_t srcSize , size_t * srcPos )
```

Same as ZSTD_decompressStream(), but using only integral types as arguments. This can be helpful for binders from dynamic languages which have troubles handling structures containing memory pointers.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\decompressStream_simpleArgs(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; dstPos := input_dstPos; src := input_src; srcSize := input_srcSize; srcPos := input_srcPos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2679](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2679) · [zstd.h:2685](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2685)


<a id="method-capi_9300c14320bcd1df"></a>
## `ZSTD_decompress_usingDDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `ddict` | `const ZSTD_DDict *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\decompress_usingDDict(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; ddict := input_ddict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1072](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1072) · [zstd.h:1078](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1078) · [dictionary_decompression.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L64)


<a id="method-capi_b3552a02896e9e53"></a>
## `ZSTD_decompress_usingDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_decompress_usingDict ( ZSTD_DCtx * dctx , void * dst , size_t dstCapacity , const void * src , size_t srcSize , const void * dict , size_t dictSize )
```

Decompression using a known Dictionary. Dictionary must be identical to the one used during compression. Note : This function loads the dictionary, resulting in significant startup delay. It's intended for a dictionary used only once. Note : When `dict == NULL || dictSize < 8` no dictionary is used. Note : The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\decompress_usingDict(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; dict := input_dict; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1003](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1003) · [zstd.h:1011](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1011)


<a id="method-capi_e6c5d428dab7e149"></a>
## `ZSTD_decompressionMargin`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const void *` | The compressed frame(s) |
| `srcSize` | `size_t` | The size of the compressed frame(s) |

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

**Call shape:**

```lm2
archive\zstd\decompressionMargin(src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1605](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1605) · [zstd.h:1628](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1628)


<a id="method-capi_dfaf2482220625de"></a>
## `ZSTD_defaultCLevel`

### Arguments

No arguments.

```c
ZSTDLIB_API int ZSTD_defaultCLevel ( void )
```

< default compression level, specified by ZSTD_CLEVEL_DEFAULT, requires v1.5.0+

**Native result:** `int`.

**Call shape:**

```lm2
archive\zstd\defaultCLevel()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:286](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L286) · [zstd.h:286](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L286)


<a id="method-capi_fe1d50c3f54854fe"></a>
## `ZSTD_endStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Parameter of the source C declaration. |
| `output` | `ZSTD_outBuffer *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_endStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output )
```

Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_end).

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\endStream(zcs := input_zcs; output := input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:902](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L902) · [zstd.h:903](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L903)


<a id="method-capi_71d2b336e05d254d"></a>
## `ZSTD_estimateCCtxSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `maxCompressionLevel` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\estimateCCtxSize(maxCompressionLevel := input_maxCompressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1826) · [zstd.h:1853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1853)


<a id="method-capi_63daf399bfb00f0a"></a>
## `ZSTD_estimateCCtxSize_usingCCtxParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `params` | `const ZSTD_CCtx_params *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCCtxSize_usingCCtxParams ( const ZSTD_CCtx_params * params )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\estimateCCtxSize_usingCCtxParams(params := input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1855](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1855)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d7d6a878e04b7eca"></a>
## `ZSTD_estimateCCtxSize_usingCParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cParams` | `ZSTD_compressionParameters` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCCtxSize_usingCParams ( ZSTD_compressionParameters cParams )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\estimateCCtxSize_usingCParams(cParams := input_cParams)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1854](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1854)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7b98909dc81e2d4a"></a>
## `ZSTD_estimateCDictSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCDictSize ( size_t dictSize , int compressionLevel )
```

ZSTD_estimate?DictSize() : ZSTD_estimateCDictSize() will bet that src size is relatively "small", and content is copied, like ZSTD_createCDict(). ZSTD_estimateCDictSize_advanced() makes it possible to control compression parameters precisely, like ZSTD_createCDict_advanced(). These estimates return an error code if dictSize is too large. Check the result with ZSTD_isError(). Note : dictionaries created by reference (`ZSTD_dlm_byRef`) are logically smaller.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\estimateCDictSize(dictSize := input_dictSize; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1884](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1884) · [zstd.h:1891](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1891)


<a id="method-capi_5af7d6123f171e3b"></a>
## `ZSTD_estimateCDictSize_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `cParams` | `ZSTD_compressionParameters` | Parameter of the source C declaration. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCDictSize_advanced ( size_t dictSize , ZSTD_compressionParameters cParams , ZSTD_dictLoadMethod_e dictLoadMethod )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\estimateCDictSize_advanced(dictSize := input_dictSize; cParams := input_cParams; dictLoadMethod := input_dictLoadMethod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1892](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1892)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_54b1dee9d87ca3d2"></a>
## `ZSTD_estimateCStreamSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `maxCompressionLevel` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\estimateCStreamSize(maxCompressionLevel := input_maxCompressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1858](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1858) · [zstd.h:1878](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1878)


<a id="method-capi_e17b59ec85ca081b"></a>
## `ZSTD_estimateCStreamSize_usingCCtxParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `params` | `const ZSTD_CCtx_params *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCStreamSize_usingCCtxParams ( const ZSTD_CCtx_params * params )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\estimateCStreamSize_usingCCtxParams(params := input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1880](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1880)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_af004c4456b31fea"></a>
## `ZSTD_estimateCStreamSize_usingCParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cParams` | `ZSTD_compressionParameters` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateCStreamSize_usingCParams ( ZSTD_compressionParameters cParams )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\estimateCStreamSize_usingCParams(cParams := input_cParams)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1879](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1879)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4593046add561c9c"></a>
## `ZSTD_estimateDCtxSize`

### Arguments

No arguments.

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDCtxSize ( void )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\estimateDCtxSize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:1856](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1856)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e774c65661fac9f3"></a>
## `ZSTD_estimateDDictSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDDictSize ( size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\estimateDDictSize(dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1893](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1893)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b12d9dc9727f1800"></a>
## `ZSTD_estimateDStreamSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `maxWindowSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDStreamSize ( size_t maxWindowSize )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\estimateDStreamSize(maxWindowSize := input_maxWindowSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1881](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1881)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a522d9c627454efb"></a>
## `ZSTD_estimateDStreamSize_fromFrame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_estimateDStreamSize_fromFrame ( const void * src , size_t srcSize )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\estimateDStreamSize_fromFrame(src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1882](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1882)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b20cfa599edf96bd"></a>
## `ZSTD_findDecompressedSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\findDecompressedSize(src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1555](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1555) · [zstd.h:1576](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1576)


<a id="method-capi_aa79a7c76921c349"></a>
## `ZSTD_findFrameCompressedSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\findFrameCompressedSize(src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:216](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L216) · [zstd.h:227](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L227)


<a id="method-capi_0edae9e26573f9c2"></a>
## `ZSTD_flushStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Parameter of the source C declaration. |
| `output` | `ZSTD_outBuffer *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_flushStream ( ZSTD_CStream * zcs , ZSTD_outBuffer * output )
```

Equivalent to ZSTD_compressStream2(zcs, output, &emptyInput, ZSTD_e_flush).

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\flushStream(zcs := input_zcs; output := input_output)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:900](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L900) · [zstd.h:901](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L901)


<a id="method-capi_d0600b77263e088d"></a>
## `ZSTD_frameHeaderSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_frameHeaderSize ( const void * src , size_t srcSize )
```

srcSize must be large enough, aka >= ZSTD_FRAMEHEADERSIZE_PREFIX.

**Result:** : size of the Frame Header,
or an error code (if srcSize is too small)

**Call shape:**

```lm2
archive\zstd\frameHeaderSize(src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1594](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1594) · [zstd.h:1598](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1598)


<a id="method-capi_e3f5c3c6e141fcc6"></a>
## `ZSTD_freeCCtx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\freeCCtx(cctx := input_cctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:304](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L304) · [zstd.h:304](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L304) · [dictionary_compression.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L63)


<a id="method-capi_a988b594bb4a21c9"></a>
## `ZSTD_freeCCtxParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `params` | `ZSTD_CCtx_params *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_freeCCtxParams ( ZSTD_CCtx_params * params )
```

accept NULL pointer

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\freeCCtxParams(params := input_params)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2455](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2455) · [zstd.h:2455](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2455)


<a id="method-capi_b8f26b19fb621e5a"></a>
## `ZSTD_freeCDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `CDict` | `ZSTD_CDict *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\freeCDict(CDict := input_CDict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1037](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1037) · [zstd.h:1040](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1040) · [dictionary_compression.c:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_compression.c#L104)


<a id="method-capi_e48f3c63ea7fe5c7"></a>
## `ZSTD_freeCStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_freeCStream ( ZSTD_CStream * zcs )
```

accept NULL pointer

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\freeCStream(zcs := input_zcs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:810](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L810) · [zstd.h:810](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L810)


<a id="method-capi_9519bc16376e96aa"></a>
## `ZSTD_freeDCtx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\freeDCtx(dctx := input_dctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:327](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L327) · [zstd.h:327](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L327) · [dictionary_decompression.c:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L72)


<a id="method-capi_8194a25f0ec8d847"></a>
## `ZSTD_freeDDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ddict` | `ZSTD_DDict *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\freeDDict(ddict := input_ddict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1067](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1067) · [zstd.h:1070](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1070) · [dictionary_decompression.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L96)


<a id="method-capi_529d7b119ee8f933"></a>
## `ZSTD_freeDStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zds` | `ZSTD_DStream *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_freeDStream ( ZSTD_DStream * zds )
```

accept NULL pointer

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\freeDStream(zds := input_zds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:942](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L942) · [zstd.h:942](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L942)


<a id="method-capi_b625862812a3c2ab"></a>
## `ZSTD_freeThreadPool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pool` | `ZSTD_threadPool *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API void ZSTD_freeThreadPool ( ZSTD_threadPool * pool )
```

accept NULL pointer

**Native result:** `void`.

**Call shape:**

```lm2
archive\zstd\freeThreadPool(pool := input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1984) · [zstd.h:1984](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1984)


<a id="method-capi_90803b6c8419d2ee"></a>
## `ZSTD_generateSequences`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zc` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `outSeqs` | `ZSTD_Sequence *` | Parameter of the source C declaration. |
| `outSeqsCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "For debugging only, will be replaced by ZSTD_extractSequences()" ) ZSTDLIB_STATIC_API size_t ZSTD_generateSequences ( ZSTD_CCtx * zc , ZSTD_Sequence * outSeqs , size_t outSeqsCapacity , const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "For debugging only, will be replaced by ZSTD_extractSequences()" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:1695](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1695)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6d220f0cceac8118"></a>
## `ZSTD_getBlockSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `const ZSTD_CCtx *` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_getBlockSize ( const ZSTD_CCtx * cctx )
```

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:3283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3283)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3addaaba370fde2"></a>
## `ZSTD_getCParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `compressionLevel` | `int` | Parameter of the source C declaration. |
| `estimatedSrcSize` | `unsigned long long` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_compressionParameters ZSTD_getCParams ( int compressionLevel , unsigned long long estimatedSrcSize , size_t dictSize )
```

**Result:** ZSTD_compressionParameters structure for a selected compression level and estimated srcSize.
`estimatedSrcSize` value is optional, select 0 if not known

**Call shape:**

```lm2
archive\zstd\getCParams(compressionLevel := input_compressionLevel; estimatedSrcSize := input_estimatedSrcSize; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2017](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2017) · [zstd.h:2020](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2020)


<a id="method-capi_a30eb585b0e111be"></a>
## `ZSTD_getDecompressedSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "Replaced by ZSTD_getFrameContentSize" ) ZSTDLIB_API unsigned long long ZSTD_getDecompressedSize ( const void * src , size_t srcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "Replaced by ZSTD_getFrameContentSize" ) unsigned long long`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:214](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L214)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1a6f075cf11d4ffb"></a>
## `ZSTD_getDictID_fromCDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cdict` | `const ZSTD_CDict *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromCDict ( const ZSTD_CDict * cdict )
```

Requires v1.5.0+ Provides the dictID of the dictionary loaded into `cdict`. If @return == 0, the dictionary is not conformant to Zstandard specification, or empty. Non-conformant dictionaries can still be loaded, but as content-only dictionaries.

**Native result:** `unsigned`.

**Call shape:**

```lm2
archive\zstd\getDictID_fromCDict(cdict := input_cdict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1094](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1094) · [zstd.h:1098](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1098)


<a id="method-capi_6ae584679becb71d"></a>
## `ZSTD_getDictID_fromDDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ddict` | `const ZSTD_DDict *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\getDictID_fromDDict(ddict := input_ddict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1100) · [zstd.h:1104](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1104) · [dictionary_decompression.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L50)


<a id="method-capi_041813f41e26ad9d"></a>
## `ZSTD_getDictID_fromDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_API unsigned ZSTD_getDictID_fromDict ( const void * dict , size_t dictSize )
```

Requires v1.4.0+ Provides the dictID stored within dictionary. if @return == 0, the dictionary is not conformant with Zstandard specification. It can still be loaded, but as a content-only dictionary.

**Native result:** `unsigned`.

**Call shape:**

```lm2
archive\zstd\getDictID_fromDict(dict := input_dict; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1088](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1088) · [zstd.h:1092](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1092)


<a id="method-capi_c5e192fbf915632c"></a>
## `ZSTD_getDictID_fromFrame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\getDictID_fromFrame(src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1106](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1106) · [zstd.h:1116](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1116) · [dictionary_decompression.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/dictionary_decompression.c#L51)


<a id="method-capi_76814638b8f45501"></a>
## `ZSTD_getErrorCode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `functionResult` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_API ZSTD_ErrorCode ZSTD_getErrorCode ( size_t functionResult )
```

convert a result into an error code, which can be compared to error enum list

**Native result:** `ZSTD_ErrorCode`.

**Call shape:**

```lm2
archive\zstd\getErrorCode(functionResult := input_functionResult)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:282](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L282) · [zstd.h:282](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L282)


<a id="method-capi_44bbfeb8d8ce01cb"></a>
## `ZSTD_getErrorName`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_API const char * ZSTD_getErrorName ( size_t result )
```

< provides readable string from a function result

**Native result:** `const char *`.

**Call shape:**

```lm2
archive\zstd\getErrorName(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L283) · [zstd.h:283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L283)


<a id="method-capi_58f634ae736cf2c3"></a>
## `ZSTD_getErrorString`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `code` | `ZSTD_ErrorCode` | Parameter of the source C declaration. |

```c
ZSTDERRORLIB_API const char * ZSTD_getErrorString ( ZSTD_ErrorCode code )
```

< Same as ZSTD_getErrorName, but using a `ZSTD_ErrorCode` enum argument

**Native result:** `const char *`.

**Call shape:**

```lm2
archive\zstd\getErrorString(code := input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd_errors.h:100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd_errors.h#L100) · [zstd_errors.h:100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd_errors.h#L100)


<a id="method-capi_13af5c9a3b508a69"></a>
## `ZSTD_getFrameContentSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const void *` | Pointer to the beginning of a ZSTD encoded frame. |
| `srcSize` | `size_t` | Size of the buffer pointed to by `src.` It must be at least as large as the frame header. Any value greater than or equal to `ZSTD_frameHeaderSize_max` is sufficient. |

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

**Call shape:**

```lm2
archive\zstd\getFrameContentSize(src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:179](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L179) · [zstd.h:205](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L205) · [simple_decompression.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/simple_decompression.c#L26)


<a id="method-capi_a271e91beaeb99ec"></a>
## `ZSTD_getFrameHeader`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zfhPtr` | `ZSTD_FrameHeader *` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_getFrameHeader ( ZSTD_FrameHeader * zfhPtr , const void * src , size_t srcSize )
```

Requires v1.6.0+ decode Frame Header into `zfhPtr`, or requires larger `srcSize`.

**Result:** : 0 => header is complete, `zfhPtr` is correctly filled,
>0 => `srcSize` is too small, @return value is the wanted `srcSize` amount, `zfhPtr` is not filled,
or an error code, which can be tested using ZSTD_isError()

**Call shape:**

```lm2
archive\zstd\getFrameHeader(zfhPtr := input_zfhPtr; src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:244](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L244) · [zstd.h:249](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L249)


<a id="method-capi_2346f1c391c9ea22"></a>
## `ZSTD_getFrameHeader_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zfhPtr` | `ZSTD_FrameHeader *` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `format` | `ZSTD_format_e` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_getFrameHeader_advanced ( ZSTD_FrameHeader * zfhPtr , const void * src , size_t srcSize , ZSTD_format_e format )
```

same as ZSTD_getFrameHeader(), with added capability to select a format (like ZSTD_f_zstd1_magicless)

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\getFrameHeader_advanced(zfhPtr := input_zfhPtr; src := input_src; srcSize := input_srcSize; format := input_format)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1600](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1600) · [zstd.h:1603](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1603)


<a id="method-capi_87f801e8240409ad"></a>
## `ZSTD_getFrameProgression`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `const ZSTD_CCtx *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_frameProgression ZSTD_getFrameProgression ( const ZSTD_CCtx * cctx )
```

tells how much data has been ingested (read from input) consumed (input actually compressed) and produced (output) for current frame. Note : (ingested - consumed) is amount of input data buffered internally, not yet compressed. Aggregates progression inside active worker threads.

**Native result:** `ZSTD_frameProgression`.

**Call shape:**

```lm2
archive\zstd\getFrameProgression(cctx := input_cctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2818](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2818) · [zstd.h:2824](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2824)


<a id="method-capi_622bc55c200ead3e"></a>
## `ZSTD_getParams`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `compressionLevel` | `int` | Parameter of the source C declaration. |
| `estimatedSrcSize` | `unsigned long long` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_parameters ZSTD_getParams ( int compressionLevel , unsigned long long estimatedSrcSize , size_t dictSize )
```

same as ZSTD_getCParams(), but @return a full `ZSTD_parameters` object instead of sub-component `ZSTD_compressionParameters`. All fields of `ZSTD_frameParameters` are set to default : contentSize=1, checksum=0, noDictID=0

**Native result:** `ZSTD_parameters`.

**Call shape:**

```lm2
archive\zstd\getParams(compressionLevel := input_compressionLevel; estimatedSrcSize := input_estimatedSrcSize; dictSize := input_dictSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2022](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2022) · [zstd.h:2025](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2025)


<a id="method-capi_fe3cad5a76fe302e"></a>
## `ZSTD_initCStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\initCStream(zcs := input_zcs; compressionLevel := input_compressionLevel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:882](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L882) · [zstd.h:892](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L892)


<a id="method-capi_36ff9e540b219002"></a>
## `ZSTD_initCStream_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `params` | `ZSTD_parameters` | Parameter of the source C declaration. |
| `pledgedSrcSize` | `unsigned long long` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_advanced ( ZSTD_CStream * zcs , const void * dict , size_t dictSize , ZSTD_parameters params , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:2750](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2750)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e78c155bac5860e5"></a>
## `ZSTD_initCStream_srcSize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |
| `pledgedSrcSize` | `unsigned long long` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_srcSize ( ZSTD_CStream * zcs , int compressionLevel , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:2714](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2714)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d73c0b39a455dd4a"></a>
## `ZSTD_initCStream_usingCDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Parameter of the source C declaration. |
| `cdict` | `const ZSTD_CDict *` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingCDict ( ZSTD_CStream * zcs , const ZSTD_CDict * cdict )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:2765](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2765)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a2f606ed3fcaf549"></a>
## `ZSTD_initCStream_usingCDict_advanced`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Parameter of the source C declaration. |
| `cdict` | `const ZSTD_CDict *` | Parameter of the source C declaration. |
| `fParams` | `ZSTD_frameParameters` | Parameter of the source C declaration. |
| `pledgedSrcSize` | `unsigned long long` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingCDict_advanced ( ZSTD_CStream * zcs , const ZSTD_CDict * cdict , ZSTD_frameParameters fParams , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset and ZSTD_CCtx_refCDict, see zstd.h for detailed instructions" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:2781](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2781)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cc19338a9fd0065e"></a>
## `ZSTD_initCStream_usingDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `compressionLevel` | `int` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initCStream_usingDict ( ZSTD_CStream * zcs , const void * dict , size_t dictSize , int compressionLevel )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:2732](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2732)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4b578587d85d89db"></a>
## `ZSTD_initDStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zds` | `ZSTD_DStream *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_initDStream ( ZSTD_DStream * zds )
```

Initialize/reset DStream state for new decompression operation. Call before new decompression operation using same DStream.

Note : This function is redundant with the advanced API and equivalent to:
ZSTD_DCtx_reset(zds, ZSTD_reset_session_only);
ZSTD_DCtx_refDDict(zds, NULL);

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\initDStream(zds := input_zds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:946](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L946) · [zstd.h:954](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L954)


<a id="method-capi_db92c717ae962271"></a>
## `ZSTD_initDStream_usingDDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zds` | `ZSTD_DStream *` | Parameter of the source C declaration. |
| `ddict` | `const ZSTD_DDict *` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_refDDict, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initDStream_usingDDict ( ZSTD_DStream * zds , const ZSTD_DDict * ddict )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_refDDict, see zstd.h for detailed instructions" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:2864](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2864)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bf58228fbdd4a13d"></a>
## `ZSTD_initDStream_usingDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zds` | `ZSTD_DStream *` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_loadDictionary, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_initDStream_usingDict ( ZSTD_DStream * zds , const void * dict , size_t dictSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset + ZSTD_DCtx_loadDictionary, see zstd.h for detailed instructions" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:2853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2853)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b674299c1eca324c"></a>
## `ZSTD_initStaticCCtx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `workspace` | `void *` | The memory area to emplace the object into. |
| `workspaceSize` | `size_t` | Use ZSTD_estimate*Size() to determine |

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

**Call shape:**

```lm2
archive\zstd\initStaticCCtx(workspace := input_workspace; workspaceSize := input_workspaceSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1895](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1895) · [zstd.h:1919](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1919)


<a id="method-capi_fa5375ef900d0d39"></a>
## `ZSTD_initStaticCDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `workspace` | `void *` | Parameter of the source C declaration. |
| `workspaceSize` | `size_t` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Parameter of the source C declaration. |
| `dictContentType` | `ZSTD_dictContentType_e` | Parameter of the source C declaration. |
| `cParams` | `ZSTD_compressionParameters` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API const ZSTD_CDict * ZSTD_initStaticCDict ( void * workspace , size_t workspaceSize , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType , ZSTD_compressionParameters cParams )
```

**Native result:** `const ZSTD_CDict *`.

**Call shape:**

```lm2
archive\zstd\initStaticCDict(workspace := input_workspace; workspaceSize := input_workspaceSize; dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType; cParams := input_cParams)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1925](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1925)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bcd3b262c5c0ff73"></a>
## `ZSTD_initStaticCStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `workspace` | `void *` | Parameter of the source C declaration. |
| `workspaceSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_CStream * ZSTD_initStaticCStream ( void * workspace , size_t workspaceSize )
```

< same as ZSTD_initStaticCCtx()

**Native result:** `ZSTD_CStream *`.

**Call shape:**

```lm2
archive\zstd\initStaticCStream(workspace := input_workspace; workspaceSize := input_workspaceSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1920](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1920) · [zstd.h:1920](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1920)


<a id="method-capi_eb12b2fe87c7e12e"></a>
## `ZSTD_initStaticDCtx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `workspace` | `void *` | Parameter of the source C declaration. |
| `workspaceSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_DCtx * ZSTD_initStaticDCtx ( void * workspace , size_t workspaceSize )
```

**Native result:** `ZSTD_DCtx *`.

**Call shape:**

```lm2
archive\zstd\initStaticDCtx(workspace := input_workspace; workspaceSize := input_workspaceSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1922](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1922)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c4f5334b719e9e88"></a>
## `ZSTD_initStaticDDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `workspace` | `void *` | Parameter of the source C declaration. |
| `workspaceSize` | `size_t` | Parameter of the source C declaration. |
| `dict` | `const void *` | Parameter of the source C declaration. |
| `dictSize` | `size_t` | Parameter of the source C declaration. |
| `dictLoadMethod` | `ZSTD_dictLoadMethod_e` | Parameter of the source C declaration. |
| `dictContentType` | `ZSTD_dictContentType_e` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API const ZSTD_DDict * ZSTD_initStaticDDict ( void * workspace , size_t workspaceSize , const void * dict , size_t dictSize , ZSTD_dictLoadMethod_e dictLoadMethod , ZSTD_dictContentType_e dictContentType )
```

**Native result:** `const ZSTD_DDict *`.

**Call shape:**

```lm2
archive\zstd\initStaticDDict(workspace := input_workspace; workspaceSize := input_workspaceSize; dict := input_dict; dictSize := input_dictSize; dictLoadMethod := input_dictLoadMethod; dictContentType := input_dictContentType)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1932](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1932)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_956e2742c7fd5dd6"></a>
## `ZSTD_initStaticDStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `workspace` | `void *` | Parameter of the source C declaration. |
| `workspaceSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_DStream * ZSTD_initStaticDStream ( void * workspace , size_t workspaceSize )
```

< same as ZSTD_initStaticDCtx()

**Native result:** `ZSTD_DStream *`.

**Call shape:**

```lm2
archive\zstd\initStaticDStream(workspace := input_workspace; workspaceSize := input_workspaceSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1923](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1923) · [zstd.h:1923](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1923)


<a id="method-capi_357cc420a044f45f"></a>
## `ZSTD_insertBlock`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |
| `blockStart` | `const void *` | Parameter of the source C declaration. |
| `blockSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) ZSTDLIB_STATIC_API size_t ZSTD_insertBlock ( ZSTD_DCtx * dctx , const void * blockStart , size_t blockSize )
```

< insert uncompressed block into `dctx` history. Useful for multi-blocks decompression.

**Native result:** `ZSTD_DEPRECATED ( "The block API is deprecated in favor of the normal compression API. See docs." ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:3289](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3289) · [zstd.h:3289](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3289)


<a id="method-capi_b631dccf97cf6f6a"></a>
## `ZSTD_isDeterministicBuild`

### Arguments

No arguments.

```c
ZSTDLIB_API int ZSTD_isDeterministicBuild ( void )
```

Returns 1 if the library is built using standard compilation flags, and participates in determinism guarantees with other builds of the same version. If this function returns 0, it means the library was compiled with non-standard compilation flags that change the output of the compressor. This is mainly used for Zstd's determinism test suite, which is only run when this function returns 1.

**Native result:** `int`.

**Call shape:**

```lm2
archive\zstd\isDeterministicBuild()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:3226](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3226) · [zstd.h:3236](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3236)


<a id="method-capi_9dd75f33780541a0"></a>
## `ZSTD_isError`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `result` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\isError(result := input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:276](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L276) · [zstd.h:281](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L281) · [streaming_compression.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/zstd/examples/streaming_compression.c#L47)


<a id="method-capi_e42cdb55c836df41"></a>
## `ZSTD_isFrame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API unsigned ZSTD_isFrame ( const void * buffer , size_t size )
```

Tells if the content of `buffer` starts with a valid Frame Identifier. Note : Frame Identifier is 4 bytes. If `size < 4`, @return will always be 0. Note 2 : Legacy Frame Identifiers are considered valid only if Legacy Support is enabled. Note 3 : Skippable Frame Identifiers are considered valid.

**Native result:** `unsigned`.

**Call shape:**

```lm2
archive\zstd\isFrame(buffer := input_buffer; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2518](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2518) · [zstd.h:2523](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2523)


<a id="method-capi_9dad9af652a2116d"></a>
## `ZSTD_isSkippableFrame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API unsigned ZSTD_isSkippableFrame ( const void * buffer , size_t size )
```

Tells if the content of `buffer` starts with a valid Frame Identifier for a skippable frame.

**Native result:** `unsigned`.

**Call shape:**

```lm2
archive\zstd\isSkippableFrame(buffer := input_buffer; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1815](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1815) · [zstd.h:1818](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1818)


<a id="method-capi_4e215c2c331de2c6"></a>
## `ZSTD_maxCLevel`

### Arguments

No arguments.

```c
ZSTDLIB_API int ZSTD_maxCLevel ( void )
```

< maximum compression level available

**Native result:** `int`.

**Call shape:**

```lm2
archive\zstd\maxCLevel()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:285](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L285) · [zstd.h:285](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L285)


<a id="method-capi_78817dc0b704ec5a"></a>
## `ZSTD_mergeBlockDelimiters`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sequences` | `ZSTD_Sequence *` | Parameter of the source C declaration. |
| `seqsSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_mergeBlockDelimiters ( ZSTD_Sequence * sequences , size_t seqsSize )
```

Given an array of ZSTD_Sequence, remove all sequences that represent block delimiters/last literals by merging them into the literals of the next sequence.

As such, the final generated result has no explicit representation of block boundaries,
and the final last literals segment is not represented in the sequences.

The output of this function can be fed into ZSTD_compressSequences() with CCtx
setting of ZSTD_c_blockDelimiters as ZSTD_sf_noBlockDelimiters

**Result:** : number of sequences left after merging

**Call shape:**

```lm2
archive\zstd\mergeBlockDelimiters(sequences := input_sequences; seqsSize := input_seqsSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1699](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1699) · [zstd.h:1710](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1710)


<a id="method-capi_97ca6b7d954da259"></a>
## `ZSTD_minCLevel`

### Arguments

No arguments.

```c
ZSTDLIB_API int ZSTD_minCLevel ( void )
```

< minimum negative compression level allowed, requires v1.4.0+

**Native result:** `int`.

**Call shape:**

```lm2
archive\zstd\minCLevel()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:284](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L284) · [zstd.h:284](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L284)


<a id="method-capi_43befd72b02b80f0"></a>
## `ZSTD_nextInputType`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API ZSTD_nextInputType_e ZSTD_nextInputType ( ZSTD_DCtx * dctx )
```

**Native result:** `ZSTD_nextInputType_e`.

**Call shape:**

```lm2
archive\zstd\nextInputType(dctx := input_dctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:3222](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3222)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4704d1af4174d333"></a>
## `ZSTD_nextSrcSizeToDecompress`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `ZSTD_DCtx *` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_nextSrcSizeToDecompress ( ZSTD_DCtx * dctx )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\nextSrcSizeToDecompress(dctx := input_dctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:3210](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3210)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c2bf796aa3e0957d"></a>
## `ZSTD_readSkippableFrame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `magicVariant` | `unsigned *` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_readSkippableFrame ( void * dst , size_t dstCapacity , unsigned * magicVariant , const void * src , size_t srcSize )
```

Retrieves the content of a zstd skippable frame starting at @src, and writes it to @dst buffer.

The parameter @magicVariant will receive the magicVariant that was supplied when the frame was written,
i.e. magicNumber - ZSTD_MAGIC_SKIPPABLE_START.
This can be NULL if the caller is not interested in the magicVariant.

Returns an error if destination buffer is not large enough, or if the frame is not skippable.

**Result:** : number of bytes written or a ZSTD error.

**Call shape:**

```lm2
archive\zstd\readSkippableFrame(dst := input_dst; dstCapacity := input_dstCapacity; magicVariant := input_magicVariant; src := input_src; srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1800](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1800) · [zstd.h:1811](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1811)


<a id="method-capi_0204a01127fc15e3"></a>
## `ZSTD_registerSequenceProducer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |
| `sequenceProducerState` | `void *` | Parameter of the source C declaration. |
| `sequenceProducer` | `ZSTD_sequenceProducer_F` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\registerSequenceProducer(cctx := input_cctx; sequenceProducerState := input_sequenceProducerState; sequenceProducer := input_sequenceProducer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:3012](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3012) · [zstd.h:3032](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3032)


<a id="method-capi_29cc3122c194a213"></a>
## `ZSTD_resetCStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zcs` | `ZSTD_CStream *` | Parameter of the source C declaration. |
| `pledgedSrcSize` | `unsigned long long` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_resetCStream ( ZSTD_CStream * zcs , unsigned long long pledgedSrcSize )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_CCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:2806](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2806)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8a854b1a8d75c682"></a>
## `ZSTD_resetDStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zds` | `ZSTD_DStream *` | Parameter of the source C declaration. |

```c
ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset, see zstd.h for detailed instructions" ) ZSTDLIB_STATIC_API size_t ZSTD_resetDStream ( ZSTD_DStream * zds )
```

**Native result:** `ZSTD_DEPRECATED ( "use ZSTD_DCtx_reset, see zstd.h for detailed instructions" ) size_t`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [zstd.h:2874](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2874)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7dbefc9b47df67de"></a>
## `ZSTD_sequenceBound`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `srcSize` | `size_t` | Parameter of the source C declaration. |

```c
ZSTDLIB_STATIC_API size_t ZSTD_sequenceBound ( size_t srcSize )
```

`srcSize` : size of the input buffer

**Result:** : upper-bound for the number of sequences that can be generated
from a buffer of srcSize bytes

note : returns number of sequences - to get bytes, multiply by sizeof(ZSTD_Sequence).

**Call shape:**

```lm2
archive\zstd\sequenceBound(srcSize := input_srcSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1656](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1656) · [zstd.h:1663](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1663)


<a id="method-capi_94accdbfaea32920"></a>
## `ZSTD_sizeof_CCtx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `const ZSTD_CCtx *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_sizeof_CCtx ( const ZSTD_CCtx * cctx )
```

ZSTD_sizeof_*() : Requires v1.4.0+ These functions give the _current_ memory usage of selected object. Note that object memory usage can evolve (increase or decrease) over time.

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\sizeof_CCtx(cctx := input_cctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1303](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1303) · [zstd.h:1306](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1306)


<a id="method-capi_8fe3f13389cb8466"></a>
## `ZSTD_sizeof_CDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cdict` | `const ZSTD_CDict *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_sizeof_CDict ( const ZSTD_CDict * cdict )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\sizeof_CDict(cdict := input_cdict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1310](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1310)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ca2a92c5df8c382a"></a>
## `ZSTD_sizeof_CStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zcs` | `const ZSTD_CStream *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_sizeof_CStream ( const ZSTD_CStream * zcs )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\sizeof_CStream(zcs := input_zcs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1308](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1308)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0831aef15fc5b10a"></a>
## `ZSTD_sizeof_DCtx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dctx` | `const ZSTD_DCtx *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_sizeof_DCtx ( const ZSTD_DCtx * dctx )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\sizeof_DCtx(dctx := input_dctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1307](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1307)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_072bdc2ab5be510c"></a>
## `ZSTD_sizeof_DDict`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ddict` | `const ZSTD_DDict *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_sizeof_DDict ( const ZSTD_DDict * ddict )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\sizeof_DDict(ddict := input_ddict)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1311](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1311)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df7c54bc0fbf57d6"></a>
## `ZSTD_sizeof_DStream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `zds` | `const ZSTD_DStream *` | Parameter of the source C declaration. |

```c
ZSTDLIB_API size_t ZSTD_sizeof_DStream ( const ZSTD_DStream * zds )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
archive\zstd\sizeof_DStream(zds := input_zds)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1309](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1309)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4838977939ca9de9"></a>
## `ZSTD_toFlushNow`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `cctx` | `ZSTD_CCtx *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\toFlushNow(cctx := input_cctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:2826](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2826) · [zstd.h:2839](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2839)


<a id="method-capi_4ff949c990ba23b6"></a>
## `ZSTD_versionNumber`

### Arguments

No arguments.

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

**Call shape:**

```lm2
archive\zstd\versionNumber()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:117](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L117) · [zstd.h:119](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L119)


<a id="method-capi_fb3d37ab8d5de945"></a>
## `ZSTD_versionString`

### Arguments

No arguments.

```c
ZSTDLIB_API const char * ZSTD_versionString ( void )
```

Return runtime library version, like "1.4.5". Requires v1.3.0+.

**Native result:** `const char *`.

**Call shape:**

```lm2
archive\zstd\versionString()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [zstd.h:126](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L126) · [zstd.h:128](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L128)


<a id="method-capi_8e7ef085db6d9595"></a>
## `ZSTD_writeSkippableFrame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `void *` | Parameter of the source C declaration. |
| `dstCapacity` | `size_t` | Parameter of the source C declaration. |
| `src` | `const void *` | Parameter of the source C declaration. |
| `srcSize` | `size_t` | Parameter of the source C declaration. |
| `magicVariant` | `unsigned` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
archive\zstd\writeSkippableFrame(dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; magicVariant := input_magicVariant)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [zstd.h:1783](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1783) · [zstd.h:1796](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1796)
