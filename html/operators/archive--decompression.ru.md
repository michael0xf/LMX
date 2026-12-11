# Распаковка

Распаковка — библиотеки heatshrink, LZ4, LZMA SDK, miniz, zlib и Zstandard.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L3208) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| Zstandard | [Справка](../../docs/core_catalog/bindings/archives_zstd.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L13589) | Быстрое сжатие без потерь с однократными и потоковыми операциями. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_zlib.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L12007) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| heatshrink | [Справка](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L12) | Потоковое сжатие для ограниченных систем с состояниями sink, poll и finish. |
| LZ4 | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L958) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L8372) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |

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

- [`archive\AesCbc_Decode`](../../docs/core_catalog/bindings/archive.lm2#L6337)

  **Форма вызова [`AesCbc_Decode`](../../docs/core_catalog/bindings/archive.lm2#L6337):**

  ```lm2
  archive\lzma_sdk\AesCbc_Decode(input_ivAes input_data input_numBlocks)
  ```

  Источник: [Aes.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2ad73c6d2b3f9ad9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCbc_Decode_HW`](../../docs/core_catalog/bindings/archive.lm2#L6344)

  **Форма вызова [`AesCbc_Decode_HW`](../../docs/core_catalog/bindings/archive.lm2#L6344):**

  ```lm2
  archive\lzma_sdk\AesCbc_Decode_HW(input_ivAes input_data input_numBlocks)
  ```

  Источник: [Aes.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_942b95dff400e6b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\AesCbc_Decode_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6351)

  **Форма вызова [`AesCbc_Decode_HW_256`](../../docs/core_catalog/bindings/archive.lm2#L6351):**

  ```lm2
  archive\lzma_sdk\AesCbc_Decode_HW_256(input_ivAes input_data input_numBlocks)
  ```

  Источник: [Aes.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Aes.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7a269f099b0dce42).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Bcj2Dec_Decode`](../../docs/core_catalog/bindings/archive.lm2#L6879)

  **Результат:** SZ_OK
  SZ_ERROR_DATA : if данные в стартовых byte 5 stream BCJ2_STREAM_RC неверны.

  **Форма вызова [`Bcj2Dec_Decode`](../../docs/core_catalog/bindings/archive.lm2#L6879):**

  ```lm2
  archive\lzma_sdk\Bcj2Dec_Decode(input_p)
  ```

  <a id="worked-capi_a7fbb0305abbd0f6"></a>
  **Пример на LMX · `Bcj2Dec_Decode`**

  Соберём входные данные для `Bcj2Dec_Decode` в одном описании метода.

  ```lm2
  ReadBcj2DecDecode:
      @archive\lzma_sdk\CBcj2Dec: p
      return: archive\lzma_sdk\SRes
      run:
          return: archive\lzma_sdk\Bcj2Dec_Decode(p)
  ```

  При вызове `run` получим значение типа `SRes`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [Bcj2.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.c&lang=ru#line-28)

  Источник: [Bcj2.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L117) · [Bcj2.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a7fbb0305abbd0f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Bcj2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L6889)

  Примечание. Bcj2Dec_Init() устанавливает (CBcj2Dec::ip = 0), если требуется свойство (ip != 0), вызывающая сторона должна установить CBcj2Dec::ip после Bcj2Dec_Init().

  **Форма вызова [`Bcj2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L6889):**

  ```lm2
  archive\lzma_sdk\Bcj2Dec_Init(input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  UInt32 bcj2_stats[256 + 2][2];

  </details>

  **Реализация C:** [Bcj2.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FBcj2.c&lang=ru#line-16)

  Источник: [Bcj2.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.c#L14) · [Bcj2.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Bcj2.h#L110)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_3e211903061412d0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Delta_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5270)

  **Форма вызова [`Delta_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5270):**

  ```lm2
  archive\lzma_sdk\Delta_Decode(input_state input_delta input_data input_size)
  ```

  **Реализация C:** [Delta.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FDelta.c&lang=ru#line-89)

  Источник: [Delta.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Delta.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_144eadfc0744a1b0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

### Оценка размеров и параметры

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcSize`, `srcLen`, `data`, `size` | Входные сжатые данные или записанные свойства LZMA и их длина в байтах. `LzmaProps_Decode` заполняет структуру свойств `p`. |
| `p`, `dctx` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `unpackSize`, `folderIndex` | `Lzma86_GetUnpackSize` записывает распакованный размер в `unpackSize`. `folderIndex` выбирает блок архива 7z, размер которого требуется узнать. |
| `maxBlockSize`, `windowSize`, `frameContentSize` | Размер максимального блока LZ4, окна Zstandard и распакованного кадра — в байтах. По ним вычисляется требуемая ёмкость буфера декодирования. |

- [`archive\decoderRingBufferSize`](../../docs/core_catalog/bindings/archive.lm2#L1358)

  v1.8.2+

  **Результат:** : минимальный размер ring buffer или 0 в случае ошибки (недопустимый maxBlockSize).

  **Форма вызова [`LZ4_decoderRingBufferSize`](../../docs/core_catalog/bindings/archive.lm2#L1358):**

  ```lm2
  archive\lz4\decoderRingBufferSize(input_maxBlockSize)
  ```

  <a id="worked-capi_f34b805dd3ae6eeb"></a>
  **Пример на LMX · `LZ4_decoderRingBufferSize`**

  Подберём кольцевой буфер для блоков до 64 КиБ.

  ```lm2
  int: blockBytes 65536
  int: bufferBytes archive\lz4\decoderRingBufferSize(blockBytes)
  int: usable bufferBytes > 0
  ```

  Ноль сигнализирует об ошибке. Положительный результат задаёт минимальный размер буфера в байтах.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  v1.8.2+

  Примечание: в сценарии ring buffer (optional) предполагается, что блоки распаковываются рядом друг с другом до того момента, пока не станет недостаточно свободного места для следующего блока (remainingSize < maxBlockSize), , на каком этапе он возобновляется с начала ring buffer. При установке такого ring buffer для потоковой декомпрессии обеспечивается минимальный размер этого ring buffer, чтобы он был совместим с любым источником с учетом Состояние maxBlockSize.

  LZ4_decoderRingBufferSize() :
  при настройке ring buffer для streaming decompression (необязательный сценарий)
  предоставляет минимальный размер этого ring buffer,
  совместимый с любым источником, соблюдающим условие maxBlockSize.

  Примечание: при использовании ring buffer
  предполагается, что распакованные blocks располагаются друг за другом.
  Когда для следующего block не хватает места (remainingSize < maxBlockSize),
  decoding продолжается с начала ring buffer.

  </details>

  **Реализация C:** [lz4.c:2734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2734)

  Источник: [lz4.c:2723](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2723) · [lz4.h:488](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_f34b805dd3ae6eeb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decoderRingBufferSize](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L499)

- [`archive\Lzma2DecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7030)

  инициализация в однопоточном режиме

  **Форма вызова [`Lzma2DecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7030):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMtProps_Init(input_p)
  ```

  Источник: [Lzma2DecMt.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L24) · [Lzma2DecMt.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2564707aa1fc50d4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma86_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L6470)

  Lzma86_GetUnpackSize: In: src - входные данные srcLen - размер входных данных Out: unpackSize - размер несжатого stream Код возврата: SZ_OK - OK SZ_ERROR_INPUT_EOF - Ошибка в заголовках

  **Форма вызова [`Lzma86_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L6470):**

  ```lm2
  archive\lzma_sdk\Lzma86_GetUnpackSize(input_src input_srcLen input_unpackSize)
  ```

  Источник: [Lzma86.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L75) · [Lzma86.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_41feba63899392cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaProps_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5552)

  LzmaProps_Decode — декодирует свойства

  **Результат:** SZ_OK
  SZ_ERROR_UNSUPPORTED - Неподдерживаемые свойства

  **Форма вызова [`LzmaProps_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5552):**

  ```lm2
  archive\lzma_sdk\LzmaProps_Decode(input_p input_data input_size)
  ```

  **Реализация C:** [LzmaDec.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1262)

  Источник: [LzmaDec.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L37) · [LzmaDec.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cba760168e78c782).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzAr_GetFolderUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L6543)

  **Форма вызова [`SzAr_GetFolderUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L6543):**

  ```lm2
  archive\lzma_sdk\SzAr_GetFolderUnpackSize(input_p input_folderIndex)
  ```

  **Реализация C:** [7zArcIn.c:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zArcIn.c&lang=ru#line-816)

  Источник: [7z.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_67e42cf1bc4e0005).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzDecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7432)

  **Форма вызова [`XzDecMtProps_Init`](../../docs/core_catalog/bindings/archive.lm2#L7432):**

  ```lm2
  archive\lzma_sdk\XzDecMtProps_Init(input_p)
  ```

  Источник: [Xz.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L457) · [Xz.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_71aa1a68b1dac5df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_GetExtraSize`](../../docs/core_catalog/bindings/archive.lm2#L7578)

  XzUnpacker_GetExtraSize() возвращает количество неподтвержденных byte, если он находится в состоянии (XZ_STATE_STREAM_HEADER) или в состоянии (XZ_STATE_STREAM_PADDING). Эти byte могут быть какими-то данными после архива xz или началом нового stream xz.

  **Форма вызова [`XzUnpacker_GetExtraSize`](../../docs/core_catalog/bindings/archive.lm2#L7578):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_GetExtraSize(input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите XzUnpacker_GetExtraSize() после function XzUnpacker_Code(), чтобы определить реальный размер stream xz в двух случаях, если XzUnpacker_Code() возвращает:
  res == SZ_OK && status == CODER_STATUS_NEEDS_MORE_INPUT res == SZ_ERROR_NO_ARCHIVE

  </details>

  Источник: [Xz.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L380) · [Xz.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L392)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cb841abc19aaeba2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xz_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L7549)

  **Форма вызова [`Xz_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L7549):**

  ```lm2
  archive\lzma_sdk\Xz_GetUnpackSize(input_p)
  ```

  Источник: [Xz.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L130) · [Xz.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9c9a3171f7884100).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Xzs_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L7593)

  **Форма вызова [`Xzs_GetUnpackSize`](../../docs/core_catalog/bindings/archive.lm2#L7593):**

  ```lm2
  archive\lzma_sdk\Xzs_GetUnpackSize(input_p)
  ```

  Источник: [Xz.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L150) · [Xz.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L138)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a4f6d97e7e1ed5b9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\decodingBufferSize_min`](../../docs/core_catalog/bindings/archive.lm2#L16321)

  < если размер содержимого фрейма неизвестен, введите frameContentSize == ZSTD_CONTENTSIZE_UNKNOWN

  **Форма вызова [`ZSTD_decodingBufferSize_min`](../../docs/core_catalog/bindings/archive.lm2#L16321):**

  ```lm2
  archive\zstd\decodingBufferSize_min(input_windowSize input_frameContentSize)
  ```

  **Реализация C:** [zstd.c:45195](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45195)

  Источник: [zstd.h:3197](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3197)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_2cf106090bb714d1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decodingBufferSize_min](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3197)

- [`archive\decompressBound`](../../docs/core_catalog/bindings/archive.lm2#L14316)

  `src` должен указывать на начало серии ZSTD закодированных и/или пропускаемых frame. `srcSize` должен быть размером _exact_ этой серии (т. е. на `src + srcSize` должна быть граница frame).

  **Результат:** : - верхняя граница распакованного размера всех данных во всех последовательных frame.
  - если произошла ошибка: ZSTD_CONTENTSIZE_ERROR

  note 1 : ошибка может возникнуть, если `src` содержит недопустимый или неправильно отформатированный frame или граница превышает наибольшее возвращаемое значение, ZSTD_CONTENTSIZE_ERROR - 1.
  note 2 : верхняя граница является точной, когда field распакованного размера доступно в каждом закодированном ZSTD frame `src`.
  Если этот точный размер представим, `ZSTD_findDecompressedSize` и `ZSTD_decompressBound` возвращают одно и то же значение.
  примечание 3: если field размера в распакованном виде недоступно, верхняя граница для этого frame рассчитывается по формуле:
  верхняя граница = # блоков * мин(128 KB, Window_Size)

  **Форма вызова [`ZSTD_decompressBound`](../../docs/core_catalog/bindings/archive.lm2#L14316):**

  ```lm2
  archive\zstd\decompressBound(input_src input_srcSize)
  ```

  **Реализация C:** [zstd.c:43957](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43957)

  Источник: [zstd.h:1578](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1578) · [zstd.h:1592](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1592)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_1f25ccb11bc703ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decompressBound](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1592)

- [`archive\findDecompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L14336)

  `src` должен указывать на начало серии ZSTD закодированных и/или пропускаемых frame. `srcSize` должен быть размером _exact_ этой серии (т. е. на `src + srcSize` должна быть граница frame).

  **Результат:** : - распакованный размер всех данных во всех последовательных frame
  - если размер распаковки не может быть определен: ZSTD_CONTENTSIZE_UNKNOWN
  - если произошла ошибка: ZSTD_CONTENTSIZE_ERROR

  примечание 1: размер распакованного файла — это необязательное field, которое может отсутствовать, особенно в потоковом режиме. При `return==ZSTD_CONTENTSIZE_UNKNOWN` данные для распаковки могут быть любого размера. В этом случае необходимо использовать потоковый режим для распаковки данных.
  note 2 : распакованный размер всегда присутствует, когда сжатие выполняется с помощью ZSTD_compress().

  Примечание 3 : распакованный размер может быть очень большим (значение 64 в bit), потенциально больше, чем то, что локальная система может обработать как один сегмент memory. В этом случае необходимо использовать потоковый режим для распаковки данных.
  примечание 4: Если источник ненадежен, размер распакованного файла может быть неправильным или намеренно измененным. Всегда следите за тем, чтобы результат соответствовал разрешенным ограничениям приложения.

  Каждое приложение может устанавливать свои собственные ограничения. Примечание. 5 : ZSTD_findDecompressedSize  обрабатывает несколько frame, поэтому он должен пройти через вход, чтобы прочитать каждый содержащийся заголовок frame. Это быстро, поскольку большая часть данных пропускается, однако это означает, что все данные frame должны присутствовать и действительны.

  **Форма вызова [`ZSTD_findDecompressedSize`](../../docs/core_catalog/bindings/archive.lm2#L14336):**

  ```lm2
  archive\zstd\findDecompressedSize(input_src input_srcSize)
  ```

  **Реализация C:** [zstd.c:43786](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43786)

  Источник: [zstd.h:1555](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1555) · [zstd.h:1576](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1576)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b20cfa599edf96bd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_findDecompressedSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1576)

- [`archive\getDecompressedSize`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_a30eb585b0e111be)

  **Форма вызова `ZSTD_getDecompressedSize`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:43833](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-43833)

  Источник: [zstd.h:214](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L214)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a30eb585b0e111be).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_getDecompressedSize](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L214)

- [`archive\nextSrcSizeToDecompress`](../../docs/core_catalog/bindings/archive.lm2#L16070)

  **Форма вызова [`ZSTD_nextSrcSizeToDecompress`](../../docs/core_catalog/bindings/archive.lm2#L16070):**

  ```lm2
  archive\zstd\nextSrcSizeToDecompress(input_dctx)
  ```

  **Реализация C:** [zstd.c:44394](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44394)

  Источник: [zstd.h:3210](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3210)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_4704d1af4174d333).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_nextSrcSizeToDecompress](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3210)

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

- [`archive\LZ4F_createDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2572)

  Создайте object LZ4F_dctx для отслеживания всех операций распаковки. предоставленный код должен быть LZ4F_VERSION. должно быть действительным. function заполняет @dctxPtr значением pointer на выделенный и инициализированный object LZ4F_dctx. @return — это errorCode, который можно протестировать с помощью LZ4F_isError(). memory dctx можно освободить с помощью LZ4F_freeDecompressionContext(); Результат LZ4F_freeDecompressionContext() указывает текущее состояние decompressionContext при выпуске. То есть должно быть == 0, если распаковка была завершена полностью и правильно.

  **Результат:** : если != 0, при создании context произошла ошибка.

  **Форма вызова [`LZ4F_createDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2572):**

  ```lm2
  archive\lz4\LZ4F_createDecompressionContext(input_dctxPtr input_version)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LZ4F_createDecompressionContext() :
  Создать decompressionContext object, отслеживающий все операции decompression.
  Возвращает pointer на полностью выделенный и инициализированный LZ4F_decompressionContext object.
  Позже object можно освободить вызовом LZ4F_freeDecompressionContext().

  </details>

  **Реализация C:** [lz4frame.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2771)

  Источник: [lz4frame.c:2764](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2764) · [lz4frame.h:490](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L490)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_8b2d0118f6b5ca8a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_createDecompressionContext](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L500)

- [`archive\LZ4F_createDecompressionContext_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1398)

  **Форма вызова [`LZ4F_createDecompressionContext_advanced`](../../docs/core_catalog/bindings/archive.lm2#L1398):**

  ```lm2
  archive\lz4\LZ4F_createDecompressionContext_advanced(input_customMem input_version)
  ```

  **Реализация C:** [lz4frame.c:2754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2754)

  Источник: [lz4frame.h:899](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L899)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_1576e5d628e1ea65).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_createDecompressionContext_advanced](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L899)

- [`archive\LZ4F_freeDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2820)

  **Форма вызова [`LZ4F_freeDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2820):**

  ```lm2
  archive\lz4\LZ4F_freeDecompressionContext(input_dctx)
  ```

  **Реализация C:** [lz4frame.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2783)

  Источник: [lz4frame.h:501](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_350600653c9f475d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_freeDecompressionContext](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L501)

- [`archive\LZ4F_resetDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2831)

  добавлено в v1.8.0. В случае ошибки context остается в состоянии "undefined". В этом случае необходимо сбросить его перед повторным использованием. Этот method также можно использовать для резкой остановки любой незавершенной распаковки и запуска новой, используя те же ресурсы context.

  **Форма вызова [`LZ4F_resetDecompressionContext`](../../docs/core_catalog/bindings/archive.lm2#L2831):**

  ```lm2
  archive\lz4\LZ4F_resetDecompressionContext(input_dctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ==--- Операции потоковой декомпрессии ---==

  </details>

  **Реализация C:** [lz4frame.c:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-2804)

  Источник: [lz4frame.c:2803](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L2803) · [lz4frame.h:631](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L631)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_832e0ca9a0a112cb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_resetDecompressionContext](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L636)

- [`archive\createStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2730)

  ===== function потоковой декомпрессии =====

  **Форма вызова [`LZ4_createStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2730):**

  ```lm2
  archive\lz4\createStreamDecode()
  ```

  <a id="worked-capi_439c57dd8c21b6ec"></a>
  **Пример на LMX · `LZ4_createStreamDecode`**

  Сохраним адрес, возвращённый `createStreamDecode`, и проверим его перед обращением к данным.

  ```lm2
  @archive\lz4\LZ4_streamDecode_t: address archive\lz4\createStreamDecode()
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [lz4.c:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2687)

  Источник: [lz4.c:2684](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2684) · [lz4.h:474](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_439c57dd8c21b6ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_createStreamDecode](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L474)

- [`archive\freeStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2852)

  **Форма вызова [`LZ4_freeStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2852):**

  ```lm2
  archive\lz4\freeStreamDecode(input_LZ4_stream)
  ```

  **Реализация C:** [lz4.c:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2693)

  Источник: [lz4.h:475](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_6d91a69eb6b9cacf).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_freeStreamDecode](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L475)

- [`archive\Lzma2DecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4088)

  Z7_DECLARE_HANDLE(CLzma2DecMtHandle)

  **Форма вызова [`Lzma2DecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4088):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Create(input_alloc input_allocMid)
  ```

  Источник: [Lzma2DecMt.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L43) · [Lzma2DecMt.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_74f1966981851baf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2DecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3395)

  **Форма вызова [`Lzma2DecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3395):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Destroy(input_p)
  ```

  Источник: [Lzma2DecMt.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c6cceee999a5a539).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2DecMt_Init`](../../docs/core_catalog/bindings/archive.lm2#L4477)

  **Форма вызова [`Lzma2DecMt_Init`](../../docs/core_catalog/bindings/archive.lm2#L4477):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Init(input_pp input_prop input_props input_outDataSize input_finishMode input_inStream)
  ```

  Источник: [Lzma2DecMt.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L68) · [Lzma2DecMt.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c7421b40f79c0dbc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L5367)

  **Форма вызова [`Lzma2Dec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L5367):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_Allocate(input_p input_prop input_alloc)
  ```

  **Реализация C:** [Lzma2Dec.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-78)

  Источник: [Lzma2Dec.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4215bfaa6c8fa089).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L5374)

  **Форма вызова [`Lzma2Dec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L5374):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_AllocateProbs(input_p input_prop input_alloc)
  ```

  **Реализация C:** [Lzma2Dec.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-71)

  Источник: [Lzma2Dec.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_8e732bab9cfc1b56).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7020)

  **Форма вызова [`Lzma2Dec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7020):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_Init(input_p)
  ```

  **Реализация C:** [Lzma2Dec.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-85)

  Источник: [Lzma2Dec.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4454b1bca4fa2361).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L5525)

  **Форма вызова [`LzmaDec_Allocate`](../../docs/core_catalog/bindings/archive.lm2#L5525):**

  ```lm2
  archive\lzma_sdk\LzmaDec_Allocate(input_p input_props input_propsSize input_alloc)
  ```

  **Реализация C:** [LzmaDec.c:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1312)

  Источник: [LzmaDec.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L143)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_38050a1c80788e0f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L5536)

  Существует два варианта выделения состояния для интерфейса словаря: 1) LzmaDec_Allocate / LzmaDec_Free 2) LzmaDec_AllocateProbs / LzmaDec_FreeProbs . Вы можете использовать вариант 2, если вы устанавливаете buffer словаря вручную. Для буферного интерфейса всегда необходимо использовать вариант 1.

  **Форма вызова [`LzmaDec_AllocateProbs`](../../docs/core_catalog/bindings/archive.lm2#L5536):**

  ```lm2
  archive\lzma_sdk\LzmaDec_AllocateProbs(input_p input_props input_propsSize input_alloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LzmaDec_Allocate* может вернуть:
  SZ_OK
  SZ_ERROR_MEM         - Ошибка memory allocation SZ_ERROR_UNSUPPORTED — неподдерживаемые свойства

  </details>

  **Реализация C:** [LzmaDec.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1303)

  Источник: [LzmaDec.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L128) · [LzmaDec.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bfa5133ef6dbb568).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_Free`](../../docs/core_catalog/bindings/archive.lm2#L5451)

  **Форма вызова [`LzmaDec_Free`](../../docs/core_catalog/bindings/archive.lm2#L5451):**

  ```lm2
  archive\lzma_sdk\LzmaDec_Free(input_p input_alloc)
  ```

  **Реализация C:** [LzmaDec.c:1256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1256)

  Источник: [LzmaDec.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L144)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_5a1efea6cb596ca7).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_FreeProbs`](../../docs/core_catalog/bindings/archive.lm2#L5457)

  **Форма вызова [`LzmaDec_FreeProbs`](../../docs/core_catalog/bindings/archive.lm2#L5457):**

  ```lm2
  archive\lzma_sdk\LzmaDec_FreeProbs(input_p input_alloc)
  ```

  **Реализация C:** [LzmaDec.c:1244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1244)

  Источник: [LzmaDec.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L141)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_0d7cab883232dacf).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7053)

  **Форма вызова [`LzmaDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7053):**

  ```lm2
  archive\lzma_sdk\LzmaDec_Init(input_p)
  ```

  **Реализация C:** [LzmaDec.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-926)

  Источник: [LzmaDec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f0a58eb6bf2125ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDecThread_FreeInBufs`](../../docs/core_catalog/bindings/archive.lm2#L7223)

  **Форма вызова [`MtDecThread_FreeInBufs`](../../docs/core_catalog/bindings/archive.lm2#L7223):**

  ```lm2
  archive\lzma_sdk\MtDecThread_FreeInBufs(input_t)
  ```

  Источник: [MtDec.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L56) · [MtDec.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a1105c1c6b05ecb5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7a_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7309)

  Ppmd7a_* : исходный PPMdH

  **Форма вызова [`Ppmd7a_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7309):**

  ```lm2
  archive\lzma_sdk\Ppmd7a_RangeDec_Init(input_p)
  ```

  Источник: [Ppmd7.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L160) · [Ppmd7.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_8db2325d20765e99).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7315)

  Ppmd7z_*: модифицированный PPMdH с кодером диапазона 7z.

  **Форма вызова [`Ppmd7z_RangeDec_Init`](../../docs/core_catalog/bindings/archive.lm2#L7315):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_RangeDec_Init(input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ppmd7Dec.c — Ppmd7z (PPMdH с кодером диапазона 7z) Декодер 2023-09-07 : Игорь Павлов: общественное достояние. Этот код основан на:
  PPMd var.H (2001): Дмитрий Шкарин : Public Domain

  </details>

  **Реализация C:** [Ppmd7Dec.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=ru#line-16)

  Источник: [Ppmd7Dec.c:1](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L1) · [Ppmd7.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_95482de3e29f1f83).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzDecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4099)

  **Форма вызова [`XzDecMt_Create`](../../docs/core_catalog/bindings/archive.lm2#L4099):**

  ```lm2
  archive\lzma_sdk\XzDecMt_Create(input_alloc input_allocMid)
  ```

  Источник: [Xz.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L463) · [Xz.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_7670cfae59085ab3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzDecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3742)

  **Форма вызова [`XzDecMt_Destroy`](../../docs/core_catalog/bindings/archive.lm2#L3742):**

  ```lm2
  archive\lzma_sdk\XzDecMt_Destroy(input_p)
  ```

  Источник: [Xz.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L469)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a231f06416bea8dc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_Free`](../../docs/core_catalog/bindings/archive.lm2#L7477)

  **Форма вызова [`XzUnpacker_Free`](../../docs/core_catalog/bindings/archive.lm2#L7477):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Free(input_p)
  ```

  Источник: [Xz.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_98d916c80bdb3d6b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_Init`](../../docs/core_catalog/bindings/archive.lm2#L7482)

  **Форма вызова [`XzUnpacker_Init`](../../docs/core_catalog/bindings/archive.lm2#L7482):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Init(input_p)
  ```

  Источник: [Xz.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6571961d03f23f20).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\heatshrink_decoder_alloc`](../../docs/core_catalog/bindings/archive.lm2#L177)

  Выделите декодер с input buffer размером INPUT_BUFFER_SIZE byte, размером buffer расширения 2^WINDOW_SZ2 и размером упреждающего просмотра 2^lookahead_sz2. (Размеры оконного buffer и опережающего просмотра должны соответствовать настройкам, использованным при сжатии данных.) В случае ошибки возвращает NULL.

  **Форма вызова [`heatshrink_decoder_alloc`](../../docs/core_catalog/bindings/archive.lm2#L177):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_alloc(input_input_buffer_size input_expansion_buffer_sz2 input_lookahead_sz2)
  ```

  **Реализация C:** [heatshrink_decoder.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-49)

  Источник: [heatshrink_decoder.h:70](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L70) · [heatshrink_decoder.h:75](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#method-capi_480f41f89effe56e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZSS](https://ru.wikipedia.org/wiki/LZSS) · [Репозиторий: heatshrink: heatshrink_decoder_alloc](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L75)

- [`archive\heatshrink_decoder_free`](../../docs/core_catalog/bindings/archive.lm2#L198)

  Бесплатный декодер.

  **Форма вызова [`heatshrink_decoder_free`](../../docs/core_catalog/bindings/archive.lm2#L198):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_free(input_hsd)
  ```

  **Реализация C:** [heatshrink_decoder.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-72)

  Источник: [heatshrink_decoder.h:78](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L78) · [heatshrink_decoder.h:79](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#method-capi_2da6e039ce6421d0).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: LZSS](https://ru.wikipedia.org/wiki/LZSS) · [Репозиторий: heatshrink: heatshrink_decoder_free](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L79)

- [`archive\heatshrink_decoder_reset`](../../docs/core_catalog/bindings/archive.lm2#L204)

  Сбросьте декодер.

  **Форма вызова [`heatshrink_decoder_reset`](../../docs/core_catalog/bindings/archive.lm2#L204):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_reset(input_hsd)
  ```

  **Реализация C:** [heatshrink_decoder.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-80)

  Источник: [heatshrink_decoder.h:82](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L82) · [heatshrink_decoder.h:83](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#method-capi_b285215ebad18dbd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZSS](https://ru.wikipedia.org/wiki/LZSS) · [Репозиторий: heatshrink: heatshrink_decoder_reset](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L83)

- [`archive\inflateBackInit_`](../../docs/core_catalog/bindings/archive.lm2#L12980)

  strm предоставляет function распределения memory в zalloc и zfree или Z_NULL для использования function распределения memory библиотеки.

  **Форма вызова [`inflateBackInit_`](../../docs/core_catalog/bindings/archive.lm2#L12980):**

  ```lm2
  archive\zlib\inflateBackInit_(input_strm input_windowBits input_window input_version input_stream_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  windowBits находится в диапазоне 8..15, , а окно — это предоставляемое пользователем окно и output buffer размером 2**windowBits bytes.

  </details>

  **Реализация C:** [infback.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=ru#line-25)

  Источник: [infback.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/infback.c#L18) · [zlib.h:1923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1923)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_9953739ba03a2b26).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L9987)

  Совместимость с zlib API. См. вызываемые function для документации.

  **Форма вызова [`inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L9987):**

  ```lm2
  archive\miniz\inflateInit(input_pStream)
  ```

  **Реализация в заголовке:** [miniz.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-542)

  Источник: [miniz.h:541](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L541) · [miniz.h:542](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L542)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_3cf9c1a34b51209b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: inflateInit](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L542)

- [`archive\inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8760)

  **Форма вызова [`inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8760):**

  ```lm2
  archive\miniz\inflateInit2(input_pStream input_window_bits)
  ```

  **Реализация в заголовке:** [miniz.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-547)

  Источник: [miniz.h:547](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L547)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_5b4ec32cbf080efb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: inflateInit2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L547)

- [`archive\inflateInit2_`](../../docs/core_catalog/bindings/archive.lm2#L12871)

  **Форма вызова [`inflateInit2_`](../../docs/core_catalog/bindings/archive.lm2#L12871):**

  ```lm2
  archive\zlib\inflateInit2_(input_strm input_windowBits input_version input_stream_size)
  ```

  **Реализация C:** [inflate.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-181)

  Источник: [zlib.h:1921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1921)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_16a6e3d99ab36f24).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateInit_`](../../docs/core_catalog/bindings/archive.lm2#L12727)

  **Форма вызова [`inflateInit_`](../../docs/core_catalog/bindings/archive.lm2#L12727):**

  ```lm2
  archive\zlib\inflateInit_(input_strm input_version input_stream_size)
  ```

  **Реализация C:** [inflate.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-222)

  Источник: [zlib.h:1915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1915)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_621ee93a0b2addcd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateReset2`](../../docs/core_catalog/bindings/archive.lm2#L12839)

  Эта function эквивалентна inflateEnd, за которым следует inflateInit, но не освобождает и не перераспределяет внутреннее состояние декомпрессии. stream сохранит атрибуты, которые могли быть установлены inflateInit2. total_in, total_out, adler, и инициализируются сообщения.

  **Форма вызова [`inflateReset2`](../../docs/core_catalog/bindings/archive.lm2#L12839):**

  ```lm2
  archive\zlib\inflateReset2(input_strm input_windowBits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  inflateReset возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние исходного stream было противоречивым (например, zalloc или состояние Z_NULL).

  </details>

  **Реализация C:** [inflate.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-144)

  Источник: [zlib.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L990) · [zlib.h:1000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1000)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_b46cc13a6d16ac72).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateResetKeep`](../../docs/core_catalog/bindings/archive.lm2#L13320)

  **Форма вызова [`inflateResetKeep`](../../docs/core_catalog/bindings/archive.lm2#L13320):**

  ```lm2
  archive\zlib\inflateResetKeep(input_arg1)
  ```

  **Реализация C:** [inflate.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-100)

  Источник: [zlib.h:2050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2050) · [inflate.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_8e2859bd4f74975b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L9992)

  **Форма вызова [`inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L9992):**

  ```lm2
  archive\miniz\inflateReset(input_pStream)
  ```

  **Реализация в заголовке:** [miniz.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-552)

  Источник: [miniz.h:552](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c59fc88027dc901d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: inflateReset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L552)

- [`archive\mz_inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L10017)

  Инициализирует декомпрессор.

  **Форма вызова [`mz_inflateInit`](../../docs/core_catalog/bindings/archive.lm2#L10017):**

  ```lm2
  archive\miniz\mz_inflateInit(input_pStream)
  ```

  **Реализация C:** [miniz.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-407)

  Источник: [miniz.h:412](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L412) · [miniz.h:413](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_213613305d65ad73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_inflateInit](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L413)

- [`archive\mz_inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8768)

  window_bits должен быть MZ_DEFAULT_WINDOW_BITS (для анализа верхнего и нижнего колонтитула zlib) или -MZ_DEFAULT_WINDOW_BITS (необработанное выкачивание).

  **Форма вызова [`mz_inflateInit2`](../../docs/core_catalog/bindings/archive.lm2#L8768):**

  ```lm2
  archive\miniz\mz_inflateInit2(input_pStream input_window_bits)
  ```

  **Реализация C:** [miniz.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-371)

  Источник: [miniz.h:416](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L416) · [miniz.h:417](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_fbbab96256893106).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_inflateInit2](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L417)

- [`archive\mz_inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10024)

  Быстро сбрасывает компрессор без необходимости ничего перераспределять. То же, что вызов mz_inflateEnd() с последующим mz_inflateInit()/mz_inflateInit2()..

  **Форма вызова [`mz_inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L10024):**

  ```lm2
  archive\miniz\mz_inflateReset(input_pStream)
  ```

  **Реализация C:** [miniz.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-412)

  Источник: [miniz.h:419](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L419) · [miniz.h:420](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L420)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_6fd6c34ea861706f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_inflateReset](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L420)

- [`archive\tinfl_decompressor_alloc`](../../docs/core_catalog/bindings/archive.lm2#L10199)

  размер structure и механизм распределения.

  **Форма вызова [`tinfl_decompressor_alloc`](../../docs/core_catalog/bindings/archive.lm2#L10199):**

  ```lm2
  archive\miniz\tinfl_decompressor_alloc()
  ```

  **Реализация C:** [miniz_tinfl.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-760)

  Источник: [miniz_tinfl.h:50](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L50) · [miniz_tinfl.h:51](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_1e8a58f36d12c21b).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)

- [`archive\tinfl_decompressor_free`](../../docs/core_catalog/bindings/archive.lm2#L10394)

  **Форма вызова [`tinfl_decompressor_free`](../../docs/core_catalog/bindings/archive.lm2#L10394):**

  ```lm2
  archive\miniz\tinfl_decompressor_free(input_pDecomp)
  ```

  **Реализация C:** [miniz_tinfl.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-768)

  Источник: [miniz_tinfl.h:52](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c8dfb5b4d6412cfc).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)

- [`archive\zlib\inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L13402)

  Устанавливает stream назначения как полную копию исходного stream.

  **Форма вызова [`inflateReset`](../../docs/core_catalog/bindings/archive.lm2#L13402):**

  ```lm2
  archive\zlib\inflateReset(input_strm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function может быть полезна при случайном доступе к большому stream.  Первый проход через stream может периодически записывать состояние инфляции, что позволяет перезапустить инфляцию в тех точках при случайном доступе к stream.

  inflateCopy возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_STREAM_ERROR, если состояние исходного stream было противоречивым (например, zalloc был Z_NULL).  msg остается неизменным как в источнике, так и в пункте назначения.  Если inflateCopy завершается с ошибкой и dest не Z_NULL, тогда dest->state устанавливается в Z_NULL, а dest в противном случае не изменяется, так что inflateEnd(dest) можно вызывать безопасно, хотя dest не является пригодным для использования stream.

  </details>

  **Реализация C:** [inflate.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-125)

  Источник: [zlib.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L973) · [zlib.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_b378aa4274160a42).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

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

- [`archive\LZ4F_decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1888)

  стабильно с версии 1.10 То же, что и LZ4F_decompress(), с использованием предопределенного словаря. Используется словарь "in place", без какой-либо предварительной обработки. * Он должен оставаться доступным на протяжении всего декодирования frame.

  **Форма вызова [`LZ4F_decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1888):**

  ```lm2
  archive\lz4\LZ4F_decompress_usingDict(input_dctxPtr input_dstBuffer input_dstSizePtr input_srcBuffer input_srcSizePtr input_dict input_dictSize input_decompressOptionsPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LZ4F_decompress_usingDict() :
  Работает как LZ4F_decompress(), но использует заранее заданный dictionary.
  Dictionary используется "in place", без предварительной обработки.
  Он должен оставаться доступным на протяжении всего декодирования frame.

  </details>

  **Реализация C:** [lz4frame.c:3583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-3583)

  Источник: [lz4frame.c:3578](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3578) · [lz4frame.h:677](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L677)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_06a5c94488ccffbb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_decompress_usingDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L682)

- [`archive\decompress_fast_usingDict`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_413c69d70ce27de1)

  **Форма вызова `LZ4_decompress_fast_usingDict`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [lz4.c:2874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2874)

  Источник: [lz4.h:857](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L857)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_413c69d70ce27de1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_fast_usingDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L857)

- [`archive\decompress_safe_partial_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1572)

  Ведет себя так же, как LZ4_decompress_safe_partial(), с добавленной возможностью указать сегмент memory для прошлых данных. Совет по повышению производительности: скорость декомпрессии можно существенно увеличить, если dst == dictStart + dictSize..

  **Форма вызова [`LZ4_decompress_safe_partial_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1572):**

  ```lm2
  archive\lz4\decompress_safe_partial_usingDict(input_src input_dst input_compressedSize input_targetOutputSize input_maxOutputSize input_dictStart input_dictSize)
  ```

  **Реализация C:** [lz4.c:2858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2858)

  Источник: [lz4.h:559](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L559) · [lz4.h:566](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L566)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_fdb66a6865f2b666).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_safe_partial_usingDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L566)

- [`archive\decompress_safe_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1473)

  Работает так же, как комбинация LZ4_setStreamDecode() с последующим LZ4_decompress_safe_continue(). Однако он не имеет состояния: ему не требуется никакого состояния LZ4_streamDecode_t. Словарь считается стабильным: он должен оставаться доступным и неизмененным во время распаковки. Совет по производительности: скорость декомпрессии можно существенно увеличить, если dst == dictStart + dictSize..

  **Форма вызова [`LZ4_decompress_safe_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L1473):**

  ```lm2
  archive\lz4\decompress_safe_usingDict(input_src input_dst input_srcSize input_dstCapacity input_dictStart input_dictSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Расширенные function декодирования:
  _usingDict():
  Эти function декодирования работают так же, как и "_continue", словарь должен быть явно указан в parameter.

  </details>

  **Реализация C:** [lz4.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2842)

  Источник: [lz4.c:2835](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2835) · [lz4.h:546](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_be7ef5ae67e767e7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_safe_usingDict](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L555)

- [`archive\decompressBegin_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15325)

  **Форма вызова [`ZSTD_decompressBegin_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15325):**

  ```lm2
  archive\zstd\decompressBegin_usingDDict(input_dctx input_ddict)
  ```

  **Реализация C:** [zstd.c:44792](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44792)

  Источник: [zstd.h:3208](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3208)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_3820e06f91e5ef2a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decompressBegin_usingDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3208)

- [`archive\decompressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15133)

  **Форма вызова [`ZSTD_decompressBegin_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15133):**

  ```lm2
  archive\zstd\decompressBegin_usingDict(input_dctx input_dict input_dictSize)
  ```

  **Реализация C:** [zstd.c:44776](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44776)

  Источник: [zstd.h:3207](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3207)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_a3ef8128b5314c9a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decompressBegin_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3207)

- [`archive\decompress_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15278)

  Распаковка с использованием переваренного словаря. Рекомендуется, когда один и тот же словарь используется несколько раз. Использует предоставленный DDict независимо от словарей, на которые есть ссылки в dctx. Сначала сбрасывается сеанс потоковой передачи @dctx, как и в случае с ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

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

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_decompress_usingDDict`](../../docs/core_catalog/bindings/archive.lm2#L15278):**

  ```lm2
  archive\zstd\decompress_usingDDict(input_dctx input_dst input_dstCapacity input_src input_srcSize input_ddict)
  ```

  **Реализация C:** [zstd.c:44851](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44851)

  Источник: [zstd.h:1072](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1072) · [zstd.h:1078](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1078)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9300c14320bcd1df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decompress_usingDDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1078)

- [`archive\decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15255)

  Распаковка с использованием известного словаря. Словарь должен быть идентичен тому, который использовался при сжатии. Примечание. Эта function загружает словарь, что приводит к значительной задержке запуска. Он предназначен для словаря, используемого только один раз. Примечание. При `dict == NULL || dictSize < 8` словарь не используется. Примечание. Сначала сеанс потоковой передачи @dctx сбрасывается, как и в случае с ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only).

  **Форма вызова [`ZSTD_decompress_usingDict`](../../docs/core_catalog/bindings/archive.lm2#L15255):**

  ```lm2
  archive\zstd\decompress_usingDict(input_dctx input_dst input_dstCapacity input_src input_srcSize input_dict input_dictSize)
  ```

  **Реализация C:** [zstd.c:44330](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44330)

  Источник: [zstd.h:1003](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1003) · [zstd.h:1011](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1011)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_b3552a02896e9e53).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decompress_usingDict](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1011)

- [`archive\inflateGetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13008)

  Инициализирует словарь распаковки из заданной несжатой последовательности byte.

  **Форма вызова [`inflateGetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13008):**

  ```lm2
  archive\zlib\inflateGetDictionary(input_strm input_dictionary input_dictLength)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализирует словарь распаковки из заданной несжатой последовательности byte. Эту function необходимо вызывать сразу после вызова inflate, если этот вызов вернул Z_NEED_DICT. Словарь, выбранный компрессором, можно определить по значению Adler-32, возвращаемому этим вызовом инфляции. Компрессор и декомпрессор должны использовать один и тот же словарь (см. deflateSetDictionary). Для необработанного расширения эту function можно вызвать в любое время для установки словаря. Если предоставленный словарь меньше окна и в окне уже есть данные, то предоставленный словарь исправит то, что там есть. Приложение должно убедиться, что предоставлен словарь, который использовался для сжатия.

  inflateSetDictionary возвращает Z_OK в случае успеха, Z_STREAM_ERROR, если parameter недействителен (например, словарь Z_NULL) или состояние stream противоречиво, Z_DATA_ERROR, если данный словарь не соответствует ожидаемому (неверное значение Adler-32).  inflateSetDictionary не выполняет никакой распаковки: это будет сделано последующими вызовами inflate().

  </details>

  **Реализация C:** [inflate.c:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1176)

  Источник: [zlib.h:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L917) · [zlib.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L937)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_0d3f0be93261f3f3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateSetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13032)

  ZEXTERN int ZEXPORT inflateInit2(z_streamp стрм, int windowBits);

  **Форма вызова [`inflateSetDictionary`](../../docs/core_catalog/bindings/archive.lm2#L13032):**

  ```lm2
  archive\zlib\inflateSetDictionary(input_strm input_dictionary input_dictLength)
  ```

  <a id="worked-capi_145ab89df2254791"></a>
  **Пример на LMX · `inflateSetDictionary`**

  Сверим ответ `inflateSetDictionary` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed archive\zlib\inflateSetDictionary(strm dictionary dictLength)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это еще одна версия inflateInit с дополнительным parameter.  field next_in, avail_in, zalloc, zfree и opaque должны быть предварительно инициализированы вызывающей стороной.

  parameter windowBits представляет собой логарифм по основанию два от максимального размера окна (размера buffer истории).  Для этой версии библиотеки оно должно находиться в диапазоне 8..15 .  Значением по умолчанию является 15, если вместо него используется inflateInit.  windowBits должен быть больше или равен значению windowBits, предоставленному deflateInit2() во время сжатия, или он должен быть равен 15, если deflateInit2() не использовался.  Если в качестве входных данных указан сжатый stream с большим размером окна, функция inflate() может вернуть значение Z_DATA_ERROR.

  windowBits , которое также может быть нулевым, чтобы запросить использование размера окна в заголовке zlib сжатого stream.

  windowBits также может быть -8..-15  для необработанного надувания. В данном случае -windowBits определяет размер окна. Затем inflate() будет обрабатывать необработанные данные выкачивания, не ища заголовок zlib или gzip, не генерируя проверочное значение и не ища каких-либо проверочных значений для сравнения в конце stream.

  Это предназначено для использования с другими format, использующими format сжатых данных deflate, например zip. Эти format предоставляют свои собственные проверочные значения. Если пользовательский format разрабатывается с использованием необработанного format дефляции для сжатых данных, рекомендуется применять к несжатым данным проверочное значение, например Adler-32 или CRC-32 , как это делается в format zlib, gzip и zip.

  Для большинства приложений format zlib следует использовать как есть. Обратите внимание, что приведенные выше комментарии об использовании deflateInit2() относятся к величине windowBits.

  windowBits , которая также может быть больше, чем 15 для дополнительного декодирования gzip. Добавьте 32 к windowBits, чтобы включить декодирование zlib и gzip с автоматическим определением заголовков, или добавьте 16, чтобы декодировать только format gzip (format zlib
  верните Z_DATA_ERROR). Если декодируется stream gzip, strm->adler — это CRC-32  вместо Adler-32.

  В отличие от утилиты Gunzip и gzread() (см. ниже), inflate() *не* автоматически декодирует объединенные элементы gzip.
  inflate() вернет Z_STREAM_END в конце элемента gzip. Состояние необходимо будет сбросить, чтобы продолжить декодирование последующего элемента gzip. Это необходимо* сделать, если после элемента gzip имеется больше данных, чтобы распаковка соответствовала стандарту gzip (RFC 1952).

  inflateInit2  возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_VERSION_ERROR, если версия библиотеки zlib несовместима с версией, предполагаемой вызывающим объектом, или Z_STREAM_ERROR, если parameter недействительны, например, null pointer на structure. msg устанавливается в значение null, если нет сообщения об ошибке. inflateInit2 не выполняет никакой распаковки, за исключением возможного чтения заголовка zlib, если он присутствует: фактическая распаковка будет выполняться с помощью функции inflate() (поэтому next_in и avail_in могут быть изменены, но next_out и avail_out не используются и не изменяются.) Текущая реализация inflateInit2() не обрабатывает никакой информации заголовка — она откладывается до вызова inflate().

  </details>

  **Реализация C:** [inflate.c:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1196)

  Источник: [zlib.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L860) · [zlib.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L914)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_145ab89df2254791).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Метод сжатия с использованием словаря](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D1%81%D0%B6%D0%B0%D1%82%D0%B8%D1%8F_%D1%81_%D0%B8%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%D0%BC_%D1%81%D0%BB%D0%BE%D0%B2%D0%B0%D1%80%D1%8F) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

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

  **Форма вызова `LZ4_decompress_fast_continue`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [lz4.c:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2794)

  Источник: [lz4.h:855](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L855)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_03c649b8bd70e8f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_fast_continue](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L855)

- [`archive\decompress_safe_continue`](../../docs/core_catalog/bindings/archive.lm2#L2040)

  Эта function декодирования позволяет распаковывать последовательные блоки в режиме "streaming". Отличие от обычных независимых блоков состоит в том, что новым блокам разрешено находить ссылки на предыдущие блоки. Блок представляет собой неделимый объект и должен быть полностью представлен function декомпрессии. LZ4_decompress_safe_continue() принимает только один блок за раз. Он создан по образцу `LZ4_decompress_safe()` и ведет себя аналогично.

  **Результат:** : количество byte, распакованных в buffer назначения (обязательно <= dstCapacity) или отрицательный error code (см. LZ4_decompress_safe()).

  Последние 64 КБ ранее декодированных данных *должны* оставаться доступными и неизмененными в той позиции memory, где они были ранее декодированы.
  Если было декодировано менее 64 КБ данных, все данные должны присутствовать.

  Специальное: если сторона декомпрессии устанавливает ring buffer, она должна соблюдать одно из следующих условий:
  - Размер buffer декомпрессии равен _at least_ LZ4_decoderRingBufferSize(maxBlockSize).
  maxBlockSize  — это максимальный размер любого отдельного блока. Оно может иметь любое значение > 16 byte.
  В этом случае buffer кодирования и декодирования не нуждаются в синхронизации.
  Фактически данные могут быть получены из любого источника, соответствующего спецификации format LZ4 и соблюдающего maxBlockSize.
  - Синхронный режим:
  Размер buffer декомпрессии _exactly_ такой же, как размер buffer сжатия, и соответствует точно такому же правилу обновления (границы блоков в тех же позициях), а function декодирования обеспечивает точный размер декомпрессии каждого блока, включая последний (декодирование может записывать до dst + dstCapacity, поверх данных все еще ссылаются), _then_ ring buffer декодирования и кодирования может иметь любой размер, включая маленькие ( < 64 KB).
  - buffer декомпрессии больше, чем buffer кодирования, минимум на maxBlockSize + 64 byte.
  В этом случае buffer кодирования и декодирования не нуждаются в синхронизации, а ring buffer кодирования может иметь любой размер, в том числе небольшой ( < 64 KB).

  ). Если эти условия невозможны, сохраните последние 64 КБ декодированных данных в безопасный buffer, где они не могут быть изменены во время распаковки, а затем укажите, где эти данные сохраняются с помощью LZ4_setStreamDecode(), перед распаковкой следующего блока.

  **Форма вызова [`LZ4_decompress_safe_continue`](../../docs/core_catalog/bindings/archive.lm2#L2040):**

  ```lm2
  archive\lz4\decompress_safe_continue(input_LZ4_streamDecode input_src input_dst input_srcSize input_dstCapacity)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  @ LZ4_streamDecode: состояние распаковки, отслеживание положения в memory прошлых данных: точный полный размер одного сжатого блока.
  : размер целевого buffer (который должен быть уже выделен) должен быть верхней границей распакованного размера.

  _продолжить():
  Эти function декодирования позволяют распаковывать несколько блоков в режиме "streaming".
  Ранее декодированные блоки должны оставаться доступными в той позиции memory, где они были декодированы.
  Если это невозможно, сохраните соответствующую часть декодированных данных в безопасный buffer и укажите, где она находится, с помощью LZ4_setStreamDecode().

  </details>

  **Реализация C:** [lz4.c:2754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2754)

  Источник: [lz4.c:2746](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2746) · [lz4.h:502](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_b7771acf889e315b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_safe_continue](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L541)

- [`archive\setStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2002)

  context LZ4_streamDecode_t можно выделить один раз и повторно использовать несколько раз. Используйте эту function, чтобы начать распаковку нового stream блоков. При желании можно установить словарь. Используйте NULL или размер 0 для сброса заказа. Словарь считается стабильным: он должен оставаться доступным и неизмененным во время следующей распаковки.

  **Результат:** : 1, если ошибка OK, 0 .

  **Форма вызова [`LZ4_setStreamDecode`](../../docs/core_catalog/bindings/archive.lm2#L2002):**

  ```lm2
  archive\lz4\setStreamDecode(input_LZ4_streamDecode input_dictionary input_dictSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  LZ4_setStreamDecode() :
  Используйте эту function, чтобы указать расположение dictionary.
  Она не требуется, если предыдущие данные всё ещё доступны там, где были декодированы.
  Разрешена загрузка с size 0; это эквивалентно отсутствию dictionary.

  </details>

  **Реализация C:** [lz4.c:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2707)

  Источник: [lz4.c:2701](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2701) · [lz4.h:479](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L479)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_33fee554de88eff4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_setStreamDecode](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L486)

- [`archive\XzUnpacker_Code`](../../docs/core_catalog/bindings/archive.lm2#L6250)

  finishMode: имеет смысл только в том случае, если декодирование достигает предела вывода (*destLen). CODER_FINISH_ANY - используйте наименьшее количество входных byte CODER_FINISH_END - читайте маркер EndOfStream после декодирования

  **Результат:** SZ_OK
  статус:
  CODER_STATUS_NOT_FINISHED,
  CODER_STATUS_NEEDS_MORE_INPUT - декодер может вернуть его в двух случаях:
  1) для завершения текущего stream xz требуется больше входных данных. 2) stream xz успешно завершен. Но декодер поддерживает несколько объединенных stream xz. Поэтому он ожидает больше входных данных для новых stream xz.
  Вызовите XzUnpacker_IsStreamWasFinished(), чтобы убедиться, что последний stream xz успешно завершен.

  SZ_ERROR_MEM — Ошибка memory allocation. SZ_ERROR_DATA — Ошибка данных. SZ_ERROR_UNSUPPORTED — Неподдерживаемый method или свойства method. SZ_ERROR_CRC  - CRC Error SZ_ERROR_INPUT_EOF — Требуется больше byte во input buffer (src).

  SZ_ERROR_NO_ARCHIVE — ошибка с заголовком stream xz по одной из следующих причин:
  - ошибка подписи stream xz
  - Ошибка CRC32 заголовка stream xz.
  — Размер заполнения stream не кратен четырем byte.
  Эту ошибку можно получить, если stream xz был завершен и stream содержит другие данные. В этом случае вы можете вызвать function XzUnpacker_GetExtraSize(), чтобы получить реальный размер stream xz.

  **Форма вызова [`XzUnpacker_Code`](../../docs/core_catalog/bindings/archive.lm2#L6250):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Code(input_p input_dest input_destLen input_src input_srcLen input_srcFinished input_finishMode input_status)
  ```

  Источник: [Xz.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L333) · [Xz.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ac9a919122bc76ea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_CodeFull`](../../docs/core_catalog/bindings/archive.lm2#L6209)

  **Форма вызова [`XzUnpacker_CodeFull`](../../docs/core_catalog/bindings/archive.lm2#L6209):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_CodeFull(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
  ```

  Источник: [Xz.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_9ed6eba5267164cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6187)

  **Форма вызова [`XzUnpacker_Construct`](../../docs/core_catalog/bindings/archive.lm2#L6187):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_Construct(input_p input_alloc)
  ```

  Источник: [Xz.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L281) · [Xz.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_adaa4ce9b72ea487).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_IsBlockFinished`](../../docs/core_catalog/bindings/archive.lm2#L7559)

  **Форма вызова [`XzUnpacker_IsBlockFinished`](../../docs/core_catalog/bindings/archive.lm2#L7559):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_IsBlockFinished(input_p)
  ```

  Источник: [Xz.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_8d2bb4d4b69f56ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_IsStreamWasFinished`](../../docs/core_catalog/bindings/archive.lm2#L7566)

  Если вы декодируете полный stream(и) xz, то вы можете вызвать XzUnpacker_IsStreamWasFinished() после успешного XzUnpacker_CodeFull() или после последнего вызова XzUnpacker_Code().

  **Форма вызова [`XzUnpacker_IsStreamWasFinished`](../../docs/core_catalog/bindings/archive.lm2#L7566):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_IsStreamWasFinished(input_p)
  ```

  Источник: [Xz.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L373) · [Xz.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L378)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_623bf777b5095345).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_PrepareToRandomBlockDecoding`](../../docs/core_catalog/bindings/archive.lm2#L7489)

  для случайного декодирования блоков: XzUnpacker_Init(); установите CXzUnpacker::streamFlags XzUnpacker_PrepareToRandomBlockDecoding() loop { XzUnpacker_Code() XzUnpacker_IsBlockFinished() }

  **Форма вызова [`XzUnpacker_PrepareToRandomBlockDecoding`](../../docs/core_catalog/bindings/archive.lm2#L7489):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_PrepareToRandomBlockDecoding(input_p)
  ```

  Источник: [Xz.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L395) · [Xz.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L407)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d97732b5346d8643).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzUnpacker_SetOutBuf`](../../docs/core_catalog/bindings/archive.lm2#L6263)

  **Форма вызова [`XzUnpacker_SetOutBuf`](../../docs/core_catalog/bindings/archive.lm2#L6263):**

  ```lm2
  archive\lzma_sdk\XzUnpacker_SetOutBuf(input_p input_outBuf input_outBufSize)
  ```

  Источник: [Xz.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_36030e45b47d0a6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\decompressBegin`](../../docs/core_catalog/bindings/archive.lm2#L16059)

  Инициализируйте безбуферный декодер, чтобы начать новый frame без словаря. parameter декомпрессии необходимо настроить перед вызовом этой function. Вызовите эту function ZSTD_decompressBegin_usingDict() или ZSTD_decompressBegin_usingDDict() перед первым вызовом ZSTD_decompressContinue() для каждого frame, в том числе после ZSTD_DCtx_reset(). Используйте варианты использования словаря, когда фрейму требуется словарь.

  **Форма вызова [`ZSTD_decompressBegin`](../../docs/core_catalog/bindings/archive.lm2#L16059):**

  ```lm2
  archive\zstd\decompressBegin(input_dctx)
  ```

  **Реализация C:** [zstd.c:44747](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44747)

  Источник: [zstd.h:3199](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3199) · [zstd.h:3206](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3206)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_5274d213365784b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decompressBegin](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3206)

- [`archive\decompressContinue`](../../docs/core_catalog/bindings/archive.lm2#L15218)

  Декодируйте следующую часть frame, инициализированного с помощью ZSTD_decompressBegin() или одного из его вариантов использования словаря. Эта function не инициализирует декодер. После завершения frame или сброса сеанса снова инициализируйте декодер, прежде чем вызывать эту function для нового frame.

  **Форма вызова [`ZSTD_decompressContinue`](../../docs/core_catalog/bindings/archive.lm2#L15218):**

  ```lm2
  archive\zstd\decompressContinue(input_dctx input_dst input_dstCapacity input_src input_srcSize)
  ```

  **Реализация C:** [zstd.c:44447](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44447)

  Источник: [zstd.h:3212](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3212) · [zstd.h:3218](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3218)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_9c211fad7df28e49).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decompressContinue](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3218)

- [`archive\decompressStream`](../../docs/core_catalog/bindings/archive.lm2#L15367)

  function потоковой декомпрессии.

  **Результат:** : 0, когда frame полностью декодирован и полностью сброшен, или error code, который можно проверить с помощью ZSTD_isError(), или любое другое значение > 0, что означает, что для завершения текущего frame необходимо выполнить некоторое декодирование или очистку.

  Примечание. Если операция возвращается с error code, состояние @zds может остаться в неопределенном состоянии.
  Это UB для вызова `ZSTD_decompressStream()` в таком состоянии.
  Чтобы повторно использовать такое состояние, его необходимо сначала сбросить, что можно сделать явно (`ZSTD_DCtx_reset(zds, ZSTD_reset_session_only)`) или подразумевается для операций, запускающих новое задание распаковки (`ZSTD_initDStream()`, `ZSTD_decompressDCtx()`, `ZSTD_decompress_usingDict()`, `ZSTD_decompress_usingDDict()`).
  ). Одноразовые function также оставляют сеанс чистым:
  потоковая передача может впоследствии начать новый frame без явного сброса.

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

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_decompressStream`](../../docs/core_catalog/bindings/archive.lm2#L15367):**

  ```lm2
  archive\zstd\decompressStream(input_zds input_output input_input)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function потоковой декомпрессии.

  Вызовите повторно, чтобы использовать весь ввод, обновляя его по мере необходимости. function обновит как входные, так и выходные field `pos`, раскрывая текущее состояние через эти field: - `input.pos < input.size`, остается некоторый ввод, и вызывающий абонент должен предоставить оставшийся ввод при следующем вызове. - `output.pos < output.size`, декодер очищает внутренний output buffer. - `output.pos == output.size`, несброшенные данные потенциально присутствуют во внутренних buffer, проверьте return value ZSTD_decompressStream(), если > 0, вызовите его снова, чтобы сбросить оставшиеся данные на вывод.

  Примечание. Без дополнительного ввода объем сбрасываемых данных <= ZSTD_BLOCKSIZE_MAX.

  </details>

  **Реализация C:** [zstd.c:45293](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45293)

  Источник: [zstd.h:956](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L956) · [zstd.h:981](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L981)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_679d14c1ce5224b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decompressStream](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L981)

- [`archive\decompressStream_simpleArgs`](../../docs/core_catalog/bindings/archive.lm2#L15302)

  То же, что ZSTD_decompressStream(), но использует в качестве argument только целочисленные type. Это может быть полезно для связующих из динамических языков, у которых возникают проблемы с обработкой structure, содержащих pointer на memory.

  **Форма вызова [`ZSTD_decompressStream_simpleArgs`](../../docs/core_catalog/bindings/archive.lm2#L15302):**

  ```lm2
  archive\zstd\decompressStream_simpleArgs(input_dctx input_dst input_dstCapacity input_dstPos input_src input_srcSize input_srcPos)
  ```

  **Реализация C:** [zstd.c:45621](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-45621)

  Источник: [zstd.h:2679](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2679) · [zstd.h:2685](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2685)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_de82321fd284fd28).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decompressStream_simpleArgs](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L2685)

- [`archive\heatshrink_decoder_finish`](../../docs/core_catalog/bindings/archive.lm2#L189)

  Сообщите декодеру, что input stream завершен. Если return value — HSDR_FINISH_MORE, выходных данных все равно больше, поэтому вызовите heatshrink_decoder_poll и повторите.

  **Форма вызова [`heatshrink_decoder_finish`](../../docs/core_catalog/bindings/archive.lm2#L189):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_finish(input_hsd)
  ```

  **Реализация C:** [heatshrink_decoder.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-337)

  Источник: [heatshrink_decoder.h:95](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L95) · [heatshrink_decoder.h:98](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#method-capi_0789c79a656d9661).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZSS](https://ru.wikipedia.org/wiki/LZSS) · [Репозиторий: heatshrink: heatshrink_decoder_finish](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L98)

- [`archive\heatshrink_decoder_poll`](../../docs/core_catalog/bindings/archive.lm2#L125)

  Опрос выходных данных декодера, копирование не более byte OUT_BUF_SIZE в OUT_BUF (установка *OUTPUT_SIZE для фактического скопированного объема).

  **Форма вызова [`heatshrink_decoder_poll`](../../docs/core_catalog/bindings/archive.lm2#L125):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_poll(input_hsd input_out_buf input_out_buf_size input_output_size)
  ```

  **Реализация C:** [heatshrink_decoder.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-135)

  Источник: [heatshrink_decoder.h:90](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L90) · [heatshrink_decoder.h:92](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L92)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#method-capi_e0f2a470998dfc9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZSS](https://ru.wikipedia.org/wiki/LZSS) · [Репозиторий: heatshrink: heatshrink_decoder_poll](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L92)

- [`archive\heatshrink_decoder_sink`](../../docs/core_catalog/bindings/archive.lm2#L108)

  Погрузить не более SIZE byte из IN_BUF в декодер. *INPUT_SIZE указывает, сколько byte было фактически упущено (в случае, если buffer был заполнен).

  **Форма вызова [`heatshrink_decoder_sink`](../../docs/core_catalog/bindings/archive.lm2#L108):**

  ```lm2
  archive\heatshrink\heatshrink_decoder_sink(input_hsd input_in_buf input_size input_input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Скопируйте byte SIZE во input buffer декодера, если он поместится.

  </details>

  **Реализация C:** [heatshrink_decoder.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=ru#line-95)

  Источник: [heatshrink_decoder.c:94](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.c#L94) · [heatshrink_decoder.h:85](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#method-capi_91ccb88d82ec9ee1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZSS](https://ru.wikipedia.org/wiki/LZSS) · [Репозиторий: heatshrink: heatshrink_decoder_sink](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L87)

- [`archive\inflateBackEnd`](../../docs/core_catalog/bindings/archive.lm2#L13388)

  inflateBack() выполняет raw inflate с помощью одного вызова, используя интерфейс обратного вызова для ввода и вывода. Это потенциально более эффективно, чем inflate() для приложений файлового ввода-вывода, поскольку позволяет избежать копирования между выводом и скользящим окном, просто делая само окно output buffer. inflate() может работать быстрее на современных CPUs при использовании с большими buffer. inflateBack() доверяет приложению не изменять output buffer, переданный function вывода, по крайней мере, до тех пор, пока inflateBack() не вернет результат.

  **Форма вызова [`inflateBackEnd`](../../docs/core_catalog/bindings/archive.lm2#L13388):**

  ```lm2
  archive\zlib\inflateBackEnd(input_strm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  inflateBackInit() должен быть вызван первым, чтобы выделить внутреннее состояние и инициализировать состояние с помощью предоставленного пользователем оконного buffer.
  Затем inflateBack() можно использовать несколько раз для раздувания полного, необработанного stream выкачивания при каждом вызове.  Затем вызывается inflateBackEnd() для освобождения выделенного состояния.

  Необработанный stream deflate — это stream без заголовка или трейлера zlib или gzip.
  Эта процедура обычно используется в утилите, которая читает файлы zip или gzip и записывает несжатые файлы.  Утилита будет декодировать заголовок и обрабатывать трейлер самостоятельно, поэтому эта процедура ожидает распаковки только необработанного stream дефляции.  Это отличается от поведения по умолчанию function inflate(), которая ожидает заголовок и трейлер zlib вокруг stream deflate.

  inflateBack() использует две подпрограммы, предоставленные вызывающей стороной, которые затем вызываются inflateBack() для ввода и вывода.  inflateBack() вызывает эти процедуры до тех пор, пока не прочитает полный stream выкачивания и не выпишет все несжатые данные или пока не встретит ошибку.  parameter function и type return value определены выше в определениях type in_func и out_func.  inflateBack() вызовет in(in_desc, &buf), который должен вернуть количество byte предоставленного ввода и pointer на этот ввод в buf.

  Если доступных входных данных нет, in() должна вернуть ноль (buf в этом случае игнорируется), а inflateBack() вернет ошибку buffer.  inflateBack() вызовет(out_desc, buf, len) для записи несжатых данных buf[0..len-1].
  out() должен возвращать ноль в случае успеха или ненулевое значение в случае неудачи. Если out() возвращает ненулевое значение, inflateBack() вернет ошибку. Ни in(), ни out() не разрешено изменять содержимое окна, предоставленного inflateBackInit(), которое также является buffer, который out() использует для записи.

  Длина, записанная out(), будет не более размера окна. Любой ненулевой
  объем ввода может быть предоставлен с помощью in().

  Для удобства inflateBack() можно предоставить входные данные при первом вызове, установив strm->next_in и strm->avail_in.  Если этот ввод исчерпан, будет вызвана function in().  Поэтому strm->next_in необходимо инициализировать перед вызовом inflateBack().  Если strm->next_in равен Z_NULL, то для ввода будет немедленно вызвана function in().  Если strm->next_in не Z_NULL, тогда необходимо также инициализировать strm->avail_in, а затем, если strm->avail_in не равно нулю, входные данные изначально будут взяты из strm->next_in[0 ..  strm->avail_in - 1].

  . parameter in_desc и out_desc function inflateBack() передаются в качестве первого parameter function in() и out() соответственно при их вызове.  Эти descriptor могут опционально использоваться для передачи любой информации, которая необходима function in() и out(), предоставленным вызывающим объектом, для выполнения своей работы.

  По возвращении inflateBack() установит strm->next_in и strm->avail_in для возврата любого неиспользуемого ввода, предоставленного последним вызовом in().  return value inflateBack() могут быть Z_STREAM_END в случае успеха, Z_BUF_ERROR, если in() или out() вернули ошибку, Z_DATA_ERROR, если в stream выкачивания произошла ошибка форматирования (в этом случае parameter strm->msg установлен для указания характера ошибки) или Z_STREAM_ERROR, если stream не был правильно инициализирован.

  В случае Z_BUF_ERROR ошибку ввода или вывода можно отличить с помощью strm->next_in, который будет Z_NULL только в том случае, если in() вернул ошибку. Если strm->next_in не Z_NULL, то Z_BUF_ERROR возник из-за того, что out() вернул ненулевое значение.  (in() всегда будет вызываться перед out(), поэтому strm->next_in гарантированно будет определен, если out() возвращает ненулевое значение.) Обратите внимание, что inflateBack() не может вернуть Z_OK.

  </details>

  **Реализация C:** [infback.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=ru#line-572)

  Источник: [zlib.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1145) · [zlib.h:1212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1212)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_4a01498f10b76792).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateCodesUsed`](../../docs/core_catalog/bindings/archive.lm2#L13338)

  **Форма вызова [`inflateCodesUsed`](../../docs/core_catalog/bindings/archive.lm2#L13338):**

  ```lm2
  archive\zlib\inflateCodesUsed(input_arg1)
  ```

  **Реализация C:** [inflate.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1438)

  Источник: [zlib.h:2049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2049) · [inflate.c:1438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1438)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_d23ff18223153a5e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateCopy`](../../docs/core_catalog/bindings/archive.lm2#L13361)

  Пропускает недействительные сжатые данные до тех пор, пока не будет найдена возможная точка полной очистки (см. выше описание дефляции с помощью Z_FULL_FLUSH) или пока не будут пропущены все доступные входные данные. Выход не предусмотрен.

  **Форма вызова [`inflateCopy`](../../docs/core_catalog/bindings/archive.lm2#L13361):**

  ```lm2
  archive\zlib\inflateCopy(input_dest input_source)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  inflateSync ищет шаблон 00 00 FF FF  в сжатых данных.
  Все точки полного смыва имеют этот шаблон, но не все случаи этого шаблона являются точками полного смыва.

  inflateSync возвращает Z_OK, если была найдена возможная точка полного сброса, Z_BUF_ERROR, если больше не было введено никаких входных данных, Z_DATA_ERROR, если точка сброса не найдена, или Z_STREAM_ERROR, если structure stream была противоречивой.
  В случае успеха приложение может сохранить текущее значение total_in, которое указывает, где были найдены действительные сжатые данные.  В случае ошибки приложение может повторно вызывать inflateSync, каждый раз предоставляя больше входных данных до успешного завершения или конца входных данных.

  </details>

  **Реализация C:** [inflate.c:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1346)

  Источник: [zlib.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L953) · [zlib.h:971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L971)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_664606b37b67bffc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflatePrime`](../../docs/core_catalog/bindings/archive.lm2#L12898)

  Эта function аналогична inflateReset, но она также позволяет изменять запросы на перенос и размер окна. parameter windowBits интерпретируется так же, как и для inflateInit2. Если размер окна изменен, то memory, выделенная для окна, освобождается, и при необходимости окно будет перераспределено с помощью function inflate().

  **Форма вызова [`inflatePrime`](../../docs/core_catalog/bindings/archive.lm2#L12898):**

  ```lm2
  archive\zlib\inflatePrime(input_strm input_bits input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  inflateReset2 возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние исходного stream было противоречивым (например, zalloc или состояние Z_NULL) или если parameter windowBits недействителен.

  </details>

  **Реализация C:** [inflate.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-227)

  Источник: [zlib.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1002) · [zlib.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1014)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_cf96981af11e46b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L9981)

  **Форма вызова [`inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L9981):**

  ```lm2
  archive\miniz\inflateEnd(input_pStream)
  ```

  **Реализация в заголовке:** [miniz.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-562)

  Источник: [miniz.h:562](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L562)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_623881289b95a8ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: inflateEnd](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L562)

- [`archive\mz_inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10011)

  Деинициализирует декомпрессор.

  **Форма вызова [`mz_inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L10011):**

  ```lm2
  archive\miniz\mz_inflateEnd(input_pStream)
  ```

  <a id="worked-capi_9709811cc931661c"></a>
  **Пример на LMX · `mz_inflateEnd`**

  Сверим ответ `mz_inflateEnd` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed archive\miniz\mz_inflateEnd(pStream)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [miniz.c:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-550)

  Источник: [miniz.h:438](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L438) · [miniz.h:439](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L439)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_9709811cc931661c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_inflateEnd](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L439)

- [`archive\zlib\inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L13396)

  inflate распаковывает как можно больше данных и останавливается, когда input buffer становится пустым или output buffer заполняется. Это может привести к некоторой задержке вывода (чтение входных данных без создания каких-либо выходных данных), за исключением случаев принудительной очистки.

  **Форма вызова [`inflateEnd`](../../docs/core_catalog/bindings/archive.lm2#L13396):**

  ```lm2
  archive\zlib\inflateEnd(input_strm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подробная семантика следующая.  inflate выполняет одно или оба следующих действия:

  - Распакуйте больше входных данных, начиная с next_in, и обновите next_in и avail_in соответственно.  Если не все входные данные могут быть обработаны (поскольку в output buffer недостаточно места), то next_in и avail_in соответственно обновляются, и обработка возобновится с этого момента для следующего вызова inflate().

  - Создайте больше выходных данных, начиная с next_out, и обновите next_out и avail_out соответственно.  inflate() обеспечивает максимально возможный объем вывода до тех пор, пока не закончатся входные данные или не останется места в output buffer (см. ниже о parameter сброса).

  Перед вызовом inflate() приложение должно убедиться, что хотя бы одно из действий возможно, предоставив больше входных данных и/или потребляя больше выходных данных, и соответствующим образом обновив значения next_* и avail_*. Если вызывающая функция inflate() не предоставляет как доступное входное, так и доступное выходное пространство, возможно, прогресс не будет достигнут. Приложение может использовать несжатый вывод, когда оно хочет, например, когда output buffer полон (avail_out == 0), или после каждого вызова inflate().

  Если inflate возвращает Z_OK и с нулевым значением avail_out, его необходимо вызвать снова после освобождения места в output buffer, поскольку может быть больше ожидающих вывода.

  parameter сброса функции inflate() может быть Z_NO_FLUSH, Z_SYNC_FLUSH, Z_FINISH,
  Z_BLOCK,  или Z_TREES.  Z_SYNC_FLUSH . Запросы, которые inflate() сбрасывают в output buffer как можно больше выходных данных.  Z_BLOCK требует, чтобы функция inflate() остановилась, если и когда она достигнет следующей границы блока deflate.  При декодировании format zlib или gzip это приведет к тому, что функция inflate() вернется сразу после заголовка и перед первым блоком.  При выполнении необработанного надувания функция inflate() продолжит обработку первого блока и вернется, когда
  добирается до конца этого блока или когда у него заканчиваются данные.

  Опция Z_BLOCK помогает добавлять или объединять stream дефляции. Чтобы помочь в этом, при возврате inflate() всегда устанавливает strm->data_type в число неиспользуемых bit во входных данных, взятых из strm->next_in, плюс 64, если inflate() в данный момент декодирует последний блок в stream deflate, плюс 128, если inflate() возвращается сразу после декодирования кода конца блока или декодирование полного заголовка вплоть до первого byte stream выкачивания. Конец блока не будет указан до тех пор, пока все несжатые данные из этого блока не будут записаны в strm->next_out.

  Число неиспользуемых bit, как правило, может быть больше семи, за исключением случаев, когда установлен bit 7 в data_type, и в этом случае количество неиспользуемых bit будет меньше восьми.  data_type устанавливается, как отмечено здесь, каждый раз, когда функция inflate() возвращает значение для всех опций сброса, и поэтому может использоваться для определения количества потребляемых в данный момент входных данных в bit.

  Опция Z_TREES ведет себя так же, как Z_BLOCK, но она также возвращает значение, когда достигается конец каждого заголовка блока deflate, прежде чем какие-либо фактические данные в этом блоке будут декодированы.  Это позволяет вызывающей стороне определить длину заголовка блока deflate для последующего использования при произвольном доступе внутри блока deflate.
  256 добавляется к значению strm->data_type, когда функция inflate() возвращается сразу после достижения конца заголовка блока deflate.

  inflate() обычно следует вызывать до тех пор, пока она не вернет Z_STREAM_END или ошибку. Однако если вся распаковка должна выполняться за один шаг (один вызов инфляции), parameter сброса должен быть установлен на Z_FINISH. В этом случае весь ожидающий ввод обрабатывается, а весь ожидающий вывод сбрасывается; avail_out должен быть достаточно большим, чтобы вместить все несжатые данные для завершения операции.  (Для этой цели размер несжатых данных может быть сохранен компрессором.) Использование Z_FINISH не требуется для выполнения инфляции за один шаг.

  Однако его можно использовать, чтобы сообщить inflate о том, что для одного вызова inflate() можно использовать более быстрый подход. Z_FINISH также сообщает inflate, что после завершения stream stream не поддерживает скользящее окно, что уменьшает объем memory, занимаемый inflate. Если stream не завершается, либо из-за того, что предоставлен не весь stream, либо из-за того, что предоставлено недостаточно места для вывода, то будет выделено скользящее окно, и можно будет снова вызвать inflate(), чтобы продолжить операцию, как если бы использовался Z_NO_FLUSH.

  В этой реализации функция inflate() всегда сбрасывает в output buffer как можно больше выходных данных и всегда использует более быстрый подход при первом вызове.  Таким образом, влияние параметраlush в этой реализации влияет на return value inflate(), как отмечено ниже, когда inflate() возвращается раньше, когда используется Z_BLOCK или Z_TREES, и когда inflate() избегает выделения memory для скользящего окна, когда используется Z_FINISH.

  Если после этого вызова необходим предустановленный словарь (см. inflateSetDictionary ниже), inflate устанавливает strm->adler в контрольную сумму Adler-32 словаря, выбранного компрессором, и возвращает Z_NEED_DICT; в противном случае он устанавливает в strm->adler контрольную сумму Adler-32 всех полученных на данный момент выходных данных (то есть total_out byte) и возвращает Z_OK, Z_STREAM_END  или error code, как описано ниже.  В конце stream функция inflate() проверяет, что вычисленная контрольная сумма Adler-32 равна сумме, сохраненной компрессором, и возвращает Z_STREAM_END, только если контрольная сумма правильна.

  inflate() может распаковывать и проверять данные дефляции, упакованные в zlib или gzip.  type заголовка определяется автоматически, если он запрошен при инициализации с помощью inflateInit2().  Любая информация, содержащаяся в gzip
  заголовок не сохраняется, если не используется inflateGetHeader().  При обработке данных дефляции, упакованных в gzip, для parameter strm->adler32 устанавливается значение CRC-32  полученного на данный момент вывода.  CRC-32  проверяется по трейлеру gzip, как и несжатая длина по модулю 2^32.

  inflate() возвращает Z_OK, если был достигнут некоторый прогресс (обработано больше входных данных или создано больше выходных данных), Z_STREAM_END, если достигнут конец сжатых данных и создан весь несжатый вывод, Z_NEED_DICT, если на этом этапе необходим заранее заданный словарь, Z_DATA_ERROR, если входные данные были повреждены (input stream не соответствует format zlib или неверен) проверить значение, в этом случае strm->msg указывает на string с более конкретной ошибкой), Z_STREAM_ERROR, если structure stream была противоречивой (например, next_in или next_out была Z_NULL, или состояние было случайно переписано приложением), Z_MEM_ERROR, если не хватило memory, Z_BUF_ERROR, если прогресс невозможен или в output buffer недостаточно места при использовании Z_FINISH.

  Обратите внимание, что Z_BUF_ERROR не является фатальным, и inflate() можно вызвать снова с большим количеством входного и большего выходного пространства, чтобы продолжить распаковку. Если возвращается Z_DATA_ERROR, приложение может затем вызвать inflateSync() для поиска хорошего блока сжатия, если необходимо попытаться частично восстановить данные.

  </details>

  **Реализация C:** [inflate.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1164)

  Источник: [zlib.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L406) · [zlib.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_2607f21c261c4951).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

<a id="example-capi_0789c79a656d9661"></a>
#### Пример на LMX · `heatshrink_decoder_finish`

Декодер Heatshrink с параметрами окна 8 и просмотра 4 получил байты `A0 80`, кодирующие букву A. Проверим окончание потока до извлечения результата.

```lm2
PendingOutput:
    @archive\heatshrink\heatshrink_decoder: decoder
    return: archive\heatshrink\HSD_finish_res
    run:
        return: archive\heatshrink\heatshrink_decoder_finish(decoder)
```

Код `MORE` (1) означает, что ещё есть выходные данные. Заберите их через `heatshrink_decoder_poll` до повторной проверки.

[`heatshrink_decoder_finish`](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#method-capi_0789c79a656d9661) · [Исходные данные](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lm2#L55) · [Проверка вызова](../../docs/core_catalog/bindings/storage_extra_heatshrink.help.lm2#L80)

**Практические примеры**

- [Сжать повторяющиеся данные потоком heatshrink](../../docs/core_catalog/bindings/help/storage_extra_heatshrink.ru.md#scenario-more_data_heatshrink_roundtrip)

### Обработка готового блока

| Аргументы | Назначение и использование |
| --- | --- |
| `src`, `srcLen`, `srcSize`, `pSrc_buf`, `inStream`, `src_buf_len`, `srcBuffer` | Исходные байты и их доступная длина либо входной поток. В потоковых API состояние input также хранит текущую позицию чтения. |
| `dst`, `dest`, `destLen`, `dstCapacity`, `outStream`, `dstBuffer` | Назначение и доступная ёмкость в байтах. Фактический объём результата получают отдельно: из результата вызова или счётчика, указанного в контракте метода. |
| `p`, `strm`, `dctx`, `pStream` | Контекст кодера, декодера или подготовленный словарь выбранного семейства. Потоковые вызовы продолжают состояние этого объекта. |
| `props`, `propsSize` | Уровень, скорость и параметры формата. props/propsSize передают свойства LZMA, а preferences/params — настройки конкретного кодека. |
| `srcLen`, `finishMode`, `destLen`, `status`, `flush`, `srcSizePtr`, `dstSizePtr` | Указатели размеров сначала задают доступный вход и выходную ёмкость, затем получают использованные и записанные байты. `finishMode` задаёт требование завершения LZMA, `status` принимает состояние декодера; `flush` выбирает режим обработки zlib/miniz. |
| `alloc`, `progress`, `pPut_buf_func`, `pPut_buf_user` | Аллокаторы, обработчик прогресса или callback передачи данных. Пользовательское состояние callback передают вместе с обработчиком. |

- [`archive\LZ4F_decompress`](../../docs/core_catalog/bindings/archive.lm2#L1922)

  Постепенно распаковывает frame LZ4 в предоставленные пользователем buffer.

  **Результат:** См. случаи @retval.
  >0 Подсказка (в byte), сколько исходных byte лучше всего предоставить при следующем вызове. Это также указывает на то, что текущий frame еще не завершен: декомпрессор ожидает большего количества входных данных или может потребовать дополнительное выходное пространство для продолжения работы. Пользователь всегда может передать любой объем ввода; это значение является лишь подсказкой о производительности.

  Подсказка всегда распространяется до конца заголовка следующего блока (включая endMark) или до конца frame после использования endMark. Следовательно, предоставление точно указанного количества входных данных прекращает декодирование сразу после заголовка блока, который определяет начало блока (см. LZ4F_resumeFrame() в разделе static).
  0 Текущий frame полностью декодирован.

  Если *srcSizePtr меньше указанного значения, неизрасходованный хвост является началом другого frame (если есть).
  error error code; протестируйте с LZ4F_isError(ret). pointer размера по-прежнему сообщают о byte, израсходованных и произведенных до возникновения ошибки, но созданные byte могут быть недействительными. После ошибки dctx не возобновляется: перед повторным использованием вызовите LZ4F_resetDecompressionContext().

  **Форма вызова [`LZ4F_decompress`](../../docs/core_catalog/bindings/archive.lm2#L1922):**

  ```lm2
  archive\lz4\LZ4F_decompress(input_dctx input_dstBuffer input_dstSizePtr input_srcBuffer input_srcSizePtr input_dOptPtr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите повторно, пока return value не станет 0 (frame полностью декодирован) или пока не будет получено сообщение об ошибке.
  При каждом вызове function потребляет до *srcSizePtr byte из `srcBuffer` и создает до *dstSizePtr byte в `dstBuffer.`. Она обновляет оба pointer размера с фактическим количеством потребленных/произведенных byte. Отдельного этапа промывки нет.

  Типичный цикл:
  - Предоставьте все имеющиеся у вас входные данные и доступный output buffer.
  - Узнайте, сколько ресурсов было потреблено и сколько продукции было произведено.
  - Используйте return value как подсказку о том, какое количество исходных byte будет идеальным в следующий раз.

  Содержимое dstBuffer в [0, *dstSizePtr) a] представляет собой распакованные данные.
  Контрольная сумма содержимого, если она присутствует, проверяется только в конце frame (возврат 0).

  LZ4F_decompress() :
  . Вызовите эту function повторно, чтобы восстановить сжатые данные в srcBuffer.
  function попытается декодировать до *srcSizePtr byte из srcBuffer в dstBuffer емкостью *dstSizePtr.

  Количество byte, преобразованных в dstBuffer, будет указано в формате *dstSizePtr (обязательно <= исходное значение).

  Количество byte, эффективно прочитанных из srcBuffer, будет указано в *srcSizePtr (обязательно <= исходное значение).
  Если количество прочитанных byte < количества предоставленных byte, операция распаковки не завершена.
  Остальные данные придется представить снова при последующем вызове.

  Результат function — это подсказка о том, какой srcSize лучше использовать для следующего вызова LZ4F_decompress.
  Схематически это размер текущего (или оставшегося) сжатого блока + заголовок следующего блока.
  Соблюдение подсказки дает небольшой прирост производительности, поскольку позволяет меньше перетасовывать buffer.
  Обратите внимание, что это всего лишь подсказка, и это всегда возможно для любого значения srcSize.
  Когда frame полностью декодирован, @return будет 0.
  Если распаковка не удалась, @return — это error code, который можно проверить с помощью LZ4F_isError().

  pre: `dctx` — допустимое состояние, созданное LZ4F_createDecompressionContext().
  сообщение: *srcSizePtr и *dstSizePtr обновляются с учетом фактического использованного/выработанного byte.
  Примечание. function не может использовать все предоставленные входные данные при каждом вызове. Всегда проверяйте *srcSizePtr.
  Снова представьте все неиспользованные исходные byte при следующем вызове.
  примечание: содержимое `dstBuffer` перезаписывается; он не обязательно должен быть стабильным во время вызовов.
  Примечание. После завершения frame (return==0) вы можете сразу начать подачу следующего frame в тот же `dctx` (опционально можно использовать LZ4F_resetDecompressionContext()).

  предупреждение: если вы заранее вызвали LZ4F_getFrameInfo(), вы должны увеличить `srcBuffer` и уменьшить *srcSizePtr на количество использованных byte (заголовок frame). Невыполнение этого требования может привести к сбою распаковки или, что еще хуже, к скрытому повреждению.

  см.: LZ4F_getFrameInfo(), LZ4F_isError(), LZ4F_resetDecompressionContext(),
  LZ4F_createDecompressionContext(), LZ4F_freeDecompressionContext()

  </details>

  **Реализация C:** [lz4frame.c:3170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4frame.c&lang=ru#line-3170)

  Источник: [lz4frame.c:3152](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.c#L3152) · [lz4frame.h:571](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L571)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_682724a25a80e59f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4F_decompress](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4frame.h#L625)

- [`archive\decompress_fast`](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_20884cc781464c6c)

  **Форма вызова `LZ4_decompress_fast`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [lz4.c:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2586)

  Источник: [lz4.h:852](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L852) · [lz4.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lz4/lib/lz4.h#L839)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_20884cc781464c6c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_fast](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L852)

- [`archive\decompress_safe`](../../docs/core_catalog/bindings/archive.lm2#L1427)

  : точный полный размер сжатого блока. : размер buffer назначения (который должен быть уже выделен), предполагается верхняя граница распакованного размера.

  **Результат:** : количество byte, распакованных в buffer назначения (обязательно <= dstCapacity), или отрицательный error code (v1.11.0+) :
  -1 : общая ошибка: неверный или усеченный ввод или неверные parameter -2: декодированные данные не помещаются в dstCapacity: buffer слишком мал или поврежден ввод -3: byte ссылок на данные перед началом вывода: отсутствующий или неправильный словарь или поврежденные входные данные. Любое отрицательное значение является ошибкой: в будущих версиях могут быть добавлены более конкретные коды.

  Примечание 1: Эта function защищена от вредоносных packet данных:
  он никогда не будет записывать за пределы buffer 'dst' и не читать за пределами buffer 'source', даже если сжатый блок был злонамеренно изменен, чтобы приказать декодеру выполнить эти действия. В таком случае декодер немедленно останавливается и считает сжатый блок искаженным. Примечание.

  В function должны быть указаны 2 : compressedSize  и dstCapacity, сжатый блок их не содержит. Реализация может свободно отправлять/хранить/извлекать эту информацию любым наиболее выгодным способом. Если вам нужен другой format, объединяющий как сжатые данные, так и их метаданные, рассмотрите возможность использования lz4frame.h.

  **Форма вызова [`LZ4_decompress_safe`](../../docs/core_catalog/bindings/archive.lm2#L1427):**

  ```lm2
  archive\lz4\decompress_safe(input_src input_dst input_compressedSize input_dstCapacity)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ===== Создайте экземпляр function декодирования API. =====

  </details>

  **Реализация C:** [lz4.c:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2569)

  Источник: [lz4.c:2566](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.c#L2566) · [lz4.h:197](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2624c67b655554ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_safe](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L215)

- [`archive\decompress_safe_partial`](../../docs/core_catalog/bindings/archive.lm2#L1548)

  Распакуйте сжатый блок LZ4 размером 'srcSize' в позиции 'src' в целевой buffer 'dst' размера 'dstCapacity'. Будет декодировано до 'targetOutputSize' byte. function прекращает декодирование при достижении этой цели. Это может быть полезно для повышения производительности, когда требуется только начало блока.

  **Результат:** : количество декодированных byte в `dst` (обязательно <= targetOutputSize) или отрицательный error code (см. LZ4_decompress_safe()), никогда не -2.

  Примечание 1: @return может быть < targetOutputSize, если сжатый блок содержит меньше данных.

  Примечание. 2 : targetOutputSize  должен быть <= dstCapacity.

  Примечание 3: эта function фактически прекращает декодирование при достижении targetOutputSize, поэтому dstCapacity является своего рода избыточным.
  Это связано с тем, что в более старых версиях этой function
  операция декодирования по-прежнему будет записывать полные последовательности.
  Поэтому не было никакой гарантии, что он перестанет писать ровно на targetOutputSize, он мог записать и больше byte, правда, только до dstCapacity.
  Раньше для правильной работы этой операции требовался некоторый "margin".
  К счастью, в этом больше нет необходимости.
  Тем не менее, function сохраняет ту же signature, чтобы сохранить совместимость с API.

  Примечание 4: Если srcSize — точный размер блока,
  тогда targetOutputSize может быть любым значением, в том числе большим, чем размер распакованного блока.
  function в лучшем случае сгенерирует распакованный размер блока.

  Примечание 5: если srcSize равен _larger_, чем сжатый размер блока, то targetOutputSize **должен** быть <= распакованный размер блока.
  В противном случае *произойдет тихое повреждение*.

  **Форма вызова [`LZ4_decompress_safe_partial`](../../docs/core_catalog/bindings/archive.lm2#L1548):**

  ```lm2
  archive\lz4\decompress_safe_partial(input_src input_dst input_srcSize input_targetOutputSize input_dstCapacity)
  ```

  **Реализация C:** [lz4.c:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4.c&lang=ru#line-2577)

  Источник: [lz4.h:283](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L283) · [lz4.h:317](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L317)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_7805f144f9e885f8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: LZ4_decompress_safe_partial](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4.h#L317)

- [`archive\favorDecompressionSpeed`](../../docs/core_catalog/bindings/archive.lm2#L2122)

  v1.8.2+ (экспериментальная) Опц. parser отдает предпочтение скорости распаковки над степенью сжатия. Применимо только к уровням >= LZ4HC_CLEVEL_OPT_MIN. Настройка сохраняется с помощью LZ4_resetStreamHC_fast() и LZ4_loadDictHC(), а сбрасывается с помощью LZ4_initStreamHC().

  **Форма вызова [`LZ4_favorDecompressionSpeed`](../../docs/core_catalog/bindings/archive.lm2#L2122):**

  ```lm2
  archive\lz4\favorDecompressionSpeed(input_LZ4_streamHCPtr input_favor)
  ```

  **Реализация C:** [lz4hc.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Flz4hc.c&lang=ru#line-1725)

  Источник: [lz4hc.h:341](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L341) · [lz4hc.h:347](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/lz4hc.h#L347)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_191e3f77f1311bfb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4](https://github.com/lz4/lz4)

- [`archive\Lzma2DecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4457)

  **Форма вызова [`Lzma2DecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4457):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Decode(input_p input_prop input_props input_outStream input_outDataSize input_finishMode input_inStream input_inProcessed input_isMT input_progress)
  ```

  Источник: [Lzma2DecMt.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L48) · [Lzma2DecMt.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_69d76e2ac2570be0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2DecMt_Read`](../../docs/core_catalog/bindings/archive.lm2#L4493)

  **Форма вызова [`Lzma2DecMt_Read`](../../docs/core_catalog/bindings/archive.lm2#L4493):**

  ```lm2
  archive\lzma_sdk\Lzma2DecMt_Read(input_pp input_data input_outSize input_inStreamProcessed)
  ```

  Источник: [Lzma2DecMt.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2DecMt.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_f776b3e127290b3f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L5440)

  **Форма вызова [`Lzma2Dec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L5440):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_DecodeToBuf(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
  ```

  **Реализация C:** [Lzma2Dec.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-430)

  Источник: [Lzma2Dec.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ad8be639ead7ed24).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L5399)

  finishMode: имеет смысл только в том случае, если декодирование достигает предела вывода (*destLen или dicLimit). LZMA_FINISH_ANY -  используйте наименьшее количество входных byte LZMA_FINISH_END - прочтите маркер EndOfStream после декодирования

  **Результат:** SZ_OK
  статус:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  LZMA_STATUS_NEEDS_MORE_INPUT
  SZ_ERROR_DATA - Ошибка данных

  **Форма вызова [`Lzma2Dec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L5399):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_DecodeToDic(input_p input_dicLimit input_src input_srcLen input_finishMode input_status)
  ```

  **Реализация C:** [Lzma2Dec.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-178)

  Источник: [Lzma2Dec.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L34) · [Lzma2Dec.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_33284b84197f5bcf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Dec_Parse`](../../docs/core_catalog/bindings/archive.lm2#L5418)

  **Форма вызова [`Lzma2Dec_Parse`](../../docs/core_catalog/bindings/archive.lm2#L5418):**

  ```lm2
  archive\lzma_sdk\Lzma2Dec_Parse(input_p input_outSize input_src input_srcLen input_checkFinishBlock)
  ```

  **Реализация C:** [Lzma2Dec.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-309)

  Источник: [Lzma2Dec.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L79) · [Lzma2Dec.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_af80a79fc8a3bcc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma2Decode`](../../docs/core_catalog/bindings/archive.lm2#L5200)

  finishMode: имеет смысл только в том случае, если декодирование достигает предела вывода (*destLen). LZMA_FINISH_ANY - используйте наименьшее количество входных byte LZMA_FINISH_END - читайте маркер EndOfStream после декодирования

  **Результат:** SZ_OK
  статус:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  SZ_ERROR_DATA - Ошибка данных SZ_ERROR_MEM — Ошибка memory allocation SZ_ERROR_UNSUPPORTED — Неподдерживаемые свойства SZ_ERROR_INPUT_EOF — Требуется больше byte во input buffer (src).

  **Форма вызова [`Lzma2Decode`](../../docs/core_catalog/bindings/archive.lm2#L5200):**

  ```lm2
  archive\lzma_sdk\Lzma2Decode(input_dest input_destLen input_src input_srcLen input_prop input_finishMode input_status input_alloc)
  ```

  **Реализация C:** [Lzma2Dec.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzma2Dec.c&lang=ru#line-471)

  Источник: [Lzma2Dec.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L99) · [Lzma2Dec.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma2Dec.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b8abfc8ac2ef4898).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Lzma86_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5170)

  Lzma86_Decode: In: dest — выходные данные destLen — размер выходных данных src — входные данные srcLen — размер входных данных Out: destLen — размер обработанных выходных данных srcLen — размер обработанных входных данных Код возврата: SZ_OK - OK SZ_ERROR_DATA - Ошибка данных SZ_ERROR_MEM — memory allocation ошибка SZ_ERROR_UNSUPPORTED - неподдерживаемый файл SZ_ERROR_INPUT_EOF - ему нужно больше byte во input buffer

  **Форма вызова [`Lzma86_Decode`](../../docs/core_catalog/bindings/archive.lm2#L5170):**

  ```lm2
  archive\lzma_sdk\Lzma86_Decode(input_dest input_destLen input_src input_srcLen)
  ```

  Источник: [Lzma86.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L89) · [Lzma86.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Lzma86.h#L107)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_b1342c6a681d7eaa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L5509)

  Это zlib-подобный интерфейс. См. описание LzmaDec_DecodeToDic для получения информации о STEPS и возвращаемых результатах, но вы должны использовать LzmaDec_DecodeToBuf вместо LzmaDec_DecodeToDic, и вам не нужно работать с переменными CLzmaDec вручную.

  **Форма вызова [`LzmaDec_DecodeToBuf`](../../docs/core_catalog/bindings/archive.lm2#L5509):**

  ```lm2
  archive\lzma_sdk\LzmaDec_DecodeToBuf(input_p input_dest input_destLen input_src input_srcLen input_finishMode input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  finishMode:
  Имеет значение только при достижении output limit (*destLen) во время декодирования.
  LZMA_FINISH_ANY - Декодировать только destLen bytes.
  LZMA_FINISH_END - Stream должен завершиться после (*destLen).

  </details>

  **Реализация C:** [LzmaDec.c:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1204)

  Источник: [LzmaDec.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L194) · [LzmaDec.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ee6c3eba5faf4fa7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L5483)

  LzmaDec_DecodeToDic

  **Результат:** SZ_OK
  статус:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  LZMA_STATUS_NEEDS_MORE_INPUT
  LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK
  SZ_ERROR_DATA - Ошибка данных SZ_ERROR_FAIL — некоторая непредвиденная ошибка: внутренняя ошибка кода, повреждение memory или аппаратный сбой.

  **Форма вызова [`LzmaDec_DecodeToDic`](../../docs/core_catalog/bindings/archive.lm2#L5483):**

  ```lm2
  archive\lzma_sdk\LzmaDec_DecodeToDic(input_p input_dicLimit input_src input_srcLen input_finishMode input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Декодирование во внутренний buffer словаря (CLzmaDec::dic).
  Необходимо вручную обновить CLzmaDec::dicPos, если доходит до CLzmaDec::dicBufSize !!!

  finishMode:
  Это имеет смысл только в том случае, если декодирование достигает предела вывода (dicLimit).
  LZMA_FINISH_ANY - Decode только dicLimit byte.
  LZMA_FINISH_END — трансляция должна быть завершена после dicLimit.

  </details>

  **Реализация C:** [LzmaDec.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-956)

  Источник: [LzmaDec.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L167) · [LzmaDec.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L188)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ab84a067825a1aa5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\LzmaDecode`](../../docs/core_catalog/bindings/archive.lm2#L5233)

  LzmaDecode

  **Результат:** SZ_OK
  статус:
  LZMA_STATUS_FINISHED_WITH_MARK
  LZMA_STATUS_NOT_FINISHED
  LZMA_STATUS_MAYBE_FINISHED_WITHOUT_MARK
  SZ_ERROR_DATA - Ошибка данных SZ_ERROR_MEM — Ошибка memory allocation SZ_ERROR_UNSUPPORTED — Неподдерживаемые свойства SZ_ERROR_INPUT_EOF — Требуется больше byte во input buffer (src).
  SZ_ERROR_FAIL — некоторая непредвиденная ошибка: внутренняя ошибка кода, повреждение memory или аппаратный сбой.

  **Форма вызова [`LzmaDecode`](../../docs/core_catalog/bindings/archive.lm2#L5233):**

  ```lm2
  archive\lzma_sdk\LzmaDecode(input_dest input_destLen input_src input_srcLen input_propData input_propSize input_finishMode input_status input_alloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  finishMode:
  Имеет значение только при достижении output limit (*destLen) во время декодирования.
  LZMA_FINISH_ANY - Декодировать только destLen bytes.
  LZMA_FINISH_END - Stream должен завершиться после (*destLen).

  </details>

  **Реализация C:** [LzmaDec.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FLzmaDec.c&lang=ru#line-1344)

  Источник: [LzmaDec.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L211) · [LzmaDec.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaDec.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_10053ab7084b6456).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_Code`](../../docs/core_catalog/bindings/archive.lm2#L7183)

  MtDec_Code() возвращает: SZ_OK - в большинстве случаев MY_SRes_HRESULT_FROM_WRes(WRes_error) - в случае неожиданной ошибки в function обработки потоков.

  **Форма вызова [`MtDec_Code`](../../docs/core_catalog/bindings/archive.lm2#L7183):**

  ```lm2
  archive\lzma_sdk\MtDec_Code(input_p)
  ```

  Источник: [MtDec.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L186) · [MtDec.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_53230e60128dc070).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7209)

  **Форма вызова [`MtDec_Construct`](../../docs/core_catalog/bindings/archive.lm2#L7209):**

  ```lm2
  archive\lzma_sdk\MtDec_Construct(input_p)
  ```

  Источник: [MtDec.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_721336b99185d769).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7214)

  **Форма вызова [`MtDec_Destruct`](../../docs/core_catalog/bindings/archive.lm2#L7214):**

  ```lm2
  archive\lzma_sdk\MtDec_Destruct(input_p)
  ```

  Источник: [MtDec.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_75ecb90ac962c66b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_GetCrossBuff`](../../docs/core_catalog/bindings/archive.lm2#L7201)

  **Форма вызова [`MtDec_GetCrossBuff`](../../docs/core_catalog/bindings/archive.lm2#L7201):**

  ```lm2
  archive\lzma_sdk\MtDec_GetCrossBuff(input_p)
  ```

  Источник: [MtDec.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_756fca6f956a5b3c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_PrepareRead`](../../docs/core_catalog/bindings/archive.lm2#L7192)

  **Форма вызова [`MtDec_PrepareRead`](../../docs/core_catalog/bindings/archive.lm2#L7192):**

  ```lm2
  archive\lzma_sdk\MtDec_PrepareRead(input_p)
  ```

  Источник: [MtDec.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bf4c6e3472bfa8b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\MtDec_Read`](../../docs/core_catalog/bindings/archive.lm2#L5695)

  **Форма вызова [`MtDec_Read`](../../docs/core_catalog/bindings/archive.lm2#L5695):**

  ```lm2
  archive\lzma_sdk\MtDec_Read(input_p input_inLim)
  ```

  Источник: [MtDec.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/MtDec.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_288615ba6cf109fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7a_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L7257)

  **Форма вызова [`Ppmd7a_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L7257):**

  ```lm2
  archive\lzma_sdk\Ppmd7a_DecodeSymbol(input_p)
  ```

  Источник: [Ppmd7.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_245f2256db21757c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Ppmd7z_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L7263)

  Z7_FORCE_INLINE статический

  **Форма вызова [`Ppmd7z_DecodeSymbol`](../../docs/core_catalog/bindings/archive.lm2#L7263):**

  ```lm2
  archive\lzma_sdk\Ppmd7z_DecodeSymbol(input_p)
  ```

  **Реализация C:** [Ppmd7Dec.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FPpmd7Dec.c&lang=ru#line-64)

  Источник: [Ppmd7Dec.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7Dec.c#L62) · [Ppmd7.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Ppmd7.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_85c270961063ece7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\SzAr_DecodeFolder`](../../docs/core_catalog/bindings/archive.lm2#L6565)

  **Форма вызова [`SzAr_DecodeFolder`](../../docs/core_catalog/bindings/archive.lm2#L6565):**

  ```lm2
  archive\lzma_sdk\SzAr_DecodeFolder(input_p input_folderIndex input_stream input_startPos input_outBuffer input_outSize input_allocMain)
  ```

  **Реализация C:** [7zDec.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zDec.c&lang=ru#line-630)

  Источник: [7z.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7z.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_370a7833effae010).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\XzDecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4664)

  XzDecMt_Decode() SRes: это комбинированный результат декодирования. Он также равен stat->CombinedRes.

  **Форма вызова [`XzDecMt_Decode`](../../docs/core_catalog/bindings/archive.lm2#L4664):**

  ```lm2
  archive\lzma_sdk\XzDecMt_Decode(input_p input_props input_outDataSize input_finishMode input_outStream input_inStream input_stat input_isMT input_progress)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  SZ_OK — проверка отсутствия ошибок также выводит значение в (stat->DataAfterEnd), которое может отображать дополнительные возможные ошибки.

  SZ_ERROR_MEM — ошибка memory allocation SZ_ERROR_NO_ARCHIVE — это не архив xz SZ_ERROR_ARCHIVE — ошибка заголовков SZ_ERROR_DATA — ошибка данных SZ_ERROR_UNSUPPORTED — неподдерживаемый method или свойства method SZ_ERROR_CRC        - CRC Error SZ_ERROR_INPUT_EOF — требуется больше входных данных SZ_ERROR_WRITE - ошибка ISeqOutStream (SZ_ERROR_READ) - ошибки ISeqInStream (SZ_ERROR_PROGRESS) - ошибки ICompressProgress SZ_ERROR_THREAD - ошибка в многопоточных function MY_SRes_HRESULT_FROM_WRes(WRes_error) - ошибка в многопоточной function

  </details>

  Источник: [Xz.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L504) · [Xz.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Xz.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_299ee1d125f40022).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\decompress`](../../docs/core_catalog/bindings/archive.lm2#L15636)

  `compressedSize` : должен иметь размер _exact_ некоторого количества сжатых и/или пропускаемых frame. С помощью этого method можно одновременно распаковать несколько сжатых frame. Результатом будет объединение всех распакованных frame подряд. `dstCapacity` — это верхняя граница originalSize для регенерации. Распакованный размер первого frame можно извлечь с помощью ZSTD_getFrameContentSize(). Если максимальная верхняя граница неизвестна, лучше использовать потоковый режим для распаковки данных.

  **Результат:** : количество byte, распакованных в `dst` (<= `dstCapacity`),
   или в errorCode в случае неудачи (что можно проверить с помощью ZSTD_isError()).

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

  Укажите исходные файлы. Примерам `dictionary_*` также нужен файл словаря. Лицензия примера — BSD-3-Clause.

  **Форма вызова [`ZSTD_decompress`](../../docs/core_catalog/bindings/archive.lm2#L15636):**

  ```lm2
  archive\zstd\decompress(input_dst input_dstCapacity input_src input_compressedSize)
  ```

  **Реализация C:** [zstd.c:44373](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44373)

  Источник: [zstd.h:164](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L164) · [zstd.h:173](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_ad16ae631e328c4a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decompress](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L173)

- [`archive\decompressBlock`](../../docs/core_catalog/bindings/help/archives_zstd.md#method-capi_bf8b1a4f34d984b4)

  **Форма вызова `ZSTD_decompressBlock`:** Не удалось разрешить извлечённое исходное объявление; Результат: для type C необходимо определить соответствующее объявление

  **Реализация C:** [zstd.c:47985](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-47985)

  Источник: [zstd.h:3287](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3287)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_bf8b1a4f34d984b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decompressBlock](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L3287)

- [`archive\decompressDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15230)

  То же, что и ZSTD_decompress(), требует выделенного ZSTD_DCtx. Совместим с липкими parameter (см. ниже). Сначала сбрасывается сеанс потоковой передачи @dctx, как и в случае с ZSTD_DCtx_reset(dctx, ZSTD_reset_session_only). См. ZSTD_DCtx_refPrefix(), чтобы узнать о влиянии на ссылочный префикс.

  **Форма вызова [`ZSTD_decompressDCtx`](../../docs/core_catalog/bindings/archive.lm2#L15230):**

  ```lm2
  archive\zstd\decompressDCtx(input_dctx input_dst input_dstCapacity input_src input_srcSize)
  ```

  **Реализация C:** [zstd.c:44358](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Farchives%2Fgenerated%2Fzstd.c&lang=ru#line-44358)

  Источник: [zstd.h:329](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L329) · [zstd.h:337](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L337)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_bfaccc708e5dbecf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decompressDCtx](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L337)

- [`archive\decompressionMargin`](../../docs/core_catalog/bindings/archive.lm2#L14254)

  Zstd поддерживает декомпрессию на месте, при которой входной и output buffer перекрываются. В этом случае размер output buffer должен быть не менее (Margin + Output_Size) byte, а input buffer должен находиться в конце output buffer.

  **Результат:** Запас декомпрессии или ошибка, которую можно проверить с помощью ZSTD_isError().

  **Форма вызова [`ZSTD_decompressionMargin`](../../docs/core_catalog/bindings/archive.lm2#L14254):**

  ```lm2
  archive\zstd\decompressionMargin(input_src input_srcSize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  _______________________ output buffer ________________________
  |                                                              |
  |                                        ____ input buffer ____|
  |                                       |                      |
  v v v
  |---------------------------------------|-----------|----------|
  ^ ^ ^
  |___________________ Output_Size ___________________|_ Маржа _|

  примечание: см. также ZSTD_DECOMPRESSION_MARGIN().
  Примечание. Это применимо только к однопроходной декомпрессии с помощью ZSTD_decompress() или ZSTD_decompressDCtx().
  Примечание. Эта function поддерживает многокадровый ввод.

  </details>

  Источник: [zstd.h:1605](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1605) · [zstd.h:1628](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1628)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_zstd.ru.md#method-capi_e6c5d428dab7e149).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Zstandard](https://ru.wikipedia.org/wiki/Zstandard) · [Репозиторий: zstd: ZSTD_decompressionMargin](https://github.com/facebook/zstd/blob/916e8e70b33317d469a41ee837e47317807815c8/lib/zstd.h#L1628)

- [`archive\inflateBack`](../../docs/core_catalog/bindings/archive.lm2#L12773)

  strm предоставляет function распределения memory и оконный buffer при вводе, а также предоставляет информацию о неиспользуемом вводе при возврате. Для возврата Z_DATA_ERROR strm также выдаст сообщение об ошибке.

  **Форма вызова [`inflateBack`](../../docs/core_catalog/bindings/archive.lm2#L12773):**

  ```lm2
  archive\zlib\inflateBack(input_strm input_in input_in_desc input_out input_out_desc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  in() и out() — это function ввода и вывода обратного вызова.  Когда inflateBack() требуется дополнительная информация, она вызывает function in().  Когда inflateBack() заполняет окно выводом или когда он завершает работу с данными в окне, он вызывает out() для записи данных.  Приложение не должно изменять предоставленные входные данные до тех пор, пока in() не будет вызвана снова или inflateBack() не вернется.  Приложение не должно изменять buffer окна/вывода до тех пор, пока inflateBack() не вернет результат.

  in() и out() вызываются с parameter descriptor, предоставленным в вызове inflateBack().  Этот parameter может представлять собой structure, предоставляющую информацию, необходимую для чтения или записи, а также накопленную информацию на входе и выходе, такую ​​как итоговые и контрольные значения.

  in() должен возвращать ноль в случае неудачи.  out() должен возвращать ненулевое значение в случае ошибки.  Если in() или out() завершаются неудачно, inflateBack() возвращает Z_BUF_ERROR.  strm->next_in можно проверить на наличие Z_NULL, чтобы увидеть, был ли именно in() или out() причиной ошибки.  В противном случае inflateBack() возвращает Z_STREAM_END в случае успеха, Z_DATA_ERROR в случае ошибки format дефлирования или Z_MEM_ERROR, если не удалось выделить memory для состояния.
  inflateBack() также может возвращать Z_STREAM_ERROR, если входные parameter неверны, т. е. strm равен Z_NULL или состояние не было инициализировано.

  </details>

  **Реализация C:** [infback.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finfback.c&lang=ru#line-191)

  Источник: [infback.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/infback.c#L164) · [zlib.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1142)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_57021f75b7730042).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateGetHeader`](../../docs/core_catalog/bindings/archive.lm2#L12753)

  Эта function возвращает два значения: одно в младших bit 16 return value, а другое в оставшихся старших bit, полученных путем сдвига return value вниз по bit 16. Если верхнее значение — -1, а нижнее — ноль, то inflate() в данный момент декодирует информацию за пределами блока. Если верхнее значение равно -1, а нижнее значение не равно нулю, то inflate находится в середине сохраненного блока, при этом нижнее значение равно количеству byte из входных данных, оставшихся для копирования.

  **Форма вызова [`inflateGetHeader`](../../docs/core_catalog/bindings/archive.lm2#L12753):**

  ```lm2
  archive\zlib\inflateGetHeader(input_strm input_head)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает два значения: одно в младших bit 16 return value, а другое в оставшихся старших bit, полученных путем сдвига return value вниз по bit 16. Если верхнее значение — -1, а нижнее — ноль, то inflate() в данный момент декодирует информацию за пределами блока. Если верхнее значение равно -1, а нижнее значение не равно нулю, то inflate находится в середине сохраненного блока, при этом нижнее значение равно количеству byte из входных данных, оставшихся для копирования.

  Если верхнее значение не -1, то это количество bit назад от текущей позиции bit на входе кода (литерала или пары длина/расстояние), обрабатываемого в данный момент. В этом случае нижнее значение — это количество byte, уже отправленных для этого кода.

  Код обрабатывается, если inflate ожидает дополнительных входных данных для завершения декодирования кода или если он завершил декодирование, но ожидает большего выходного пространства для записи литерала или сопоставления данных.

  inflateMark() используется для обозначения мест во входных данных для произвольного доступа, которые могут находиться в битовых позициях, а также для обозначения тех случаев, когда выходные данные кода могут пересекать границы блоков произвольного доступа.  Текущее местоположение во input stream можно определить из avail_in и data_type, как указано в описании parameter сброса Z_BLOCK для инфляции.

  inflateMark возвращает значение, указанное выше, или -65536, если предоставленное состояние исходного stream было противоречивым.

  </details>

  **Реализация C:** [inflate.c:1229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1229)

  Источник: [zlib.h:1046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1046) · [zlib.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1073)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_05da648a2748092c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateMark`](../../docs/core_catalog/bindings/archive.lm2#L13424)

  Эта function вставляет bit во input stream инфляции. Цель состоит в том, чтобы использовать inflatePrime(), чтобы начать раздувание с битовой позиции в середине byte. Предоставленные bit будут использоваться до использования любых byte из next_in.

  **Форма вызова [`inflateMark`](../../docs/core_catalog/bindings/archive.lm2#L13424):**

  ```lm2
  archive\zlib\inflateMark(input_strm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вставляет bit во input stream инфляции. Цель состоит в том, чтобы использовать inflatePrime(), чтобы начать раздувание с битовой позиции в середине byte. Предоставленные bit будут использоваться до использования любых byte из next_in.

  Эту function следует использовать с необработанным выполнением инфляции перед первым вызовом function inflate(), после inflateInit2() или inflateReset(). Его также можно использовать после того, как возврат inflate() указывает на конец блока или заголовка deflate при использовании Z_BLOCK. bit должны быть меньше или равны 16, и что многие из младших bit значения будут вставлены во входные данные. Остальные bit значения могут быть ненулевыми и будут игнорироваться.

  Если значение bit отрицательное, то битовый buffer input stream очищается.  Затем inflatePrime() можно вызвать снова, чтобы поместить bit в buffer.  Это используется для очистки оставшихся bit после подачи описания блока перед подачей расширенных кодов.

  inflatePrime возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние исходного stream было противоречивым или если bit выходят за пределы диапазона. Если inflate находился в середине обработки заголовка, концевика или длины сохраненного блока, то в битовом buffer может быть только восемь bit. В этом случае bit > 8 считаются выходящими за пределы диапазона.

  Однако при использовании, как описано выше, в buffer всегда будут доступны bit 16 для вставки. Как отмечено в документации выше, inflate записывает количество bit в битовом buffer при возврате в data_type. 32 minus, то есть количество bit, доступных для вставки.  inflatePrime не обновляет data_type новым количеством bit в buffer.

  </details>

  **Реализация C:** [inflate.c:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1427)

  Источник: [zlib.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1017) · [zlib.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1045)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_b68b4064ff145a96).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateSync`](../../docs/core_catalog/bindings/archive.lm2#L13411)

  Возвращает скользящий словарь, поддерживаемый функцией инфляции. dictLength установлено на количество byte в словаре, и это количество byte копируется в словарь. словарь должен иметь достаточно места, где byte 32768 всегда достаточно. Если inflateGetDictionary() вызывается со словарем, равным Z_NULL, то возвращается только длина словаря и ничего не копируется. Аналогично, если dictLength равен Z_NULL, то он не установлен.

  **Форма вызова [`inflateSync`](../../docs/core_catalog/bindings/archive.lm2#L13411):**

  ```lm2
  archive\zlib\inflateSync(input_strm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  inflateGetDictionary возвращает Z_OK в случае успеха или Z_STREAM_ERROR, если состояние stream противоречиво.

  </details>

  **Реализация C:** [inflate.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1274)

  Источник: [zlib.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L940) · [zlib.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L952)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_ee375976dbb4d324).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateSyncPoint`](../../docs/core_catalog/bindings/archive.lm2#L13329)

  Возвращает true, если function inflate в данный момент находится в конце блока, сгенерированного Z_SYNC_FLUSH или Z_FULL_FLUSH. Эта function используется одной реализацией PPP для обеспечения дополнительной проверки безопасности. PPP использует Z_SYNC_FLUSH, но удаляет byte длины результирующего пустого сохраненного блока. При распаковке PPP проверяет, что в конце входного packet inflate ожидает byte этой длины.

  **Форма вызова [`inflateSyncPoint`](../../docs/core_catalog/bindings/archive.lm2#L13329):**

  ```lm2
  archive\zlib\inflateSyncPoint(input_arg1)
  ```

  **Реализация C:** [inflate.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1338)

  Источник: [inflate.c:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1330) · [zlib.h:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2045)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_3278cf11cf1a5cda).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateUndermine`](../../docs/core_catalog/bindings/archive.lm2#L12785)

  **Форма вызова [`inflateUndermine`](../../docs/core_catalog/bindings/archive.lm2#L12785):**

  ```lm2
  archive\zlib\inflateUndermine(input_arg1 input_arg2)
  ```

  **Реализация C:** [inflate.c:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1396)

  Источник: [zlib.h:2047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2047) · [inflate.c:1396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1396)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_9bb0967a4b8064e8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflateValidate`](../../docs/core_catalog/bindings/archive.lm2#L12791)

  **Форма вызова [`inflateValidate`](../../docs/core_catalog/bindings/archive.lm2#L12791):**

  ```lm2
  archive\zlib\inflateValidate(input_arg1 input_arg2)
  ```

  **Реализация C:** [inflate.c:1411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-1411)

  Источник: [zlib.h:2048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2048) · [inflate.c:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L1411)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_473ff69ba9e1e63f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\inflate`](../../docs/core_catalog/bindings/archive.lm2#L8703)

  **Форма вызова [`inflate`](../../docs/core_catalog/bindings/archive.lm2#L8703):**

  ```lm2
  archive\miniz\inflate(input_pStream input_flush)
  ```

  **Реализация в заголовке:** [miniz.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-557)

  Источник: [miniz.h:557](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L557) · [miniz.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/miniz/miniz.h#L557)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_cd94906b923cea9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: inflate](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L557)

- [`archive\mz_inflate`](../../docs/core_catalog/bindings/archive.lm2#L8726)

  с большим количеством входных данных или с большим количеством места в output buffer (кроме случаев использования декомпрессии однократного вызова, описанной выше).

  **Форма вызова [`mz_inflate`](../../docs/core_catalog/bindings/archive.lm2#L8726):**

  ```lm2
  archive\miniz\mz_inflate(input_pStream input_flush)
  ```

  **Реализация C:** [miniz.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-438)

  Источник: [miniz.h:435](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L435) · [miniz.h:436](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L436)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_0a7f37cc739377f8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_inflate](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L436)

- [`archive\tinfl_decompress`](../../docs/core_catalog/bindings/archive.lm2#L9828)

  Это универсальный API, т. е. его можно использовать в качестве строительного блока для создания любого желаемого более высокого уровня декомпрессии API. В предельном случае его можно вызывать один раз для каждого ввода или вывода byte.

  **Форма вызова [`tinfl_decompress`](../../docs/core_catalog/bindings/archive.lm2#L9828):**

  ```lm2
  archive\miniz\tinfl_decompress(input_r input_pIn_buf_next input_pIn_buf_size input_pOut_buf_start input_pOut_buf_next input_pOut_buf_size input_decomp_flags)
  ```

  **Реализация C:** [miniz_tinfl.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-187)

  Источник: [miniz_tinfl.h:103](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L103) · [miniz_tinfl.h:104](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_226335b40e2a1184).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)

- [`archive\tinfl_decompress_mem_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L8610)

  **Форма вызова [`tinfl_decompress_mem_to_callback`](../../docs/core_catalog/bindings/archive.lm2#L8610):**

  ```lm2
  archive\miniz\tinfl_decompress_mem_to_callback(input_pIn_buf input_pIn_buf_size input_pPut_buf_func input_pPut_buf_user input_flags)
  ```

  **Реализация C:** [miniz_tinfl.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-729)

  Источник: [miniz_tinfl.h:42](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_b0f0f190f13e9c21).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)

- [`archive\tinfl_decompress_mem_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8658)

  Вызывающий должен вызвать mz_free() для возвращенного блока, когда он больше не нужен.

  **Форма вызова [`tinfl_decompress_mem_to_heap`](../../docs/core_catalog/bindings/archive.lm2#L8658):**

  ```lm2
  archive\miniz\tinfl_decompress_mem_to_heap(input_pSrc_buf input_src_buf_len input_pOut_len input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательные function более высокого уровня.

  </details>

  **Реализация C:** [miniz_tinfl.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-682)

  Источник: [miniz_tinfl.c:681](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.c#L681) · [miniz_tinfl.h:31](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_09ce39c7fe43d743).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)

- [`archive\tinfl_decompress_mem_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L8907)

  Возвращает TINFL_DECOMPRESS_MEM_TO_MEM_FAILED в случае неудачи или количество byte, записанных в случае успеха.

  **Форма вызова [`tinfl_decompress_mem_to_mem`](../../docs/core_catalog/bindings/archive.lm2#L8907):**

  ```lm2
  archive\miniz\tinfl_decompress_mem_to_mem(input_pOut_buf input_out_buf_len input_pSrc_buf input_src_buf_len input_flags)
  ```

  **Реализация C:** [miniz_tinfl.c:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tinfl.c&lang=ru#line-720)

  Источник: [miniz_tinfl.h:35](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L35) · [miniz_tinfl.h:37](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tinfl.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_5dc36e2519671f9d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz](https://github.com/richgel999/miniz)

- [`archive\zlib\inflate`](../../docs/core_catalog/bindings/archive.lm2#L12825)

  ZEXTERN int ZEXPORT inflateInit(z_streamp стрм);

  **Результат:** case STATEw:
  while (want < need) {
  NEEDBITS(n);
  keep[want++] = BITS(n);
  DROPBITS(n);
  }
  state = STATEx;
  case STATEx:

  Как показано выше, если следующее состояние также является следующим случаем, то break опускается.

  Состояние также может вернуться, если для завершения этого состояния недостаточно свободного места.  Эти состояния копируют сохраненные данные, записывают буквальный byte и копируют соответствующую string.

  При возврате "goto inf_leave" используется для обновления общих счетчиков.
  обновите проверочное значение и определите, был ли достигнут какой-либо прогресс во время этого вызова inflate(), чтобы вернуть правильный код возврата.
  Прогресс определяется как изменение в strm->avail_in или strm->avail_out.
  Когда окно существует, goto inf_leave обновляет его последним записанным output.  Если goto inf_leave происходит в середине распаковки и в данный момент окна нет, goto inf_leave создаст его и скопирует
  вывод в окно для следующего вызова inflate().

  В этой реализации parameter flush функции inflate() влияет только на код возврата (согласно zlib.h).  inflate() всегда записывает в strm->next_out как можно больше данных, учитывая доступное пространство и предоставленные входные данные — эффект описан в zlib.h файла Z_SYNC_FLUSH. Кроме того, функция inflate() всегда откладывает выделение и копирование в скользящее окно до тех пор, пока это не станет необходимым.
  обеспечивает эффект, описанный в zlib.h для Z_FINISH, когда доступен весь input stream.

  Таким образом, единственное, что на самом деле делает parameter flush:
  если для flush установлено значение Z_FINISH, функция inflate() не может вернуть Z_OK. Вместо этого он вернет Z_BUF_ERROR, если он не достиг конца stream.

  **Форма вызова [`inflate`](../../docs/core_catalog/bindings/archive.lm2#L12825):**

  ```lm2
  archive\zlib\inflate(input_strm input_flush)
  ```

  <a id="worked-capi_a554bff72fc1c357"></a>
  **Пример на LMX · `inflate`**

  Сверим ответ `inflate` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed archive\zlib\inflate(strm flush)
  int: matches observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализирует состояние внутреннего stream для распаковки.  field next_in, avail_in, zalloc, zfree и opaque должны быть предварительно инициализированы вызывающей стороной.  В текущей версии inflate предоставленный ввод не читается и не используется.  Выделение скользящего окна будет отложено до первого вызова inflate (если распаковка не завершится при первом вызове).  Если для zalloc и zfree установлено значение Z_NULL, inflateInit , они обновляются для использования function распределения по умолчанию.  total_in, total_out, adler и msg инициализируются.

  inflateInit возвращает Z_OK в случае успеха, Z_MEM_ERROR, если недостаточно memory, Z_VERSION_ERROR, если версия библиотеки zlib несовместима с версией, предполагаемой вызывающей стороной, или Z_STREAM_ERROR, если parameter недопустимы, например null pointer на structure.  msg имеет значение null, если нет сообщения об ошибке.  inflateInit не выполняет распаковку.
  Фактическая декомпрессия будет выполняться function inflate().  Таким образом, next_in, avail_in,
  next_out,  и avail_out не используются и не изменяются.  Текущая реализация inflateInit() не обрабатывает никакой информации заголовка — она откладывается до вызова inflate().

  inflate() использует конечный автомат для обработки как можно большего количества входных данных и генерации как можно большего количества выходных данных перед возвратом.  Конечный автомат структурирован примерно следующим образом:

  for (;;) switch (state) {
  ...
  case STATEn:
  if (not enough input data or output space to make progress)
  return;
  ... make progress ...
  state = STATEm;
  break;
  ...
  }

  поэтому, когда inflate() вызывается снова, тот же случай предпринимается снова, и если соответствующие ресурсы предоставлены, машина переходит в следующее состояние.  Макрос NEEDBITS() обычно используется для того, чтобы состояние оценивало, может ли оно продолжать работу или должно вернуться.  NEEDBITS() возвращает результат, если запрошенные bit недоступны.  Типичное использование макроса BITS
  это:

  NEEDBITS(n);
  ... do something with BITS(n) ...
  DROPBITS(n);

  где NEEDBITS(n) либо возвращается из function inflate(), если входных данных недостаточно для загрузки n bit в аккумулятор, либо продолжается.  BITS(n) возвращает младшие n bit аккумулятора.  По завершении DROPBITS(n) удаляет младшие n bit из аккумулятора.  INITBITS() очищает аккумулятор и устанавливает количество доступных bit в ноль.  BYTEBITS() отбрасывает ровно столько bit, сколько нужно, чтобы аккумулятор оказался на границе byte.  После BYTEBITS() и NEEDBITS(8),  BITS(8)  вернет следующий byte в stream.

  NEEDBITS(n) использует PULLBYTE() для получения доступного входного byte или для возврата, если доступного ввода нет.  При декодировании кодов переменной длины PULLBYTE() напрямую используется для того, чтобы получить ровно столько byte, сколько необходимо для декодирования следующего кода, и не более того.

  Некоторые состояния зацикливаются до тех пор, пока не получат достаточно входных данных, гарантируя, что сохраняется достаточно информации о состоянии, чтобы продолжить цикл с того места, где он остановился, если NEEDBITS() вернется в цикл.  Например, в случае NEEDBITS() want, need и keep должны быть частью сохраненного состояния.

  </details>

  **Реализация C:** [inflate.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Finflate.c&lang=ru#line-482)

  Источник: [inflate.c:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/inflate.c#L400) · [zlib.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a554bff72fc1c357).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\LzmaUncompress`](../../docs/core_catalog/bindings/archive.lm2#L6589)

  LzmaUncompress -------------- In: dest - buffer выходных данных destLen - размер buffer выходных данных src - входные данные srcLen - размер входных данных Out: destLen - размер обработанных выходных данных srcLen - размер обработанных входных данных

  **Результат:** SZ_OK                - OK
  SZ_ERROR_DATA        - Ошибка данных SZ_ERROR_MEM — ошибка memory allocation SZ_ERROR_UNSUPPORTED — неподдерживаемые свойства SZ_ERROR_INPUT_EOF — требуется больше byte во input buffer (src)

  **Форма вызова [`LzmaUncompress`](../../docs/core_catalog/bindings/archive.lm2#L6589):**

  ```lm2
  archive\lzma_sdk\LzmaUncompress(input_dest input_destLen input_src input_srcLen input_props input_propsSize)
  ```

  Источник: [LzmaLib.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L114) · [LzmaLib.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/LzmaLib.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_2c17b07ecf284df4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
