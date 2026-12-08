# Dictionaries and stream options

Dictionaries and stream options — the LZ4, LZMA SDK, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3208) | LZMA/LZMA2 coding, archive primitives and checksums. |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L13589) | Fast lossless compression with one-shot and streaming contexts. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12007) | DEFLATE/zlib compression with checksums and streaming state. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lm2) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L958) | Fast lossless block compression. |

<a id="purpose-dictionaries"></a>
## Dictionaries and stream options

Prepare a dictionary for the chosen format, then pass it to the encoder or decoder. Frame options, compression level and context are separate settings; check results using that family's error convention.

### Dictionary training and identification

| Arguments | Purpose and use |
| --- | --- |
| `samplesBuffer`, `samplesSizes`, `nbSamples` | Training samples are concatenated in `samplesBuffer`. `samplesSizes` stores each sample’s byte length; `nbSamples` is the sample count. |
| `dictBuffer`, `dictBufferCapacity` | In `trainFromBuffer*`, the buffer receives the trained dictionary and capacity is in bytes. In `getDictID`/`getDictHeaderSize`, the same parameter instead denotes an existing input dictionary. |
| `dstDictBuffer`, `maxDictSize`, `dictContent`, `dictContentSize` | `finalizeDictionary` reads prepared `dictContent` bytes and writes a finished dictionary to `dstDictBuffer`. Content size and output capacity are bytes; `addEntropyTablesFromBuffer` extends the dictionary in `dictBuffer` itself. |
| `parameters` | Settings for the selected training algorithm. `optimizeTrainFromBuffer*` takes a mutable structure and also writes the selected settings back to it. |
| `dict`, `dictSize`, `cdict`, `ddict` | An ID query reads dictionary bytes from `dict`/`dictBuffer` with `dictSize`, or reads a prepared `cdict`/`ddict` object. |
| `src`, `srcSize`, `errorCode` | `src` and `srcSize` supply a frame and its available bytes for reading the dictionary ID. `errorCode` is a returned result to check with `ZDICT_isError` or convert to an error message. |

- [`archive\ZDICT_addEntropyTablesFromBuffer`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_cef05ddcb09d3baa)

  **Call form `ZDICT_addEntropyTablesFromBuffer`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:53853](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53853)

  Source: [zdict.h:474](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_cef05ddcb09d3baa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_addEntropyTablesFromBuffer](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L474)

- [`archive\ZDICT_finalizeDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15706)

  Given a custom content as a basis for dictionary, and a set of samples, finalize dictionary by adding headers and statistics according to the zstd dictionary format.

  **Call shape [`ZDICT_finalizeDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15706):**

  ```lm2
  archive\zstd\ZDICT_finalizeDictionary(input_dstDictBuffer input_maxDictSize input_dictContent input_dictContentSize input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:53586](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53586)

  Source: [zdict.h:227](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L227) · [zdict.h:262](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b18c051e098d0327).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_finalizeDictionary](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L262)

- [`archive\ZDICT_getDictHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14214)

  returns dict header size; returns a ZSTD error code on failure

  **Call shape [`ZDICT_getDictHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14214):**

  ```lm2
  archive\zstd\ZDICT_getDictHeaderSize(input_dictBuffer input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:52833](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52833)

  Source: [zdict.h:270](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6db03808d7ca41c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_getDictHeaderSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L270)

- [`archive\ZDICT_getDictID`](../../docs/core_catalog/bindings/archive.lm2#L14226)

  < extracts dictID; @return zero if error (not a valid dictionary)

  **Call shape [`ZDICT_getDictID`](../../docs/core_catalog/bindings/archive.lm2#L14226):**

  ```lm2
  archive\zstd\ZDICT_getDictID(input_dictBuffer input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:52826](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52826)

  Source: [zdict.h:269](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L269)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_04d3c199196dab74).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_getDictID](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L269)

- [`archive\ZDICT_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16232)

  **Call shape [`ZDICT_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16232):**

  ```lm2
  archive\zstd\ZDICT_getErrorName(input_errorCode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:52824](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52824)

  Source: [zdict.h:272](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9a6a17c6da99e008).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_getErrorName](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L272)

- [`archive\ZDICT_isError`](../../docs/core_catalog/bindings/archive.lm2#L16241)

  **Call shape [`ZDICT_isError`](../../docs/core_catalog/bindings/archive.lm2#L16241):**

  ```lm2
  archive\zstd\ZDICT_isError(input_errorCode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:52822](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52822)

  Source: [zdict.h:271](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b3a9cb40516483b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_isError](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L271)

- [`archive\ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15590)

  The same requirements as above hold for all the parameters except `parameters`. This function tries many parameter combinations and picks the best parameters. `*parameters` is filled with the best parameters found, dictionary constructed with those parameters is stored in `dictBuffer`.

  **Call shape [`ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15590):**

  ```lm2
  archive\zstd\ZDICT_optimizeTrainFromBuffer_cover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:49839](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-49839)

  Source: [zdict.h:357](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L357) · [zdict.h:374](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_94bd8f06bee54e81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_optimizeTrainFromBuffer_cover](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L374)

- [`archive\ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15614)

  The same requirements as above hold for all the parameters except `parameters`. This function tries many parameter combinations (specifically, k and d combinations) and picks the best parameters. `*parameters` is filled with the best parameters found, dictionary constructed with those parameters is stored in `dictBuffer`. All of the parameters d, k, steps, f, and accel are optional. If d is non-zero then we don't check multiple values of d, otherwise we check d = {6, 8}. if steps is zero it defaults to its default value. If k is non-zero then we don't check multiple values of k, otherwise we check steps values in [50, 2000]. If f is zero, default value of 20 is used. If accel is zero, default value of 1 is used.

  **Call shape [`ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15614):**

  ```lm2
  archive\zstd\ZDICT_optimizeTrainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:52573](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52573)

  Source: [zdict.h:400](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L400) · [zdict.h:418](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a95b7bf003875787).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_optimizeTrainFromBuffer_fastCover](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L418)

- [`archive\ZDICT_trainFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L15497)

  Train a dictionary from an array of samples. Redirect towards ZDICT_optimizeTrainFromBuffer_fastCover() single-threaded, with d=8, steps=4, f=20, and accel=1. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`.

  **Call shape [`ZDICT_trainFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L15497):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:53835](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53835)

  Source: [zdict.h:190](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L190) · [zdict.h:210](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6b3f975322b406cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_trainFromBuffer](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L210)

- [`archive\ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15520)

  Train a dictionary from an array of samples using the COVER algorithm. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`.

  **Call shape [`ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15520):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer_cover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:49452](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-49452)

  Source: [zdict.h:338](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L338) · [zdict.h:352](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_ea0c70926df0a9f3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_trainFromBuffer_cover](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L352)

- [`archive\ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15543)

  Train a dictionary from an array of samples using a modified version of COVER algorithm. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. d and k are required. All other parameters are optional, will use default values if not provided The resulting dictionary will be saved into `dictBuffer`.

  **Call shape [`ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15543):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:52505](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52505)

  Source: [zdict.h:379](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L379) · [zdict.h:395](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_adcd988bc86cb263).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_trainFromBuffer_fastCover](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L395)

- [`archive\ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/bindings/archive.lm2#L15567)

  Train a dictionary from an array of samples. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`. `parameters` is optional and can be provided with values set to 0 to mean "default".

  **Call shape [`ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/bindings/archive.lm2#L15567):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer_legacy(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:53812](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53812)

  Source: [zdict.h:428](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L428) · [zdict.h:443](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6252951d0241d27c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZDICT_trainFromBuffer_legacy](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zdict.h#L443)

- [`archive\getDictID_fromCDict`](../../docs/core_catalog/bindings/archive.lm2#L16170)

  Requires v1.5.0+ Provides the dictID of the dictionary loaded into `cdict`. If @return == 0, the dictionary is not conformant to Zstandard specification, or empty. Non-conformant dictionaries can still be loaded, but as content-only dictionaries.

  **Call shape [`ZSTD_getDictID_fromCDict`](../../docs/core_catalog/bindings/archive.lm2#L16170):**

  ```lm2
  archive\zstd\getDictID_fromCDict(input_cdict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29406](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29406)

  Source: [zstd.h:1094](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1094) · [zstd.h:1098](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1098)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_1a6f075cf11d4ffb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getDictID_fromCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1098)

- [`archive\getDictID_fromDDict`](../../docs/core_catalog/bindings/archive.lm2#L16212)

  Requires v1.4.0+ Provides the dictID of the dictionary loaded into `ddict`. If @return == 0, the dictionary is not conformant to Zstandard specification, or empty. Non-conformant dictionaries can still be loaded, but as content-only dictionaries.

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

  **Call shape [`ZSTD_getDictID_fromDDict`](../../docs/core_catalog/bindings/archive.lm2#L16212):**

  ```lm2
  archive\zstd\getDictID_fromDDict(input_ddict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43048](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43048)

  Source: [zstd.h:1100](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1100) · [zstd.h:1104](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1104)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6ae584679becb71d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getDictID_fromDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1104)

- [`archive\getDictID_fromDict`](../../docs/core_catalog/bindings/archive.lm2#L14239)

  Requires v1.4.0+ Provides the dictID stored within dictionary. if @return == 0, the dictionary is not conformant with Zstandard specification. It can still be loaded, but as a content-only dictionary.

  **Call shape [`ZSTD_getDictID_fromDict`](../../docs/core_catalog/bindings/archive.lm2#L14239):**

  ```lm2
  archive\zstd\getDictID_fromDict(input_dict input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:44819](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44819)

  Source: [zstd.h:1088](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1088) · [zstd.h:1092](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1092)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_041813f41e26ad9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getDictID_fromDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1092)

- [`archive\getDictID_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14296)

  Requires v1.4.0+ Provides the dictID required to decompressed the frame stored within `src`. If @return == 0, the dictID could not be decoded. This could for one of the following reasons : - The frame does not require a dictionary to be decoded (most common case). - The frame was built with dictID intentionally removed. Whatever dictionary is necessary is a hidden piece of information. Note : this use case also happens when using a non-conformant dictionary. - `srcSize` is too small, and as a result, the frame header could not be decoded (only possible if `srcSize < ZSTD_FRAMEHEADERSIZE_MAX`). - This is not a Zstandard frame. When identifying the exact failure cause, it's possible to use ZSTD_getFrameHeader(), which will provide a more precise error code.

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

  **Call shape [`ZSTD_getDictID_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14296):**

  ```lm2
  archive\zstd\getDictID_fromFrame(input_src input_srcSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:44839](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44839)

  Source: [zstd.h:1106](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1106) · [zstd.h:1116](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1116)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c5e192fbf915632c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getDictID_fromFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1116)

### Preparing and attaching dictionaries

| Arguments | Meaning and use |
| --- | --- |
| `cctx`, `dctx`, `cdict`, `ddict`, `streamPtr`, `zcs`, `streamHCPtr`, `zds` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dictSize`, `dict`, `dictBuffer`, `dictionary` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `customMem` | Allocators, a progress handler or a data-transfer callback. Supply callback state together with its handler. |
| `dictLoadMethod`, `dictContentType`, `workspace`, `workspaceSize`, `safeBuffer`, `maxDictSize` | The load mode distinguishes copying from referencing; content type distinguishes a prepared dictionary from raw bytes. workspace and safeBuffer supply explicitly sized storage. |

- [`archive\LZ4F_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L1616)

  stable since v1.10 When compressing multiple messages / blocks using the same dictionary, it's recommended to initialize it just once. LZ4_createCDict() will create a digested dictionary, ready to start future compression operations without startup delay. LZ4_CDict can be created once and shared by multiple threads concurrently, since its usage is read-only. can be released after LZ4_CDict creation, since its content is copied within CDict.

  **Result:** : digested dictionary for compression, or NULL if failed

  **Call shape [`LZ4F_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L1616):**

  ```lm2
  archive\lz4\LZ4F_createCDict(input_dictBuffer input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4frame.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-742)

  Source: [lz4frame.c:736](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L736) · [lz4frame.h:703](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L703)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_3f7c1ab22daa31ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_createCDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L708)

- [`archive\LZ4F_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1374)

  -*************************************************** Dictionary compression ***************************************************

  **Call shape [`LZ4F_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1374):**

  ```lm2
  archive\lz4\LZ4F_createCDict_advanced(input_customMem input_dictBuffer input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4frame.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-699)

  Source: [lz4frame.c:694](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L694) · [lz4frame.h:900](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L900)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2189444d6c02c9db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_createCDict_advanced](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L900)

- [`archive\LZ4F_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L2800)

  **Call shape [`LZ4F_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L2800):**

  ```lm2
  archive\lz4\LZ4F_freeCDict(input_CDict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4frame.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-748)

  Source: [lz4frame.h:709](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L709)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_87a1ab23603124d8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_freeCDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L709)

- [`archive\attach_HC_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2166)

  stable since v1.10.0 This API allows for the efficient re-use of a static dictionary many times.

  **Call shape [`LZ4_attach_HC_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2166):**

  ```lm2
  archive\lz4\attach_HC_dictionary(input_working_stream input_dictionary_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4hc.c:1763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1763)

  Source: [lz4hc.h:191](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L191) · [lz4hc.h:216](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_827d28a166c98c79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\attach_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2259)

  stable since v1.10.0

  **Call shape [`LZ4_attach_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2259):**

  ```lm2
  archive\lz4\attach_dictionary(input_workingStream input_dictionaryStream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1790)

  Source: [lz4.h:391](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L391) · [lz4.h:424](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L424)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_dffbd32229c9d603).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_attach_dictionary](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L424)

- [`archive\loadDict`](../../docs/core_catalog/bindings/archive.lm2#L2185)

  Use this function to reference a static dictionary into LZ4_stream_t. The dictionary must remain available during compression. LZ4_loadDict() triggers a reset, so any previous data will be forgotten. The same dictionary will have to be loaded on decompression side for successful decoding. Dictionary are useful for better compression of small data (KB range). While LZ4 itself accepts any input as dictionary, dictionary efficiency is also a topic. When in doubt, employ the Zstandard's Dictionary Builder. Loading a size of 0 is allowed, and is the same as reset.

  **Result:** : loaded dictionary size, in bytes (note: only the last 64 KB are loaded)

  **Call shape [`LZ4_loadDict`](../../docs/core_catalog/bindings/archive.lm2#L2185):**

  ```lm2
  archive\lz4\loadDict(input_streamPtr input_dictionary input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4.c:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1780)

  Source: [lz4.h:369](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L369) · [lz4.h:380](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_b474b88fc128f4f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_loadDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L380)

- [`archive\loadDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2055)

  LZ4_streamHCPtr is presumed properly initialized

  **Call shape [`LZ4_loadDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2055):**

  ```lm2
  archive\lz4\loadDictHC(input_streamHCPtr input_dictionary input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4hc.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1732)

  Source: [lz4hc.c:1730](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1730) · [lz4hc.h:161](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_b136e0761dcffdad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\loadDictSlow`](../../docs/core_catalog/bindings/archive.lm2#L2196)

  v1.10.0+ Same as LZ4_loadDict(), but uses a bit more cpu to reference the dictionary content more thoroughly. This is expected to slightly improve compression ratio. The extra-cpu cost is likely worth it if the dictionary is re-used across multiple sessions.

  **Result:** : loaded dictionary size, in bytes (note: only the last 64 KB are loaded)

  **Call shape [`LZ4_loadDictSlow`](../../docs/core_catalog/bindings/archive.lm2#L2196):**

  ```lm2
  archive\lz4\loadDictSlow(input_streamPtr input_dictionary input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1785)

  Source: [lz4.h:382](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L382) · [lz4.h:389](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_21664c960e7bcfe3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_loadDictSlow](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L389)

- [`archive\saveDict`](../../docs/core_catalog/bindings/archive.lm2#L2247)

  If last 64KB data cannot be guaranteed to remain available at its current memory location, save it into a safer place (char* safeBuffer). This is schematically equivalent to a memcpy() followed by LZ4_loadDict(), but is much faster, because LZ4_saveDict() doesn't need to rebuild tables.

  **Result:** : saved dictionary size in bytes (necessarily <= maxDictSize), or 0 if error.

  : saved dictionary size in bytes (necessarily <= dictSize), or 0 if error.

  **Call shape [`LZ4_saveDict`](../../docs/core_catalog/bindings/archive.lm2#L2247):**

  ```lm2
  archive\lz4\saveDict(input_streamPtr input_safeBuffer input_maxDictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1965)

  Source: [lz4.c:1958](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L1958) · [lz4.h:452](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L452)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_245644ee0e8808fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4_saveDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L459)

- [`archive\saveDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2154)

  save history content (up to 64 KB) into a user-provided buffer @param safeBuffer.

  **Result:** value is the size of dictionary effectively saved (<= MIN(maxDictSize, 64 KB)).
  This function is always successful, and expects its arguments to be valid.
  To this end, let's remind that (NULL,0) is valid,
  but (NULL,!0) is not, and will result in a segfault (or assert() depending on compilation mode).

  **Call shape [`LZ4_saveDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2154):**

  ```lm2
  archive\lz4\saveDictHC(input_streamHCPtr input_safeBuffer input_maxDictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4hc.c:1856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1856)

  Source: [lz4hc.c:1851](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.c#L1851) · [lz4hc.h:181](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_6a54d0b127fd9d33).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\CCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14570)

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

  **Call shape [`ZSTD_CCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14570):**

  ```lm2
  archive\zstd\CCtx_loadDictionary(input_cctx input_dict input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24911](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24911)

  Source: [zstd.h:1131](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1131) · [zstd.h:1153](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1153)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_3f17413822328e60).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_loadDictionary](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1153)

- [`archive\CCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14642)

  Requires v1.6.0+ Same as ZSTD_CCtx_loadDictionary(), but gives finer control over how to load the dictionary (by copy ? by reference ?) and how to interpret it (automatic ? force raw mode ? full mode only ?)

  **Call shape [`ZSTD_CCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14642):**

  ```lm2
  archive\zstd\CCtx_loadDictionary_advanced(input_cctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24873](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24873)

  Source: [zstd.h:1166](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1166) · [zstd.h:1170](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1170)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_607374ecf6587de3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_loadDictionary_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1170)

- [`archive\CCtx_refCDict`](../../docs/core_catalog/bindings/archive.lm2#L14970)

  Requires v1.4.0+ Reference a prepared dictionary, to be used for all future compressed frames. Note that compression parameters are enforced from within CDict, and supersede any compression parameter previously set within CCtx. The parameters ignored are labelled as "superseded-by-cdict" in the ZSTD_cParameter enum docs. The ignored parameters will be used again if the CCtx is returned to no-dictionary mode. The dictionary will remain valid for future compressed frames using same CCtx.

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
  Special : Referencing a NULL CDict means "return to no-dictionary mode".
  Note 1 : Currently, only one dictionary can be managed.
  Referencing a new dictionary effectively "discards" any previous one.
  Note 2 : CDict is just referenced, its lifetime must outlive its usage within CCtx.

  **Call shape [`ZSTD_CCtx_refCDict`](../../docs/core_catalog/bindings/archive.lm2#L14970):**

  ```lm2
  archive\zstd\CCtx_refCDict(input_cctx input_cdict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24918](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24918)

  Source: [zstd.h:1172](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1172) · [zstd.h:1184](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1184)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_62bb525677bb6a1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_refCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1184)

- [`archive\DCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15116)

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

  **Call shape [`ZSTD_DCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15116):**

  ```lm2
  archive\zstd\DCtx_loadDictionary(input_dctx input_dict input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:44918](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44918)

  Source: [zstd.h:1208](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1208) · [zstd.h:1225](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1225)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_cc837f674d445e3a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_loadDictionary](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1225)

- [`archive\DCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15197)

  Requires v1.6.0+ Same as ZSTD_DCtx_loadDictionary(), but gives direct control over how to load the dictionary (by copy ? by reference ?) and how to interpret it (automatic ? force raw mode ? full mode only ?).

  **Call shape [`ZSTD_DCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15197):**

  ```lm2
  archive\zstd\DCtx_loadDictionary_advanced(input_dctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:44894](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44894)

  Source: [zstd.h:1227](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1227) · [zstd.h:1232](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1232)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_7ce5520a8506281b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_loadDictionary_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1232)

- [`archive\DCtx_refDDict`](../../docs/core_catalog/bindings/archive.lm2#L15319)

  Requires v1.4.0+ Reference a prepared dictionary, to be used to decompress next frames. In single-DDict mode, the dictionary remains active for decompression of future frames using the same DCtx.

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
  Special: referencing a NULL DDict means "return to no-dictionary mode".
  Note 2 : DDict is just referenced, its lifetime must outlive its usage from DCtx.

  **Call shape [`ZSTD_DCtx_refDDict`](../../docs/core_catalog/bindings/archive.lm2#L15319):**

  ```lm2
  archive\zstd\DCtx_refDDict(input_dctx input_ddict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:44978](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44978)

  Source: [zstd.h:1234](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1234) · [zstd.h:1258](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1258)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_32a0586a4f99cba0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_refDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1258)

- [`archive\createCDict`](../../docs/core_catalog/bindings/archive.lm2#L14424)

  When compressing multiple messages or blocks using the same dictionary, it's recommended to digest the dictionary only once, since it's a costly operation. ZSTD_createCDict() will create a state from digesting a dictionary. The resulting state can be used for future compression operations with very limited startup cost. ZSTD_CDict can be created once and shared by multiple threads concurrently, since its usage is read-only. can be released after ZSTD_CDict creation, because its content is copied within CDict. Note 1 : Consider experimental function `ZSTD_createCDict_byReference()` if you prefer to not duplicate @dictBuffer content. Note 2 : A ZSTD_CDict can be created from an empty @dictBuffer, in which case the only thing that it transports is the @compressionLevel. This can be useful in a pipeline featuring ZSTD_compress_usingCDict() exclusively, expecting a ZSTD_CDict parameter with any data, including those without a known dictionary.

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

  **Call shape [`ZSTD_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L14424):**

  ```lm2
  archive\zstd\createCDict(input_dictBuffer input_dictSize input_compressionLevel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29307](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29307)

  Source: [zstd.h:1022](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1022) · [zstd.h:1034](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1034)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_06471215fc1afac5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1034)

- [`archive\createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14388)

  **Call shape [`ZSTD_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14388):**

  ```lm2
  archive\zstd\createCDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams input_customMem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29215](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29215)

  Source: [zstd.h:1965](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1965)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b6bcc1abbb1b473e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCDict_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1965)

- [`archive\createCDict_advanced2`](../../docs/core_catalog/bindings/archive.lm2#L14368)

  This API is temporary and is expected to change or disappear in the future!

  **Call shape [`ZSTD_createCDict_advanced2`](../../docs/core_catalog/bindings/archive.lm2#L14368):**

  ```lm2
  archive\zstd\createCDict_advanced2(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cctxParams input_customMem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29292](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29292)

  Source: [zstd.h:1988](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1988) · [zstd.h:1991](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1991)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5af12ec3d6fa4b3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCDict_advanced2](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1991)

- [`archive\createDDict`](../../docs/core_catalog/bindings/archive.lm2#L14193)

  Create a digested dictionary, ready to start decompression operation without startup delay. dictBuffer can be released after DDict creation, as its content is copied inside DDict.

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

  **Call shape [`ZSTD_createDDict`](../../docs/core_catalog/bindings/archive.lm2#L14193):**

  ```lm2
  archive\zstd\createDDict(input_dictBuffer input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:42976](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42976)

  Source: [zstd.h:1055](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1055) · [zstd.h:1058](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1058)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6a8ab66afd95b092).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1058)

- [`archive\createDDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14406)

  **Call shape [`ZSTD_createDDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14406):**

  ```lm2
  archive\zstd\createDDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_customMem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:42960](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42960)

  Source: [zstd.h:1998](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1998)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d7e3c880dff31b96).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDDict_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1998)

- [`archive\estimateCDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15846)

  ZSTD_estimate?DictSize() : ZSTD_estimateCDictSize() will bet that src size is relatively "small", and content is copied, like ZSTD_createCDict(). ZSTD_estimateCDictSize_advanced() makes it possible to control compression parameters precisely, like ZSTD_createCDict_advanced(). These estimates return an error code if dictSize is too large. Check the result with ZSTD_isError(). Note : dictionaries created by reference (`ZSTD_dlm_byRef`) are logically smaller.

  **Call shape [`ZSTD_estimateCDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15846):**

  ```lm2
  archive\zstd\estimateCDictSize(input_dictSize input_compressionLevel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29109](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29109)

  Source: [zstd.h:1884](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1884) · [zstd.h:1891](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1891)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_7b98909dc81e2d4a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCDictSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1891)

- [`archive\estimateCDictSize_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15818)

  **Call shape [`ZSTD_estimateCDictSize_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15818):**

  ```lm2
  archive\zstd\estimateCDictSize_advanced(input_dictSize input_cParams input_dictLoadMethod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29096](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29096)

  Source: [zstd.h:1892](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1892)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5af7d6123f171e3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCDictSize_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1892)

- [`archive\estimateDDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15830)

  **Call shape [`ZSTD_estimateDDictSize`](../../docs/core_catalog/bindings/archive.lm2#L15830):**

  ```lm2
  archive\zstd\estimateDDictSize(input_dictSize input_dictLoadMethod)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43030](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43030)

  Source: [zstd.h:1893](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1893)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e774c65661fac9f3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateDDictSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1893)

- [`archive\freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L16025)

  Function frees memory allocated by ZSTD_createCDict(). If a NULL pointer is passed, no operation is performed.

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

  **Call shape [`ZSTD_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L16025):**

  ```lm2
  archive\zstd\freeCDict(input_CDict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29329](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29329)

  Source: [zstd.h:1037](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1037) · [zstd.h:1040](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1040)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b8f26b19fb621e5a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1040)

- [`archive\freeDDict`](../../docs/core_catalog/bindings/archive.lm2#L16081)

  Function frees memory allocated with ZSTD_createDDict() If a NULL pointer is passed, no operation is performed.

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

  **Call shape [`ZSTD_freeDDict`](../../docs/core_catalog/bindings/archive.lm2#L16081):**

  ```lm2
  archive\zstd\freeDDict(input_ddict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43017](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43017)

  Source: [zstd.h:1067](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1067) · [zstd.h:1070](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1070)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8194a25f0ec8d847).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1070)

- [`archive\initCStream_usingCDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d73c0b39a455dd4a)

  **Call form `ZSTD_initCStream_usingCDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29614](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29614)

  Source: [zstd.h:2765](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2765)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d73c0b39a455dd4a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initCStream_usingCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2765)

- [`archive\initCStream_usingCDict_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a2f606ed3fcaf549)

  **Call form `ZSTD_initCStream_usingCDict_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29600](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29600)

  Source: [zstd.h:2781](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2781)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a2f606ed3fcaf549).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initCStream_usingCDict_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2781)

- [`archive\initCStream_usingDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_cc19338a9fd0065e)

  **Call form `ZSTD_initCStream_usingDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29645](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29645)

  Source: [zstd.h:2732](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2732)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_cc19338a9fd0065e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initCStream_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2732)

- [`archive\initDStream_usingDDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_db92c717ae962271)

  **Call form `ZSTD_initDStream_usingDDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:44959](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44959)

  Source: [zstd.h:2864](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2864)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_db92c717ae962271).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initDStream_usingDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2864)

- [`archive\initDStream_usingDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bf58228fbdd4a13d)

  **Call form `ZSTD_initDStream_usingDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:44939](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44939)

  Source: [zstd.h:2853](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2853)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bf58228fbdd4a13d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initDStream_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2853)

- [`archive\initStaticCDict`](../../docs/core_catalog/bindings/archive.lm2#L15660)

  **Call shape [`ZSTD_initStaticCDict`](../../docs/core_catalog/bindings/archive.lm2#L15660):**

  ```lm2
  archive\zstd\initStaticCDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29355](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29355)

  Source: [zstd.h:1925](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1925) · [zstd.c:29349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L29349)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_fa5375ef900d0d39).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initStaticCDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1925)

- [`archive\initStaticDDict`](../../docs/core_catalog/bindings/archive.lm2#L15680)

  **Call shape [`ZSTD_initStaticDDict`](../../docs/core_catalog/bindings/archive.lm2#L15680):**

  ```lm2
  archive\zstd\initStaticDDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:42993](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42993)

  Source: [zstd.h:1932](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1932)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c4f5334b719e9e88).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_initStaticDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1932)

- [`archive\sizeof_CDict`](../../docs/core_catalog/bindings/archive.lm2#L16158)

  **Call shape [`ZSTD_sizeof_CDict`](../../docs/core_catalog/bindings/archive.lm2#L16158):**

  ```lm2
  archive\zstd\sizeof_CDict(input_cdict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29115](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29115)

  Source: [zstd.h:1310](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1310)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8fe3f13389cb8466).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_sizeof_CDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1310)

- [`archive\sizeof_DDict`](../../docs/core_catalog/bindings/archive.lm2#L16200)

  **Call shape [`ZSTD_sizeof_DDict`](../../docs/core_catalog/bindings/archive.lm2#L16200):**

  ```lm2
  archive\zstd\sizeof_DDict(input_ddict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43038](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43038)

  Source: [zstd.h:1311](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1311)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_072bdc2ab5be510c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_sizeof_DDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1311)

- [`archive\CCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14579)

  Same as ZSTD_CCtx_loadDictionary(), but dictionary content is referenced, instead of being copied into CCtx. It saves some memory, but also requires that `dict` outlives its usage within `cctx`

  **Call shape [`ZSTD_CCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14579):**

  ```lm2
  archive\zstd\CCtx_loadDictionary_byReference(input_cctx input_dict input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24904](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24904)

  Source: [zstd.h:2086](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2086) · [zstd.h:2089](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2089)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a586a20ce5d40c8b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_loadDictionary_byReference](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2089)

- [`archive\DCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L15126)

  Same as ZSTD_DCtx_loadDictionary(), but references `dict` content instead of copying it into `dctx`. This saves memory if `dict` remains around., However, it's imperative that `dict` remains accessible (and unmodified) while being used, so it must outlive decompression.

  **Call shape [`ZSTD_DCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L15126):**

  ```lm2
  archive\zstd\DCtx_loadDictionary_byReference(input_dctx input_dict input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:44913](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44913)

  Source: [zstd.h:2525](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2525) · [zstd.h:2530](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2530)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c96cee22f3ba266f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_loadDictionary_byReference](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2530)

- [`archive\createCDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14434)

  Create a digested dictionary for compression Dictionary content is just referenced, not duplicated. As a consequence, `dictBuffer` **must** outlive CDict, and its content must remain unmodified throughout the lifetime of CDict. note: equivalent to ZSTD_createCDict_advanced(), with dictLoadMethod==ZSTD_dlm_byRef

  **Call shape [`ZSTD_createCDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14434):**

  ```lm2
  archive\zstd\createCDict_byReference(input_dictBuffer input_dictSize input_compressionLevel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:29318](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29318)

  Source: [zstd.h:2009](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2009) · [zstd.h:2015](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2015)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_64643ee7b93df014).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCDict_byReference](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2015)

- [`archive\createDDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14202)

  Requires v1.6.0+ Create a digested dictionary, ready to start decompression operation without startup delay. Dictionary content is referenced, and therefore stays in dictBuffer. It is important that dictBuffer outlives DDict, it must remain read accessible throughout the lifetime of DDict

  **Call shape [`ZSTD_createDDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14202):**

  ```lm2
  archive\zstd\createDDict_byReference(input_dictBuffer input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:42986](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42986)

  Source: [zstd.h:1060](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1060) · [zstd.h:1065](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1065)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5b939b11f335548d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createDDict_byReference](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1065)

### Frame and block information

| Arguments | Meaning and use |
| --- | --- |
| `src`, `srcSize`, `srcBuffer`, `inStream` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dstCapacity`, `dst`, `dstBuffer` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `p`, `cctx`, `dctx` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dict`, `dictSize` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `zfhPtr`, `magicVariant`, `frameInfoPtr`, `frameInfo`, `header`, `headerSizeRes`, `blockSizeID`, `format` | Frame/header information filled by the reader; block-size identifiers and header variants select the required mode. |

- [`archive\LZ4F_flush`](../../docs/core_catalog/bindings/archive.lm2#L1815)

  When data must be generated and sent immediately, without waiting for a block to be completely filled, it's possible to call LZ4_flush(). It will immediately compress any data buffered within cctx. Each invocation fills dstBuffer, or completes the flush (v1.11.0+) : while it returns dstCapacity, output may remain : invoke LZ4F_flush() again, with any dstCapacity. In single-threaded mode, a single invocation completes the flush when dstCapacity >= LZ4F_compressBound(0, prefsPtr). The first invocation compresses buffered input : after it returns, input is no longer read (see LZ4F_srcStableUntilFlush). LZ4F_compressUpdate() may follow an incomplete flush : remaining output comes first. `cOptPtr` is optional : it's possible to provide NULL, all options will be set to default.

  **Result:** : nb of bytes written into dstBuffer (can be zero, when there is no data stored within cctx)
  or an error code if it fails (which can be tested using LZ4F_isError())
  dstCapacity == 0 is rejected (LZ4F_ERROR_dstCapacity_tooSmall) when output remains, without modifying the frame.
  LZ4F_flush() requires a frame in progress.

  **Call shape [`LZ4F_flush`](../../docs/core_catalog/bindings/archive.lm2#L1815):**

  ```lm2
  archive\lz4\LZ4F_flush(input_cctx input_dstBuffer input_dstCapacity input_cOptPtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4frame.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2619)

  Source: [lz4frame.c:2606](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2606) · [lz4frame.h:434](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L434)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_ec3c95732054f619).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_flush](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L448)

- [`archive\LZ4F_getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L998)

  **Result:** , in scalar format (size_t),
  the maximum block size associated with @blockSizeID,
  or an error code (can be tested using LZ4F_isError()) if @blockSizeID is invalid.

  **Call shape [`LZ4F_getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L998):**

  ```lm2
  archive\lz4\LZ4F_getBlockSize(input_blockSizeID)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4frame.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-411)

  Source: [lz4frame.h:821](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L821) · [lz4frame.h:826](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L826)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_b5fdfcd9b267dfe1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_getBlockSize](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L826)

- [`archive\LZ4F_getFrameInfo`](../../docs/core_catalog/bindings/archive.lm2#L1862)

  This function extracts frame parameters (max blockSize, dictID, etc.). Its usage is optional: user can also invoke LZ4F_decompress() directly.

  **Result:** : a hint about how many srcSize bytes LZ4F_decompress() expects for next call,
  or an error code which can be tested using LZ4F_isError().
  note 1 : in case of error, dctx is not modified. Decoding operation can resume from beginning safely.
  note 2 : frame parameters are *copied into* an already allocated LZ4F_frameInfo_t structure.

  : an hint about how many srcSize bytes LZ4F_decompress() expects for next call,
  or an error code which can be tested using LZ4F_isError()
  note 1 : in case of error, dctx is not modified. Decoding operations can resume from where they stopped.
  note 2 : frame parameters are *copied into* an already allocated LZ4F_frameInfo_t structure.

  **Call shape [`LZ4F_getFrameInfo`](../../docs/core_catalog/bindings/archive.lm2#L1862):**

  ```lm2
  archive\lz4\LZ4F_getFrameInfo(input_dctx input_frameInfoPtr input_srcBuffer input_srcSizePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4frame.c:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2961)

  Source: [lz4frame.c:2946](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2946) · [lz4frame.h:523](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_81734c5f1e7c9f60).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_getFrameInfo](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L567)

- [`archive\LZ4F_headerSize`](../../docs/core_catalog/bindings/archive.lm2#L1632)

  v1.9.0+ Provide the header size of a frame starting at `src`. `srcSize` must be >= LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH, which is enough to decode the header length.

  **Result:** : size of frame header
  or an error code, which can be tested using LZ4F_isError()
  note : Frame header size is variable, but is guaranteed to be
  >= LZ4F_HEADER_SIZE_MIN bytes, and <= LZ4F_HEADER_SIZE_MAX bytes.

  : size of frame header
  or an error code, which can be tested using LZ4F_isError()

  **Call shape [`LZ4F_headerSize`](../../docs/core_catalog/bindings/archive.lm2#L1632):**

  ```lm2
  archive\lz4\LZ4F_headerSize(input_src input_srcSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4frame.c:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2920)

  Source: [lz4frame.c:2916](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2916) · [lz4frame.h:512](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_f89a1e927bcd6da3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_headerSize](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L521)

- [`archive\LZ4F_resumeFrame`](../../docs/core_catalog/bindings/archive.lm2#L1945)

  v1.11.0+ Prepares @dctx to decode a frame starting from one of its blocks, instead of from its beginning. Typical use case is random access, using information recorded during a previous decoding pass. Block starts can be located by providing LZ4F_decompress() with exactly the hinted amount of input : decoding then stops right after a block header (the block starts at the beginning of this header). : frame parameters, as provided by LZ4F_getFrameInfo(). : position of the block within the frame's decoded content. , @dictSize : data the block may refer to, which must be saved during the previous decoding pass : - linked blocks : a copy of the (up to) 64 KB decoded right before the block. When less than 64 KB were decoded, they must be preceded by the end of the frame's dictionary, if any. Saving 64 KB per resume point is the cost of random access within frames using linked blocks. - independent blocks : the frame's dictionary if any, or NULL. No history needed. must remain accessible until the end of the frame. Then, provide LZ4F_decompress() with compressed data starting at the block header. Block checksums and content size remain verified, but the content checksum, which covers the whole frame, is skipped. Any decoding in progress within @dctx is abandoned.

  **Result:** : 0, or an error code (can be tested using LZ4F_isError())

  **Call shape [`LZ4F_resumeFrame`](../../docs/core_catalog/bindings/archive.lm2#L1945):**

  ```lm2
  archive\lz4\LZ4F_resumeFrame(input_dctx input_frameInfo input_decodedPos input_dict input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4frame.c:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-3600)

  Source: [lz4frame.c:3598](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3598) · [lz4frame.h:850](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L850)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_50eaa9b6efe028c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_resumeFrame](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L870)

- [`archive\MatchFinder_MoveBlock`](../../docs/core_catalog/bindings/archive.lm2#L7118)

  Byte *MatchFinder_GetPointerToCurrentPos(CMatchFinder *p);

  **Call shape [`MatchFinder_MoveBlock`](../../docs/core_catalog/bindings/archive.lm2#L7118):**

  ```lm2
  archive\lzma_sdk\MatchFinder_MoveBlock(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [LzFind.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L68) · [LzFind.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzFind.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2f61eaf6328d196d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzBlock_Parse`](../../docs/core_catalog/bindings/archive.lm2#L6105)

  **Call shape [`XzBlock_Parse`](../../docs/core_catalog/bindings/archive.lm2#L6105):**

  ```lm2
  archive\lzma_sdk\XzBlock_Parse(input_p input_header)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L58) · [Xz.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_384306a894335c5d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzBlock_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6093)

  **Call shape [`XzBlock_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6093):**

  ```lm2
  archive\lzma_sdk\XzBlock_ReadHeader(input_p input_inStream input_isIndex input_headerSizeRes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L59) · [Xz.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b5a103ed4d363a4a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_GetNumBlocks`](../../docs/core_catalog/bindings/archive.lm2#L7588)

  **Call shape [`Xzs_GetNumBlocks`](../../docs/core_catalog/bindings/archive.lm2#L7588):**

  ```lm2
  archive\lzma_sdk\Xzs_GetNumBlocks(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [Xz.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L149) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b4022215fd42b336).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\estimateDStreamSize_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14260)

  **Call shape [`ZSTD_estimateDStreamSize_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14260):**

  ```lm2
  archive\zstd\estimateDStreamSize_fromFrame(input_src input_srcSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:45208](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45208)

  Source: [zstd.h:1882](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1882)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a522d9c627454efb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateDStreamSize_fromFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1882)

- [`archive\frameHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14281)

  srcSize must be large enough, aka >= ZSTD_FRAMEHEADERSIZE_PREFIX.

  **Result:** : size of the Frame Header,
  or an error code (if srcSize is too small)

  **Call shape [`ZSTD_frameHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14281):**

  ```lm2
  archive\zstd\frameHeaderSize(input_src input_srcSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43578](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43578)

  Source: [zstd.h:1594](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1594) · [zstd.h:1598](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1598)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d0600b77263e088d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_frameHeaderSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1598)

- [`archive\getBlockSize`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6d220f0cceac8118)

  **Call form `ZSTD_getBlockSize`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:28410](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28410)

  Source: [zstd.h:3283](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3283)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6d220f0cceac8118).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getBlockSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3283)

- [`archive\getFrameContentSize`](../../docs/core_catalog/bindings/archive.lm2#L14347)

  Returns the decompressed content size stored in a ZSTD frame header.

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Файлы пользователя; для dictionary_* также файл словаря.

  **Call shape [`ZSTD_getFrameContentSize`](../../docs/core_catalog/bindings/archive.lm2#L14347):**

  ```lm2
  archive\zstd\getFrameContentSize(input_src input_srcSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43712](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43712)

  Source: [zstd.h:179](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L179) · [zstd.h:205](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_13af5c9a3b508a69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getFrameContentSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L205)

- [`archive\getFrameHeader`](../../docs/core_catalog/bindings/archive.lm2#L15384)

  Requires v1.6.0+ decode Frame Header into `zfhPtr`, or requires larger `srcSize`.

  **Result:** : 0 => header is complete, `zfhPtr` is correctly filled,
  >0 => `srcSize` is too small, @return value is the wanted `srcSize` amount, `zfhPtr` is not filled,
  or an error code, which can be tested using ZSTD_isError()

  **Call shape [`ZSTD_getFrameHeader`](../../docs/core_catalog/bindings/archive.lm2#L15384):**

  ```lm2
  archive\zstd\getFrameHeader(input_zfhPtr input_src input_srcSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43702](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43702)

  Source: [zstd.h:244](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L244) · [zstd.h:249](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a271e91beaeb99ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getFrameHeader](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L249)

- [`archive\getFrameHeader_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15401)

  same as ZSTD_getFrameHeader(), with added capability to select a format (like ZSTD_f_zstd1_magicless)

  **Call shape [`ZSTD_getFrameHeader_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15401):**

  ```lm2
  archive\zstd\getFrameHeader_advanced(input_zfhPtr input_src input_srcSize input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43590](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43590)

  Source: [zstd.h:1600](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1600) · [zstd.h:1603](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1603)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_2346f1c391c9ea22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getFrameHeader_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1603)

- [`archive\getFrameProgression`](../../docs/core_catalog/bindings/archive.lm2#L16122)

  tells how much data has been ingested (read from input) consumed (input actually compressed) and produced (output) for current frame. Note : (ingested - consumed) is amount of input data buffered internally, not yet compressed. Aggregates progression inside active worker threads.

  **Call shape [`ZSTD_getFrameProgression`](../../docs/core_catalog/bindings/archive.lm2#L16122):**

  ```lm2
  archive\zstd\getFrameProgression(input_cctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:25481](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25481)

  Source: [zstd.h:2818](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2818) · [zstd.h:2824](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2824)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_87f801e8240409ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getFrameProgression](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2824)

- [`archive\insertBlock`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_357cc420a044f45f)

  < insert uncompressed block into `dctx` history. Useful for multi-blocks decompression.

  **Call form `ZSTD_insertBlock`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:44029](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44029)

  Source: [zstd.h:3289](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3289)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_357cc420a044f45f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_insertBlock](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3289)

- [`archive\isFrame`](../../docs/core_catalog/bindings/archive.lm2#L14173)

  Tells if the content of `buffer` starts with a valid Frame Identifier. Note : Frame Identifier is 4 bytes. If `size < 4`, @return will always be 0. Note 2 : Legacy Frame Identifiers are considered valid only if Legacy Support is enabled. Note 3 : Skippable Frame Identifiers are considered valid.

  **Call shape [`ZSTD_isFrame`](../../docs/core_catalog/bindings/archive.lm2#L14173):**

  ```lm2
  archive\zstd\isFrame(input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43528](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43528)

  Source: [zstd.h:2518](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2518) · [zstd.h:2523](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2523)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e42cdb55c836df41).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_isFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2523)

- [`archive\isSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14180)

  Tells if the content of `buffer` starts with a valid Frame Identifier for a skippable frame.

  **Call shape [`ZSTD_isSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14180):**

  ```lm2
  archive\zstd\isSkippableFrame(input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43545](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43545)

  Source: [zstd.h:1815](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1815) · [zstd.h:1818](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1818)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9dad9af652a2116d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_isSkippableFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1818)

- [`archive\mergeBlockDelimiters`](../../docs/core_catalog/bindings/archive.lm2#L15416)

  Given an array of ZSTD_Sequence, remove all sequences that represent block delimiters/last literals by merging them into the literals of the next sequence.

  **Result:** : number of sequences left after merging

  **Call shape [`ZSTD_mergeBlockDelimiters`](../../docs/core_catalog/bindings/archive.lm2#L15416):**

  ```lm2
  archive\zstd\mergeBlockDelimiters(input_sequences input_seqsSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:27085](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-27085)

  Source: [zstd.h:1699](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1699) · [zstd.h:1710](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1710)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_78817dc0b704ec5a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_mergeBlockDelimiters](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1710)

- [`archive\readSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L15771)

  Retrieves the content of a zstd skippable frame starting at @src, and writes it to @dst buffer.

  **Result:** : number of bytes written or a ZSTD error.

  **Call shape [`ZSTD_readSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L15771):**

  ```lm2
  archive\zstd\readSkippableFrame(input_dst input_dstCapacity input_magicVariant input_src input_srcSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:43757](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43757)

  Source: [zstd.h:1800](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1800) · [zstd.h:1811](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1811)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c2bf796aa3e0957d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_readSkippableFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1811)

- [`archive\writeSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L15749)

  Generates a zstd skippable frame containing data given by src, and writes it to dst buffer.

  **Result:** : number of bytes written or a ZSTD error.

  **Call shape [`ZSTD_writeSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L15749):**

  ```lm2
  archive\zstd\writeSkippableFrame(input_dst input_dstCapacity input_src input_srcSize input_magicVariant)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:28284](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28284)

  Source: [zstd.h:1783](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1783) · [zstd.h:1796](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1796)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8e7ef085db6d9595).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_writeSkippableFrame](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1796)

### Error codes and messages

| Arguments | Meaning and use |
| --- | --- |
| `code`, `functionResult` | An operation result or extracted error code, checked or converted to an error name by the matching LZ4/Zstandard family. |

- [`archive\LZ4F_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L2999)

  former name, kept for compatibility

  **Call shape [`LZ4F_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L2999):**

  ```lm2
  archive\lz4\LZ4F_getErrorCode(input_functionResult)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4frame.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-362)

  Source: [lz4frame.h:812](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L812) · [lz4frame.h:815](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L815)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_9d8371761afd7873).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_getErrorCode](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L815)

- [`archive\LZ4F_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L1039)

  < return error code string; for debugging

  **Call shape [`LZ4F_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L1039):**

  ```lm2
  archive\lz4\LZ4F_getErrorName(input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4frame.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-355)

  Source: [lz4frame.h:120](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_d0700752777414d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_getErrorName](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L120)

- [`archive\LZ4F_isError`](../../docs/core_catalog/bindings/archive.lm2#L1049)

  < tells when a function result is an error code

  **Call shape [`LZ4F_isError`](../../docs/core_catalog/bindings/archive.lm2#L1049):**

  ```lm2
  archive\lz4\LZ4F_isError(input_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4frame.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-350)

  Source: [lz4frame.h:119](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_961ebc4ec0dc51a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_isError](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L119)

### Parameters, memory and versions

| Arguments | Meaning and use |
| --- | --- |
| `srcSize` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `cctx`, `dctx` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `prefix`, `prefixSize`, `dictSize` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `params`, `param`, `value`, `compressionLevel`, `cctxParams`, `cParams`, `cparams`, `fparams` | A parameter set, the parameter identifier and its value. Compression, frame and decompression settings use different types. |

- [`archive\LZ4F_cctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2926)

  Context size inspection : v1.11.0+ These functions return the total memory footprint of the provided context.

  **Call shape [`LZ4F_cctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2926):**

  ```lm2
  archive\lz4\LZ4F_cctx_size(input_cctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4frame.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-905)

  Source: [lz4frame.h:902](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L902) · [lz4frame.h:905](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L905)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_90399fc52058e896).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_cctx_size](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L905)

- [`archive\LZ4F_dctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2936)

  **Call shape [`LZ4F_dctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2936):**

  ```lm2
  archive\lz4\LZ4F_dctx_size(input_dctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lz4frame.c:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2795)

  Source: [lz4frame.h:906](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L906)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_19025645f5c9748a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_dctx_size](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L906)

- [`archive\LZ4F_getMaxNbWorkers`](../../docs/core_catalog/bindings/archive.lm2#L2780)

  v1.11.0+ (experimental, see LZ4F_preferences_t.nbWorkers)

  **Result:** : the maximum nb of worker threads a compression context can employ :
  0 when this library is compiled without multi-threading support (LZ4F_MULTITHREAD),
  otherwise the cap applied to LZ4F_preferences_t.nbWorkers (1024, or 128 on 32-bit systems).

  **Call shape [`LZ4F_getMaxNbWorkers`](../../docs/core_catalog/bindings/archive.lm2#L2780):**

  ```lm2
  archive\lz4\LZ4F_getMaxNbWorkers()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [lz4frame.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-510)

  Source: [lz4frame.h:828](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L828) · [lz4frame.h:833](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L833)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4feb96acae0c09df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_getMaxNbWorkers](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L833)

- [`archive\LZ4F_getVersion`](../../docs/core_catalog/bindings/archive.lm2#L2785)

  **Call shape [`LZ4F_getVersion`](../../docs/core_catalog/bindings/archive.lm2#L2785):**

  ```lm2
  archive\lz4\LZ4F_getVersion()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [lz4frame.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-407)

  Source: [lz4frame.h:337](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_6c992c810a9d4bf8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4: LZ4F_getVersion](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L337)

- [`archive\CCtxParams_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15804)

  Similar to ZSTD_CCtx_getParameter. Get the requested value of one compression parameter, selected by enum ZSTD_cParameter.

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

  **Call shape [`ZSTD_CCtxParams_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15804):**

  ```lm2
  archive\zstd\CCtxParams_getParameter(input_params input_param input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24611](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24611)

  Source: [zstd.h:2484](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2484) · [zstd.h:2489](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2489)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_ded0f917ca2b318a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtxParams_getParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2489)

- [`archive\CCtxParams_init`](../../docs/core_catalog/bindings/archive.lm2#L14692)

  Initializes the compression parameters of cctxParams according to compression level. All other parameters are reset to their default values.

  **Call shape [`ZSTD_CCtxParams_init`](../../docs/core_catalog/bindings/archive.lm2#L14692):**

  ```lm2
  archive\zstd\CCtxParams_init(input_cctxParams input_compressionLevel)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:23941](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23941)

  Source: [zstd.h:2462](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2462) · [zstd.h:2466](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2466)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_801eefdd93e7c15b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtxParams_init](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2466)

- [`archive\CCtxParams_init_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14678)

  Initialize an existing compression-parameter object from a ZSTD_parameters value. Compression parameters and frame parameters are taken from params; all other settings return to their defaults. Apply the parameter object to a compression context with ZSTD_CCtx_setParametersUsingCCtxParams before using that context for compression.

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

  Written LMX example: creates and releases its own native parameter object and checks the native status. Load the zstd binding with its advanced-API native header profile. This configures parameters only; it does not compress data. Execution: NOT_RUN.

  **Call shape [`ZSTD_CCtxParams_init_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14678):**

  ```lm2
  archive\zstd\CCtxParams_init_advanced(input_cctxParams input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:23978](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23978)

  Source: [zstd.c:23978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/archives/generated/zstd.c#L23978) · [zstd.h:2468](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2468)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_69505a85fb6391d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtxParams_init_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2472)

- [`archive\CCtxParams_reset`](../../docs/core_catalog/bindings/archive.lm2#L16008)

  Reset params to default values.

  **Call shape [`ZSTD_CCtxParams_reset`](../../docs/core_catalog/bindings/archive.lm2#L16008):**

  ```lm2
  archive\zstd\CCtxParams_reset(input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:23936](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23936)

  Source: [zstd.h:2457](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2457) · [zstd.h:2460](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2460)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_f8f424ebeb24753e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtxParams_reset](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2460)

- [`archive\CCtxParams_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14659)

  Requires v1.4.0+ Similar to ZSTD_CCtx_setParameter. Set one compression parameter, selected by enum ZSTD_cParameter. Parameters must be applied to a ZSTD_CCtx using ZSTD_CCtx_setParametersUsingCCtxParams().

  **Result:** : a code representing success or failure (which can be tested with
  ZSTD_isError()).

  **Call shape [`ZSTD_CCtxParams_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14659):**

  ```lm2
  archive\zstd\CCtxParams_setParameter(input_params input_param input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24353](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24353)

  Source: [zstd.h:2474](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2474) · [zstd.h:2482](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2482)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_2970801b0014132e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtxParams_setParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2482)

- [`archive\CCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15787)

  Get the requested compression parameter value, selected by enum ZSTD_cParameter, and store it into int* value.

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

  **Call shape [`ZSTD_CCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15787):**

  ```lm2
  archive\zstd\CCtx_getParameter(input_cctx input_param input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24606](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24606)

  Source: [zstd.h:2429](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2429) · [zstd.h:2434](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2434)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a84059c77d420e5f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_getParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2434)

- [`archive\CCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L14604)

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

  **Call shape [`ZSTD_CCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L14604):**

  ```lm2
  archive\zstd\CCtx_refPrefix(input_cctx input_prefix input_prefixSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24945](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24945)

  Source: [zstd.h:1186](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1186) · [zstd.h:1205](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1205)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_f2b4d49ad6f0de55).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_refPrefix](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1205)

- [`archive\CCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14622)

  Same as ZSTD_CCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?)

  **Call shape [`ZSTD_CCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14622):**

  ```lm2
  archive\zstd\CCtx_refPrefix_advanced(input_cctx input_prefix input_prefixSize input_dictContentType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24950](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24950)

  Source: [zstd.h:2091](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2091) · [zstd.h:2094](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2094)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_db33a091ad0af70f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_refPrefix_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2094)

- [`archive\CCtx_setCParams`](../../docs/core_catalog/bindings/archive.lm2#L14516)

  Set all parameters provided within `cparams` into the working `cctx.` Note : if modifying parameters during compression (MT mode only), note that changes to the .windowLog parameter will be ignored.

  **Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).
  On failure, no parameters are updated.

  **Call shape [`ZSTD_CCtx_setCParams`](../../docs/core_catalog/bindings/archive.lm2#L14516):**

  ```lm2
  archive\zstd\CCtx_setCParams(input_cctx input_cparams)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24775](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24775)

  Source: [zstd.h:2040](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2040) · [zstd.h:2047](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2047)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_743e7d1d99721176).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_setCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2047)

- [`archive\CCtx_setFParams`](../../docs/core_catalog/bindings/archive.lm2#L14530)

  Set all parameters provided within `fparams` into the working `cctx.`

  **Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).

  **Call shape [`ZSTD_CCtx_setFParams`](../../docs/core_catalog/bindings/archive.lm2#L14530):**

  ```lm2
  archive\zstd\CCtx_setFParams(input_cctx input_fparams)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24791](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24791)

  Source: [zstd.h:2049](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2049) · [zstd.h:2053](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2053)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8e4e9c64711e31fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_setFParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2053)

- [`archive\CCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14500)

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

  **Call shape [`ZSTD_CCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14500):**

  ```lm2
  archive\zstd\CCtx_setParameter(input_cctx input_param input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24291](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24291)

  Source: [zstd.h:584](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L584) · [zstd.h:595](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L595)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_93c9693e62b6a194).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_setParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L595)

- [`archive\CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L14950)

  Apply a set of ZSTD_CCtx_params to the compression context. This can be done even after compression is started, if nbWorkers==0, this will have no impact until a new compression is started. if nbWorkers>=1, new parameters will be picked up at next job, with a few restrictions (windowLog, pledgedSrcSize, nbWorkers, jobSize, and overlapLog are not updated).

  **Call shape [`ZSTD_CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L14950):**

  ```lm2
  archive\zstd\CCtx_setParametersUsingCCtxParams(input_cctx input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24761](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24761)

  Source: [zstd.h:2491](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2491) · [zstd.h:2498](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2498)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6d0a56829cd2948f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_setParametersUsingCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2498)

- [`archive\CCtx_setParams`](../../docs/core_catalog/bindings/archive.lm2#L14544)

  Set all parameters provided within `params` into the working `cctx.`

  **Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).

  **Call shape [`ZSTD_CCtx_setParams`](../../docs/core_catalog/bindings/archive.lm2#L14544):**

  ```lm2
  archive\zstd\CCtx_setParams(input_cctx input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24801](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24801)

  Source: [zstd.h:2055](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2055) · [zstd.h:2059](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2059)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_de4aab0228e56298).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_CCtx_setParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2059)

- [`archive\DCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15092)

  Get the requested decompression parameter value, selected by enum ZSTD_dParameter, and store it into int* value.

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

  **Call shape [`ZSTD_DCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15092):**

  ```lm2
  archive\zstd\DCtx_getParameter(input_dctx input_param input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:45079](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45079)

  Source: [zstd.h:2548](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2548) · [zstd.h:2553](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2553)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_61a80d3a9f791f59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_getParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2553)

- [`archive\DCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L15158)

  Requires v1.4.0+ Reference a prefix (single-usage dictionary) for decompression. This is the reverse operation of ZSTD_CCtx_refPrefix(), and must use the same prefix as the one used during compression. The prefix is **only used once**: - ZSTD_decompressDCtx() uses it for exactly one call, including all frames in concatenated input. The call consumes the prefix even if the input is empty, contains only skippable frames, or produces an error. - ZSTD_decompressStream() uses it until the first frame is completely decoded and flushed, as indicated by a return value of 0. This includes empty and skippable frames, even though they produce no output. The explicit-dictionary functions ZSTD_decompress_usingDict() and ZSTD_decompress_usingDDict() use their dictionary argument instead and do not consume the prefix configured on the DCtx.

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

  **Call shape [`ZSTD_DCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L15158):**

  ```lm2
  archive\zstd\DCtx_refPrefix(input_dctx input_prefix input_prefixSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:44930](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44930)

  Source: [zstd.h:1260](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1260) · [zstd.h:1298](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1298)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5756e43130beb926).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_refPrefix](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1298)

- [`archive\DCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15177)

  Same as ZSTD_DCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?). The prefix has the same single-use lifetime and reset behavior described by ZSTD_DCtx_refPrefix().

  **Call shape [`ZSTD_DCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15177):**

  ```lm2
  archive\zstd\DCtx_refPrefix_advanced(input_dctx input_prefix input_prefixSize input_dictContentType)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:44923](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44923)

  Source: [zstd.h:2532](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2532) · [zstd.h:2537](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2537)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_2d37a56a395a1ca0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_refPrefix_advanced](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2537)

- [`archive\DCtx_setFormat`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d3c29a0d00eaf687)

  **Call form `ZSTD_DCtx_setFormat`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:45018](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45018)

  Source: [zstd.h:2677](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2677)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d3c29a0d00eaf687).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_setFormat](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2677)

- [`archive\DCtx_setMaxWindowSize`](../../docs/core_catalog/bindings/archive.lm2#L15341)

  Refuses allocating internal buffers for frames requiring a window size larger than provided limit. This protects a decoder context from reserving too much memory for itself (potential attack scenario). This parameter is only useful in streaming mode, since no internal buffer is allocated in single-pass mode. By default, a decompression context accepts all window sizes <= (1 << ZSTD_WINDOWLOG_LIMIT_DEFAULT)

  **Result:** : 0, or an error code (which can be tested using ZSTD_isError()).

  **Call shape [`ZSTD_DCtx_setMaxWindowSize`](../../docs/core_catalog/bindings/archive.lm2#L15341):**

  ```lm2
  archive\zstd\DCtx_setMaxWindowSize(input_dctx input_maxWindowSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:45006](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45006)

  Source: [zstd.h:2539](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2539) · [zstd.h:2546](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2546)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_80731b804c70b4db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_setMaxWindowSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2546)

- [`archive\DCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L15076)

  Set one compression parameter, selected by enum ZSTD_dParameter. All parameters have valid bounds. Bounds can be queried using ZSTD_dParam_getBounds(). Providing a value beyond bound will either clamp it, or trigger an error (depending on parameter). Setting a parameter is only possible during frame initialization (before starting decompression).

  **Result:** : 0, or an error code (which can be tested using ZSTD_isError()).

  **Call shape [`ZSTD_DCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L15076):**

  ```lm2
  archive\zstd\DCtx_setParameter(input_dctx input_param input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:45108](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45108)

  Source: [zstd.h:705](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L705) · [zstd.h:712](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L712)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a93ca57ef335f1e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_DCtx_setParameter](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L712)

- [`archive\adjustCParams`](../../docs/core_catalog/bindings/archive.lm2#L14158)

  optimize params for a given `srcSize` and `dictSize`. `srcSize` can be unknown, in which case use ZSTD_CONTENTSIZE_UNKNOWN. `dictSize` must be `0` when there is no dictionary. cPar can be invalid : all parameters will be clamped within valid range in the @return struct. This function never fails (wide contract)

  **Call shape [`ZSTD_adjustCParams`](../../docs/core_catalog/bindings/archive.lm2#L14158):**

  ```lm2
  archive\zstd\adjustCParams(input_cPar input_srcSize input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:25216](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25216)

  Source: [zstd.h:2032](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2032) · [zstd.h:2038](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2038)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_af69013399075e52).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_adjustCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2038)

- [`archive\cParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L13802)

  All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.

  **Result:** : a structure, ZSTD_bounds, which contains
  - an error status field, which must be tested using ZSTD_isError()
  - lower and upper bounds, both inclusive

  **Call shape [`ZSTD_cParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L13802):**

  ```lm2
  archive\zstd\cParam_getBounds(input_cParam)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24002](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24002)

  Source: [zstd.h:575](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L575) · [zstd.h:582](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L582)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_0638446e33efbb21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_cParam_getBounds](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L582)

- [`archive\checkCParams`](../../docs/core_catalog/bindings/archive.lm2#L13838)

  Ensure param values remain within authorized range.

  **Result:** 0 on success, or an error code (can be checked with ZSTD_isError())

  **Call shape [`ZSTD_checkCParams`](../../docs/core_catalog/bindings/archive.lm2#L13838):**

  ```lm2
  archive\zstd\checkCParams(input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:24992](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24992)

  Source: [zstd.h:2027](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2027) · [zstd.h:2030](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2030)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b869fe1f5d9a625d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_checkCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2030)

- [`archive\createCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15906)

  ZSTD_CCtx_params : Quick howto : - ZSTD_createCCtxParams() : Create a ZSTD_CCtx_params structure - ZSTD_CCtxParams_setParameter() : Push parameters one by one into an existing ZSTD_CCtx_params structure. This is similar to ZSTD_CCtx_setParameter(). - ZSTD_CCtx_setParametersUsingCCtxParams() : Apply parameters to an existing CCtx. These parameters will be applied to all subsequent frames. - ZSTD_compressStream2() : Do compression using the CCtx. - ZSTD_freeCCtxParams() : Free the memory, accept NULL pointer.

  **Call shape [`ZSTD_createCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15906):**

  ```lm2
  archive\zstd\createCCtxParams()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [zstd.c:23924](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23924)

  Source: [zstd.h:2437](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2437) · [zstd.h:2454](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2454)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_3dc4ec7ad278a871).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_createCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2454)

- [`archive\dParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L13909)

  All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.

  **Result:** : a structure, ZSTD_bounds, which contains
  - an error status field, which must be tested using ZSTD_isError()
  - both lower and upper bounds, inclusive

  **Call shape [`ZSTD_dParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L13909):**

  ```lm2
  archive\zstd\dParam_getBounds(input_dParam)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:45023](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45023)

  Source: [zstd.h:696](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L696) · [zstd.h:703](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L703)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_566072334303ae06).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_dParam_getBounds](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L703)

- [`archive\estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16143)

  **Call shape [`ZSTD_estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16143):**

  ```lm2
  archive\zstd\estimateCCtxSize_usingCCtxParams(input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:25358](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25358)

  Source: [zstd.h:1855](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1855)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_63daf399bfb00f0a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCCtxSize_usingCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1855)

- [`archive\estimateCCtxSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L13822)

  **Call shape [`ZSTD_estimateCCtxSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L13822):**

  ```lm2
  archive\zstd\estimateCCtxSize_usingCParams(input_cParams)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:25377](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25377)

  Source: [zstd.h:1854](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1854)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d7d6a878e04b7eca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCCtxSize_usingCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1854)

- [`archive\estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16148)

  **Call shape [`ZSTD_estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16148):**

  ```lm2
  archive\zstd\estimateCStreamSize_usingCCtxParams(input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:25419](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25419)

  Source: [zstd.h:1880](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1880)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e17b59ec85ca081b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCStreamSize_usingCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1880)

- [`archive\estimateCStreamSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L13827)

  **Call shape [`ZSTD_estimateCStreamSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L13827):**

  ```lm2
  archive\zstd\estimateCStreamSize_usingCParams(input_cParams)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:25443](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25443)

  Source: [zstd.h:1879](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1879)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_af004c4456b31fea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_estimateCStreamSize_usingCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1879)

- [`archive\freeCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16014)

  accept NULL pointer

  **Call shape [`ZSTD_freeCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16014):**

  ```lm2
  archive\zstd\freeCCtxParams(input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:23929](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23929)

  Source: [zstd.h:2455](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2455)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a988b594bb4a21c9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_freeCCtxParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2455)

- [`archive\getCParams`](../../docs/core_catalog/bindings/archive.lm2#L14450)

  **Result:** ZSTD_compressionParameters structure for a selected compression level and estimated srcSize.
  `estimatedSrcSize` value is optional, select 0 if not known

  **Call shape [`ZSTD_getCParams`](../../docs/core_catalog/bindings/archive.lm2#L14450):**

  ```lm2
  archive\zstd\getCParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:32045](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32045)

  Source: [zstd.h:2017](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2017) · [zstd.h:2020](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2020)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a3addaaba370fde2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getCParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2020)

- [`archive\getParams`](../../docs/core_catalog/bindings/archive.lm2#L14466)

  same as ZSTD_getCParams(), but @return a full `ZSTD_parameters` object instead of sub-component `ZSTD_compressionParameters`. All fields of `ZSTD_frameParameters` are set to default : contentSize=1, checksum=0, noDictID=0

  **Call shape [`ZSTD_getParams`](../../docs/core_catalog/bindings/archive.lm2#L14466):**

  ```lm2
  archive\zstd\getParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [zstd.c:32071](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32071)

  Source: [zstd.h:2022](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2022) · [zstd.h:2025](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2025)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_622bc55c200ead3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [Repository: zstd: ZSTD_getParams](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2025)

- [`archive\gzsetparams`](../../docs/core_catalog/bindings/archive.lm2#L12295)

  Set the internal buffer size used by this library's functions for file to size. The default buffer size is 8192 bytes. This function must be called after gzopen() or gzdopen(), and before any other calls that read or write the file. The buffer memory allocation is always deferred to the first read or write. Three times that size in buffer space is allocated. A larger buffer size of, for example, 64K or 128K bytes will noticeably increase the speed of decompression (reading).

  **Call shape [`gzsetparams`](../../docs/core_catalog/bindings/archive.lm2#L12295):**

  ```lm2
  archive\zlib\gzsetparams(input_file input_level input_strategy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [gzwrite.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-665)

  Source: [gzwrite.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/gzwrite.c#L664) · [zlib.h:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_f2ad655befc6e27c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
