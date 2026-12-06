# Распаковка

Распаковка — библиотеки heatshrink, LZ4, LZMA SDK, miniz, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L2748) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L11280) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L9878) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| heatshrink | [Справка](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L12) | Потоковое сжатие для ограниченных систем с состояниями sink, poll и finish. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L838) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L6768) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |

<a id="purpose-decompression"></a>
## Распаковка

Декодер получает сжатые байты и доступный выходной буфер. Для потокового чтения сохраняют контекст между порциями, учитывают число использованных и полученных байтов и отдельно проверяют завершение потока.

### Преобразования и шифрование блоков

AES, BCJ2 и Delta преобразуют блоки своими алгоритмами; их состояние отделено от состояния кодека сжатия.

| Аргументы | Назначение и использование |
| --- | --- |
| `ivAes` | `ivAes` — подготовленное состояние CBC с ключом и начальным вектором; декодирование обновляет его между блоками. |
| `data`, `numBlocks`, `state`, `delta`, `size` | AES изменяет `data` на месте, `numBlocks` считает 16-байтовые блоки. Delta также изменяет `data` на месте: `size` — число байтов, `delta` — расстояние до предыдущего байта, `state` сохраняет историю между порциями. |
| `p` | Состояние BCJ2: содержит позиции его входных и выходных потоков. `Init` подготавливает состояние, `Encode` или `Decode` обрабатывает доступные данные. |

- [`archive\AesCbc_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5085)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\AesCbc_Decode(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Aes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2ad73c6d2b3f9ad9).

- [`archive\AesCbc_Decode_HW`](../../docs/core_catalog/bindings/archive.lm2#L5092)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\AesCbc_Decode_HW(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Aes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_942b95dff400e6b2).

- [`archive\AesCbc_Decode_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L5099)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\AesCbc_Decode_HW_256(ivAes := input_ivAes; data := input_data; numBlocks := input_numBlocks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Aes.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7a269f099b0dce42).

- [`archive\Bcj2Dec_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5399)

  **Результат:** SZ_OK
  SZ_ERROR_DATA : if data in 5 starting bytes of BCJ2_STREAM_RC stream are not correct

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Bcj2Dec_Decode(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Bcj2.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L117) · [Bcj2.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a7fbb0305abbd0f6).

- [`archive\Bcj2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L5409)

  Note: Bcj2Dec_Init() sets (CBcj2Dec::ip = 0) if (ip != 0) property is required, the caller must set CBcj2Dec::ip after Bcj2Dec_Init()

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Bcj2Dec_Init(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Bcj2.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.c#L14) · [Bcj2.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_3e211903061412d0).

- [`archive\Delta_Decode`](../../docs/core_catalog/bindings/archive.lm2#L3995)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Delta_Decode(state := input_state; delta := input_delta; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Delta.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_144eadfc0744a1b0).

### Оценка размеров и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `srcLen`, `data`, `size` | Входные сжатые данные или записанные свойства LZMA и их длина в байтах. `LzmaProps_Decode` заполняет структуру свойств `p`. |
| `p`, `dctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `unpackSize`, `folderIndex` | `Lzma86_GetUnpackSize` записывает распакованный размер в `unpackSize`. `folderIndex` выбирает блок архива 7z, размер которого требуется узнать. |
| `maxBlockSize`, `windowSize`, `frameContentSize` | Размер максимального блока LZ4, окна Zstandard и распакованного кадра — в байтах. По ним вычисляется требуемая ёмкость буфера декодирования. |

- [`archive\decoderRingBufferSize`](../../docs/core_catalog/bindings/archive.lm2#L971)

  v1.8.2+ Note : in a ring buffer scenario (optional), blocks are presumed decompressed next to each other up to the moment there is not enough remaining space for next block (remainingSize < maxBlockSize), at which stage it resumes from beginning of ring buffer. When setting such a ring buffer for streaming decompression, provides the minimum size of this ring buffer to be compatible with any source respecting maxBlockSize condition.

  **Результат:** : minimum ring buffer size,
  or 0 if there is an error (invalid maxBlockSize).

  **Форма вызова:**

  ```lm2
  archive\lz4\decoderRingBufferSize(maxBlockSize := input_maxBlockSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4.c:2723](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2723) · [lz4.h:488](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_f34b805dd3ae6eeb).

- [`archive\Lzma2DecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L5550)

  init to single-thread mode

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma2DecMtProps_Init(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma2DecMt.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L24) · [Lzma2DecMt.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2564707aa1fc50d4).

- [`archive\Lzma86_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L3500)

  Lzma86_GetUnpackSize: In: src - input data srcLen - input data size Out: unpackSize - size of uncompressed stream Return code: SZ_OK - OK SZ_ERROR_INPUT_EOF - Error in headers

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma86_GetUnpackSize(src := input_src; srcLen := input_srcLen; unpackSize := input_unpackSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma86.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L75) · [Lzma86.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_41feba63899392cc).

- [`archive\LzmaProps_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4272)

  LzmaProps_Decode - decodes properties

  **Результат:** SZ_OK
  SZ_ERROR_UNSUPPORTED - Unsupported properties

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LzmaProps_Decode(p := input_p; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [LzmaDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L37) · [LzmaDec.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cba760168e78c782).

- [`archive\SzAr_GetFolderUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L3573)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SzAr_GetFolderUnpackSize(p := input_p; folderIndex := input_folderIndex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [7z.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_67e42cf1bc4e0005).

- [`archive\XzDecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L5952)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzDecMtProps_Init(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_71aa1a68b1dac5df).

- [`archive\XzUnpacker_GetExtraSize`](../../docs/core_catalog/bindings/archive.lm2#L2958)

  XzUnpacker_GetExtraSize() returns then number of unconfirmed bytes, if it's in (XZ_STATE_STREAM_HEADER) state or in (XZ_STATE_STREAM_PADDING) state. These bytes can be some data after xz archive, or it can be start of new xz stream.

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzUnpacker_GetExtraSize(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L380) · [Xz.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cb841abc19aaeba2).

- [`archive\Xz_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L2929)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Xz_GetUnpackSize(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9c9a3171f7884100).

- [`archive\Xzs_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L2973)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Xzs_GetUnpackSize(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L150)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a4f6d97e7e1ed5b9).

- [`archive\decodingBufferSize_min`](../../docs/core_catalog/bindings/archive.lm2#L11506)

  < when frame content size is not known, pass in frameContentSize == ZSTD_CONTENTSIZE_UNKNOWN

  **Форма вызова:**

  ```lm2
  archive\zstd\decodingBufferSize_min(windowSize := input_windowSize; frameContentSize := input_frameContentSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zstd.h:3197](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3197) · [zstd.h:3197](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3197)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_2cf106090bb714d1).

- [`archive\decompressBound`](../../docs/core_catalog/bindings/archive.lm2#L11679)

  `src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)

  **Результат:** : - upper-bound for the decompressed size of all data in all successive frames
  - if an error occurred: ZSTD_CONTENTSIZE_ERROR

  note 1  : an error can occur if `src` contains an invalid or incorrectly formatted frame,
  or the bound exceeds the largest returnable value, ZSTD_CONTENTSIZE_ERROR - 1.
  note 2  : the upper-bound is exact when the decompressed size field is available in every ZSTD encoded frame of `src`.
  When this exact size is representable, `ZSTD_findDecompressedSize` and `ZSTD_decompressBound` return the same value.
  note 3  : when the decompressed size field isn't available, the upper-bound for that frame is calculated by:
  upper-bound = # blocks * min(128 KB, Window_Size)

  **Форма вызова:**

  ```lm2
  archive\zstd\decompressBound(src := input_src; srcSize := input_srcSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zstd.h:1578](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1578) · [zstd.h:1592](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1592)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_1f25ccb11bc703ff).

- [`archive\findDecompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L11699)

  `src` should point to the start of a series of ZSTD encoded and/or skippable frames `srcSize` must be the _exact_ size of this series (i.e. there should be a frame boundary at `src + srcSize`)

  **Результат:** : - decompressed size of all data in all successive frames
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

  **Форма вызова:**

  ```lm2
  archive\zstd\findDecompressedSize(src := input_src; srcSize := input_srcSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zstd.h:1555](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1555) · [zstd.h:1576](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1576)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b20cfa599edf96bd).

- [`archive\getDecompressedSize`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a30eb585b0e111be)

  **Форма вызова:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  Источник: [zstd.h:214](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a30eb585b0e111be).

- [`archive\nextSrcSizeToDecompress`](../../docs/core_catalog/bindings/archive.lm2#L13453)

  **Форма вызова:**

  ```lm2
  archive\zstd\nextSrcSizeToDecompress(dctx := input_dctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zstd.h:3210](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3210)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_4704d1af4174d333).

### Создание, сброс и освобождение контекста

| Аргументы | Назначение и использование |
| --- | --- |
| `inStream` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `p`, `pStream`, `strm`, `dctx`, `hsd` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `prop`, `props`, `propsSize`, `windowBits`, `window_bits` | `prop` либо `props` с длиной `propsSize` передают свойства LZMA. Для `Lzma2DecMt_Init` структура `props` задаёт настройки многопоточного декодера. В zlib/miniz `windowBits`/`window_bits` задаёт окно и формат потока. |
| `finishMode`, `outDataSize` | Для LZMA2 MT `outDataSize` указывает ожидаемый распакованный размер либо равен NULL. `finishMode = 0` разрешает частичное декодирование, `1` требует завершения потока LZMA2. |
| `alloc`, `allocMid`, `customMem` | `alloc` и дополнительные аллокаторы управляют памятью LZMA/XZ; `customMem` задаёт выделение и освобождение памяти LZ4F. |
| `input_buffer_size`, `expansion_buffer_sz2`, `lookahead_sz2` | В Heatshrink `input_buffer_size` измеряется в байтах; два параметра `*_sz2` задают степени двойки для окна и поиска совпадений. |
| `dctxPtr`, `version`, `stream_size`, `window` | `dctxPtr` принимает новый контекст LZ4F, `version` передаёт `LZ4F_VERSION`. В zlib `version` — `ZLIB_VERSION`, `stream_size` — размер `z_stream`; `inflateBackInit_` получает готовое окно `window`. |
| `pp`, `t`, `LZ4_stream`, `pDecomp` | Состояния LZMA2, рабочего потока LZMA, LZ4 и miniz соответственно; передают объект, созданный для того же семейства методов. |

- [`archive\LZ4F_createDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2185)

  Create an LZ4F_dctx object, to track all decompression operations. provided MUST be LZ4F_VERSION. MUST be valid. The function fills @dctxPtr with the value of a pointer to an allocated and initialized LZ4F_dctx object. The @return is an errorCode, which can be tested using LZ4F_isError(). dctx memory can be released using LZ4F_freeDecompressionContext(); Result of LZ4F_freeDecompressionContext() indicates current state of decompressionContext when being released. That is, it should be == 0 if decompression has been completed fully and correctly.

  **Результат:** : if != 0, there was an error during context creation.

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_createDecompressionContext(dctxPtr := input_dctxPtr; version := input_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4frame.c:2764](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2764) · [lz4frame.h:490](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_8b2d0118f6b5ca8a).

- [`archive\LZ4F_createDecompressionContext_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1011)

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_createDecompressionContext_advanced(customMem := input_customMem; version := input_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4frame.h:899](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L899)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_1576e5d628e1ea65).

- [`archive\LZ4F_freeDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2433)

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_freeDecompressionContext(dctx := input_dctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4frame.h:501](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_350600653c9f475d).

- [`archive\LZ4F_resetDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2444)

  added in v1.8.0 In case of an error, the context is left in "undefined" state. In which case, it's necessary to reset it, before re-using it. This method can also be used to abruptly stop any unfinished decompression, and start a new one using same context resources.

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_resetDecompressionContext(dctx := input_dctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4frame.c:2803](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2803) · [lz4frame.h:631](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L631)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_832e0ca9a0a112cb).

- [`archive\createStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2343)

  ===== streaming decompression functions =====

  **Форма вызова:**

  ```lm2
  archive\lz4\createStreamDecode()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [lz4.c:2684](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2684) · [lz4.h:474](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_439c57dd8c21b6ec).

- [`archive\freeStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2465)

  **Форма вызова:**

  ```lm2
  archive\lz4\freeStreamDecode(LZ4_stream := input_LZ4_stream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4.h:475](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_6d91a69eb6b9cacf).

- [`archive\Lzma2DecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L2868)

  Z7_DECLARE_HANDLE(CLzma2DecMtHandle)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Create(alloc := input_alloc; allocMid := input_allocMid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma2DecMt.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L43) · [Lzma2DecMt.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_74f1966981851baf).

- [`archive\Lzma2DecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L2755)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Destroy(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma2DecMt.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c6cceee999a5a539).

- [`archive\Lzma2DecMt_Init`](../../docs/core_catalog/bindings/archive.lm2#L2993)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Init(pp := input_pp; prop := input_prop; props := input_props; outDataSize := input_outDataSize; finishMode := input_finishMode; inStream := input_inStream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma2DecMt.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c7421b40f79c0dbc).

- [`archive\Lzma2Dec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L4092)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_Allocate(p := input_p; prop := input_prop; alloc := input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma2Dec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4215bfaa6c8fa089).

- [`archive\Lzma2Dec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L4099)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_AllocateProbs(p := input_p; prop := input_prop; alloc := input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma2Dec.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8e732bab9cfc1b56).

- [`archive\Lzma2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L5540)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_Init(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma2Dec.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4454b1bca4fa2361).

- [`archive\LzmaDec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L4220)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LzmaDec_Allocate(p := input_p; props := input_props; propsSize := input_propsSize; alloc := input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [LzmaDec.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_38050a1c80788e0f).

- [`archive\LzmaDec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L4231)

  There are two variants to allocate state for Dictionary Interface: 1) LzmaDec_Allocate / LzmaDec_Free 2) LzmaDec_AllocateProbs / LzmaDec_FreeProbs You can use variant 2, if you set dictionary buffer manually. For Buffer Interface you must always use variant 1.

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LzmaDec_AllocateProbs(p := input_p; props := input_props; propsSize := input_propsSize; alloc := input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [LzmaDec.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L128) · [LzmaDec.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bfa5133ef6dbb568).

- [`archive\LzmaDec_Free`](../../docs/core_catalog/bindings/archive.lm2#L4174)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LzmaDec_Free(p := input_p; alloc := input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [LzmaDec.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_5a1efea6cb596ca7).

- [`archive\LzmaDec_FreeProbs`](../../docs/core_catalog/bindings/archive.lm2#L4180)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LzmaDec_FreeProbs(p := input_p; alloc := input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [LzmaDec.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_0d7cab883232dacf).

- [`archive\LzmaDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L5573)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LzmaDec_Init(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [LzmaDec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f0a58eb6bf2125ca).

- [`archive\MtDecThread_FreeInBufs`](../../docs/core_catalog/bindings/archive.lm2#L5743)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtDecThread_FreeInBufs(t := input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [MtDec.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a1105c1c6b05ecb5).

- [`archive\Ppmd7a_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L5829)

  Ppmd7a_* : original PPMdH

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7a_RangeDec_Init(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Ppmd7.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L160) · [Ppmd7.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8db2325d20765e99).

- [`archive\Ppmd7z_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L5835)

  Ppmd7z_* : modified PPMdH with 7z Range Coder

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7z_RangeDec_Init(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Ppmd7Dec.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L1) · [Ppmd7.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_95482de3e29f1f83).

- [`archive\XzDecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L2879)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzDecMt_Create(alloc := input_alloc; allocMid := input_allocMid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L463) · [Xz.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_7670cfae59085ab3).

- [`archive\XzDecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L2792)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzDecMt_Destroy(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a231f06416bea8dc).

- [`archive\XzUnpacker_Free`](../../docs/core_catalog/bindings/archive.lm2#L5997)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Free(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_98d916c80bdb3d6b).

- [`archive\XzUnpacker_Init`](../../docs/core_catalog/bindings/archive.lm2#L6002)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Init(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6571961d03f23f20).

- [`archive\heatshrink_decoder_alloc`](../../docs/core_catalog/bindings/archive.lm2#L40)

  Allocate a decoder with an input buffer of INPUT_BUFFER_SIZE bytes, an expansion buffer size of 2^WINDOW_SZ2, and a lookahead size of 2^lookahead_sz2. (The window buffer and lookahead sizes must match the settings used when the data was compressed.) Returns NULL on error.

  **Форма вызова:**

  ```lm2
  archive\heatshrink\heatshrink_decoder_alloc(input_buffer_size := input_input_buffer_size; expansion_buffer_sz2 := input_expansion_buffer_sz2; lookahead_sz2 := input_lookahead_sz2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [heatshrink_decoder.h:70](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L70) · [heatshrink_decoder.h:75](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_480f41f89effe56e).

- [`archive\heatshrink_decoder_free`](../../docs/core_catalog/bindings/archive.lm2#L131)

  Free a decoder.

  **Форма вызова:**

  ```lm2
  archive\heatshrink\heatshrink_decoder_free(hsd := input_hsd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [heatshrink_decoder.h:78](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L78) · [heatshrink_decoder.h:79](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_2da6e039ce6421d0).

- [`archive\heatshrink_decoder_reset`](../../docs/core_catalog/bindings/archive.lm2#L137)

  Reset a decoder.

  **Форма вызова:**

  ```lm2
  archive\heatshrink\heatshrink_decoder_reset(hsd := input_hsd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [heatshrink_decoder.h:82](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L82) · [heatshrink_decoder.h:83](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_b285215ebad18dbd).

- [`archive\inflateBackInit_`](../../docs/core_catalog/bindings/archive.lm2#L10772)

  strm provides memory allocation functions in zalloc and zfree, or Z_NULL to use the library memory allocation functions.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateBackInit_(strm := input_strm; windowBits := input_windowBits; window := input_window; version := input_version; stream_size := input_stream_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [infback.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/infback.c#L18) · [zlib.h:1923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1923)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_9953739ba03a2b26).

- [`archive\inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L6792)

  Compatiblity with zlib API. See called functions for documentation

  **Форма вызова:**

  ```lm2
  archive\miniz\inflateInit(pStream := input_pStream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.h:541](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L541) · [miniz.h:542](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_3cf9c1a34b51209b).

- [`archive\inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L7285)

  **Форма вызова:**

  ```lm2
  archive\miniz\inflateInit2(pStream := input_pStream; window_bits := input_window_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.h:547](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L547)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_5b4ec32cbf080efb).

- [`archive\inflateInit2_`](../../docs/core_catalog/bindings/archive.lm2#L10752)

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateInit2_(strm := input_strm; windowBits := input_windowBits; version := input_version; stream_size := input_stream_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1921)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_16a6e3d99ab36f24).

- [`archive\inflateInit_`](../../docs/core_catalog/bindings/archive.lm2#L10623)

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateInit_(strm := input_strm; version := input_version; stream_size := input_stream_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1915)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_621ee93a0b2addcd).

- [`archive\inflateReset2`](../../docs/core_catalog/bindings/archive.lm2#L10720)

  This function is equivalent to inflateEnd followed by inflateInit, but does not free and reallocate the internal decompression state. The stream will keep attributes that may have been set by inflateInit2. total_in, total_out, adler, and msg are initialized.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateReset2(strm := input_strm; windowBits := input_windowBits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L990) · [zlib.h:1000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1000)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b46cc13a6d16ac72).

- [`archive\inflateResetKeep`](../../docs/core_catalog/bindings/archive.lm2#L10086)

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateResetKeep(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:2050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2050)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_8e2859bd4f74975b).

- [`archive\inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L6797)

  **Форма вызова:**

  ```lm2
  archive\miniz\inflateReset(pStream := input_pStream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.h:552](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c59fc88027dc901d).

- [`archive\mz_inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L6822)

  Initializes a decompressor.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_inflateInit(pStream := input_pStream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.h:412](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L412) · [miniz.h:413](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_213613305d65ad73).

- [`archive\mz_inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L7293)

  window_bits must be MZ_DEFAULT_WINDOW_BITS (to parse zlib header/footer) or -MZ_DEFAULT_WINDOW_BITS (raw deflate).

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_inflateInit2(pStream := input_pStream; window_bits := input_window_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.h:416](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L416) · [miniz.h:417](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_fbbab96256893106).

- [`archive\mz_inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L6829)

  Quickly resets a compressor without having to reallocate anything. Same as calling mz_inflateEnd() followed by mz_inflateInit()/mz_inflateInit2().

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_inflateReset(pStream := input_pStream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.h:419](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L419) · [miniz.h:420](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_6fd6c34ea861706f).

- [`archive\tinfl_decompressor_alloc`](../../docs/core_catalog/bindings/archive.lm2#L8359)

  structure size and allocation mechanism.

  **Форма вызова:**

  ```lm2
  archive\miniz\tinfl_decompressor_alloc()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [miniz_tinfl.h:50](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L50) · [miniz_tinfl.h:51](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_1e8a58f36d12c21b).

- [`archive\tinfl_decompressor_free`](../../docs/core_catalog/bindings/archive.lm2#L8554)

  **Форма вызова:**

  ```lm2
  archive\miniz\tinfl_decompressor_free(pDecomp := input_pDecomp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz_tinfl.h:52](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c8dfb5b4d6412cfc).

- [`archive\zlib\inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10172)

  Sets the destination stream as a complete copy of the source stream.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateReset(strm := input_strm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L973) · [zlib.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b378aa4274160a42).

### Словари и подготовленные состояния

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `srcBuffer` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dst`, `dstCapacity`, `dstBuffer` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `dctx`, `strm`, `ddict` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dict`, `dictStart`, `dictSize`, `dictionary`, `dictLength` | Входной словарь и его размер в байтах. В `deflateSetDictionary`/`inflateSetDictionary` читаются `dictionary` и `dictLength`; в `*GetDictionary` оба параметра принимают результат: байты текущего словаря и их число. |
| `srcSizePtr`, `dstSizePtr` | В LZ4F перед вызовом задают доступные входные байты и выходную ёмкость; после — использованные и записанные байты. |
| `originalSize`, `targetOutputSize`, `maxOutputSize`, `compressedSize` | В LZ4 `originalSize` — точный распакованный размер; `compressedSize` — размер сжатого входа. Частичные формы отдельно принимают желаемый выход `targetOutputSize` и его предел `maxOutputSize`. Все размеры — в байтах. |
| `decompressOptionsPtr` | Настройки текущего вызова LZ4F, включая обещание сохранять выходной буфер между вызовами при `stableDst`. |

- [`archive\LZ4F_decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1663)

  stable since v1.10 Same as LZ4F_decompress(), using a predefined dictionary. Dictionary is used "in place", without any preprocessing. * It must remain accessible throughout the entire frame decoding.

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_decompress_usingDict(dctxPtr := input_dctxPtr; dstBuffer := input_dstBuffer; dstSizePtr := input_dstSizePtr; srcBuffer := input_srcBuffer; srcSizePtr := input_srcSizePtr; dict := input_dict; dictSize := input_dictSize; decompressOptionsPtr := input_decompressOptionsPtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4frame.c:3578](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3578) · [lz4frame.h:677](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L677)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_06a5c94488ccffbb).

- [`archive\decompress_fast_usingDict`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_413c69d70ce27de1)

  **Форма вызова:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  Источник: [lz4.h:857](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L857)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_413c69d70ce27de1).

- [`archive\decompress_safe_partial_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1110)

  Behaves the same as LZ4_decompress_safe_partial() with the added ability to specify a memory segment for past data. Performance tip : Decompression speed can be substantially increased when dst == dictStart + dictSize.

  **Форма вызова:**

  ```lm2
  archive\lz4\decompress_safe_partial_usingDict(src := input_src; dst := input_dst; compressedSize := input_compressedSize; targetOutputSize := input_targetOutputSize; maxOutputSize := input_maxOutputSize; dictStart := input_dictStart; dictSize := input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4.h:559](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L559) · [lz4.h:566](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_fdb66a6865f2b666).

- [`archive\decompress_safe_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1086)

  Works the same as a combination of LZ4_setStreamDecode() followed by LZ4_decompress_safe_continue() However, it's stateless: it doesn't need any LZ4_streamDecode_t state. Dictionary is presumed stable : it must remain accessible and unmodified during decompression. Performance tip : Decompression speed can be substantially increased when dst == dictStart + dictSize.

  **Форма вызова:**

  ```lm2
  archive\lz4\decompress_safe_usingDict(src := input_src; dst := input_dst; srcSize := input_srcSize; dstCapacity := input_dstCapacity; dictStart := input_dictStart; dictSize := input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4.c:2835](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2835) · [lz4.h:546](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_be7ef5ae67e767e7).

- [`archive\decompressBegin_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L12886)

  **Форма вызова:**

  ```lm2
  archive\zstd\decompressBegin_usingDDict(dctx := input_dctx; ddict := input_ddict)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zstd.h:3208](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3208)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_3820e06f91e5ef2a).

- [`archive\decompressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L12966)

  **Форма вызова:**

  ```lm2
  archive\zstd\decompressBegin_usingDict(dctx := input_dctx; dict := input_dict; dictSize := input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zstd.h:3207](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3207)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a3ef8128b5314c9a).

- [`archive\decompress_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L13072)

  Decompression using a digested Dictionary. Recommended when same dictionary is used multiple times. Uses the supplied DDict, regardless of dictionaries referenced in dctx. The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

  **Фрагмент исходного примера:**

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

  Источник: [zstd.h:1072](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1072) · [zstd.h:1078](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9300c14320bcd1df).

- [`archive\decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L13016)

  Decompression using a known Dictionary. Dictionary must be identical to the one used during compression. Note : This function loads the dictionary, resulting in significant startup delay. It's intended for a dictionary used only once. Note : When `dict == NULL || dictSize < 8` no dictionary is used. Note : The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

  **Форма вызова:**

  ```lm2
  archive\zstd\decompress_usingDict(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize; dict := input_dict; dictSize := input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zstd.h:1003](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1003) · [zstd.h:1011](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1011)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_b3552a02896e9e53).

- [`archive\inflateGetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L10889)

  Initializes the decompression dictionary from the given uncompressed byte sequence. This function must be called immediately after a call of inflate, if that call returned Z_NEED_DICT. The dictionary chosen by the compressor can be determined from the Adler-32 value returned by that call of inflate. The compressor and decompressor must use exactly the same dictionary (see deflateSetDictionary). For raw inflate, this function can be called at any time to set the dictionary. If the provided dictionary is smaller than the window and there is already data in the window, then the provided dictionary will amend what's there. The application must insure that the dictionary that was used for compression is provided.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateGetDictionary(strm := input_strm; dictionary := input_dictionary; dictLength := input_dictLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L917) · [zlib.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L937)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_0d3f0be93261f3f3).

- [`archive\inflateSetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L10609)

  ZEXTERN int ZEXPORT inflateInit2(z_streamp strm, int windowBits);

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateSetDictionary(strm := input_strm; dictionary := input_dictionary; dictLength := input_dictLength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L860) · [zlib.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L914)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_145ab89df2254791).

### Обработка последовательных порций

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `srcLen`, `in_buf`, `input` | Исходные данные и доступная длина в байтах. В Zstandard `input` хранит буфер, размер и текущую позицию `pos`, которую вызов обновляет. |
| `dst`, `dstCapacity`, `destLen`, `out_buf`, `output`, `dest` | Выходной буфер и его ёмкость в байтах. Zstandard обновляет `output.pos`. В `inflateCopy`/`deflateCopy` параметры `source` и `dest` обозначают исходный поток и место для копии его состояния. |
| `p`, `dctx`, `strm`, `hsd`, `LZ4_streamDecode`, `pStream`, `zds` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `dictionary`, `dictSize` | Содержимое словаря или префикса и его длина в байтах. В вариантах byReference исходные байты сохраняют до завершения использования контекстом. |
| `input_size`, `output_size`, `srcPos`, `dstPos` | `srcPos` и `dstPos` — позиции чтения и записи в байтах; Zstandard обновляет их после вызова. `endOp` выбирает продолжение, flush или завершение. В Heatshrink `input_size` и `output_size` принимают число использованных и выданных байтов. |
| `alloc` | Аллокаторы, обработчик прогресса или callback передачи данных. Пользовательское состояние callback передают вместе с обработчиком. |
| `in_buf`, `size`, `out_buf`, `out_buf_size` | Heatshrink `sink` читает не более `size` байтов из `in_buf`; `poll` записывает не более `out_buf_size` байтов в `out_buf`. |
| `bits`, `value` | В `*Prime` значение `bits` задаёт число младших битов `value`, добавляемых в битовый буфер потока. |
| `srcFinished`, `finishMode`, `status` | XZ: `srcFinished` сообщает, что вход закончился; `finishMode` задаёт требование завершения. `status` принимает состояние декодера после обработки. |

- [`archive\decompress_fast_continue`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_03c649b8bd70e8f7)

  **Форма вызова:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  Источник: [lz4.h:855](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L855)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_03c649b8bd70e8f7).

- [`archive\decompress_safe_continue`](../../docs/core_catalog/bindings/archive.lm2#L1817)

  This decoding function allows decompression of consecutive blocks in "streaming" mode. The difference with the usual independent blocks is that new blocks are allowed to find references into former blocks. A block is an unsplittable entity, and must be presented entirely to the decompression function. LZ4_decompress_safe_continue() only accepts one block at a time. It's modeled after `LZ4_decompress_safe()` and behaves similarly.

  **Результат:** : number of bytes decompressed into destination buffer (necessarily <= dstCapacity)
  or a negative error code (see LZ4_decompress_safe()).

  The last 64KB of previously decoded data *must* remain available and unmodified
  at the memory position where they were previously decoded.
  If less than 64KB of data has been decoded, all the data must be present.

  Special : if decompression side sets a ring buffer, it must respect one of the following conditions :
  - Decompression buffer size is _at least_ LZ4_decoderRingBufferSize(maxBlockSize).
  maxBlockSize is the maximum size of any single block. It can have any value > 16 bytes.
  In which case, encoding and decoding buffers do not need to be synchronized.
  Actually, data can be produced by any source compliant with LZ4 format specification, and respecting maxBlockSize.
  - Synchronized mode :
  Decompression buffer size is _exactly_ the same as compression buffer size,
  and follows exactly same update rule (block boundaries at same positions),
  and decoding function is provided with exact decompressed size of each block, including the last one
  (decoding may write up to dst + dstCapacity, over data still referenced),
  _then_ decoding & encoding ring buffer can have any size, including small ones ( < 64 KB).
  - Decompression buffer is larger than encoding buffer, by a minimum of maxBlockSize + 64 bytes.
  In which case, encoding and decoding buffers do not need to be synchronized,
  and encoding ring buffer can have any size, including small ones ( < 64 KB).

  Whenever these conditions are not possible,
  save the last 64KB of decoded data into a safe buffer where it can't be modified during decompression,
  then indicate where this data is saved using LZ4_setStreamDecode(), before decompressing next block.

  **Форма вызова:**

  ```lm2
  archive\lz4\decompress_safe_continue(LZ4_streamDecode := input_LZ4_streamDecode; src := input_src; dst := input_dst; srcSize := input_srcSize; dstCapacity := input_dstCapacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4.c:2746](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2746) · [lz4.h:502](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_b7771acf889e315b).

- [`archive\setStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L1779)

  An LZ4_streamDecode_t context can be allocated once and re-used multiple times. Use this function to start decompression of a new stream of blocks. A dictionary can optionally be set. Use NULL or size 0 for a reset order. Dictionary is presumed stable : it must remain accessible and unmodified during next decompression.

  **Результат:** : 1 if OK, 0 if error

  **Форма вызова:**

  ```lm2
  archive\lz4\setStreamDecode(LZ4_streamDecode := input_LZ4_streamDecode; dictionary := input_dictionary; dictSize := input_dictSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4.c:2701](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2701) · [lz4.h:479](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_33fee554de88eff4).

- [`archive\XzUnpacker_Code`](../../docs/core_catalog/bindings/archive.lm2#L4943)

  finishMode: It has meaning only if the decoding reaches output limit (*destLen). CODER_FINISH_ANY - use smallest number of input bytes CODER_FINISH_END - read EndOfStream marker after decoding

  **Результат:** SZ_OK
  status:
  CODER_STATUS_NOT_FINISHED,
  CODER_STATUS_NEEDS_MORE_INPUT - the decoder can return it in two cases:
  1) it needs more input data to finish current xz stream
  2) xz stream was finished successfully. But the decoder supports multiple
  concatented xz streams. So it expects more input data for new xz streams.
  Call XzUnpacker_IsStreamWasFinished() to check that latest xz stream was finished successfully.

  SZ_ERROR_MEM  - Memory allocation error
  SZ_ERROR_DATA - Data error
  SZ_ERROR_UNSUPPORTED - Unsupported method or method properties
  SZ_ERROR_CRC  - CRC error
  SZ_ERROR_INPUT_EOF - It needs more bytes in input buffer (src).

  SZ_ERROR_NO_ARCHIVE - the error with xz Stream Header with one of the following reasons:
  - xz Stream Signature failure
  - CRC32 of xz Stream Header is failed
  - The size of Stream padding is not multiple of four bytes.
  It's possible to get that error, if xz stream was finished and the stream
  contains some another data. In that case you can call XzUnpacker_GetExtraSize()
  function to get real size of xz stream.

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Code(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; srcFinished := input_srcFinished; finishMode := input_finishMode; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L333) · [Xz.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ac9a919122bc76ea).

- [`archive\XzUnpacker_CodeFull`](../../docs/core_catalog/bindings/archive.lm2#L4965)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzUnpacker_CodeFull(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_9ed6eba5267164cc).

- [`archive\XzUnpacker_Construct`](../../docs/core_catalog/bindings/archive.lm2#L4907)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Construct(p := input_p; alloc := input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L281) · [Xz.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_adaa4ce9b72ea487).

- [`archive\XzUnpacker_IsBlockFinished`](../../docs/core_catalog/bindings/archive.lm2#L2939)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzUnpacker_IsBlockFinished(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_8d2bb4d4b69f56ca).

- [`archive\XzUnpacker_IsStreamWasFinished`](../../docs/core_catalog/bindings/archive.lm2#L2946)

  If you decode full xz stream(s), then you can call XzUnpacker_IsStreamWasFinished() after successful XzUnpacker_CodeFull() or after last call of XzUnpacker_Code().

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzUnpacker_IsStreamWasFinished(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L373) · [Xz.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_623bf777b5095345).

- [`archive\XzUnpacker_PrepareToRandomBlockDecoding`](../../docs/core_catalog/bindings/archive.lm2#L6009)

  for random block decoding: XzUnpacker_Init(); set CXzUnpacker::streamFlags XzUnpacker_PrepareToRandomBlockDecoding() loop { XzUnpacker_Code() XzUnpacker_IsBlockFinished() }

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzUnpacker_PrepareToRandomBlockDecoding(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L395) · [Xz.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d97732b5346d8643).

- [`archive\XzUnpacker_SetOutBuf`](../../docs/core_catalog/bindings/archive.lm2#L4978)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzUnpacker_SetOutBuf(p := input_p; outBuf := input_outBuf; outBufSize := input_outBufSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_36030e45b47d0a6a).

- [`archive\decompressBegin`](../../docs/core_catalog/bindings/archive.lm2#L13442)

  Initialize the bufferless decoder to start a new frame without a dictionary. Decompression parameters must be configured before calling this function. Call this function, ZSTD_decompressBegin_usingDict(), or ZSTD_decompressBegin_usingDDict() before the first ZSTD_decompressContinue() call for each frame, including after ZSTD_DCtx_reset(). Use the dictionary-taking variants when the frame requires a dictionary.

  **Форма вызова:**

  ```lm2
  archive\zstd\decompressBegin(dctx := input_dctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zstd.h:3199](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3199) · [zstd.h:3206](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3206)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_5274d213365784b7).

- [`archive\decompressContinue`](../../docs/core_catalog/bindings/archive.lm2#L13037)

  Decode the next part of a frame initialized with ZSTD_decompressBegin() or one of its dictionary-taking variants. This function does not initialize the decoder. After finishing a frame or resetting the session, initialize the decoder again before calling this function for a new frame.

  **Форма вызова:**

  ```lm2
  archive\zstd\decompressContinue(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zstd.h:3212](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3212) · [zstd.h:3218](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3218)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_9c211fad7df28e49).

- [`archive\decompressStream`](../../docs/core_catalog/bindings/archive.lm2#L13138)

  Streaming decompression function. Call repetitively to consume full input updating it as necessary. Function will update both input and output `pos` fields exposing current state via these fields: - `input.pos < input.size`, some input remaining and caller should provide remaining input on the next call. - `output.pos < output.size`, decoder flushed internal output buffer. - `output.pos == output.size`, unflushed data potentially present in the internal buffers, check ZSTD_decompressStream() @return value, if > 0, invoke it again to flush remaining data to output. Note : with no additional input, amount of data flushed <= ZSTD_BLOCKSIZE_MAX.

  **Результат:** : 0 when a frame is completely decoded and fully flushed,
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

  **Фрагмент исходного примера:**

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

  Источник: [zstd.h:956](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L956) · [zstd.h:981](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L981)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_679d14c1ce5224b2).

- [`archive\decompressStream_simpleArgs`](../../docs/core_catalog/bindings/archive.lm2#L13096)

  Same as ZSTD_decompressStream(), but using only integral types as arguments. This can be helpful for binders from dynamic languages which have troubles handling structures containing memory pointers.

  **Форма вызова:**

  ```lm2
  archive\zstd\decompressStream_simpleArgs(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; dstPos := input_dstPos; src := input_src; srcSize := input_srcSize; srcPos := input_srcPos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zstd.h:2679](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2679) · [zstd.h:2685](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2685)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_de82321fd284fd28).

- [`archive\heatshrink_decoder_finish`](../../docs/core_catalog/bindings/archive.lm2#L122)

  Notify the dencoder that the input stream is finished. If the return value is HSDR_FINISH_MORE, there is still more output, so call heatshrink_decoder_poll and repeat.

  **Форма вызова:**

  ```lm2
  archive\heatshrink\heatshrink_decoder_finish(hsd := input_hsd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [heatshrink_decoder.h:95](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L95) · [heatshrink_decoder.h:98](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_0789c79a656d9661).

- [`archive\heatshrink_decoder_poll`](../../docs/core_catalog/bindings/archive.lm2#L75)

  Poll for output from the decoder, copying at most OUT_BUF_SIZE bytes into OUT_BUF (setting *OUTPUT_SIZE to the actual amount copied).

  **Форма вызова:**

  ```lm2
  archive\heatshrink\heatshrink_decoder_poll(hsd := input_hsd; out_buf := input_out_buf; out_buf_size := input_out_buf_size; output_size := input_output_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [heatshrink_decoder.h:90](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L90) · [heatshrink_decoder.h:92](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_e0f2a470998dfc9c).

- [`archive\heatshrink_decoder_sink`](../../docs/core_catalog/bindings/archive.lm2#L58)

  Sink at most SIZE bytes from IN_BUF into the decoder. *INPUT_SIZE is set to indicate how many bytes were actually sunk (in case a buffer was filled).

  **Форма вызова:**

  ```lm2
  archive\heatshrink\heatshrink_decoder_sink(hsd := input_hsd; in_buf := input_in_buf; size := input_size; input_size := input_input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [heatshrink_decoder.c:94](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.c#L94) · [heatshrink_decoder.h:85](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.md#method-capi_91ccb88d82ec9ee1).

- [`archive\inflateBackEnd`](../../docs/core_catalog/bindings/archive.lm2#L10158)

  inflateBack() does a raw inflate with a single call using a call-back interface for input and output. This is potentially more efficient than inflate() for file i/o applications, in that it avoids copying between the output and the sliding window by simply making the window itself the output buffer. inflate() can be faster on modern CPUs when used with large buffers. inflateBack() trusts the application to not change the output buffer passed by the output function, at least until inflateBack() returns.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateBackEnd(strm := input_strm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1145) · [zlib.h:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_4a01498f10b76792).

- [`archive\inflateCodesUsed`](../../docs/core_catalog/bindings/archive.lm2#L10072)

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateCodesUsed(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:2049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2049)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_d23ff18223153a5e).

- [`archive\inflateCopy`](../../docs/core_catalog/bindings/archive.lm2#L10118)

  Skips invalid compressed data until a possible full flush point (see above for the description of deflate with Z_FULL_FLUSH) can be found, or until all available input is skipped. No output is provided.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateCopy(dest := input_dest; source := input_source)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L953) · [zlib.h:971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L971)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_664606b37b67bffc).

- [`archive\inflatePrime`](../../docs/core_catalog/bindings/archive.lm2#L10799)

  This function is the same as inflateReset, but it also permits changing the wrap and window size requests. The windowBits parameter is interpreted the same as it is for inflateInit2. If the window size is changed, then the memory allocated for the window is freed, and the window will be reallocated by inflate() if needed.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflatePrime(strm := input_strm; bits := input_bits; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1002) · [zlib.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1014)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_cf96981af11e46b2).

- [`archive\inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L6786)

  **Форма вызова:**

  ```lm2
  archive\miniz\inflateEnd(pStream := input_pStream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.h:562](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L562)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_623881289b95a8ec).

- [`archive\mz_inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L6816)

  Deinitializes a decompressor.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_inflateEnd(pStream := input_pStream)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.h:438](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L438) · [miniz.h:439](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_9709811cc931661c).

- [`archive\zlib\inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10166)

  inflate decompresses as much data as possible, and stops when the input buffer becomes empty or the output buffer becomes full. It may introduce some output latency (reading input without producing any output) except when forced to flush.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateEnd(strm := input_strm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L406) · [zlib.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_2607f21c261c4951).

<a id="example-capi_0789c79a656d9661"></a>
#### Шаблон вызова: `archive\heatshrink_decoder_finish`

Проверка результата MORE у finish после sink сжатого потока с литералом A, но до poll.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @c.heatshrink_decoder: hsd
        return: c.HSD_finish_res
        run:
            return: archive\heatshrink_decoder_finish(hsd := hsd)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `hsd` | A reset decoder with window_sz2=8 and lookahead_sz2=4, successfully sunk with both bytes 0xA0,0x80 and not yet polled. |

Условия этого примера:

- Use matching encoder/decoder window parameters. The bytes contain a literal marker and ASCII A, followed by zero padding.
- The fixture checks the sink result and consumed-byte count. After the assertion, drain output and finish before releasing the decoder.
- The fixture owns the decoder and its input/output storage; finish does not consume the pending bytes.

Проверка ожидает нативный результат: `1`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| After the pending-result assertion, synchronously poll and drain the SAME decoder used by this request, respecting produced and consumed byte counts. Publish the resulting one-byte output as a live LMX []u8 array and retain the final finish status for the next observer. Do not poll before the selected finish call. | `[65]` |
| Read the actual final HSDR_FINISH_DONE result after the preceding drain observer has consumed the pending stream; 0 is the pinned enum ordinal. | `0` |

[Пример LMX](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lm2#L54) · [Проверка LMX](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lm2#L79)

Статус исполнения проверок: `NOT_RUN`.

### Обработка готового блока

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcLen`, `srcSize`, `pSrc_buf`, `inStream`, `src_buf_len`, `srcBuffer` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dst`, `dest`, `destLen`, `dstCapacity`, `outStream`, `dstBuffer` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `p`, `strm`, `dctx`, `pStream` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `props`, `propsSize` | Уровень, скорость и параметры формата. props/propsSize передают свойства LZMA, а preferences/params — настройки конкретного кодека. |
| `srcLen`, `finishMode`, `destLen`, `status`, `flush`, `srcSizePtr`, `dstSizePtr` | Указатели размеров сначала задают доступный вход и выходную ёмкость, затем получают использованные и записанные байты. `finishMode` задаёт требование завершения LZMA, `status` принимает состояние декодера; `flush` выбирает режим обработки zlib/miniz. |
| `alloc`, `progress`, `pPut_buf_func`, `pPut_buf_user` | Аллокаторы, обработчик прогресса или callback передачи данных. Пользовательское состояние callback передают вместе с обработчиком. |

- [`archive\LZ4F_decompress`](../../docs/core_catalog/bindings/archive.lm2#L1697)

  Incrementally decompresses an LZ4 frame into user-provided buffers.

  **Результат:** See @retval cases.
  >0  Hint (in bytes) for how many source bytes are ideal to provide on the next call.
  This also indicates the current frame is not yet complete: the decompressor
  expects more input, or may require additional output space to make progress.
  User can always pass any amount of input; this value is only a performance hint.
  The hint always extends up to the end of next block header (endMark included),
  or up to the end of frame once endMark is consumed. Hence, providing exactly the hinted
  amount of input stops decoding right after a block header, which locates block starts
  (see LZ4F_resumeFrame() in the static section).
  0   The current frame is fully decoded. If *srcSizePtr is less than the provided value,
  the unconsumed tail is the start of another frame (if any).
  error  An error code; test with LZ4F_isError(ret). The size pointers still report
  the bytes consumed and produced before the error, but produced bytes may be invalid.
  After an error, dctx is not resumable: call LZ4F_resetDecompressionContext() before reusing it.

  **Форма вызова:**

  ```lm2
  archive\lz4\LZ4F_decompress(dctx := input_dctx; dstBuffer := input_dstBuffer; dstSizePtr := input_dstSizePtr; srcBuffer := input_srcBuffer; srcSizePtr := input_srcSizePtr; dOptPtr := input_dOptPtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4frame.c:3152](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3152) · [lz4frame.h:571](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L571)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_682724a25a80e59f).

- [`archive\decompress_fast`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_20884cc781464c6c)

  **Форма вызова:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  Источник: [lz4.h:852](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L852)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_20884cc781464c6c).

- [`archive\decompress_safe`](../../docs/core_catalog/bindings/archive.lm2#L1040)

  : is the exact complete size of the compressed block. : is the size of destination buffer (which must be already allocated), presumed an upper bound of decompressed size.

  **Результат:** : the number of bytes decompressed into destination buffer (necessarily <= dstCapacity),
  or a negative error code (v1.11.0+) :
  -1 : generic error : malformed or truncated input, or invalid parameters
  -2 : decoded data doesn't fit into dstCapacity : buffer too small, or corrupted input
  -3 : data references bytes before the start of output : missing or wrong dictionary, or corrupted input
  Any negative value is an error : more specific codes may be added in future versions.
  Note 1 : This function is protected against malicious data packets :
  it will never writes outside 'dst' buffer, nor read outside 'source' buffer,
  even if the compressed block is maliciously modified to order the decoder to do these actions.
  In such case, the decoder stops immediately, and considers the compressed block malformed.
  Note 2 : compressedSize and dstCapacity must be provided to the function, the compressed block does not contain them.
  The implementation is free to send / store / derive this information in whichever way is most beneficial.
  If there is a need for a different format which bundles together both compressed data and its metadata, consider looking at lz4frame.h instead.

  **Форма вызова:**

  ```lm2
  archive\lz4\decompress_safe(src := input_src; dst := input_dst; compressedSize := input_compressedSize; dstCapacity := input_dstCapacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4.c:2566](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2566) · [lz4.h:197](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2624c67b655554ba).

- [`archive\decompress_safe_partial`](../../docs/core_catalog/bindings/archive.lm2#L1185)

  Decompress an LZ4 compressed block, of size 'srcSize' at position 'src', into destination buffer 'dst' of size 'dstCapacity'. Up to 'targetOutputSize' bytes will be decoded. The function stops decoding on reaching this objective. This can be useful to boost performance whenever only the beginning of a block is required.

  **Результат:** : the number of bytes decoded in `dst` (necessarily <= targetOutputSize)
  or a negative error code (see LZ4_decompress_safe()), never -2.

  Note 1 : @return can be < targetOutputSize, if compressed block contains less data.

  Note 2 : targetOutputSize must be <= dstCapacity

  Note 3 : this function effectively stops decoding on reaching targetOutputSize,
  so dstCapacity is kind of redundant.
  This is because in older versions of this function,
  decoding operation would still write complete sequences.
  Therefore, there was no guarantee that it would stop writing at exactly targetOutputSize,
  it could write more bytes, though only up to dstCapacity.
  Some "margin" used to be required for this operation to work properly.
  Thankfully, this is no longer necessary.
  The function nonetheless keeps the same signature, in an effort to preserve API compatibility.

  Note 4 : If srcSize is the exact size of the block,
  then targetOutputSize can be any value,
  including larger than the block's decompressed size.
  The function will, at most, generate block's decompressed size.

  Note 5 : If srcSize is _larger_ than block's compressed size,
  then targetOutputSize **MUST** be <= block's decompressed size.
  Otherwise, *silent corruption will occur*.

  **Форма вызова:**

  ```lm2
  archive\lz4\decompress_safe_partial(src := input_src; dst := input_dst; srcSize := input_srcSize; targetOutputSize := input_targetOutputSize; dstCapacity := input_dstCapacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4.h:283](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L283) · [lz4.h:317](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_7805f144f9e885f8).

- [`archive\favorDecompressionSpeed`](../../docs/core_catalog/bindings/archive.lm2#L1911)

  v1.8.2+ (experimental) Opt. Parser will favor decompression speed over compression ratio. Only applicable to levels >= LZ4HC_CLEVEL_OPT_MIN. The setting is preserved by LZ4_resetStreamHC_fast() and LZ4_loadDictHC(), it is reset by LZ4_initStreamHC().

  **Форма вызова:**

  ```lm2
  archive\lz4\favorDecompressionSpeed(LZ4_streamHCPtr := input_LZ4_streamHCPtr; favor := input_favor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [lz4hc.h:341](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L341) · [lz4hc.h:347](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_191e3f77f1311bfb).

- [`archive\Lzma2DecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L3021)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Decode(p := input_p; prop := input_prop; props := input_props; outStream := input_outStream; outDataSize := input_outDataSize; finishMode := input_finishMode; inStream := input_inStream; inProcessed := input_inProcessed; isMT := input_isMT; progress := input_progress)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma2DecMt.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_69d76e2ac2570be0).

- [`archive\Lzma2DecMt_Read`](../../docs/core_catalog/bindings/archive.lm2#L3037)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Read(pp := input_pp; data := input_data; outSize := input_outSize; inStreamProcessed := input_inStreamProcessed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma2DecMt.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_f776b3e127290b3f).

- [`archive\Lzma2Dec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L4163)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_DecodeToBuf(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma2Dec.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ad8be639ead7ed24).

- [`archive\Lzma2Dec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L4123)

  finishMode: It has meaning only if the decoding reaches output limit (*destLen or dicLimit). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding

  **Результат:** SZ_OK
  status:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  LZMA_STATUS_NEEDS_MORE_INPUT
  SZ_ERROR_DATA - Data error

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_DecodeToDic(p := input_p; dicLimit := input_dicLimit; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma2Dec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L34) · [Lzma2Dec.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_33284b84197f5bcf).

- [`archive\Lzma2Dec_Parse`](../../docs/core_catalog/bindings/archive.lm2#L4141)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_Parse(p := input_p; outSize := input_outSize; src := input_src; srcLen := input_srcLen; checkFinishBlock := input_checkFinishBlock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma2Dec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_af80a79fc8a3bcc2).

- [`archive\Lzma2Decode`](../../docs/core_catalog/bindings/archive.lm2#L3897)

  finishMode: It has meaning only if the decoding reaches output limit (*destLen). LZMA_FINISH_ANY - use smallest number of input bytes LZMA_FINISH_END - read EndOfStream marker after decoding

  **Результат:** SZ_OK
  status:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  SZ_ERROR_DATA - Data error
  SZ_ERROR_MEM  - Memory allocation error
  SZ_ERROR_UNSUPPORTED - Unsupported properties
  SZ_ERROR_INPUT_EOF - It needs more bytes in input buffer (src).

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma2Decode(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; prop := input_prop; finishMode := input_finishMode; status := input_status; alloc := input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma2Dec.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L99) · [Lzma2Dec.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b8abfc8ac2ef4898).

- [`archive\Lzma86_Decode`](../../docs/core_catalog/bindings/archive.lm2#L3868)

  Lzma86_Decode: In: dest - output data destLen - output data size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size Return code: SZ_OK - OK SZ_ERROR_DATA - Data error SZ_ERROR_MEM - Memory allocation error SZ_ERROR_UNSUPPORTED - unsupported file SZ_ERROR_INPUT_EOF - it needs more bytes in input buffer

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Lzma86_Decode(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Lzma86.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L89) · [Lzma86.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_b1342c6a681d7eaa).

- [`archive\LzmaDec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L4256)

  It's zlib-like interface. See LzmaDec_DecodeToDic description for information about STEPS and return results, but you must use LzmaDec_DecodeToBuf instead of LzmaDec_DecodeToDic and you don't need to work with CLzmaDec variables manually.

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LzmaDec_DecodeToBuf(p := input_p; dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [LzmaDec.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L194) · [LzmaDec.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ee6c3eba5faf4fa7).

- [`archive\LzmaDec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L4204)

  LzmaDec_DecodeToDic

  **Результат:** SZ_OK
  status:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  LZMA_STATUS_NEEDS_MORE_INPUT
  LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK
  SZ_ERROR_DATA - Data error
  SZ_ERROR_FAIL - Some unexpected error: internal error of code, memory corruption or hardware failure

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LzmaDec_DecodeToDic(p := input_p; dicLimit := input_dicLimit; src := input_src; srcLen := input_srcLen; finishMode := input_finishMode; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [LzmaDec.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L167) · [LzmaDec.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ab84a067825a1aa5).

- [`archive\LzmaDecode`](../../docs/core_catalog/bindings/archive.lm2#L3928)

  LzmaDecode

  **Результат:** SZ_OK
  status:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK
  SZ_ERROR_DATA - Data error
  SZ_ERROR_MEM  - Memory allocation error
  SZ_ERROR_UNSUPPORTED - Unsupported properties
  SZ_ERROR_INPUT_EOF - It needs more bytes in input buffer (src).
  SZ_ERROR_FAIL - Some unexpected error: internal error of code, memory corruption or hardware failure

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LzmaDecode(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; propData := input_propData; propSize := input_propSize; finishMode := input_finishMode; status := input_status; alloc := input_alloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [LzmaDec.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L211) · [LzmaDec.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_10053ab7084b6456).

- [`archive\MtDec_Code`](../../docs/core_catalog/bindings/archive.lm2#L5703)

  MtDec_Code() returns: SZ_OK - in most cases MY_SRes_HRESULT_FROM_WRes(WRes_error) - in case of unexpected error in threading function

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtDec_Code(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [MtDec.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L186) · [MtDec.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_53230e60128dc070).

- [`archive\MtDec_Construct`](../../docs/core_catalog/bindings/archive.lm2#L5729)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtDec_Construct(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [MtDec.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_721336b99185d769).

- [`archive\MtDec_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L5734)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtDec_Destruct(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [MtDec.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_75ecb90ac962c66b).

- [`archive\MtDec_GetCrossBuff`](../../docs/core_catalog/bindings/archive.lm2#L5721)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtDec_GetCrossBuff(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [MtDec.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_756fca6f956a5b3c).

- [`archive\MtDec_PrepareRead`](../../docs/core_catalog/bindings/archive.lm2#L5712)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtDec_PrepareRead(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [MtDec.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bf4c6e3472bfa8b7).

- [`archive\MtDec_Read`](../../docs/core_catalog/bindings/archive.lm2#L4415)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\MtDec_Read(p := input_p; inLim := input_inLim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [MtDec.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_288615ba6cf109fe).

- [`archive\Ppmd7a_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L5777)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7a_DecodeSymbol(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Ppmd7.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_245f2256db21757c).

- [`archive\Ppmd7z_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L5783)

  Z7_FORCE_INLINE static

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Ppmd7z_DecodeSymbol(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Ppmd7Dec.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L62) · [Ppmd7.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_85c270961063ece7).

- [`archive\SzAr_DecodeFolder`](../../docs/core_catalog/bindings/archive.lm2#L3595)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\SzAr_DecodeFolder(p := input_p; folderIndex := input_folderIndex; stream := input_stream; startPos := input_startPos; outBuffer := input_outBuffer; outSize := input_outSize; allocMain := input_allocMain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [7z.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_370a7833effae010).

- [`archive\XzDecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L3207)

  XzDecMt_Decode() SRes: it's combined decoding result. It also is equal to stat->CombinedRes.

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\XzDecMt_Decode(p := input_p; props := input_props; outDataSize := input_outDataSize; finishMode := input_finishMode; outStream := input_outStream; inStream := input_inStream; stat := input_stat; isMT := input_isMT; progress := input_progress)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Xz.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L504) · [Xz.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_299ee1d125f40022).

- [`archive\decompress`](../../docs/core_catalog/bindings/archive.lm2#L12174)

  `compressedSize` : must be the _exact_ size of some number of compressed and/or skippable frames. Multiple compressed frames can be decompressed at once with this method. The result will be the concatenation of all decompressed frames, back to back. `dstCapacity` is an upper bound of originalSize to regenerate. First frame's decompressed size can be extracted using ZSTD_getFrameContentSize(). If maximum upper bound isn't known, prefer using streaming mode to decompress data.

  **Результат:** : the number of bytes decompressed into `dst` (<= `dstCapacity`),
  or an errorCode if it fails (which can be tested using ZSTD_isError()).

  **Фрагмент исходного примера:**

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

  Источник: [zstd.h:164](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L164) · [zstd.h:173](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_ad16ae631e328c4a).

- [`archive\decompressBlock`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bf8b1a4f34d984b4)

  **Форма вызова:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  Источник: [zstd.h:3287](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3287)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bf8b1a4f34d984b4).

- [`archive\decompressDCtx`](../../docs/core_catalog/bindings/archive.lm2#L13049)

  Same as ZSTD_decompress(), requires an allocated ZSTD_DCtx. Compatible with sticky parameters (see below). The streaming session of @dctx is reset first, as with ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only). See ZSTD_DCtx_refPrefix() for the effect on a referenced prefix.

  **Форма вызова:**

  ```lm2
  archive\zstd\decompressDCtx(dctx := input_dctx; dst := input_dst; dstCapacity := input_dstCapacity; src := input_src; srcSize := input_srcSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zstd.h:329](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L329) · [zstd.h:337](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bfaccc708e5dbecf).

- [`archive\decompressionMargin`](../../docs/core_catalog/bindings/archive.lm2#L11725)

  Zstd supports in-place decompression, where the input and output buffers overlap. In this case, the output buffer must be at least (Margin + Output_Size) bytes large, and the input buffer must be at the end of the output buffer.

  **Результат:** The decompression margin or an error that can be checked with ZSTD_isError().

  **Форма вызова:**

  ```lm2
  archive\zstd\decompressionMargin(src := input_src; srcSize := input_srcSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zstd.h:1605](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1605) · [zstd.h:1628](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1628)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_e6c5d428dab7e149).

- [`archive\inflateBack`](../../docs/core_catalog/bindings/archive.lm2#L10585)

  strm provides the memory allocation functions and window buffer on input, and provides information on the unused input on return. For Z_DATA_ERROR returns, strm will also provide an error message.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateBack(strm := input_strm; in := input_in; in_desc := input_in_desc; out := input_out; out_desc := input_out_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [infback.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/infback.c#L164) · [zlib.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_57021f75b7730042).

- [`archive\inflateGetHeader`](../../docs/core_catalog/bindings/archive.lm2#L10565)

  This function returns two values, one in the lower 16 bits of the return value, and the other in the remaining upper bits, obtained by shifting the return value down 16 bits. If the upper value is -1 and the lower value is zero, then inflate() is currently decoding information outside of a block. If the upper value is -1 and the lower value is non-zero, then inflate is in the middle of a stored block, with the lower value equaling the number of bytes from the input remaining to copy. If the upper value is not -1, then it is the number of bits back from the current bit position in the input of the code (literal or length/distance pair) currently being processed. In that case the lower value is the number of bytes already emitted for that code.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateGetHeader(strm := input_strm; head := input_head)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1046) · [zlib.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1073)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_05da648a2748092c).

- [`archive\inflateMark`](../../docs/core_catalog/bindings/archive.lm2#L10131)

  This function inserts bits in the inflate input stream. The intent is to use inflatePrime() to start inflating at a bit position in the middle of a byte. The provided bits will be used before any bytes are used from next_in. This function should be used with raw inflate, before the first inflate() call, after inflateInit2() or inflateReset(). It can also be used after an inflate() return indicates the end of a deflate block or header when using Z_BLOCK. bits must be less than or equal to 16, and that many of the least significant bits of value will be inserted in the input. The other bits in value can be non-zero, and will be ignored.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateMark(strm := input_strm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1017) · [zlib.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1045)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b68b4064ff145a96).

- [`archive\inflateSync`](../../docs/core_catalog/bindings/archive.lm2#L10181)

  Returns the sliding dictionary being maintained by inflate. dictLength is set to the number of bytes in the dictionary, and that many bytes are copied to dictionary. dictionary must have enough space, where 32768 bytes is always enough. If inflateGetDictionary() is called with dictionary equal to Z_NULL, then only the dictionary length is returned, and nothing is copied. Similarly, if dictLength is Z_NULL, then it is not set.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateSync(strm := input_strm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L940) · [zlib.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L952)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_ee375976dbb4d324).

- [`archive\inflateSyncPoint`](../../docs/core_catalog/bindings/archive.lm2#L10095)

  Returns true if inflate is currently at the end of a block generated by Z_SYNC_FLUSH or Z_FULL_FLUSH. This function is used by one PPP implementation to provide an additional safety check. PPP uses Z_SYNC_FLUSH but removes the length bytes of the resulting empty stored block. When decompressing, PPP checks that at the end of input packet, inflate is waiting for these length bytes.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateSyncPoint(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [inflate.c:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1330) · [zlib.h:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2045)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_3278cf11cf1a5cda).

- [`archive\inflateUndermine`](../../docs/core_catalog/bindings/archive.lm2#L10666)

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateUndermine(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:2047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_9bb0967a4b8064e8).

- [`archive\inflateValidate`](../../docs/core_catalog/bindings/archive.lm2#L10672)

  **Форма вызова:**

  ```lm2
  archive\zlib\inflateValidate(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:2048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2048)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_473ff69ba9e1e63f).

- [`archive\inflate`](../../docs/core_catalog/bindings/archive.lm2#L7239)

  **Форма вызова:**

  ```lm2
  archive\miniz\inflate(pStream := input_pStream; flush := input_flush)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.h:557](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_cd94906b923cea9d).

- [`archive\mz_inflate`](../../docs/core_catalog/bindings/archive.lm2#L7255)

  with more input data, or with more room in the output buffer (except when using single call decompression, described above).

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_inflate(pStream := input_pStream; flush := input_flush)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.h:435](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L435) · [miniz.h:436](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_0a7f37cc739377f8).

- [`archive\tinfl_decompress`](../../docs/core_catalog/bindings/archive.lm2#L8331)

  This is a universal API, i.e. it can be used as a building block to build any desired higher level decompression API. In the limit case, it can be called once per every byte input or output.

  **Форма вызова:**

  ```lm2
  archive\miniz\tinfl_decompress(r := input_r; pIn_buf_next := input_pIn_buf_next; pIn_buf_size := input_pIn_buf_size; pOut_buf_start := input_pOut_buf_start; pOut_buf_next := input_pOut_buf_next; pOut_buf_size := input_pOut_buf_size; decomp_flags := input_decomp_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz_tinfl.h:103](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L103) · [miniz_tinfl.h:104](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_226335b40e2a1184).

- [`archive\tinfl_decompress_mem_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L7045)

  **Форма вызова:**

  ```lm2
  archive\miniz\tinfl_decompress_mem_to_callback(pIn_buf := input_pIn_buf; pIn_buf_size := input_pIn_buf_size; pPut_buf_func := input_pPut_buf_func; pPut_buf_user := input_pPut_buf_user; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz_tinfl.h:42](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_b0f0f190f13e9c21).

- [`archive\tinfl_decompress_mem_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L7108)

  The caller must call mz_free() on the returned block when it's no longer needed.

  **Форма вызова:**

  ```lm2
  archive\miniz\tinfl_decompress_mem_to_heap(pSrc_buf := input_pSrc_buf; src_buf_len := input_src_buf_len; pOut_len := input_pOut_len; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz_tinfl.c:681](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.c#L681) · [miniz_tinfl.h:31](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_09ce39c7fe43d743).

- [`archive\tinfl_decompress_mem_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L7412)

  Returns TINFL_DECOMPRESS_MEM_TO_MEM_FAILED on failure, or the number of bytes written on success.

  **Форма вызова:**

  ```lm2
  archive\miniz\tinfl_decompress_mem_to_mem(pOut_buf := input_pOut_buf; out_buf_len := input_out_buf_len; pSrc_buf := input_pSrc_buf; src_buf_len := input_src_buf_len; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz_tinfl.h:35](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L35) · [miniz_tinfl.h:37](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_5dc36e2519671f9d).

- [`archive\zlib\inflate`](../../docs/core_catalog/bindings/archive.lm2#L10706)

  ZEXTERN int ZEXPORT inflateInit(z_streamp strm);

  **Результат:** case STATEw:
  while (want < need) {
  NEEDBITS(n);
  keep[want++] = BITS(n);
  DROPBITS(n);
  }
  state = STATEx;
  case STATEx:

  As shown above, if the next state is also the next case, then the break
  is omitted.

  A state may also return if there is not enough output space available to
  complete that state.  Those states are copying stored data, writing a
  literal byte, and copying a matching string.

  When returning, a "goto inf_leave" is used to update the total counters,
  update the check value, and determine whether any progress has been made
  during that inflate() call in order to return the proper return code.
  Progress is defined as a change in either strm->avail_in or strm->avail_out.
  When there is a window, goto inf_leave will update the window with the last
  output written.  If a goto inf_leave occurs in the middle of decompression
  and there is no window currently, goto inf_leave will create one and copy
  output to the window for the next call of inflate().

  In this implementation, the flush parameter of inflate() only affects the
  return code (per zlib.h).  inflate() always writes as much as possible to
  strm->next_out, given the space available and the provided input--the effect
  documented in zlib.h of Z_SYNC_FLUSH.  Furthermore, inflate() always defers
  the allocation of and copying into a sliding window until necessary, which
  provides the effect documented in zlib.h for Z_FINISH when the entire input
  stream available.  So the only thing the flush parameter actually does is:
  when flush is set to Z_FINISH, inflate() cannot return Z_OK.  Instead it
  will return Z_BUF_ERROR if it has not reached the end of the stream.

  **Форма вызова:**

  ```lm2
  archive\zlib\inflate(strm := input_strm; flush := input_flush)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [inflate.c:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L400) · [zlib.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a554bff72fc1c357).

- [`archive\LzmaUncompress`](../../docs/core_catalog/bindings/archive.lm2#L3658)

  LzmaUncompress -------------- In: dest - output data buffer destLen - output data buffer size src - input data srcLen - input data size Out: destLen - processed output size srcLen - processed input size

  **Результат:** SZ_OK                - OK
  SZ_ERROR_DATA        - Data error
  SZ_ERROR_MEM         - Memory allocation arror
  SZ_ERROR_UNSUPPORTED - Unsupported properties
  SZ_ERROR_INPUT_EOF   - it needs more bytes in input buffer (src)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\LzmaUncompress(dest := input_dest; destLen := input_destLen; src := input_src; srcLen := input_srcLen; props := input_props; propsSize := input_propsSize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [LzmaLib.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L114) · [LzmaLib.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_2c17b07ecf284df4).

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
