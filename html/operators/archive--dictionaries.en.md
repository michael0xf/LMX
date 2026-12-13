# Dictionaries and stream options

Dictionaries and stream options — the LZ4, LZMA SDK, zlib and Zstandard libraries.

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `archive`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| LZMA SDK | [Help](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3224) | LZMA/LZMA2 coding, archive primitives and checksums. |
| Zstandard | [Help](../../docs/core_catalog/bindings/archives_zstd.help.lm2) · [Example](../../docs/core_catalog/bindings/help/archives_zstd.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L13903) | Fast lossless compression with one-shot and streaming contexts. |
| zlib | [Help](../../docs/core_catalog/bindings/base_zlib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_zlib.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L12291) | DEFLATE/zlib compression with checksums and streaming state. |
| LZ4 | [Help](../../docs/core_catalog/bindings/systems_lz4.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_lz4.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L991) | Fast lossless block compression. |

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

  Source: [zdict.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-474) · [LMX description: archives_zstd.lmx:57](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-57)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_cef05ddcb09d3baa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:474 (zstd: ZDICT_addEntropyTablesFromBuffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-474) · [LMX description: archives_zstd.lmx:57](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-57)

- [`archive\ZDICT_finalizeDictionary`](../../docs/core_catalog/bindings/archive.lm2#L16014)

  Given a custom content as a basis for dictionary, and a set of samples, finalize dictionary by adding headers and statistics according to the zstd dictionary format.

  **Call shape [`ZDICT_finalizeDictionary`](../../docs/core_catalog/bindings/archive.lm2#L16014):**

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

  **C implementation:** [zstd.c:53586](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53586)

  Source: [zdict.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-227) · [LMX adapter: archive.lm2:15990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15990) · [zdict.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-262) · [LMX adapter: archive.lm2:15990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15990)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b18c051e098d0327).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:262 (zstd: ZDICT_finalizeDictionary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-262) · [LMX adapter: archive.lm2:15990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15990)

- [`archive\ZDICT_getDictHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14483)

  returns dict header size; returns a ZSTD error code on failure

  **Call shape [`ZDICT_getDictHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14483):**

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

  **C implementation:** [zstd.c:52833](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52833)

  Source: [zdict.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-270) · [LMX adapter: archive.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14475)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6db03808d7ca41c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:270 (zstd: ZDICT_getDictHeaderSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-270) · [LMX adapter: archive.lm2:14475](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14475)

- [`archive\ZDICT_getDictID`](../../docs/core_catalog/bindings/archive.lm2#L14495)

  < extracts dictID; @return zero if error (not a valid dictionary)

  **Call shape [`ZDICT_getDictID`](../../docs/core_catalog/bindings/archive.lm2#L14495):**

  ```lm2
  archive\zstd\ZDICT_getDictID(input_dictBuffer input_dictSize)
  ```

  **C implementation:** [zstd.c:52826](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52826)

  Source: [zdict.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-269) · [LMX adapter: archive.lm2:14487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14487)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_04d3c199196dab74).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:269 (zstd: ZDICT_getDictID)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-269) · [LMX adapter: archive.lm2:14487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14487)

- [`archive\ZDICT_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16542)

  **Call shape [`ZDICT_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L16542):**

  ```lm2
  archive\zstd\ZDICT_getErrorName(input_errorCode)
  ```

  **C implementation:** [zstd.c:52824](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52824)

  Source: [zdict.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-272) · [LMX adapter: archive.lm2:16537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16537)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9a6a17c6da99e008).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:272 (zstd: ZDICT_getErrorName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-272) · [LMX adapter: archive.lm2:16537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16537)

- [`archive\ZDICT_isError`](../../docs/core_catalog/bindings/archive.lm2#L16551)

  **Call shape [`ZDICT_isError`](../../docs/core_catalog/bindings/archive.lm2#L16551):**

  ```lm2
  archive\zstd\ZDICT_isError(input_errorCode)
  ```

  **C implementation:** [zstd.c:52822](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52822)

  Source: [zdict.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-271) · [LMX adapter: archive.lm2:16546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16546)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b3a9cb40516483b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:271 (zstd: ZDICT_isError)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-271) · [LMX adapter: archive.lm2:16546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16546)

- [`archive\ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15889)

  The same requirements as above hold for all the parameters except `parameters`. This function tries many parameter combinations and picks the best parameters. `*parameters` is filled with the best parameters found, dictionary constructed with those parameters is stored in `dictBuffer`.

  **Call shape [`ZDICT_optimizeTrainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15889):**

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

  **C implementation:** [zstd.c:49839](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-49839)

  Source: [zdict.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-357) · [LMX adapter: archive.lm2:15869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15869) · [zdict.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-374) · [LMX adapter: archive.lm2:15869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15869)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_94bd8f06bee54e81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:374 (zstd: ZDICT_optimizeTrainFromBuffer_cover)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-374) · [LMX adapter: archive.lm2:15869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15869)

- [`archive\ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15915)

  The same requirements as above hold for all the parameters except `parameters`. This function tries many parameter combinations (specifically, k and d combinations) and picks the best parameters. `*parameters` is filled with the best parameters found, dictionary constructed with those parameters is stored in `dictBuffer`. All of the parameters d, k, steps, f, and accel are optional.

  **Call shape [`ZDICT_optimizeTrainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15915):**

  ```lm2
  archive\zstd\ZDICT_optimizeTrainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The same requirements as above hold for all the parameters except `parameters`. This function tries many parameter combinations (specifically, k and d combinations) and picks the best parameters. `*parameters` is filled with the best parameters found, dictionary constructed with those parameters is stored in `dictBuffer`. All of the parameters d, k, steps, f, and accel are optional.

  If d is non-zero then we don't check multiple values of d, otherwise we check d = {6, 8}. if steps is zero it defaults to its default value. If k is non-zero then we don't check multiple values of k, otherwise we check steps values in [50, 2000]. If f is zero, default value of 20 is used.

  If accel is zero, default value of 1 is used.

  </details>

  **C implementation:** [zstd.c:52573](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52573)

  Source: [zdict.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-400) · [LMX adapter: archive.lm2:15894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15894) · [zdict.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-418) · [LMX adapter: archive.lm2:15894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15894)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a95b7bf003875787).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:418 (zstd: ZDICT_optimizeTrainFromBuffer_fastCover)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-418) · [LMX adapter: archive.lm2:15894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15894)

- [`archive\ZDICT_trainFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L15788)

  Train a dictionary from an array of samples. Redirect towards ZDICT_optimizeTrainFromBuffer_fastCover() single-threaded, with d=8, steps=4, f=20, and accel=1. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`.

  **Call shape [`ZDICT_trainFromBuffer`](../../docs/core_catalog/bindings/archive.lm2#L15788):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples)
  ```

  **C implementation:** [zstd.c:53835](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53835)

  Source: [zdict.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-190) · [LMX adapter: archive.lm2:15770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15770) · [zdict.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-210) · [LMX adapter: archive.lm2:15770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15770)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6b3f975322b406cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:210 (zstd: ZDICT_trainFromBuffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-210) · [LMX adapter: archive.lm2:15770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15770)

- [`archive\ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15813)

  Train a dictionary from an array of samples using the COVER algorithm. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`.

  **Call shape [`ZDICT_trainFromBuffer_cover`](../../docs/core_catalog/bindings/archive.lm2#L15813):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer_cover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  **C implementation:** [zstd.c:49452](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-49452)

  Source: [zdict.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-338) · [LMX adapter: archive.lm2:15793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15793) · [zdict.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-352) · [LMX adapter: archive.lm2:15793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15793)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_ea0c70926df0a9f3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:352 (zstd: ZDICT_trainFromBuffer_cover)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-352) · [LMX adapter: archive.lm2:15793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15793)

- [`archive\ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15838)

  Train a dictionary from an array of samples using a modified version of COVER algorithm. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. d and k are required. All other parameters are optional, will use default values if not provided The resulting dictionary will be saved into `dictBuffer`.

  **Call shape [`ZDICT_trainFromBuffer_fastCover`](../../docs/core_catalog/bindings/archive.lm2#L15838):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer_fastCover(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  **C implementation:** [zstd.c:52505](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-52505)

  Source: [zdict.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-379) · [LMX adapter: archive.lm2:15818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15818) · [zdict.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-395) · [LMX adapter: archive.lm2:15818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15818)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_adcd988bc86cb263).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:395 (zstd: ZDICT_trainFromBuffer_fastCover)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-395) · [LMX adapter: archive.lm2:15818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15818)

- [`archive\ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/bindings/archive.lm2#L15864)

  Train a dictionary from an array of samples. Samples must be stored concatenated in a single flat buffer `samplesBuffer`, supplied with an array of sizes `samplesSizes`, providing the size of each sample, in order. The resulting dictionary will be saved into `dictBuffer`. `parameters` is optional and can be provided with values set to 0 to mean "default".

  **Call shape [`ZDICT_trainFromBuffer_legacy`](../../docs/core_catalog/bindings/archive.lm2#L15864):**

  ```lm2
  archive\zstd\ZDICT_trainFromBuffer_legacy(input_dictBuffer input_dictBufferCapacity input_samplesBuffer input_samplesSizes input_nbSamples input_parameters)
  ```

  **C implementation:** [zstd.c:53812](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-53812)

  Source: [zdict.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-428) · [LMX adapter: archive.lm2:15843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15843) · [zdict.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-443) · [LMX adapter: archive.lm2:15843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15843)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6252951d0241d27c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zdict.h:443 (zstd: ZDICT_trainFromBuffer_legacy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzdict.h&lang=en#line-443) · [LMX adapter: archive.lm2:15843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15843)

- [`archive\getDictID_fromCDict`](../../docs/core_catalog/bindings/archive.lm2#L16480)

  Requires v1.5.0+ Provides the dictID of the dictionary loaded into `cdict`. If @return == 0, the dictionary is not conformant to Zstandard specification, or empty. Non-conformant dictionaries can still be loaded, but as content-only dictionaries.

  **Call shape [`ZSTD_getDictID_fromCDict`](../../docs/core_catalog/bindings/archive.lm2#L16480):**

  ```lm2
  archive\zstd\getDictID_fromCDict(input_cdict)
  ```

  **C implementation:** [zstd.c:29406](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29406)

  Source: [zstd.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1094) · [LMX adapter: archive.lm2:16472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16472) · [zstd.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1098) · [LMX adapter: archive.lm2:16472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16472)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_1a6f075cf11d4ffb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1098 (zstd: ZSTD_getDictID_fromCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1098) · [LMX adapter: archive.lm2:16472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16472)

- [`archive\getDictID_fromDDict`](../../docs/core_catalog/bindings/archive.lm2#L16522)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_getDictID_fromDDict`](../../docs/core_catalog/bindings/archive.lm2#L16522):**

  ```lm2
  archive\zstd\getDictID_fromDDict(input_ddict)
  ```

  **C implementation:** [zstd.c:43048](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43048)

  Source: [zstd.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1100) · [LMX adapter: archive.lm2:16514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16514) · [zstd.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1104) · [LMX adapter: archive.lm2:16514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16514)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6ae584679becb71d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1104 (zstd: ZSTD_getDictID_fromDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1104) · [LMX adapter: archive.lm2:16514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16514)

- [`archive\getDictID_fromDict`](../../docs/core_catalog/bindings/archive.lm2#L14508)

  Requires v1.4.0+ Provides the dictID stored within dictionary. if @return == 0, the dictionary is not conformant with Zstandard specification. It can still be loaded, but as a content-only dictionary.

  **Call shape [`ZSTD_getDictID_fromDict`](../../docs/core_catalog/bindings/archive.lm2#L14508):**

  ```lm2
  archive\zstd\getDictID_fromDict(input_dict input_dictSize)
  ```

  **C implementation:** [zstd.c:44819](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44819)

  Source: [zstd.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1088) · [LMX adapter: archive.lm2:14499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14499) · [zstd.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1092) · [LMX adapter: archive.lm2:14499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14499)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_041813f41e26ad9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1092 (zstd: ZSTD_getDictID_fromDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1092) · [LMX adapter: archive.lm2:14499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14499)

- [`archive\getDictID_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14565)

  Requires v1.4.0+ Provides the dictID required to decompressed the frame stored within `src`. If @return == 0, the dictID could not be decoded. This could for one of the following reasons : - The frame does not require a dictionary to be decoded (most common case). - The frame was built with dictID intentionally removed.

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

  **Call shape [`ZSTD_getDictID_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14565):**

  ```lm2
  archive\zstd\getDictID_fromFrame(input_src input_srcSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Requires v1.4.0+ Provides the dictID required to decompressed the frame stored within `src`. If @return == 0, the dictID could not be decoded. This could for one of the following reasons : - The frame does not require a dictionary to be decoded (most common case). - The frame was built with dictID intentionally removed.

  Whatever dictionary is necessary is a hidden piece of information. Note : this use case also happens when using a non-conformant dictionary. - `srcSize` is too small, and as a result, the frame header could not be decoded (only possible if `srcSize < ZSTD_FRAMEHEADERSIZE_MAX`). - This is not a Zstandard frame. When identifying the exact failure cause, it's possible to use ZSTD_getFrameHeader(), which will provide a more precise error code.

  </details>

  **C implementation:** [zstd.c:44839](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44839)

  Source: [zstd.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1106) · [LMX adapter: archive.lm2:14554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14554) · [zstd.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1116) · [LMX adapter: archive.lm2:14554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14554)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c5e192fbf915632c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1116 (zstd: ZSTD_getDictID_fromFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1116) · [LMX adapter: archive.lm2:14554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14554)

### Preparing and attaching dictionaries

| Arguments | Meaning and use |
| --- | --- |
| `cctx`, `dctx`, `cdict`, `ddict`, `streamPtr`, `zcs`, `streamHCPtr`, `zds` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dictSize`, `dict`, `dictBuffer`, `dictionary` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `customMem` | Allocators, a progress handler or a data-transfer callback. Supply callback state together with its handler. |
| `dictLoadMethod`, `dictContentType`, `workspace`, `workspaceSize`, `safeBuffer`, `maxDictSize` | The load mode distinguishes copying from referencing; content type distinguishes a prepared dictionary from raw bytes. workspace and safeBuffer supply explicitly sized storage. |

- [`archive\LZ4F_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L1578)

  stable since v1.10 When compressing multiple messages / blocks using the same dictionary, it's recommended to initialize it just once. LZ4_createCDict() will create a digested dictionary, ready to start future compression operations without startup delay. LZ4_CDict can be created once and shared by multiple threads concurrently, since its usage is read-only. can be released after LZ4_CDict creation, since its content is copied within CDict.

  **Result:** : digested dictionary for compression, or NULL if failed

  **Call shape [`LZ4F_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L1578):**

  ```lm2
  archive\lz4\LZ4F_createCDict(input_dictBuffer input_dictSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LZ4F_createCDict() :
  When compressing multiple messages / blocks with the same dictionary, it's recommended to load it just once.
  LZ4F_createCDict() will create a digested dictionary, ready to start future compression operations without startup delay.
  LZ4F_CDict can be created once and shared by multiple threads concurrently, since its usage is read-only.
  can be released after LZ4F_CDict creation, since its content is copied within CDict

  </details>

  **C implementation:** [lz4frame.c:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-742)

  Source: [lz4frame.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-736) · [lz4frame.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-703) · [LMX adapter: archive.lm2:1566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1566)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_3f7c1ab22daa31ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:708 (lz4: LZ4F_createCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-708) · [LMX adapter: archive.lm2:1566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1566)

- [`archive\LZ4F_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1344)

  -*************************************************** Dictionary compression ***************************************************

  **Call shape [`LZ4F_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1344):**

  ```lm2
  archive\lz4\LZ4F_createCDict_advanced(input_customMem input_dictBuffer input_dictSize)
  ```

  **C implementation:** [lz4frame.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-699)

  Source: [lz4frame.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-694) · [lz4frame.h:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-900) · [LMX adapter: archive.lm2:1332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1332)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2189444d6c02c9db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:900 (lz4: LZ4F_createCDict_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-900) · [LMX adapter: archive.lm2:1332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1332)

- [`archive\LZ4F_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L2803)

  **Call shape [`LZ4F_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L2803):**

  ```lm2
  archive\lz4\LZ4F_freeCDict(input_CDict)
  ```

  **C implementation:** [lz4frame.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-748)

  Source: [lz4frame.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-709) · [LMX adapter: archive.lm2:2799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2799)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_87a1ab23603124d8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:709 (lz4: LZ4F_freeCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-709) · [LMX adapter: archive.lm2:2799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2799)

- [`archive\attach_HC_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2163)

  stable since v1.10.0 This API allows for the efficient re-use of a static dictionary many times.

  **Call shape [`LZ4_attach_HC_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2163):**

  ```lm2
  archive\lz4\attach_HC_dictionary(input_working_stream input_dictionary_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Rather than re-loading the dictionary buffer into a working context before
  each compression, or copying a pre-loaded dictionary's LZ4_streamHC_t into a
  working LZ4_streamHC_t, this function introduces a no-copy setup mechanism,
  in which the working stream references the dictionary stream in-place.

  Several assumptions are made about the state of the dictionary stream.
  Currently, only streams which have been prepared by LZ4_loadDictHC() should
  be expected to work.

  Alternatively, the provided dictionary stream pointer may be NULL, in which
  case any existing dictionary stream is unset.

  A dictionary should only be attached to a stream without any history (i.e.,
  a stream that has just been reset).

  The dictionary will remain attached to the working stream only for the
  current stream session. Calls to LZ4_resetStreamHC_fast() or LZ4_initStreamHC()
  will remove the dictionary context association from the working stream. The dictionary
  stream (and source buffer) must remain in-place / accessible / unchanged
  through the lifetime of the stream session.

  </details>

  **C implementation:** [lz4hc.c:1763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1763)

  Source: [lz4hc.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-191) · [LMX adapter: archive.lm2:2154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2154) · [lz4hc.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-216) · [LMX adapter: archive.lm2:2154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2154)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_827d28a166c98c79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\attach_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2255)

  stable since v1.10.0

  **Call shape [`LZ4_attach_dictionary`](../../docs/core_catalog/bindings/archive.lm2#L2255):**

  ```lm2
  archive\lz4\attach_dictionary(input_workingStream input_dictionaryStream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This allows efficient re-use of a static dictionary multiple times.

  Rather than re-loading the dictionary buffer into a working context before
  each compression, or copying a pre-loaded dictionary's LZ4_stream_t into a
  working LZ4_stream_t, this function introduces a no-copy setup mechanism,
  in which the working stream references @dictionaryStream in-place.

  Several assumptions are made about the state of @dictionaryStream.
  Currently, only states which have been prepared by LZ4_loadDict() or
  LZ4_loadDictSlow() should be expected to work.

  Alternatively, the provided @dictionaryStream may be NULL,
  in which case any existing dictionary stream is unset.

  If a dictionary is provided, it replaces any pre-existing stream history.
  The dictionary contents are the only history that can be referenced and
  logically immediately precede the data compressed in the first subsequent
  compression call.

  The dictionary will only remain attached to the working stream through the
  first compression call, at the end of which it is cleared.
  stream (and source buffer) must remain in-place / accessible / unchanged
  through the completion of the compression session.

  Note: there is no equivalent LZ4_attach_*() method on the decompression side
  because there is no initialization cost, hence no need to share the cost across multiple sessions.
  To decompress LZ4 blocks using dictionary, attached or not,
  just employ the regular LZ4_setStreamDecode() for streaming,
  or the stateless LZ4_decompress_safe_usingDict() for one-shot decompression.

  </details>

  **C implementation:** [lz4.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1790)

  Source: [lz4.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-391) · [LMX adapter: archive.lm2:2247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2247) · [lz4.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-424) · [LMX adapter: archive.lm2:2247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2247)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_dffbd32229c9d603).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:424 (lz4: LZ4_attach_dictionary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-424) · [LMX adapter: archive.lm2:2247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2247)

- [`archive\loadDict`](../../docs/core_catalog/bindings/archive.lm2#L2182)

  Use this function to reference a static dictionary into LZ4_stream_t. The dictionary must remain available during compression. LZ4_loadDict() triggers a reset, so any previous data will be forgotten. The same dictionary will have to be loaded on decompression side for successful decoding. Dictionary are useful for better compression of small data (KB range). While LZ4 itself accepts any input as dictionary, dictionary efficiency is also a topic. When in doubt, employ the Zstandard's Dictionary Builder. Loading a size of 0 is allowed, and is the same as reset.

  **Result:** : loaded dictionary size, in bytes (note: only the last 64 KB are loaded)

  **Call shape [`LZ4_loadDict`](../../docs/core_catalog/bindings/archive.lm2#L2182):**

  ```lm2
  archive\lz4\loadDict(input_streamPtr input_dictionary input_dictSize)
  ```

  **C implementation:** [lz4.c:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1780)

  Source: [lz4.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-369) · [LMX adapter: archive.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2168) · [lz4.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-380) · [LMX adapter: archive.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2168)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_b474b88fc128f4f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:380 (lz4: LZ4_loadDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-380) · [LMX adapter: archive.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2168)

- [`archive\loadDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2043)

  LZ4_streamHCPtr is presumed properly initialized

  **Call shape [`LZ4_loadDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2043):**

  ```lm2
  archive\lz4\loadDictHC(input_streamHCPtr input_dictionary input_dictSize)
  ```

  **C implementation:** [lz4hc.c:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1732)

  Source: [lz4hc.c:1730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1730) · [lz4hc.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-161) · [LMX adapter: archive.lm2:2032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2032)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_b136e0761dcffdad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\loadDictSlow`](../../docs/core_catalog/bindings/archive.lm2#L2193)

  v1.10.0+ Same as LZ4_loadDict(), but uses a bit more cpu to reference the dictionary content more thoroughly. This is expected to slightly improve compression ratio. The extra-cpu cost is likely worth it if the dictionary is re-used across multiple sessions.

  **Result:** : loaded dictionary size, in bytes (note: only the last 64 KB are loaded)

  **Call shape [`LZ4_loadDictSlow`](../../docs/core_catalog/bindings/archive.lm2#L2193):**

  ```lm2
  archive\lz4\loadDictSlow(input_streamPtr input_dictionary input_dictSize)
  ```

  **C implementation:** [lz4.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1785)

  Source: [lz4.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-382) · [LMX adapter: archive.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2168) · [lz4.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-389) · [LMX adapter: archive.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2168)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_21664c960e7bcfe3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:389 (lz4: LZ4_loadDictSlow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-389) · [LMX adapter: archive.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2168)

- [`archive\saveDict`](../../docs/core_catalog/bindings/archive.lm2#L2242)

  If last 64KB data cannot be guaranteed to remain available at its current memory location, save it into a safer place (char* safeBuffer). This is schematically equivalent to a memcpy() followed by LZ4_loadDict(), but is much faster, because LZ4_saveDict() doesn't need to rebuild tables.

  **Result:** : saved dictionary size in bytes (necessarily <= maxDictSize), or 0 if error.

  : saved dictionary size in bytes (necessarily <= dictSize), or 0 if error.

  **Call shape [`LZ4_saveDict`](../../docs/core_catalog/bindings/archive.lm2#L2242):**

  ```lm2
  archive\lz4\saveDict(input_streamPtr input_safeBuffer input_maxDictSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LZ4_saveDict() :
  If previously compressed data block is not guaranteed to remain available at its memory location,
  save it into a safer place (char* safeBuffer).
  Note : no need to call LZ4_loadDict() afterwards, dictionary is immediately usable,
  one can therefore call LZ4_compress_fast_continue() right after.

  </details>

  **C implementation:** [lz4.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1965)

  Source: [lz4.c:1958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=en#line-1958) · [lz4.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-452) · [LMX adapter: archive.lm2:2228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2228)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_245644ee0e8808fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4.h:459 (lz4: LZ4_saveDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.h&lang=en#line-459) · [LMX adapter: archive.lm2:2228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2228)

- [`archive\saveDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2149)

  save history content (up to 64 KB) into a user-provided buffer @param safeBuffer.

  **Result:** value is the size of dictionary effectively saved (<= MIN(maxDictSize, 64 KB)).
  This function is always successful, and expects its arguments to be valid.
  To this end, let's remind that (NULL,0) is valid,
  but (NULL,!0) is not, and will result in a segfault (or assert() depending on compilation mode).

  **Call shape [`LZ4_saveDictHC`](../../docs/core_catalog/bindings/archive.lm2#L2149):**

  ```lm2
  archive\lz4\saveDictHC(input_streamHCPtr input_safeBuffer input_maxDictSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LZ4_saveDictHC :
  save history content
  into a user-provided buffer
  which is then used to continue compression

  </details>

  **C implementation:** [lz4hc.c:1856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1856)

  Source: [lz4hc.c:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=en#line-1851) · [lz4hc.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.h&lang=en#line-181) · [LMX adapter: archive.lm2:2135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2135)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_6a54d0b127fd9d33).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [Repository: lz4](https://github.com/lz4/lz4)

- [`archive\CCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14848)

  Requires v1.4.0+ Create an internal CDict from `dict` buffer. Decompression will have to use same dictionary.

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

  **Call shape [`ZSTD_CCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L14848):**

  ```lm2
  archive\zstd\CCtx_loadDictionary(input_cctx input_dict input_dictSize)
  ```

  **C implementation:** [zstd.c:24911](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24911)

  Source: [zstd.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1131) · [LMX adapter: archive.lm2:14827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14827) · [zstd.h:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1153) · [LMX adapter: archive.lm2:14827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14827)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_3f17413822328e60).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1153 (zstd: ZSTD_CCtx_loadDictionary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1153) · [LMX adapter: archive.lm2:14827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14827)

- [`archive\CCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14923)

  Requires v1.6.0+ Same as ZSTD_CCtx_loadDictionary(), but gives finer control over how to load the dictionary (by copy ? by reference ?) and how to interpret it (automatic ? force raw mode ? full mode only ?)

  **Call shape [`ZSTD_CCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14923):**

  ```lm2
  archive\zstd\CCtx_loadDictionary_advanced(input_cctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
  ```

  **C implementation:** [zstd.c:24873](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24873)

  Source: [zstd.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1166) · [LMX adapter: archive.lm2:14906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14906) · [zstd.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1170) · [LMX adapter: archive.lm2:14906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14906)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_607374ecf6587de3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1170 (zstd: ZSTD_CCtx_loadDictionary_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1170) · [LMX adapter: archive.lm2:14906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14906)

- [`archive\CCtx_refCDict`](../../docs/core_catalog/bindings/archive.lm2#L15253)

  Requires v1.4.0+ Reference a prepared dictionary, to be used for all future compressed frames. Note that compression parameters are enforced from within CDict, and supersede any compression parameter previously set within CCtx. The parameters ignored are labelled as "superseded-by-cdict" in the ZSTD_cParameter enum docs. The ignored parameters will be used again if the CCtx is returned to no-dictionary mode. The dictionary will remain valid for future compressed frames using same CCtx.

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
  Special : Referencing a NULL CDict means "return to no-dictionary mode".
  Note 1 : Currently, only one dictionary can be managed.
  Referencing a new dictionary effectively "discards" any previous one.
  Note 2 : CDict is just referenced, its lifetime must outlive its usage within CCtx.

  **Call shape [`ZSTD_CCtx_refCDict`](../../docs/core_catalog/bindings/archive.lm2#L15253):**

  ```lm2
  archive\zstd\CCtx_refCDict(input_cctx input_cdict)
  ```

  **C implementation:** [zstd.c:24918](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24918)

  Source: [zstd.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1172) · [LMX adapter: archive.lm2:15238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15238) · [zstd.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1184) · [LMX adapter: archive.lm2:15238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15238)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_62bb525677bb6a1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1184 (zstd: ZSTD_CCtx_refCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1184) · [LMX adapter: archive.lm2:15238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15238)

- [`archive\DCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15400)

  Requires v1.4.0+ Create an internal DDict from dict buffer, to be used to decompress all future frames. The dictionary remains valid for all future frames, until explicitly invalidated, or a new dictionary is loaded.

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()). Special : Adding a NULL (or 0-size) dictionary invalidates any previous dictionary,
  meaning "return to no-dictionary mode". Loading any dictionary also discards the multiple-DDict reference table,
  without disabling ZSTD_d_refMultipleDDicts.

  Note 1 : Loading a dictionary involves building tables,
  which has a non-negligible impact on CPU usage and latency. It's recommended to "load once, use many times", to amortize the cost
  Note 2 :`dict` content will be copied internally, so `dict` can be released after loading. Use ZSTD_DCtx_loadDictionary_byReference() to reference dictionary content instead.

  Note 3 : Use ZSTD_DCtx_loadDictionary_advanced() to take control of
  how dictionary content is loaded and interpreted.

  **Call shape [`ZSTD_DCtx_loadDictionary`](../../docs/core_catalog/bindings/archive.lm2#L15400):**

  ```lm2
  archive\zstd\DCtx_loadDictionary(input_dctx input_dict input_dictSize)
  ```

  **C implementation:** [zstd.c:44918](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44918)

  Source: [zstd.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1208) · [LMX adapter: archive.lm2:15381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381) · [zstd.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1225) · [LMX adapter: archive.lm2:15381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_cc837f674d445e3a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1225 (zstd: ZSTD_DCtx_loadDictionary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1225) · [LMX adapter: archive.lm2:15381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381)

- [`archive\DCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15484)

  Requires v1.6.0+ Same as ZSTD_DCtx_loadDictionary(), but gives direct control over how to load the dictionary (by copy ? by reference ?) and how to interpret it (automatic ? force raw mode ? full mode only ?).

  **Call shape [`ZSTD_DCtx_loadDictionary_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15484):**

  ```lm2
  archive\zstd\DCtx_loadDictionary_advanced(input_dctx input_dict input_dictSize input_dictLoadMethod input_dictContentType)
  ```

  **C implementation:** [zstd.c:44894](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44894)

  Source: [zstd.h:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1227) · [LMX adapter: archive.lm2:15467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15467) · [zstd.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1232) · [LMX adapter: archive.lm2:15467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15467)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_7ce5520a8506281b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1232 (zstd: ZSTD_DCtx_loadDictionary_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1232) · [LMX adapter: archive.lm2:15467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15467)

- [`archive\DCtx_refDDict`](../../docs/core_catalog/bindings/archive.lm2#L15606)

  Requires v1.4.0+ Reference a prepared dictionary, to be used to decompress next frames. In single-DDict mode, the dictionary remains active for decompression of future frames using the same DCtx.

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()).
  Special: referencing a NULL DDict means "return to no-dictionary mode".
  Note 2 : DDict is just referenced, its lifetime must outlive its usage from DCtx.

  **Call shape [`ZSTD_DCtx_refDDict`](../../docs/core_catalog/bindings/archive.lm2#L15606):**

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

  **C implementation:** [zstd.c:44978](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44978)

  Source: [zstd.h:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1234) · [LMX adapter: archive.lm2:15594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15594) · [zstd.h:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1258) · [LMX adapter: archive.lm2:15594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15594)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_32a0586a4f99cba0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1258 (zstd: ZSTD_DCtx_refDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1258) · [LMX adapter: archive.lm2:15594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15594)

- [`archive\createCDict`](../../docs/core_catalog/bindings/archive.lm2#L14699)

  When compressing multiple messages or blocks using the same dictionary, it's recommended to digest the dictionary only once, since it's a costly operation. ZSTD_createCDict() will create a state from digesting a dictionary. The resulting state can be used for future compression operations with very limited startup cost.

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

  **Call shape [`ZSTD_createCDict`](../../docs/core_catalog/bindings/archive.lm2#L14699):**

  ```lm2
  archive\zstd\createCDict(input_dictBuffer input_dictSize input_compressionLevel)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When compressing multiple messages or blocks using the same dictionary, it's recommended to digest the dictionary only once, since it's a costly operation. ZSTD_createCDict() will create a state from digesting a dictionary. The resulting state can be used for future compression operations with very limited startup cost.

  ZSTD_CDict can be created once and shared by multiple threads concurrently, since its usage is read-only. can be released after ZSTD_CDict creation, because its content is copied within CDict. Note 1 : Consider experimental function `ZSTD_createCDict_byReference()` if you prefer to not duplicate @dictBuffer content. Note 2 : A ZSTD_CDict can be created from an empty @dictBuffer, in which case the only thing that it transports is the @compressionLevel.

  This can be useful in a pipeline featuring ZSTD_compress_usingCDict() exclusively, expecting a ZSTD_CDict parameter with any data, including those without a known dictionary.

  </details>

  **C implementation:** [zstd.c:29307](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29307)

  Source: [zstd.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1022) · [LMX adapter: archive.lm2:14686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14686) · [zstd.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1034) · [LMX adapter: archive.lm2:14686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14686)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_06471215fc1afac5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1034 (zstd: ZSTD_createCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1034) · [LMX adapter: archive.lm2:14686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14686)

- [`archive\createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14661)

  **Call shape [`ZSTD_createCDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14661):**

  ```lm2
  archive\zstd\createCDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams input_customMem)
  ```

  **C implementation:** [zstd.c:29215](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29215)

  Source: [zstd.h:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1965) · [LMX adapter: archive.lm2:14644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14644)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b6bcc1abbb1b473e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1965 (zstd: ZSTD_createCDict_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1965) · [LMX adapter: archive.lm2:14644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14644)

- [`archive\createCDict_advanced2`](../../docs/core_catalog/bindings/archive.lm2#L14639)

  This API is temporary and is expected to change or disappear in the future!

  **Call shape [`ZSTD_createCDict_advanced2`](../../docs/core_catalog/bindings/archive.lm2#L14639):**

  ```lm2
  archive\zstd\createCDict_advanced2(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cctxParams input_customMem)
  ```

  **C implementation:** [zstd.c:29292](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29292)

  Source: [zstd.h:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1988) · [LMX adapter: archive.lm2:14621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14621) · [zstd.h:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1991) · [LMX adapter: archive.lm2:14621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14621)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5af12ec3d6fa4b3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1991 (zstd: ZSTD_createCDict_advanced2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1991) · [LMX adapter: archive.lm2:14621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14621)

- [`archive\createDDict`](../../docs/core_catalog/bindings/archive.lm2#L14462)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_createDDict`](../../docs/core_catalog/bindings/archive.lm2#L14462):**

  ```lm2
  archive\zstd\createDDict(input_dictBuffer input_dictSize)
  ```

  **C implementation:** [zstd.c:42976](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42976)

  Source: [zstd.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1055) · [LMX adapter: archive.lm2:14453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14453) · [zstd.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1058) · [LMX adapter: archive.lm2:14453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14453)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6a8ab66afd95b092).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1058 (zstd: ZSTD_createDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1058) · [LMX adapter: archive.lm2:14453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14453)

- [`archive\createDDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14681)

  **Call shape [`ZSTD_createDDict_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14681):**

  ```lm2
  archive\zstd\createDDict_advanced(input_dict input_dictSize input_dictLoadMethod input_dictContentType input_customMem)
  ```

  **C implementation:** [zstd.c:42960](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42960)

  Source: [zstd.h:1998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1998) · [LMX adapter: archive.lm2:14666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14666)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d7e3c880dff31b96).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1998 (zstd: ZSTD_createDDict_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1998) · [LMX adapter: archive.lm2:14666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14666)

- [`archive\estimateCDictSize`](../../docs/core_catalog/bindings/archive.lm2#L16156)

  ZSTD_estimate?DictSize() : ZSTD_estimateCDictSize() will bet that src size is relatively "small", and content is copied, like ZSTD_createCDict(). ZSTD_estimateCDictSize_advanced() makes it possible to control compression parameters precisely, like ZSTD_createCDict_advanced(). These estimates return an error code if dictSize is too large. Check the result with ZSTD_isError(). Note : dictionaries created by reference (`ZSTD_dlm_byRef`) are logically smaller.

  **Call shape [`ZSTD_estimateCDictSize`](../../docs/core_catalog/bindings/archive.lm2#L16156):**

  ```lm2
  archive\zstd\estimateCDictSize(input_dictSize input_compressionLevel)
  ```

  **C implementation:** [zstd.c:29109](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29109)

  Source: [zstd.h:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1884) · [LMX adapter: archive.lm2:16145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16145) · [zstd.h:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1891) · [LMX adapter: archive.lm2:16145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16145)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_7b98909dc81e2d4a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1891 (zstd: ZSTD_estimateCDictSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1891) · [LMX adapter: archive.lm2:16145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16145)

- [`archive\estimateCDictSize_advanced`](../../docs/core_catalog/bindings/archive.lm2#L16127)

  **Call shape [`ZSTD_estimateCDictSize_advanced`](../../docs/core_catalog/bindings/archive.lm2#L16127):**

  ```lm2
  archive\zstd\estimateCDictSize_advanced(input_dictSize input_cParams input_dictLoadMethod)
  ```

  **C implementation:** [zstd.c:29096](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29096)

  Source: [zstd.h:1892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1892) · [LMX adapter: archive.lm2:16117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16117)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5af7d6123f171e3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1892 (zstd: ZSTD_estimateCDictSize_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1892) · [LMX adapter: archive.lm2:16117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16117)

- [`archive\estimateDDictSize`](../../docs/core_catalog/bindings/archive.lm2#L16140)

  **Call shape [`ZSTD_estimateDDictSize`](../../docs/core_catalog/bindings/archive.lm2#L16140):**

  ```lm2
  archive\zstd\estimateDDictSize(input_dictSize input_dictLoadMethod)
  ```

  **C implementation:** [zstd.c:43030](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43030)

  Source: [zstd.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1893) · [LMX adapter: archive.lm2:16132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16132)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e774c65661fac9f3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1893 (zstd: ZSTD_estimateDDictSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1893) · [LMX adapter: archive.lm2:16132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16132)

- [`archive\freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L16335)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_freeCDict`](../../docs/core_catalog/bindings/archive.lm2#L16335):**

  ```lm2
  archive\zstd\freeCDict(input_CDict)
  ```

  **C implementation:** [zstd.c:29329](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29329)

  Source: [zstd.h:1037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1037) · [LMX adapter: archive.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16329) · [zstd.h:1040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1040) · [LMX adapter: archive.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16329)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b8f26b19fb621e5a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1040 (zstd: ZSTD_freeCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1040) · [LMX adapter: archive.lm2:16329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16329)

- [`archive\freeDDict`](../../docs/core_catalog/bindings/archive.lm2#L16391)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_freeDDict`](../../docs/core_catalog/bindings/archive.lm2#L16391):**

  ```lm2
  archive\zstd\freeDDict(input_ddict)
  ```

  **C implementation:** [zstd.c:43017](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43017)

  Source: [zstd.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1067) · [LMX adapter: archive.lm2:16385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16385) · [zstd.h:1070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1070) · [LMX adapter: archive.lm2:16385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16385)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8194a25f0ec8d847).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1070 (zstd: ZSTD_freeDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1070) · [LMX adapter: archive.lm2:16385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16385)

- [`archive\initCStream_usingCDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d73c0b39a455dd4a)

  **Call form `ZSTD_initCStream_usingCDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29614](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29614)

  Source: [zstd.h:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2765) · [LMX description: archives_zstd.lmx:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-215)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d73c0b39a455dd4a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2765 (zstd: ZSTD_initCStream_usingCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2765) · [LMX description: archives_zstd.lmx:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-215)

- [`archive\initCStream_usingCDict_advanced`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a2f606ed3fcaf549)

  **Call form `ZSTD_initCStream_usingCDict_advanced`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29600](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29600)

  Source: [zstd.h:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2781) · [LMX description: archives_zstd.lmx:216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-216)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a2f606ed3fcaf549).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2781 (zstd: ZSTD_initCStream_usingCDict_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2781) · [LMX description: archives_zstd.lmx:216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-216)

- [`archive\initCStream_usingDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_cc19338a9fd0065e)

  **Call form `ZSTD_initCStream_usingDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:29645](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29645)

  Source: [zstd.h:2732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2732) · [LMX description: archives_zstd.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_cc19338a9fd0065e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2732 (zstd: ZSTD_initCStream_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2732) · [LMX description: archives_zstd.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-217)

- [`archive\initDStream_usingDDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_db92c717ae962271)

  **Call form `ZSTD_initDStream_usingDDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:44959](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44959)

  Source: [zstd.h:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2864) · [LMX description: archives_zstd.lmx:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-219)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_db92c717ae962271).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2864 (zstd: ZSTD_initDStream_usingDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2864) · [LMX description: archives_zstd.lmx:219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-219)

- [`archive\initDStream_usingDict`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bf58228fbdd4a13d)

  **Call form `ZSTD_initDStream_usingDict`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:44939](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44939)

  Source: [zstd.h:2853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2853) · [LMX description: archives_zstd.lmx:220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-220)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bf58228fbdd4a13d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2853 (zstd: ZSTD_initDStream_usingDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2853) · [LMX description: archives_zstd.lmx:220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-220)

- [`archive\initStaticCDict`](../../docs/core_catalog/bindings/archive.lm2#L15963)

  **Call shape [`ZSTD_initStaticCDict`](../../docs/core_catalog/bindings/archive.lm2#L15963):**

  ```lm2
  archive\zstd\initStaticCDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType input_cParams)
  ```

  **C implementation:** [zstd.c:29355](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29355)

  Source: [zstd.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1925) · [LMX adapter: archive.lm2:15942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15942) · [zstd.c:29349](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29349)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_fa5375ef900d0d39).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1925 (zstd: ZSTD_initStaticCDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1925) · [LMX adapter: archive.lm2:15942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15942)

- [`archive\initStaticDDict`](../../docs/core_catalog/bindings/archive.lm2#L15985)

  **Call shape [`ZSTD_initStaticDDict`](../../docs/core_catalog/bindings/archive.lm2#L15985):**

  ```lm2
  archive\zstd\initStaticDDict(input_workspace input_workspaceSize input_dict input_dictSize input_dictLoadMethod input_dictContentType)
  ```

  **C implementation:** [zstd.c:42993](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42993)

  Source: [zstd.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1932) · [LMX adapter: archive.lm2:15968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15968)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c4f5334b719e9e88).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1932 (zstd: ZSTD_initStaticDDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1932) · [LMX adapter: archive.lm2:15968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15968)

- [`archive\sizeof_CDict`](../../docs/core_catalog/bindings/archive.lm2#L16468)

  **Call shape [`ZSTD_sizeof_CDict`](../../docs/core_catalog/bindings/archive.lm2#L16468):**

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

  **C implementation:** [zstd.c:29115](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29115)

  Source: [zstd.h:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1310) · [LMX adapter: archive.lm2:16463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16463)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8fe3f13389cb8466).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1310 (zstd: ZSTD_sizeof_CDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1310) · [LMX adapter: archive.lm2:16463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16463)

- [`archive\sizeof_DDict`](../../docs/core_catalog/bindings/archive.lm2#L16510)

  **Call shape [`ZSTD_sizeof_DDict`](../../docs/core_catalog/bindings/archive.lm2#L16510):**

  ```lm2
  archive\zstd\sizeof_DDict(input_ddict)
  ```

  **C implementation:** [zstd.c:43038](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43038)

  Source: [zstd.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1311) · [LMX adapter: archive.lm2:16505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16505)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_072bdc2ab5be510c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1311 (zstd: ZSTD_sizeof_DDict)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1311) · [LMX adapter: archive.lm2:16505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16505)

- [`archive\CCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14857)

  Same as ZSTD_CCtx_loadDictionary(), but dictionary content is referenced, instead of being copied into CCtx. It saves some memory, but also requires that `dict` outlives its usage within `cctx`

  **Call shape [`ZSTD_CCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14857):**

  ```lm2
  archive\zstd\CCtx_loadDictionary_byReference(input_cctx input_dict input_dictSize)
  ```

  **C implementation:** [zstd.c:24904](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24904)

  Source: [zstd.h:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2086) · [LMX adapter: archive.lm2:14827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14827) · [zstd.h:2089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2089) · [LMX adapter: archive.lm2:14827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14827)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a586a20ce5d40c8b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2089 (zstd: ZSTD_CCtx_loadDictionary_byReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2089) · [LMX adapter: archive.lm2:14827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14827)

- [`archive\DCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L15410)

  Same as ZSTD_DCtx_loadDictionary(), but references `dict` content instead of copying it into `dctx`. This saves memory if `dict` remains around., However, it's imperative that `dict` remains accessible (and unmodified) while being used, so it must outlive decompression.

  **Call shape [`ZSTD_DCtx_loadDictionary_byReference`](../../docs/core_catalog/bindings/archive.lm2#L15410):**

  ```lm2
  archive\zstd\DCtx_loadDictionary_byReference(input_dctx input_dict input_dictSize)
  ```

  **C implementation:** [zstd.c:44913](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44913)

  Source: [zstd.h:2525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2525) · [LMX adapter: archive.lm2:15381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381) · [zstd.h:2530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2530) · [LMX adapter: archive.lm2:15381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c96cee22f3ba266f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2530 (zstd: ZSTD_DCtx_loadDictionary_byReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2530) · [LMX adapter: archive.lm2:15381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15381)

- [`archive\createCDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14709)

  Create a digested dictionary for compression Dictionary content is just referenced, not duplicated. As a consequence, `dictBuffer` **must** outlive CDict, and its content must remain unmodified throughout the lifetime of CDict. note: equivalent to ZSTD_createCDict_advanced(), with dictLoadMethod==ZSTD_dlm_byRef

  **Call shape [`ZSTD_createCDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14709):**

  ```lm2
  archive\zstd\createCDict_byReference(input_dictBuffer input_dictSize input_compressionLevel)
  ```

  **C implementation:** [zstd.c:29318](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-29318)

  Source: [zstd.h:2009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2009) · [LMX adapter: archive.lm2:14686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14686) · [zstd.h:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2015) · [LMX adapter: archive.lm2:14686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14686)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_64643ee7b93df014).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2015 (zstd: ZSTD_createCDict_byReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2015) · [LMX adapter: archive.lm2:14686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14686)

- [`archive\createDDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14471)

  Requires v1.6.0+ Create a digested dictionary, ready to start decompression operation without startup delay. Dictionary content is referenced, and therefore stays in dictBuffer. It is important that dictBuffer outlives DDict, it must remain read accessible throughout the lifetime of DDict

  **Call shape [`ZSTD_createDDict_byReference`](../../docs/core_catalog/bindings/archive.lm2#L14471):**

  ```lm2
  archive\zstd\createDDict_byReference(input_dictBuffer input_dictSize)
  ```

  **C implementation:** [zstd.c:42986](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-42986)

  Source: [zstd.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1060) · [LMX adapter: archive.lm2:14453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14453) · [zstd.h:1065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1065) · [LMX adapter: archive.lm2:14453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14453)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5b939b11f335548d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Dictionary coder](https://en.wikipedia.org/wiki/Dictionary_coder) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1065 (zstd: ZSTD_createDDict_byReference)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1065) · [LMX adapter: archive.lm2:14453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14453)

### Frame and block information

| Arguments | Meaning and use |
| --- | --- |
| `src`, `srcSize`, `srcBuffer`, `inStream` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `dstCapacity`, `dst`, `dstBuffer` | Destination storage and available capacity in bytes. The actual output length is obtained separately from the return value or the counter specified by the method contract. |
| `p`, `cctx`, `dctx` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `dict`, `dictSize` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `zfhPtr`, `magicVariant`, `frameInfoPtr`, `frameInfo`, `header`, `headerSizeRes`, `blockSizeID`, `format` | Frame/header information filled by the reader; block-size identifiers and header variants select the required mode. |

- [`archive\LZ4F_flush`](../../docs/core_catalog/bindings/archive.lm2#L1791)

  When data must be generated and sent immediately, without waiting for a block to be completely filled, it's possible to call LZ4_flush(). It will immediately compress any data buffered within cctx. Each invocation fills dstBuffer, or completes the flush (v1.11.0+) : while it returns dstCapacity, output may remain : invoke LZ4F_flush() again, with any dstCapacity.

  **Result:** : nb of bytes written into dstBuffer (can be zero, when there is no data stored within cctx)
  or an error code if it fails (which can be tested using LZ4F_isError())
  dstCapacity == 0 is rejected (LZ4F_ERROR_dstCapacity_tooSmall) when output remains, without modifying the frame.
  LZ4F_flush() requires a frame in progress.

  **Call shape [`LZ4F_flush`](../../docs/core_catalog/bindings/archive.lm2#L1791):**

  ```lm2
  archive\lz4\LZ4F_flush(input_cctx input_dstBuffer input_dstCapacity input_cOptPtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When data must be generated and sent immediately, without waiting for a block to be completely filled, it's possible to call LZ4_flush(). It will immediately compress any data buffered within cctx. Each invocation fills dstBuffer, or completes the flush (v1.11.0+) : while it returns dstCapacity, output may remain : invoke LZ4F_flush() again, with any dstCapacity.

  In single-threaded mode, a single invocation completes the flush when dstCapacity >= LZ4F_compressBound(0, prefsPtr). The first invocation compresses buffered input : after it returns, input is no longer read (see LZ4F_srcStableUntilFlush). LZ4F_compressUpdate() may follow an incomplete flush : remaining output comes first. `cOptPtr` is optional : it's possible to provide NULL, all options will be set to default.

  LZ4F_flush() :
  When compressed data must be sent immediately, without waiting for a block to be filled,
  invoke LZ4F_flush(), which will immediately compress any remaining data stored within LZ4F_cctx. The invocation fills @dstBuffer, or completes the flush :
  as long as it returns @dstCapacity, output may remain : invoke LZ4F_flush() again. The first invocation sets the flush point : input retained within cctx is compressed (all jobs completed).

  The result of the function is the number of bytes written into dstBuffer. It can be zero, this means there was no data left within LZ4F_cctx. The function outputs an error code if it fails (can be tested using LZ4F_isError())
  A single invocation completes the flush when dstCapacity >= LZ4F_compressBound(0, preferencesPtr).
  dstCapacity == 0 is rejected (dstCapacity_tooSmall) when there is something to flush, without modifying the frame.

  LZ4F_compressOptions_t* is optional : NULL is a valid argument.

  </details>

  **C implementation:** [lz4frame.c:2619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2619)

  Source: [lz4frame.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2606) · [lz4frame.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-434) · [LMX adapter: archive.lm2:1754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1754)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_ec3c95732054f619).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:448 (lz4: LZ4F_flush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-448) · [LMX adapter: archive.lm2:1754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1754)

- [`archive\LZ4F_getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L1037)

  **Result:** , in scalar format (size_t),
  the maximum block size associated with @blockSizeID,
  or an error code (can be tested using LZ4F_isError()) if @blockSizeID is invalid.

  **Call shape [`LZ4F_getBlockSize`](../../docs/core_catalog/bindings/archive.lm2#L1037):**

  ```lm2
  archive\lz4\LZ4F_getBlockSize(input_blockSizeID)
  ```

  **C implementation:** [lz4frame.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-411)

  Source: [lz4frame.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-821) · [LMX adapter: archive.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1030) · [lz4frame.h:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-826) · [LMX adapter: archive.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1030)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_b5fdfcd9b267dfe1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:826 (lz4: LZ4F_getBlockSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-826) · [LMX adapter: archive.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1030)

- [`archive\LZ4F_getFrameInfo`](../../docs/core_catalog/bindings/archive.lm2#L1842)

  This function extracts frame parameters (max blockSize, dictID, etc.). Its usage is optional: user can also invoke LZ4F_decompress() directly.

  **Result:** : a hint about how many srcSize bytes LZ4F_decompress() expects for next call,
  or an error code which can be tested using LZ4F_isError().
  note 1 : in case of error, dctx is not modified. Decoding operation can resume from beginning safely.
  note 2 : frame parameters are *copied into* an already allocated LZ4F_frameInfo_t structure.

  : an hint about how many srcSize bytes LZ4F_decompress() expects for next call,
  or an error code which can be tested using LZ4F_isError()
  note 1 : in case of error, dctx is not modified. Decoding operations can resume from where they stopped.
  note 2 : frame parameters are *copied into* an already allocated LZ4F_frameInfo_t structure.

  **Call shape [`LZ4F_getFrameInfo`](../../docs/core_catalog/bindings/archive.lm2#L1842):**

  ```lm2
  archive\lz4\LZ4F_getFrameInfo(input_dctx input_frameInfoPtr input_srcBuffer input_srcSizePtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Extracted information will fill an existing LZ4F_frameInfo_t structure.
  This can be useful for allocation and dictionary identification purposes.

  LZ4F_getFrameInfo() can work in the following situations :

  1) At the beginning of a new frame, before any invocation of LZ4F_decompress().
  It will decode header from `srcBuffer`,
  consuming the header and starting the decoding process.

  Input size must be large enough to contain the full frame header.
  Frame header size can be known beforehand by LZ4F_headerSize().
  Frame header size is variable, but is guaranteed to be >= LZ4F_HEADER_SIZE_MIN bytes,
  and not more than <= LZ4F_HEADER_SIZE_MAX bytes.
  Hence, blindly providing LZ4F_HEADER_SIZE_MAX bytes or more will always work.
  It's allowed to provide more input data than the header size,
  LZ4F_getFrameInfo() will only consume the header.

  If input size is not large enough,
  aka if it's smaller than header size,
  function will fail and return an error code.

  2) After decoding has been started,
  it's possible to invoke LZ4F_getFrameInfo() anytime
  to extract already decoded frame parameters stored within dctx.

  Note that, if decoding has barely started,
  and not yet read enough information to decode the header,
  LZ4F_getFrameInfo() will fail.

  The number of bytes consumed from srcBuffer will be updated in *srcSizePtr (necessarily <= original value).
  LZ4F_getFrameInfo() only consumes bytes when decoding has not yet started,
  and when decoding the header has been successful.
  Decompression must then resume from (srcBuffer + *srcSizePtr).

  LZ4F_getFrameInfo() :
  This function extracts frame parameters (max blockSize, frame checksum, etc.).
  Usage is optional. Objective is to provide relevant information for allocation purposes.
  This function works in 2 situations :
  - At the beginning of a new frame, in which case it will decode this information from `srcBuffer`, and start the decoding process.
  Amount of input data provided must be large enough to successfully decode the frame header.
  A header size is variable, but is guaranteed to be <= LZ4F_HEADER_SIZE_MAX bytes. It's possible to provide more input data than this minimum.
  - After decoding has been started. In which case, no input is read, frame parameters are extracted from dctx.
  The number of bytes consumed from srcBuffer will be updated within *srcSizePtr (necessarily <= original value).
  Decompression must resume from (srcBuffer + *srcSizePtr).

  </details>

  **C implementation:** [lz4frame.c:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2961)

  Source: [lz4frame.c:2946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2946) · [lz4frame.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-523) · [LMX adapter: archive.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1820)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_81734c5f1e7c9f60).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:567 (lz4: LZ4F_getFrameInfo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-567) · [LMX adapter: archive.lm2:1820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1820)

- [`archive\LZ4F_headerSize`](../../docs/core_catalog/bindings/archive.lm2#L1594)

  v1.9.0+ Provide the header size of a frame starting at `src`. `srcSize` must be >= LZ4F_MIN_SIZE_TO_KNOW_HEADER_LENGTH, which is enough to decode the header length.

  **Result:** : size of frame header
  or an error code, which can be tested using LZ4F_isError()
  note : Frame header size is variable, but is guaranteed to be
  >= LZ4F_HEADER_SIZE_MIN bytes, and <= LZ4F_HEADER_SIZE_MAX bytes.

  : size of frame header
  or an error code, which can be tested using LZ4F_isError()

  **Call shape [`LZ4F_headerSize`](../../docs/core_catalog/bindings/archive.lm2#L1594):**

  ```lm2
  archive\lz4\LZ4F_headerSize(input_src input_srcSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  LZ4F_headerSize() :

  </details>

  **C implementation:** [lz4frame.c:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2920)

  Source: [lz4frame.c:2916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2916) · [lz4frame.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-512) · [LMX adapter: archive.lm2:1582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1582)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_f89a1e927bcd6da3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:521 (lz4: LZ4F_headerSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-521) · [LMX adapter: archive.lm2:1582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1582)

- [`archive\LZ4F_resumeFrame`](../../docs/core_catalog/bindings/archive.lm2#L1931)

  v1.11.0+ Prepares @dctx to decode a frame starting from one of its blocks, instead of from its beginning. Typical use case is random access, using information recorded during a previous decoding pass.

  **Result:** : 0, or an error code (can be tested using LZ4F_isError())

  **Call shape [`LZ4F_resumeFrame`](../../docs/core_catalog/bindings/archive.lm2#L1931):**

  ```lm2
  archive\lz4\LZ4F_resumeFrame(input_dctx input_frameInfo input_decodedPos input_dict input_dictSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  v1.11.0+ Prepares @dctx to decode a frame starting from one of its blocks, instead of from its beginning. Typical use case is random access, using information recorded during a previous decoding pass.

  Block starts can be located by providing LZ4F_decompress() with exactly the hinted amount of input : decoding then stops right after a block header (the block starts at the beginning of this header). : frame parameters, as provided by LZ4F_getFrameInfo(). : position of the block within the frame's decoded content. , @dictSize : data the block may refer to, which must be saved during the previous decoding pass : - linked blocks : a copy of the (up to) 64 KB decoded right before the block. When less than 64 KB were decoded, they must be preceded by the end of the frame's dictionary, if any.

  Saving 64 KB per resume point is the cost of random access within frames using linked blocks. - independent blocks : the frame's dictionary if any, or NULL. No history needed. must remain accessible until the end of the frame. Then, provide LZ4F_decompress() with compressed data starting at the block header.

  Block checksums and content size remain verified, but the content checksum, which covers the whole frame, is skipped. Any decoding in progress within @dctx is abandoned.

  LZ4F_resumeFrame() :
  see lz4frame.h (static section)

  </details>

  **C implementation:** [lz4frame.c:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-3600)

  Source: [lz4frame.c:3598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-3598) · [lz4frame.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-850) · [LMX adapter: archive.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1910)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_50eaa9b6efe028c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:870 (lz4: LZ4F_resumeFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-870) · [LMX adapter: archive.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1910)

- [`archive\MatchFinder_MoveBlock`](../../docs/core_catalog/bindings/archive.lm2#L7262)

  Byte *MatchFinder_GetPointerToCurrentPos(CMatchFinder *p);

  **Call shape [`MatchFinder_MoveBlock`](../../docs/core_catalog/bindings/archive.lm2#L7262):**

  ```lm2
  archive\lzma_sdk\MatchFinder_MoveBlock(input_p)
  ```

  Source: [LzFind.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-68) · [LMX adapter: archive.lm2:7237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7237) · [LzFind.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzFind.h&lang=en#line-69) · [LMX adapter: archive.lm2:7237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7237)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2f61eaf6328d196d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzBlock_Parse`](../../docs/core_catalog/bindings/archive.lm2#L6221)

  **Call shape [`XzBlock_Parse`](../../docs/core_catalog/bindings/archive.lm2#L6221):**

  ```lm2
  archive\lzma_sdk\XzBlock_Parse(input_p input_header)
  ```

  Source: [Xz.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-58) · [LMX adapter: archive.lm2:6213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6213) · [Xz.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-51) · [LMX adapter: archive.lm2:6213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6213)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_384306a894335c5d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzBlock_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6208)

  **Call shape [`XzBlock_ReadHeader`](../../docs/core_catalog/bindings/archive.lm2#L6208):**

  ```lm2
  archive\lzma_sdk\XzBlock_ReadHeader(input_p input_inStream input_isIndex input_headerSizeRes)
  ```

  Source: [Xz.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-59) · [LMX adapter: archive.lm2:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6196) · [Xz.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-51) · [LMX adapter: archive.lm2:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-6196)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b5a103ed4d363a4a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_GetNumBlocks`](../../docs/core_catalog/bindings/archive.lm2#L7747)

  **Call shape [`Xzs_GetNumBlocks`](../../docs/core_catalog/bindings/archive.lm2#L7747):**

  ```lm2
  archive\lzma_sdk\Xzs_GetNumBlocks(input_p)
  ```

  Source: [Xz.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-149) · [LMX adapter: archive.lm2:7741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7741) · [Xz.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXz.h&lang=en#line-138) · [LMX adapter: archive.lm2:7741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-7741)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b4022215fd42b336).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZMA](https://en.wikipedia.org/wiki/LZMA) · [Repository: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\estimateDStreamSize_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14529)

  **Call shape [`ZSTD_estimateDStreamSize_fromFrame`](../../docs/core_catalog/bindings/archive.lm2#L14529):**

  ```lm2
  archive\zstd\estimateDStreamSize_fromFrame(input_src input_srcSize)
  ```

  **C implementation:** [zstd.c:45208](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45208)

  Source: [zstd.h:1882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1882) · [LMX adapter: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a522d9c627454efb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1882 (zstd: ZSTD_estimateDStreamSize_fromFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1882) · [LMX adapter: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)

- [`archive\frameHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14550)

  srcSize must be large enough, aka >= ZSTD_FRAMEHEADERSIZE_PREFIX.

  **Result:** : size of the Frame Header,
  or an error code (if srcSize is too small)

  **Call shape [`ZSTD_frameHeaderSize`](../../docs/core_catalog/bindings/archive.lm2#L14550):**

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

  **C implementation:** [zstd.c:43578](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43578)

  Source: [zstd.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1594) · [LMX adapter: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512) · [zstd.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1598) · [LMX adapter: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d0600b77263e088d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1598 (zstd: ZSTD_frameHeaderSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1598) · [LMX adapter: archive.lm2:14512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14512)

- [`archive\getBlockSize`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6d220f0cceac8118)

  **Call form `ZSTD_getBlockSize`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:28410](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28410)

  Source: [zstd.h:3283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3283) · [LMX description: archives_zstd.lmx:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-197)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6d220f0cceac8118).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3283 (zstd: ZSTD_getBlockSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3283) · [LMX description: archives_zstd.lmx:197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-197)

- [`archive\getFrameContentSize`](../../docs/core_catalog/bindings/archive.lm2#L14616)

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

  Supply the input files. The `dictionary_*` examples also need a dictionary file. Example license — BSD-3-Clause.

  **Call shape [`ZSTD_getFrameContentSize`](../../docs/core_catalog/bindings/archive.lm2#L14616):**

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

  **C implementation:** [zstd.c:43712](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43712)

  Source: [zstd.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-179) · [LMX adapter: archive.lm2:14569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569) · [zstd.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-205) · [LMX adapter: archive.lm2:14569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_13af5c9a3b508a69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:205 (zstd: ZSTD_getFrameContentSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-205) · [LMX adapter: archive.lm2:14569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14569)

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-frame-size.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzstd-frame-size.lm3&lang=en&ref=main#line-1)

- [`archive\getFrameHeader`](../../docs/core_catalog/bindings/archive.lm2#L15672)

  Requires v1.6.0+ decode Frame Header into `zfhPtr`, or requires larger `srcSize`.

  **Result:** : 0 => header is complete, `zfhPtr` is correctly filled,
  >0 => `srcSize` is too small, @return value is the wanted `srcSize` amount, `zfhPtr` is not filled,
  or an error code, which can be tested using ZSTD_isError()

  **Call shape [`ZSTD_getFrameHeader`](../../docs/core_catalog/bindings/archive.lm2#L15672):**

  ```lm2
  archive\zstd\getFrameHeader(input_zfhPtr input_src input_srcSize)
  ```

  **C implementation:** [zstd.c:43702](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43702)

  Source: [zstd.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-244) · [LMX adapter: archive.lm2:15659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15659) · [zstd.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-249) · [LMX adapter: archive.lm2:15659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15659)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a271e91beaeb99ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:249 (zstd: ZSTD_getFrameHeader)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-249) · [LMX adapter: archive.lm2:15659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15659)

- [`archive\getFrameHeader_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15690)

  same as ZSTD_getFrameHeader(), with added capability to select a format (like ZSTD_f_zstd1_magicless)

  **Call shape [`ZSTD_getFrameHeader_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15690):**

  ```lm2
  archive\zstd\getFrameHeader_advanced(input_zfhPtr input_src input_srcSize input_format)
  ```

  **C implementation:** [zstd.c:43590](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43590)

  Source: [zstd.h:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1600) · [LMX adapter: archive.lm2:15677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15677) · [zstd.h:1603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1603) · [LMX adapter: archive.lm2:15677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15677)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_2346f1c391c9ea22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1603 (zstd: ZSTD_getFrameHeader_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1603) · [LMX adapter: archive.lm2:15677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15677)

- [`archive\getFrameProgression`](../../docs/core_catalog/bindings/archive.lm2#L16432)

  tells how much data has been ingested (read from input) consumed (input actually compressed) and produced (output) for current frame. Note : (ingested - consumed) is amount of input data buffered internally, not yet compressed. Aggregates progression inside active worker threads.

  **Call shape [`ZSTD_getFrameProgression`](../../docs/core_catalog/bindings/archive.lm2#L16432):**

  ```lm2
  archive\zstd\getFrameProgression(input_cctx)
  ```

  **C implementation:** [zstd.c:25481](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25481)

  Source: [zstd.h:2818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2818) · [LMX adapter: archive.lm2:16424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16424) · [zstd.h:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2824) · [LMX adapter: archive.lm2:16424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16424)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_87f801e8240409ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2824 (zstd: ZSTD_getFrameProgression)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2824) · [LMX adapter: archive.lm2:16424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16424)

- [`archive\insertBlock`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_357cc420a044f45f)

  < insert uncompressed block into `dctx` history. Useful for multi-blocks decompression.

  **Call form `ZSTD_insertBlock`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:44029](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44029)

  Source: [zstd.h:3289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3289) · [LMX description: archives_zstd.lmx:227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-227)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_357cc420a044f45f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:3289 (zstd: ZSTD_insertBlock)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-3289) · [LMX description: archives_zstd.lmx:227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-227)

- [`archive\isFrame`](../../docs/core_catalog/bindings/archive.lm2#L14442)

  Tells if the content of `buffer` starts with a valid Frame Identifier. Note : Frame Identifier is 4 bytes. If `size < 4`, @return will always be 0. Note 2 : Legacy Frame Identifiers are considered valid only if Legacy Support is enabled. Note 3 : Skippable Frame Identifiers are considered valid.

  **Call shape [`ZSTD_isFrame`](../../docs/core_catalog/bindings/archive.lm2#L14442):**

  ```lm2
  archive\zstd\isFrame(input_buffer input_size)
  ```

  **C implementation:** [zstd.c:43528](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43528)

  Source: [zstd.h:2518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2518) · [LMX adapter: archive.lm2:14432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14432) · [zstd.h:2523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2523) · [LMX adapter: archive.lm2:14432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14432)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e42cdb55c836df41).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2523 (zstd: ZSTD_isFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2523) · [LMX adapter: archive.lm2:14432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14432)

- [`archive\isSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14449)

  Tells if the content of `buffer` starts with a valid Frame Identifier for a skippable frame.

  **Call shape [`ZSTD_isSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L14449):**

  ```lm2
  archive\zstd\isSkippableFrame(input_buffer input_size)
  ```

  **C implementation:** [zstd.c:43545](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43545)

  Source: [zstd.h:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1815) · [LMX adapter: archive.lm2:14432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14432) · [zstd.h:1818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1818) · [LMX adapter: archive.lm2:14432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14432)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9dad9af652a2116d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1818 (zstd: ZSTD_isSkippableFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1818) · [LMX adapter: archive.lm2:14432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14432)

- [`archive\mergeBlockDelimiters`](../../docs/core_catalog/bindings/archive.lm2#L15706)

  Given an array of ZSTD_Sequence, remove all sequences that represent block delimiters/last literals by merging them into the literals of the next sequence.

  **Result:** : number of sequences left after merging

  **Call shape [`ZSTD_mergeBlockDelimiters`](../../docs/core_catalog/bindings/archive.lm2#L15706):**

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

  **C implementation:** [zstd.c:27085](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-27085)

  Source: [zstd.h:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1699) · [LMX adapter: archive.lm2:15695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15695) · [zstd.h:1710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1710) · [LMX adapter: archive.lm2:15695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15695)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_78817dc0b704ec5a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1710 (zstd: ZSTD_mergeBlockDelimiters)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1710) · [LMX adapter: archive.lm2:15695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15695)

- [`archive\readSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L16079)

  Retrieves the content of a zstd skippable frame starting at @src, and writes it to @dst buffer.

  **Result:** : number of bytes written or a ZSTD error.

  **Call shape [`ZSTD_readSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L16079):**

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

  **C implementation:** [zstd.c:43757](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-43757)

  Source: [zstd.h:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1800) · [LMX adapter: archive.lm2:16062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16062) · [zstd.h:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1811) · [LMX adapter: archive.lm2:16062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16062)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_c2bf796aa3e0957d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1811 (zstd: ZSTD_readSkippableFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1811) · [LMX adapter: archive.lm2:16062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16062)

- [`archive\writeSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L16057)

  Generates a zstd skippable frame containing data given by src, and writes it to dst buffer.

  **Result:** : number of bytes written or a ZSTD error.

  **Call shape [`ZSTD_writeSkippableFrame`](../../docs/core_catalog/bindings/archive.lm2#L16057):**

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

  **C implementation:** [zstd.c:28284](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-28284)

  Source: [zstd.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1783) · [LMX adapter: archive.lm2:16042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16042) · [zstd.h:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1796) · [LMX adapter: archive.lm2:16042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16042)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8e7ef085db6d9595).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1796 (zstd: ZSTD_writeSkippableFrame)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1796) · [LMX adapter: archive.lm2:16042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16042)

### Error codes and messages

| Arguments | Meaning and use |
| --- | --- |
| `code`, `functionResult` | An operation result or extracted error code, checked or converted to an error name by the matching LZ4/Zstandard family. |

- [`archive\LZ4F_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L3012)

  former name, kept for compatibility

  **Call shape [`LZ4F_getErrorCode`](../../docs/core_catalog/bindings/archive.lm2#L3012):**

  ```lm2
  archive\lz4\LZ4F_getErrorCode(input_functionResult)
  ```

  <a id="worked-capi_9d8371761afd7873"></a>
  **LMX example · `LZ4F_getErrorCode`**

  Collect the inputs of `LZ4F_getErrorCode` in one method description.

  ```lm2
  ReadLZ4FGetErrorCode:
      size_t: functionResult
      return: archive\lz4\LZ4F_errorCodes
      run:
          return: archive\lz4\LZ4F_getErrorCode(functionResult)
  ```

  Calling `run` yields a `LZ4F_errorCodes` value that another method of the same input type can receive.

  **C implementation:** [lz4frame.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-362)

  Source: [lz4frame.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-812) · [LMX adapter: archive.lm2:3006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-3006) · [lz4frame.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-815) · [LMX adapter: archive.lm2:3006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-3006)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_9d8371761afd7873).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:815 (lz4: LZ4F_getErrorCode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-815) · [LMX adapter: archive.lm2:3006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-3006)

- [`archive\LZ4F_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L1108)

  < return error code string; for debugging

  **Call shape [`LZ4F_getErrorName`](../../docs/core_catalog/bindings/archive.lm2#L1108):**

  ```lm2
  archive\lz4\LZ4F_getErrorName(input_code)
  ```

  **C implementation:** [lz4frame.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-355)

  Source: [lz4frame.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-120) · [LMX adapter: archive.lm2:1102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1102)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_d0700752777414d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:120 (lz4: LZ4F_getErrorName)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-120) · [LMX adapter: archive.lm2:1102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1102)

- [`archive\LZ4F_isError`](../../docs/core_catalog/bindings/archive.lm2#L1118)

  < tells when a function result is an error code

  **Call shape [`LZ4F_isError`](../../docs/core_catalog/bindings/archive.lm2#L1118):**

  ```lm2
  archive\lz4\LZ4F_isError(input_code)
  ```

  **C implementation:** [lz4frame.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-350)

  Source: [lz4frame.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-119) · [LMX adapter: archive.lm2:1112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1112)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_961ebc4ec0dc51a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:119 (lz4: LZ4F_isError)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-119) · [LMX adapter: archive.lm2:1112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-1112)

### Parameters, memory and versions

| Arguments | Meaning and use |
| --- | --- |
| `srcSize` | Source bytes and their available length, or an input stream. In streaming APIs, input state also records the current read position. |
| `cctx`, `dctx` | The selected family’s encoder/decoder context or prepared dictionary. Streaming calls continue the state of this object. |
| `prefix`, `prefixSize`, `dictSize` | Dictionary or prefix contents and their byte length. With byReference variants, retain the original bytes for as long as the context uses them. |
| `params`, `param`, `value`, `compressionLevel`, `cctxParams`, `cParams`, `cparams`, `fparams` | A parameter set, the parameter identifier and its value. Compression, frame and decompression settings use different types. |

- [`archive\LZ4F_cctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2935)

  Context size inspection : v1.11.0+ These functions return the total memory footprint of the provided context.

  **Call shape [`LZ4F_cctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2935):**

  ```lm2
  archive\lz4\LZ4F_cctx_size(input_cctx)
  ```

  <a id="worked-capi_90399fc52058e896"></a>
  **LMX example · `LZ4F_cctx_size`**

  Compare the result of `LZ4F_cctx_size` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := archive\lz4\LZ4F_cctx_size(cctx)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [lz4frame.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-905)

  Source: [lz4frame.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-902) · [LMX adapter: archive.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2928) · [lz4frame.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-905) · [LMX adapter: archive.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2928)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_90399fc52058e896).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:905 (lz4: LZ4F_cctx_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-905) · [LMX adapter: archive.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2928)

- [`archive\LZ4F_dctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2946)

  **Call shape [`LZ4F_dctx_size`](../../docs/core_catalog/bindings/archive.lm2#L2946):**

  ```lm2
  archive\lz4\LZ4F_dctx_size(input_dctx)
  ```

  **C implementation:** [lz4frame.c:2795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-2795)

  Source: [lz4frame.h:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-906) · [LMX adapter: archive.lm2:2940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2940)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_19025645f5c9748a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:906 (lz4: LZ4F_dctx_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-906) · [LMX adapter: archive.lm2:2940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2940)

- [`archive\LZ4F_getMaxNbWorkers`](../../docs/core_catalog/bindings/archive.lm2#L2783)

  v1.11.0+ (experimental, see LZ4F_preferences_t.nbWorkers)

  **Result:** : the maximum nb of worker threads a compression context can employ :
  0 when this library is compiled without multi-threading support (LZ4F_MULTITHREAD),
  otherwise the cap applied to LZ4F_preferences_t.nbWorkers (1024, or 128 on 32-bit systems).

  **Call shape [`LZ4F_getMaxNbWorkers`](../../docs/core_catalog/bindings/archive.lm2#L2783):**

  ```lm2
  archive\lz4\LZ4F_getMaxNbWorkers()
  ```

  **C implementation:** [lz4frame.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-510)

  Source: [lz4frame.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-828) · [LMX adapter: archive.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2774) · [lz4frame.h:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-833) · [LMX adapter: archive.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2774)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4feb96acae0c09df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:833 (lz4: LZ4F_getMaxNbWorkers)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-833) · [LMX adapter: archive.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2774)

- [`archive\LZ4F_getVersion`](../../docs/core_catalog/bindings/archive.lm2#L2788)

  **Call shape [`LZ4F_getVersion`](../../docs/core_catalog/bindings/archive.lm2#L2788):**

  ```lm2
  archive\lz4\LZ4F_getVersion()
  ```

  **C implementation:** [lz4frame.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=en#line-407)

  Source: [lz4frame.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-337) · [LMX adapter: archive.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2774)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_6c992c810a9d4bf8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: LZ4 (compression algorithm)](https://en.wikipedia.org/wiki/LZ4_%28compression_algorithm%29) · [C source: lz4frame.h:337 (lz4: LZ4F_getVersion)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.h&lang=en#line-337) · [LMX adapter: archive.lm2:2774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-2774)

- [`archive\CCtxParams_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L16112)

  Similar to ZSTD_CCtx_getParameter. Get the requested value of one compression parameter, selected by enum ZSTD_cParameter.

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

  **Call shape [`ZSTD_CCtxParams_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L16112):**

  ```lm2
  archive\zstd\CCtxParams_getParameter(input_params input_param input_value)
  ```

  **C implementation:** [zstd.c:24611](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24611)

  Source: [zstd.h:2484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2484) · [LMX adapter: archive.lm2:16100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16100) · [zstd.h:2489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2489) · [LMX adapter: archive.lm2:16100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16100)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_ded0f917ca2b318a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2489 (zstd: ZSTD_CCtxParams_getParameter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2489) · [LMX adapter: archive.lm2:16100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16100)

- [`archive\CCtxParams_init`](../../docs/core_catalog/bindings/archive.lm2#L14973)

  Initializes the compression parameters of cctxParams according to compression level. All other parameters are reset to their default values.

  **Call shape [`ZSTD_CCtxParams_init`](../../docs/core_catalog/bindings/archive.lm2#L14973):**

  ```lm2
  archive\zstd\CCtxParams_init(input_cctxParams input_compressionLevel)
  ```

  **C implementation:** [zstd.c:23941](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23941)

  Source: [zstd.h:2462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2462) · [LMX adapter: archive.lm2:14964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14964) · [zstd.h:2466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2466) · [LMX adapter: archive.lm2:14964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14964)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_801eefdd93e7c15b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2466 (zstd: ZSTD_CCtxParams_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2466) · [LMX adapter: archive.lm2:14964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14964)

- [`archive\CCtxParams_init_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14959)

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

  Enable the advanced Zstandard interface. The method creates a parameter set, checks the status and releases the set. Compression is a separate step.

  **Call shape [`ZSTD_CCtxParams_init_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14959):**

  ```lm2
  archive\zstd\CCtxParams_init_advanced(input_cctxParams input_params)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This declaration belongs to the advanced API selected by ZSTD_STATIC_LINKING_ONLY in the retained header. The native include/build profile must select that declaration.

  </details>

  **C implementation:** [zstd.c:23978](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23978)

  Source: [zstd.c:23978](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23978) · [zstd.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2468) · [LMX adapter: archive.lm2:14945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14945)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_69505a85fb6391d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2472 (zstd: ZSTD_CCtxParams_init_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2472) · [LMX adapter: archive.lm2:14945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14945)

- [`archive\CCtxParams_reset`](../../docs/core_catalog/bindings/archive.lm2#L16318)

  Reset params to default values.

  **Call shape [`ZSTD_CCtxParams_reset`](../../docs/core_catalog/bindings/archive.lm2#L16318):**

  ```lm2
  archive\zstd\CCtxParams_reset(input_params)
  ```

  **C implementation:** [zstd.c:23936](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23936)

  Source: [zstd.h:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2457) · [LMX adapter: archive.lm2:16312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16312) · [zstd.h:2460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2460) · [LMX adapter: archive.lm2:16312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16312)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_f8f424ebeb24753e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2460 (zstd: ZSTD_CCtxParams_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2460) · [LMX adapter: archive.lm2:16312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16312)

- [`archive\CCtxParams_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14940)

  Requires v1.4.0+ Similar to ZSTD_CCtx_setParameter. Set one compression parameter, selected by enum ZSTD_cParameter. Parameters must be applied to a ZSTD_CCtx using ZSTD_CCtx_setParametersUsingCCtxParams().

  **Result:** : a code representing success or failure (which can be tested with
  ZSTD_isError()).

  **Call shape [`ZSTD_CCtxParams_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14940):**

  ```lm2
  archive\zstd\CCtxParams_setParameter(input_params input_param input_value)
  ```

  **C implementation:** [zstd.c:24353](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24353)

  Source: [zstd.h:2474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2474) · [LMX adapter: archive.lm2:14928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14928) · [zstd.h:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2482) · [LMX adapter: archive.lm2:14928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14928)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_2970801b0014132e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2482 (zstd: ZSTD_CCtxParams_setParameter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2482) · [LMX adapter: archive.lm2:14928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14928)

- [`archive\CCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L16095)

  Get the requested compression parameter value, selected by enum ZSTD_cParameter, and store it into int* value.

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

  **Call shape [`ZSTD_CCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L16095):**

  ```lm2
  archive\zstd\CCtx_getParameter(input_cctx input_param input_value)
  ```

  **C implementation:** [zstd.c:24606](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24606)

  Source: [zstd.h:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2429) · [LMX adapter: archive.lm2:16084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16084) · [zstd.h:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2434) · [LMX adapter: archive.lm2:16084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16084)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a84059c77d420e5f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2434 (zstd: ZSTD_CCtx_getParameter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2434) · [LMX adapter: archive.lm2:16084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16084)

- [`archive\CCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L14882)

  Requires v1.4.0+ Reference a prefix (single-usage dictionary) for next compressed frame. A prefix is **only used once**. Tables are discarded at end of frame (ZSTD_e_end). Decompression will need same prefix to properly regenerate data. Compressing with a prefix is similar in outcome as performing a diff and compressing it, but performs much faster, especially during decompression (compression speed is tunable with compression level). This method is compatible with LDM (long distance mode).

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()). Special: Adding any prefix (including NULL) invalidates any previous prefix or dictionary
  Note 1 : Prefix buffer is referenced. It **must** outlive compression.

  Its content must remain unmodified during compression. Note 2 : If the intention is to diff some large src data blob with some prior version of itself,
  ensure that the window size is large enough to contain the entire source. See ZSTD_c_windowLog.

  Note 3 : Referencing a prefix involves building tables, which are dependent on compression parameters. It's a CPU consuming operation, with non-negligible impact on latency. If there is a need to use the same prefix multiple times, consider loadDictionary instead.

  Note 4 : By default, the prefix is interpreted as raw content (ZSTD_dct_rawContent). Use experimental ZSTD_CCtx_refPrefix_advanced() to alter dictionary interpretation.

  **Call shape [`ZSTD_CCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L14882):**

  ```lm2
  archive\zstd\CCtx_refPrefix(input_cctx input_prefix input_prefixSize)
  ```

  **C implementation:** [zstd.c:24945](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24945)

  Source: [zstd.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1186) · [LMX adapter: archive.lm2:14861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14861) · [zstd.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1205) · [LMX adapter: archive.lm2:14861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14861)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_f2b4d49ad6f0de55).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1205 (zstd: ZSTD_CCtx_refPrefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1205) · [LMX adapter: archive.lm2:14861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14861)

- [`archive\CCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14901)

  Same as ZSTD_CCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?)

  **Call shape [`ZSTD_CCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L14901):**

  ```lm2
  archive\zstd\CCtx_refPrefix_advanced(input_cctx input_prefix input_prefixSize input_dictContentType)
  ```

  **C implementation:** [zstd.c:24950](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24950)

  Source: [zstd.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2091) · [LMX adapter: archive.lm2:14887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14887) · [zstd.h:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2094) · [LMX adapter: archive.lm2:14887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14887)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_db33a091ad0af70f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2094 (zstd: ZSTD_CCtx_refPrefix_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2094) · [LMX adapter: archive.lm2:14887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14887)

- [`archive\CCtx_setCParams`](../../docs/core_catalog/bindings/archive.lm2#L14793)

  Set all parameters provided within `cparams` into the working `cctx.` Note : if modifying parameters during compression (MT mode only), note that changes to the .windowLog parameter will be ignored.

  **Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).
  On failure, no parameters are updated.

  **Call shape [`ZSTD_CCtx_setCParams`](../../docs/core_catalog/bindings/archive.lm2#L14793):**

  ```lm2
  archive\zstd\CCtx_setCParams(input_cctx input_cparams)
  ```

  **C implementation:** [zstd.c:24775](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24775)

  Source: [zstd.h:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2040) · [LMX adapter: archive.lm2:14782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14782) · [zstd.h:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2047) · [LMX adapter: archive.lm2:14782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14782)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_743e7d1d99721176).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2047 (zstd: ZSTD_CCtx_setCParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2047) · [LMX adapter: archive.lm2:14782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14782)

- [`archive\CCtx_setFParams`](../../docs/core_catalog/bindings/archive.lm2#L14808)

  Set all parameters provided within `fparams` into the working `cctx.`

  **Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).

  **Call shape [`ZSTD_CCtx_setFParams`](../../docs/core_catalog/bindings/archive.lm2#L14808):**

  ```lm2
  archive\zstd\CCtx_setFParams(input_cctx input_fparams)
  ```

  **C implementation:** [zstd.c:24791](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24791)

  Source: [zstd.h:2049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2049) · [LMX adapter: archive.lm2:14798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14798) · [zstd.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2053) · [LMX adapter: archive.lm2:14798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14798)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_8e4e9c64711e31fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2053 (zstd: ZSTD_CCtx_setFParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2053) · [LMX adapter: archive.lm2:14798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14798)

- [`archive\CCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14777)

  Set one compression parameter, selected by enum ZSTD_cParameter.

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

  **Call shape [`ZSTD_CCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L14777):**

  ```lm2
  archive\zstd\CCtx_setParameter(input_cctx input_param input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set one compression parameter, selected by enum ZSTD_cParameter. All parameters have valid bounds. Bounds can be queried using ZSTD_cParam_getBounds(). Providing a value beyond bound will either clamp it, or trigger an error (depending on parameter). Setting a parameter is generally only possible during frame initialization (before starting compression). Exception : when using multi-threading mode (nbWorkers >= 1), the following parameters can be updated _during_ compression (within same frame): => compressionLevel, hashLog, chainLog, searchLog, minMatch, targetLength and strategy. new parameters will be active for next job only (after a flush()).

  </details>

  **C implementation:** [zstd.c:24291](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24291)

  Source: [zstd.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-584) · [LMX adapter: archive.lm2:14764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14764) · [zstd.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-595) · [LMX adapter: archive.lm2:14764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14764)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_93c9693e62b6a194).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:595 (zstd: ZSTD_CCtx_setParameter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-595) · [LMX adapter: archive.lm2:14764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14764)

- [`archive\CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15233)

  Apply a set of ZSTD_CCtx_params to the compression context. This can be done even after compression is started, if nbWorkers==0, this will have no impact until a new compression is started. if nbWorkers>=1, new parameters will be picked up at next job, with a few restrictions (windowLog, pledgedSrcSize, nbWorkers, jobSize, and overlapLog are not updated).

  **Call shape [`ZSTD_CCtx_setParametersUsingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L15233):**

  ```lm2
  archive\zstd\CCtx_setParametersUsingCCtxParams(input_cctx input_params)
  ```

  **C implementation:** [zstd.c:24761](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24761)

  Source: [zstd.h:2491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2491) · [LMX adapter: archive.lm2:15223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15223) · [zstd.h:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2498) · [LMX adapter: archive.lm2:15223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15223)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_6d0a56829cd2948f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2498 (zstd: ZSTD_CCtx_setParametersUsingCCtxParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2498) · [LMX adapter: archive.lm2:15223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15223)

- [`archive\CCtx_setParams`](../../docs/core_catalog/bindings/archive.lm2#L14822)

  Set all parameters provided within `params` into the working `cctx.`

  **Result:** 0 on success, or an error code (can be checked with ZSTD_isError()).

  **Call shape [`ZSTD_CCtx_setParams`](../../docs/core_catalog/bindings/archive.lm2#L14822):**

  ```lm2
  archive\zstd\CCtx_setParams(input_cctx input_params)
  ```

  **C implementation:** [zstd.c:24801](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24801)

  Source: [zstd.h:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2055) · [LMX adapter: archive.lm2:14813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14813) · [zstd.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2059) · [LMX adapter: archive.lm2:14813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14813)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_de4aab0228e56298).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2059 (zstd: ZSTD_CCtx_setParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2059) · [LMX adapter: archive.lm2:14813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14813)

- [`archive\DCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15376)

  Get the requested decompression parameter value, selected by enum ZSTD_dParameter, and store it into int* value.

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()).

  **Call shape [`ZSTD_DCtx_getParameter`](../../docs/core_catalog/bindings/archive.lm2#L15376):**

  ```lm2
  archive\zstd\DCtx_getParameter(input_dctx input_param input_value)
  ```

  **C implementation:** [zstd.c:45079](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45079)

  Source: [zstd.h:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2548) · [LMX adapter: archive.lm2:15365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15365) · [zstd.h:2553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2553) · [LMX adapter: archive.lm2:15365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15365)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_61a80d3a9f791f59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2553 (zstd: ZSTD_DCtx_getParameter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2553) · [LMX adapter: archive.lm2:15365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15365)

- [`archive\DCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L15442)

  Requires v1.4.0+ Reference a prefix (single-usage dictionary) for decompression. This is the reverse operation of ZSTD_CCtx_refPrefix(), and must use the same prefix as the one used during compression. The prefix is **only used once**: - ZSTD_decompressDCtx() uses it for exactly one call, including all frames in concatenated input.

  **Result:** : 0, or an error code (which can be tested with ZSTD_isError()). Note 1 : Adding any prefix (including NULL or a zero-sized prefix) invalidates
  any previously set prefix or dictionary,
  including the multiple-DDict reference table. Successfully loading or referencing another dictionary, or calling
  ZSTD_initDStream(), also discards the prefix.

  Note 2 : Prefix buffer is referenced. It **must** outlive decompression. It must remain unmodified until the one-shot call returns, the
  streaming frame completes, or the prefix is explicitly discarded.

  Note 3 : By default, the prefix is treated as raw content (ZSTD_dct_rawContent). Use ZSTD_DCtx_refPrefix_advanced() to alter dictMode (Experimental section)
  Note 4 : Referencing a raw content prefix has almost no cpu nor memory cost. A full dictionary is more costly, as it requires building tables.

  **Call shape [`ZSTD_DCtx_refPrefix`](../../docs/core_catalog/bindings/archive.lm2#L15442):**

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

  **C implementation:** [zstd.c:44930](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44930)

  Source: [zstd.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1260) · [LMX adapter: archive.lm2:15421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15421) · [zstd.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1298) · [LMX adapter: archive.lm2:15421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15421)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5756e43130beb926).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1298 (zstd: ZSTD_DCtx_refPrefix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1298) · [LMX adapter: archive.lm2:15421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15421)

- [`archive\DCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15462)

  Same as ZSTD_DCtx_refPrefix(), but gives finer control over how to interpret prefix content (automatic ? force raw mode (default) ? full mode only ?). The prefix has the same single-use lifetime and reset behavior described by ZSTD_DCtx_refPrefix().

  **Call shape [`ZSTD_DCtx_refPrefix_advanced`](../../docs/core_catalog/bindings/archive.lm2#L15462):**

  ```lm2
  archive\zstd\DCtx_refPrefix_advanced(input_dctx input_prefix input_prefixSize input_dictContentType)
  ```

  **C implementation:** [zstd.c:44923](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-44923)

  Source: [zstd.h:2532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2532) · [LMX adapter: archive.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15447) · [zstd.h:2537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2537) · [LMX adapter: archive.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15447)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_2d37a56a395a1ca0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2537 (zstd: ZSTD_DCtx_refPrefix_advanced)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2537) · [LMX adapter: archive.lm2:15447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15447)

- [`archive\DCtx_setFormat`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d3c29a0d00eaf687)

  **Call form `ZSTD_DCtx_setFormat`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [zstd.c:45018](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45018)

  Source: [zstd.h:2677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2677) · [LMX description: archives_zstd.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-101)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d3c29a0d00eaf687).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2677 (zstd: ZSTD_DCtx_setFormat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2677) · [LMX description: archives_zstd.lmx:101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Farchives_zstd.lmx&lang=en#line-101)

- [`archive\DCtx_setMaxWindowSize`](../../docs/core_catalog/bindings/archive.lm2#L15628)

  Refuses allocating internal buffers for frames requiring a window size larger than provided limit. This protects a decoder context from reserving too much memory for itself (potential attack scenario). This parameter is only useful in streaming mode, since no internal buffer is allocated in single-pass mode. By default, a decompression context accepts all window sizes <= (1 << ZSTD_WINDOWLOG_LIMIT_DEFAULT)

  **Result:** : 0, or an error code (which can be tested using ZSTD_isError()).

  **Call shape [`ZSTD_DCtx_setMaxWindowSize`](../../docs/core_catalog/bindings/archive.lm2#L15628):**

  ```lm2
  archive\zstd\DCtx_setMaxWindowSize(input_dctx input_maxWindowSize)
  ```

  **C implementation:** [zstd.c:45006](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45006)

  Source: [zstd.h:2539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2539) · [LMX adapter: archive.lm2:15617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15617) · [zstd.h:2546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2546) · [LMX adapter: archive.lm2:15617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15617)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_80731b804c70b4db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2546 (zstd: ZSTD_DCtx_setMaxWindowSize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2546) · [LMX adapter: archive.lm2:15617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15617)

- [`archive\DCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L15360)

  Set one compression parameter, selected by enum ZSTD_dParameter. All parameters have valid bounds. Bounds can be queried using ZSTD_dParam_getBounds(). Providing a value beyond bound will either clamp it, or trigger an error (depending on parameter). Setting a parameter is only possible during frame initialization (before starting decompression).

  **Result:** : 0, or an error code (which can be tested using ZSTD_isError()).

  **Call shape [`ZSTD_DCtx_setParameter`](../../docs/core_catalog/bindings/archive.lm2#L15360):**

  ```lm2
  archive\zstd\DCtx_setParameter(input_dctx input_param input_value)
  ```

  **C implementation:** [zstd.c:45108](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45108)

  Source: [zstd.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-705) · [LMX adapter: archive.lm2:15347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15347) · [zstd.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-712) · [LMX adapter: archive.lm2:15347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15347)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a93ca57ef335f1e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:712 (zstd: ZSTD_DCtx_setParameter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-712) · [LMX adapter: archive.lm2:15347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-15347)

- [`archive\adjustCParams`](../../docs/core_catalog/bindings/archive.lm2#L14427)

  optimize params for a given `srcSize` and `dictSize`. `srcSize` can be unknown, in which case use ZSTD_CONTENTSIZE_UNKNOWN. `dictSize` must be `0` when there is no dictionary. cPar can be invalid : all parameters will be clamped within valid range in the @return struct. This function never fails (wide contract)

  **Call shape [`ZSTD_adjustCParams`](../../docs/core_catalog/bindings/archive.lm2#L14427):**

  ```lm2
  archive\zstd\adjustCParams(input_cPar input_srcSize input_dictSize)
  ```

  **C implementation:** [zstd.c:25216](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25216)

  Source: [zstd.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2032) · [LMX adapter: archive.lm2:14414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14414) · [zstd.h:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2038) · [LMX adapter: archive.lm2:14414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14414)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_af69013399075e52).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2038 (zstd: ZSTD_adjustCParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2038) · [LMX adapter: archive.lm2:14414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14414)

- [`archive\cParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L14142)

  All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.

  **Result:** : a structure, ZSTD_bounds, which contains
  - an error status field, which must be tested using ZSTD_isError()
  - lower and upper bounds, both inclusive

  **Call shape [`ZSTD_cParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L14142):**

  ```lm2
  archive\zstd\cParam_getBounds(input_cParam)
  ```

  **C implementation:** [zstd.c:24002](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24002)

  Source: [zstd.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-575) · [LMX adapter: archive.lm2:14133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14133) · [zstd.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-582) · [LMX adapter: archive.lm2:14133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14133)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_0638446e33efbb21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:582 (zstd: ZSTD_cParam_getBounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-582) · [LMX adapter: archive.lm2:14133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14133)

- [`archive\checkCParams`](../../docs/core_catalog/bindings/archive.lm2#L14180)

  Ensure param values remain within authorized range.

  **Result:** 0 on success, or an error code (can be checked with ZSTD_isError())

  **Call shape [`ZSTD_checkCParams`](../../docs/core_catalog/bindings/archive.lm2#L14180):**

  ```lm2
  archive\zstd\checkCParams(input_params)
  ```

  **C implementation:** [zstd.c:24992](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-24992)

  Source: [zstd.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2027) · [LMX adapter: archive.lm2:14173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14173) · [zstd.h:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2030) · [LMX adapter: archive.lm2:14173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14173)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b869fe1f5d9a625d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2030 (zstd: ZSTD_checkCParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2030) · [LMX adapter: archive.lm2:14173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14173)

- [`archive\createCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16216)

  ZSTD_CCtx_params : Quick howto : - ZSTD_createCCtxParams() : Create a ZSTD_CCtx_params structure - ZSTD_CCtxParams_setParameter() : Push parameters one by one into an existing ZSTD_CCtx_params structure. This is similar to ZSTD_CCtx_setParameter(). - ZSTD_CCtx_setParametersUsingCCtxParams() : Apply parameters to an existing CCtx. These parameters will be applied to all subsequent frames. - ZSTD_compressStream2() : Do compression using the CCtx. - ZSTD_freeCCtxParams() : Free the memory, accept NULL pointer.

  **Call shape [`ZSTD_createCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16216):**

  ```lm2
  archive\zstd\createCCtxParams()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This can be used with ZSTD_estimateCCtxSize_advanced_usingCCtxParams()
  for static allocation of CCtx for single-threaded compression.

  </details>

  **C implementation:** [zstd.c:23924](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23924)

  Source: [zstd.h:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2437) · [LMX adapter: archive.lm2:16207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16207) · [zstd.h:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2454) · [LMX adapter: archive.lm2:16207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16207)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_3dc4ec7ad278a871).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2454 (zstd: ZSTD_createCCtxParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2454) · [LMX adapter: archive.lm2:16207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16207)

- [`archive\dParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L14255)

  All parameters must belong to an interval with lower and upper bounds, otherwise they will either trigger an error or be automatically clamped.

  **Result:** : a structure, ZSTD_bounds, which contains
  - an error status field, which must be tested using ZSTD_isError()
  - both lower and upper bounds, inclusive

  **Call shape [`ZSTD_dParam_getBounds`](../../docs/core_catalog/bindings/archive.lm2#L14255):**

  ```lm2
  archive\zstd\dParam_getBounds(input_dParam)
  ```

  **C implementation:** [zstd.c:45023](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-45023)

  Source: [zstd.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-696) · [LMX adapter: archive.lm2:14246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14246) · [zstd.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-703) · [LMX adapter: archive.lm2:14246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14246)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_566072334303ae06).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:703 (zstd: ZSTD_dParam_getBounds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-703) · [LMX adapter: archive.lm2:14246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14246)

- [`archive\estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16453)

  **Call shape [`ZSTD_estimateCCtxSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16453):**

  ```lm2
  archive\zstd\estimateCCtxSize_usingCCtxParams(input_params)
  ```

  **C implementation:** [zstd.c:25358](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25358)

  Source: [zstd.h:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1855) · [LMX adapter: archive.lm2:16448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16448)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_63daf399bfb00f0a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1855 (zstd: ZSTD_estimateCCtxSize_usingCCtxParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1855) · [LMX adapter: archive.lm2:16448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16448)

- [`archive\estimateCCtxSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L14164)

  **Call shape [`ZSTD_estimateCCtxSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L14164):**

  ```lm2
  archive\zstd\estimateCCtxSize_usingCParams(input_cParams)
  ```

  **C implementation:** [zstd.c:25377](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25377)

  Source: [zstd.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1854) · [LMX adapter: archive.lm2:14159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14159)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_d7d6a878e04b7eca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1854 (zstd: ZSTD_estimateCCtxSize_usingCParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1854) · [LMX adapter: archive.lm2:14159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14159)

- [`archive\estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16458)

  **Call shape [`ZSTD_estimateCStreamSize_usingCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16458):**

  ```lm2
  archive\zstd\estimateCStreamSize_usingCCtxParams(input_params)
  ```

  **C implementation:** [zstd.c:25419](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25419)

  Source: [zstd.h:1880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1880) · [LMX adapter: archive.lm2:16448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16448)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e17b59ec85ca081b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1880 (zstd: ZSTD_estimateCStreamSize_usingCCtxParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1880) · [LMX adapter: archive.lm2:16448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16448)

- [`archive\estimateCStreamSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L14169)

  **Call shape [`ZSTD_estimateCStreamSize_usingCParams`](../../docs/core_catalog/bindings/archive.lm2#L14169):**

  ```lm2
  archive\zstd\estimateCStreamSize_usingCParams(input_cParams)
  ```

  **C implementation:** [zstd.c:25443](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-25443)

  Source: [zstd.h:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1879) · [LMX adapter: archive.lm2:14159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14159)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_af004c4456b31fea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:1879 (zstd: ZSTD_estimateCStreamSize_usingCParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-1879) · [LMX adapter: archive.lm2:14159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14159)

- [`archive\freeCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16324)

  accept NULL pointer

  **Call shape [`ZSTD_freeCCtxParams`](../../docs/core_catalog/bindings/archive.lm2#L16324):**

  ```lm2
  archive\zstd\freeCCtxParams(input_params)
  ```

  **C implementation:** [zstd.c:23929](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-23929)

  Source: [zstd.h:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2455) · [LMX adapter: archive.lm2:16312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16312)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a988b594bb4a21c9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2455 (zstd: ZSTD_freeCCtxParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2455) · [LMX adapter: archive.lm2:16312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-16312)

- [`archive\getCParams`](../../docs/core_catalog/bindings/archive.lm2#L14726)

  **Result:** ZSTD_compressionParameters structure for a selected compression level and estimated srcSize.
  `estimatedSrcSize` value is optional, select 0 if not known

  **Call shape [`ZSTD_getCParams`](../../docs/core_catalog/bindings/archive.lm2#L14726):**

  ```lm2
  archive\zstd\getCParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
  ```

  **C implementation:** [zstd.c:32045](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32045)

  Source: [zstd.h:2017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2017) · [LMX adapter: archive.lm2:14714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14714) · [zstd.h:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2020) · [LMX adapter: archive.lm2:14714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14714)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a3addaaba370fde2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2020 (zstd: ZSTD_getCParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2020) · [LMX adapter: archive.lm2:14714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14714)

- [`archive\getParams`](../../docs/core_catalog/bindings/archive.lm2#L14743)

  same as ZSTD_getCParams(), but @return a full `ZSTD_parameters` object instead of sub-component `ZSTD_compressionParameters`. All fields of `ZSTD_frameParameters` are set to default : contentSize=1, checksum=0, noDictID=0

  **Call shape [`ZSTD_getParams`](../../docs/core_catalog/bindings/archive.lm2#L14743):**

  ```lm2
  archive\zstd\getParams(input_compressionLevel input_estimatedSrcSize input_dictSize)
  ```

  **C implementation:** [zstd.c:32071](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=en#line-32071)

  Source: [zstd.h:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2022) · [LMX adapter: archive.lm2:14730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14730) · [zstd.h:2025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2025) · [LMX adapter: archive.lm2:14730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14730)

  [Full method reference](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_622bc55c200ead3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zstd](https://en.wikipedia.org/wiki/Zstd) · [C source: zstd.h:2025 (zstd: ZSTD_getParams)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzstd%2Flib%2Fzstd.h&lang=en#line-2025) · [LMX adapter: archive.lm2:14730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-14730)

- [`archive\gzsetparams`](../../docs/core_catalog/bindings/archive.lm2#L12579)

  Set the internal buffer size used by this library's functions for file to size. The default buffer size is 8192 bytes. This function must be called after gzopen() or gzdopen(), and before any other calls that read or write the file. The buffer memory allocation is always deferred to the first read or write. Three times that size in buffer space is allocated. A larger buffer size of, for example, 64K or 128K bytes will noticeably increase the speed of decompression (reading).

  **Call shape [`gzsetparams`](../../docs/core_catalog/bindings/archive.lm2#L12579):**

  ```lm2
  archive\zlib\gzsetparams(input_file input_level input_strategy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The new buffer size also affects the maximum length for gzprintf().

  gzbuffer() returns 0 on success, or -1 on failure, such as being called
  too late.

  -- see zlib.h --

  </details>

  **C implementation:** [gzwrite.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-665)

  Source: [gzwrite.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fgzwrite.c&lang=en#line-664) · [zlib.h:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=en#line-1434) · [LMX adapter: archive.lm2:12566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-12566)

  [Full method reference](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_f2ad655befc6e27c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Zlib](https://en.wikipedia.org/wiki/Zlib) · [Repository: zlib](https://github.com/madler/zlib)

[All operator groups](../operators.en.md) · [Archives and compression](archive.en.md)
