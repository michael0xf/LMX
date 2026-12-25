# Контрольные суммы

Контрольные суммы — библиотеки LZMA SDK, miniz, xxHash, zip и zlib.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| zip | [Справка](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L277) | Создание, чтение и дополнение ZIP-архивов через дескриптор архива и явно открытую текущую запись. |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L3150) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_zlib.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L11899) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| xxHash | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L965) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/archive.lm2#L8258) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |

<a id="purpose-checksums"></a>
## Контрольные суммы

Однократная функция считает сумму всего буфера. Потоковые варианты обновляют состояние по частям; начальное значение и завершающее преобразование зависят от алгоритма. CRC, Adler, xxHash и SHA используют разные состояния и результаты.

### CRC и объединение контрольных сумм

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size`, `buf`, `ptr`, `len`, `buf_len` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `crc`, `crc1`, `crc2`, `op` | Предыдущая сумма при продолжении расчёта; для combine передают суммы двух частей и длину второй части, чтобы получить сумму их конкатенации. |
| `arg1`, `arg2`, `arg3` | В безымянных объявлениях zlib позиции crc32_combine/adler32_combine означают сумму первой части, сумму второй и длину второй части; в crc32/adler32 — начальную сумму, буфер и его длину. |

- [`archive.CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L6539)

  **Форма вызова [`CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L6539):**

  ```lm2
  archive.lzma_sdk\CPU_IsSupported_CRC32()
  ```

  **Реализация C — варианты исходников:** [CpuArch.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-787) · [CpuArch.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-825)

  Источник: [CpuArch.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-695) · [LMX adapter: archive.lm2:6506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6506)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_95ae6796c331c2a8).

  <a id="reading-method-capi_95ae6796c331c2a8"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6624)

  внешний UInt64 g_Crc64Table[];

  **Форма вызова [`Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6624):**

  ```lm2
  archive.lzma_sdk\Crc64GenerateTable()
  ```

  Источник: [XzCrc64.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzCrc64.h&lang=ru#line-13) · [LMX adapter: archive.lm2:6618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6618) · [XzCrc64.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzCrc64.h&lang=ru#line-15) · [LMX adapter: archive.lm2:6618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6618)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bdf8aa0eb25c6746).

  <a id="reading-method-capi_bdf8aa0eb25c6746"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L4769)

  #define CRC64_UPDATE_BYTE(crc, b) (g_Crc64Table[((crc) ^ (b)) & 0xFF] ^ ((crc) >> 8))

  **Форма вызова [`Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L4769):**

  ```lm2
  archive.lzma_sdk\Crc64Update(input_crc input_data input_size)
  ```

  Источник: [XzCrc64.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzCrc64.h&lang=ru#line-19) · [LMX adapter: archive.lm2:4759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4759) · [XzCrc64.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FXzCrc64.h&lang=ru#line-21) · [LMX adapter: archive.lm2:4759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4759)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d653177390a6a770).

  <a id="reading-method-capi_d653177390a6a770"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L4808)

  **Форма вызова [`CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L4808):**

  ```lm2
  archive.lzma_sdk\CrcCalc(input_data input_size)
  ```

  **Реализация C:** [7zCrc.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=ru#line-298)

  Источник: [7zCrc.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=ru#line-21) · [LMX adapter: archive.lm2:4801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4801)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bbee104113a18a45).

  <a id="reading-method-capi_bbee104113a18a45"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6665)

  Вызовите CrcGenerateTable один раз перед другими function CRC.

  **Форма вызова [`CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6665):**

  ```lm2
  archive.lzma_sdk\CrcGenerateTable()
  ```

  <a id="worked-capi_191acfa161c0b61d"></a>
  **Пример на LMX · `CrcGenerateTable`**

  Посчитаем вызовы `CrcGenerateTable` при обработке очередного элемента.

  ```lm2
  if: hasItem
      archive.lzma_sdk\CrcGenerateTable()
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [7zCrc.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=ru#line-308)

  Источник: [7zCrc.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=ru#line-13) · [LMX adapter: archive.lm2:6659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6659) · [7zCrc.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=ru#line-14) · [LMX adapter: archive.lm2:6659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6659)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_191acfa161c0b61d).

  <a id="reading-method-capi_191acfa161c0b61d"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L4728)

  **Форма вызова [`CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L4728):**

  ```lm2
  archive.lzma_sdk\CrcUpdate(input_crc input_data input_size)
  ```

  Источник: [7zCrc.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=ru#line-20) · [LMX adapter: archive.lm2:4719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-4719)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ab260654a8551074).

  <a id="reading-method-capi_ab260654a8551074"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12523)

  **Форма вызова [`crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12523):**

  ```lm2
  archive.zlib\crc32_combine(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [crc32.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-981)

  Источник: [zlib.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2031) · [LMX adapter: archive.lm2:12508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12508) · [crc32.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-981)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_1ed8b56517cc7169).

  <a id="reading-method-capi_1ed8b56517cc7169"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

  <a id="scenario-zlib-combine-checksums"></a>
  **Собрать контрольную сумму из двух блоков**

  Части «1234» и «56789» могли быть прочитаны независимо. Рассчитаем CRC-32 каждой части и объединим их, указав длину второй части.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  # Adapter: ../bindings/archive.lm2; reference: ../bindings/help/base_zlib.md.
  ZlibCombineChecksums:
      return: int
      run:
          []uchar:
              first := [49 50 51 52]
              second := [53 54 55 56 57]
              whole := [49 50 51 52 53 54 55 56 57]
          archive.zlib\uLong:
              left := archive.zlib\crc32(0 @first[0] 4)
              right := archive.zlib\crc32(0 @second[0] 5)
              combined := archive.crc32_combine(left right 5)
          if: combined != archive.zlib\crc32(0 @whole[0] 9) || combined != 0xcbf43926
              return: 1
          if: archive.crc32_combine(left right 4) = combined
              return: 1
          standard.puts("zlib-combine-checksums: ok")
          return: 0
  ```

  Результат совпадает с CRC-32 целой строки «123456789»: 0xCBF43926. Для объединения не требуется повторно читать сами данные.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzlib-combine-checksums.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzlib-combine-checksums.lm3&lang=ru&ref=main#line-1)

- [`archive.crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12503)

  **Форма вызова [`crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12503):**

  ```lm2
  archive.zlib\crc32_combine64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [crc32.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-976)

  Источник: [zlib.h:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1994) · [LMX adapter: archive.lm2:12488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12488) · [crc32.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-976)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a41f845b98b94ab5).

  <a id="reading-method-capi_a41f845b98b94ab5"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L13019)

  **Форма вызова [`crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L13019):**

  ```lm2
  archive.zlib\crc32_combine_gen(input_arg1)
  ```

  **Реализация C:** [crc32.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-964)

  Источник: [zlib.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2032) · [LMX adapter: archive.lm2:13014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13014) · [crc32.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-964)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_1edb3d5c722d3869).

  <a id="reading-method-capi_1edb3d5c722d3869"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L13009)

  **Форма вызова [`crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L13009):**

  ```lm2
  archive.zlib\crc32_combine_gen64(input_arg1)
  ```

  **Реализация C:** [crc32.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-954)

  Источник: [zlib.h:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1995) · [LMX adapter: archive.lm2:13004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-13004) · [crc32.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-954)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_593e8de0636544ff).

  <a id="reading-method-capi_593e8de0636544ff"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L12986)

  ZEXTERN uLong ZEXPORT crc32_combine_gen(z_off_t len2);

  **Форма вызова [`crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L12986):**

  ```lm2
  archive.zlib\crc32_combine_op(input_crc1 input_crc2 input_op)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает operator, соответствующий длине len2, который будет использоваться с crc32_combine_op(). len2 должно быть неотрицательным, иначе возвращается ноль.

  </details>

  **Реализация C:** [crc32.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-969)

  Источник: [zlib.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1893) · [LMX adapter: archive.lm2:12978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12978) · [zlib.h:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1900) · [LMX adapter: archive.lm2:12978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12978)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_b5abdd00091862fc).

  <a id="reading-method-capi_b5abdd00091862fc"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L12483)

  Обновите работающий CRC-32  с помощью byte buf[0..len-1] и верните обновленное значение CRC-32. A CRC-32 , которое находится в диапазоне 32-битного integer без знака. Если buf равен Z_NULL, эта function возвращает необходимое начальное значение crc. Предварительное и постобусловливание (дополнение до единицы) выполняется внутри этой function, поэтому приложение не должно выполнять его.

  **Форма вызова [`crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L12483):**

  ```lm2
  archive.zlib\crc32_z(input_crc input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример использования:

  uLong crc = crc32(0L, Z_NULL, 0);

  while (read_buffer(buffer, length) != EOF) {
  crc = crc32(crc, buffer, length);
  }
  if (crc != original_crc) error();

  </details>

  **Реализация C — варианты исходников:** [crc32.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-508) · [crc32.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-626)

  Источник: [zlib.h:1859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1859) · [LMX adapter: archive.lm2:12469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12469) · [zlib.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1876) · [LMX adapter: archive.lm2:12469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12469)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_b0e53a585b0dc546).

  <a id="reading-method-capi_b0e53a585b0dc546"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L12964)

  ===================================================================== Эта function может использоваться ассемблерными версиями crc32() и для принудительной генерации таблиц CRC в многопоточном приложении.

  **Форма вызова [`get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L12964):**

  ```lm2
  archive.zlib\get_crc_table()
  ```

  **Реализация C:** [crc32.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-482)

  Источник: [crc32.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-478) · [zlib.h:2046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2046) · [LMX adapter: archive.lm2:12957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12957)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_556216ec025c953e).

  <a id="reading-method-capi_556216ec025c953e"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.crc32`](../../docs/core_catalog/bindings/archive.lm2#L8723)

  **Форма вызова [`crc32`](../../docs/core_catalog/bindings/archive.lm2#L8723):**

  ```lm2
  archive.miniz\crc32(input_crc input_ptr input_buf_len)
  ```

  **Реализация в заголовке:** [miniz.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-578) · [LMX adapter: archive.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8713)

  Источник: [miniz.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-578) · [LMX adapter: archive.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8713)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d0506acf5bd86049).

  <a id="reading-method-capi_d0506acf5bd86049"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L8732)

  mz_crc32() возвращает исходное значение CRC-32 , которое будет использоваться при вызове с ptr==NULL.

  **Форма вызова [`mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L8732):**

  ```lm2
  archive.miniz\mz_crc32(input_crc input_ptr input_buf_len)
  ```

  **Реализация C — варианты исходников:** [miniz.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-70) · [miniz.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-95)

  Источник: [miniz.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-253) · [LMX adapter: archive.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8713) · [miniz.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-254) · [LMX adapter: archive.lm2:8713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8713)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_21c948acc80dbbdd).

  <a id="reading-method-capi_21c948acc80dbbdd"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L7532)

  **Форма вызова [`z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L7532):**

  ```lm2
  archive.lzma_sdk\z7_GetFunc_CrcUpdate(input_algo)
  ```

  **Реализация C:** [7zCrc.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=ru#line-377)

  Источник: [7zCrc.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.h&lang=ru#line-24) · [LMX adapter: archive.lm2:7526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7526)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a7286ebdd682fea0).

  <a id="reading-method-capi_a7286ebdd682fea0"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L788)

  Возвращает контрольную сумму CRC-32  текущей записи zip.

  **Результат:** контрольная сумма CRC-32 .

  **Фрагмент исходного примера:**

  ```c
    continue;
  }

  unsigned long long uncomp = zip_entry_size(zip);
  unsigned long long comp = zip_entry_comp_size(zip);
  unsigned int crc = zip_entry_crc32(zip);
  int isdir = zip_entry_isdir(zip);

  size_human(uncomp, sbuf, sizeof(sbuf));
  printf(" %11s", sbuf);
  size_human(comp, sbuf, sizeof(sbuf));
  printf(" %11s", sbuf);
  printf(" %08x", crc);
  ```

  Имена файлов, архив и режим работы задаются в аргументах команды. Лицензия примера — MIT; bundled miniz retains MIT and Unlicense notices.

  **Форма вызова [`zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L788):**

  ```lm2
  archive.kuba_zip\zip_entry_crc32(input_zip)
  ```

  **Реализация C:** [zip.c:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2393)

  Источник: [zip.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-362) · [LMX adapter: archive.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-781) · [zip.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.h&lang=ru#line-369) · [LMX adapter: archive.lm2:781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-781)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_f38e3feb24123668).

  <a id="reading-method-capi_f38e3feb24123668"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.zlib\crc32`](../../docs/core_catalog/bindings/archive.lm2#L12447)

  ZEXTERN uLong ZEXPORT adler32_combine(uLong adler1, uLong adler2, z_off_t len2);

  **Форма вызова [`crc32`](../../docs/core_catalog/bindings/archive.lm2#L12447):**

  ```lm2
  archive.zlib\crc32(input_crc input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Объедините две контрольные суммы Adler-32 в одну.  Для двух последовательностей byte seq1 и seq2 длиной len1 и len2 были рассчитаны контрольные суммы Adler-32 для каждой, adler1 и adler2.  adler32_combine() возвращает объединенную контрольную сумму Adler-32 последовательностей seq1 и seq2, требуя только adler1, adler2 и len2.  Обратите внимание, что type z_off_t (например, off_t) представляет собой integer со знаком.  Если len2 отрицательное значение, результат не имеет смысла или полезности.

  </details>

  **Реализация C:** [crc32.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-946)

  Источник: [zlib.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1846) · [LMX adapter: archive.lm2:12436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12436) · [zlib.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1858) · [LMX adapter: archive.lm2:12436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12436)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_339deaaf0dc42c50).

  <a id="reading-method-capi_339deaaf0dc42c50"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

<a id="example-capi_bbee104113a18a45"></a>
#### Пример на LMX · `CrcCalc`

Перед первым расчётом CRC-32 вызовем `CrcGenerateTable` для подготовки таблицы. В буфере `digits` лежат девять байтов ASCII `123456789`.

```lm2
BlockChecksum:
    const: digits :@
    return: archive.lzma_sdk\UInt32_Z7_FASTCALL
    run:
        byteCount :size_t 9
        return: archive.lzma_sdk\CrcCalc(digits byteCount)
```

Контрольная сумма равна `0xCBF43926`. Если захватить завершающий нулевой байт, изменится и сумма.

[`CrcCalc`](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bbee104113a18a45) · [Исходные данные](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2#L54) · [Проверка вызова](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2#L68)

**Практические примеры**

- [Подготовить отсчёты дельта-фильтром](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#scenario-more_data_lzma_delta)

<a id="example-capi_21c948acc80dbbdd"></a>
#### Пример на LMX · `mz_crc32`

Проверим CRC-32 перед упаковкой девяти байтов ASCII `123456789`. Начальное значение для новой последовательности равно нулю.

```lm2
ZipChecksum:
    const: bytes :@uchar
    return: archive.miniz\mz_ulong
    run:
        initial :archive.miniz\mz_ulong 0
        count :size_t 9
        return: archive.miniz\mz_crc32(initial bytes count)
```

Контрольная сумма равна 3421780262. Включение завершающего нуля изменило бы объём входных данных.

[`mz_crc32`](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_21c948acc80dbbdd) · [Исходные данные](../../docs/core_catalog/bindings/systems_miniz.help.lm2#L57) · [Проверка вызова](../../docs/core_catalog/bindings/systems_miniz.help.lm2#L72)

**Практические примеры**

- [Записать и прочитать именованную запись ZIP в памяти](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#scenario-miniz-memory-zip)
- [Сжать поток DEFLATE без контейнера](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#scenario-miniz-raw-deflate)

### Adler-32

| Аргументы | Назначение и использование |
| --- | --- |
| `buf`, `ptr`, `len`, `buf_len` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `adler` | Предыдущая сумма при продолжении расчёта; для combine передают суммы двух частей и длину второй части, чтобы получить сумму их конкатенации. |
| `arg1`, `arg2`, `arg3` | В безымянных объявлениях zlib позиции crc32_combine/adler32_combine означают сумму первой части, сумму второй и длину второй части; в crc32/adler32 — начальную сумму, буфер и его длину. |

- [`archive.adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12516)

  **Форма вызова [`adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12516):**

  ```lm2
  archive.zlib\adler32_combine(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [adler32.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-158)

  Источник: [zlib.h:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-2030) · [LMX adapter: archive.lm2:12508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12508) · [adler32.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-158)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_dcae325360586b57).

  <a id="reading-method-capi_dcae325360586b57"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12496)

  **Форма вызова [`adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12496):**

  ```lm2
  archive.zlib\adler32_combine64(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [adler32.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-162)

  Источник: [zlib.h:1993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1993) · [LMX adapter: archive.lm2:12488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12488) · [adler32.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_6f13e96144726dd7).

  <a id="reading-method-capi_6f13e96144726dd7"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L12465)

  Обновите работающую контрольную сумму Adler-32 byte buf[0..len-1] и верните обновленную контрольную сумму. Значение Adler-32 находится в диапазоне 32-битного integer без знака. Если buf равен Z_NULL, эта function возвращает необходимое начальное значение контрольной суммы.

  **Форма вызова [`adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L12465):**

  ```lm2
  archive.zlib\adler32_z(input_adler input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Контрольная сумма Adler-32 почти так же надежна, как и CRC-32 , но ее можно вычислить гораздо быстрее.

  Пример использования:

  uLong adler = adler32(0L, Z_NULL, 0);

  while (read_buffer(buffer, length) != EOF) {
  adler = adler32(adler, buffer, length);
  }
  if (adler != original_adler) error();

  </details>

  **Реализация C:** [adler32.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-61)

  Источник: [zlib.h:1820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1820) · [LMX adapter: archive.lm2:12452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12452) · [zlib.h:1839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1839) · [LMX adapter: archive.lm2:12452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12452)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_7c929f7e26849776).

  <a id="reading-method-capi_7c929f7e26849776"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.adler32`](../../docs/core_catalog/bindings/archive.lm2#L8700)

  **Форма вызова [`adler32`](../../docs/core_catalog/bindings/archive.lm2#L8700):**

  ```lm2
  archive.miniz\adler32(input_adler input_ptr input_buf_len)
  ```

  **Реализация в заголовке:** [miniz.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-583) · [LMX adapter: archive.lm2:8690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8690)

  Источник: [miniz.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-583) · [LMX adapter: archive.lm2:8690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8690)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c59c05919ff2347f).

  <a id="reading-method-capi_c59c05919ff2347f"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L8709)

  mz_adler32() возвращает исходное значение adler-32, которое будет использоваться при вызове с ptr==NULL.

  **Форма вызова [`mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L8709):**

  ```lm2
  archive.miniz\mz_adler32(input_adler input_ptr input_buf_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------- API в стиле zlib

  </details>

  **Реализация C:** [miniz.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-40)

  Источник: [miniz.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-38) · [miniz.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-249) · [LMX adapter: archive.lm2:8690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-8690)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_b8b4c65c54f7017d).

  <a id="reading-method-capi_b8b4c65c54f7017d"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L10124)

  **Форма вызова [`tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L10124):**

  ```lm2
  archive.miniz\tdefl_get_adler32(input_d)
  ```

  <a id="worked-capi_f35053ed03415d0f"></a>
  **Пример на LMX · `tdefl_get_adler32`**

  Соберём входные данные для `tdefl_get_adler32` в одном описании метода.

  ```lm2
  ReadTdeflGetAdler32:
      d :@archive.miniz\tdefl_compressor
      return: archive.miniz\mz_uint32
      run:
          return: archive.miniz\tdefl_get_adler32(d)
  ```

  При вызове `run` получим значение типа `mz_uint32`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [miniz_tdef.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1381)

  Источник: [miniz_tdef.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.h&lang=ru#line-179) · [LMX adapter: archive.lm2:10118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-10118)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f35053ed03415d0f).

  <a id="reading-method-capi_f35053ed03415d0f"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

- [`archive.zlib\adler32`](../../docs/core_catalog/bindings/archive.lm2#L12432)

  Функция вычисляет контрольную сумму. Её можно применять отдельно от сжатия данных.

  **Форма вызова [`adler32`](../../docs/core_catalog/bindings/archive.lm2#L12432):**

  ```lm2
  archive.zlib\adler32(input_adler input_buf input_len)
  ```

  **Реализация C:** [adler32.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-128)

  Источник: [zlib.h:1813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1813) · [LMX adapter: archive.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12420) · [zlib.h:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fzlib.h&lang=ru#line-1819) · [LMX adapter: archive.lm2:12420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-12420)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_8a8201965bb8d0b4).

  <a id="reading-method-capi_8a8201965bb8d0b4"></a>

  [По теме: Как checksum и CRC замечают повреждения данных](../read.html?doc=html/reading/checksums.ru.md&lang=ru)

  <a id="scenario-zlib-incremental-adler"></a>
  **Обновлять Adler-32 при чтении порциями**

  Получим строку «Wikipedia» тремя порциями: «Wi», «kipe» и «dia». Перед каждой новой порцией сохраним состояние Adler-32 предыдущей.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/archive.lm2"

  ZlibIncrementalAdler:
      return: int
      run:
          message :[]uchar [87 105 107 105 112 101 100 105 97]
          state :archive.zlib\uLong archive.zlib\adler32(0 0 0)
          state := archive.zlib\adler32(state @message[0] 2)
          prefix :archive.zlib\uLong state
          if: archive.zlib\adler32(state @message[2] 0) != prefix
              return: 1
          state := archive.zlib\adler32(state @message[2] 4)
          state := archive.zlib\adler32(state @message[6] 3)
          if: state != archive.zlib\adler32(1 @message[0] 9) || state != 0x11e60398
              return: 1
          standard.puts("zlib-incremental-adler: ok")
          return: 0
  ```

  Итоговая сумма 0x11E60398 совпадает с расчётом для целого сообщения. Пустая порция не меняет состояние.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzlib-incremental-adler.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fzlib-incremental-adler.lm3&lang=ru&ref=main#line-1)

### Хеширование xxHash

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `length` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `statePtr`, `seed`, `src_state`, `dst_state`, `hash`, `src`, `dst` | statePtr хранит потоковый хеш, seed задаёт начальное значение. copyState копирует состояние; canonical-преобразования переводят hash в переносимую байтовую запись и обратно. |

- [`archive.XXH32`](../../docs/core_catalog/bindings/archive.lm2#L1540)

  Вычислите 32-битовый хеш последовательности "length" byte, хранящихся по адресу memory "input". Memory между input и input+length должна быть допустимой (выделенной и доступной для чтения). "seed" можно использовать для предсказуемого изменения результата. Скорость на Core 2 Duo @ 3 GHz (один thread, тест SMHasher): 5.4 GB/s

  **Форма вызова [`XXH32`](../../docs/core_catalog/bindings/archive.lm2#L1540):**

  ```lm2
  archive.lz4\XXH32(input_input input_length input_seed)
  ```

  **Реализация C:** [xxhash.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-392)

  Источник: [xxhash.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-164) · [LMX adapter: archive.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1528) · [xxhash.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-169) · [LMX adapter: archive.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1528)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_333a3dcb43470d1b).

  <a id="reading-method-capi_333a3dcb43470d1b"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2215)

  type результатов XXH по умолчанию — это базовые unsigned bit 32 и 64. Каноническое представление соответствует удобочитаемому соглашению о записи, известному как big-endian (сначала большие цифры). Эти function позволяют преобразовывать результат хеширования в канонический format и обратно. Таким образом, хеш-значения могут быть записаны в файл или buffer, оставаясь сопоставимыми в разных системах.

  **Форма вызова [`XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2215):**

  ```lm2
  archive.lz4\XXH32_canonicalFromHash(input_dst input_hash)
  ```

  **Реализация C:** [xxhash.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-565)

  Источник: [xxhash.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-559) · [xxhash.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-205) · [LMX adapter: archive.lm2:2205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2205)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_74b63ddd20e0abce).

  <a id="reading-method-capi_74b63ddd20e0abce"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2240)

  **Форма вызова [`XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2240):**

  ```lm2
  archive.lz4\XXH32_copyState(input_dst_state input_src_state)
  ```

  **Реализация C:** [xxhash.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-432)

  Источник: [xxhash.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-175) · [LMX adapter: archive.lm2:2234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2234)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_839cae9e58b5db87).

  <a id="reading-method-capi_839cae9e58b5db87"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L2691)

  ====== Потоковая передача хеша ======

  **Форма вызова [`XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L2691):**

  ```lm2
  archive.lz4\XXH32_createState()
  ```

  **Реализация C:** [xxhash.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-422)

  Источник: [xxhash.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-420) · [xxhash.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-173) · [LMX adapter: archive.lm2:2685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2685)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2bc8cd91c141b3fd).

  <a id="reading-method-capi_2bc8cd91c141b3fd"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L2909)

  **Форма вызова [`XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L2909):**

  ```lm2
  archive.lz4\XXH32_digest(input_statePtr)
  ```

  **Реализация C:** [xxhash.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-546)

  Источник: [xxhash.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-179) · [LMX adapter: archive.lm2:2903](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2903)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_020d9f7dd118c06e).

  <a id="reading-method-capi_020d9f7dd118c06e"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2842)

  **Форма вызова [`XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2842):**

  ```lm2
  archive.lz4\XXH32_freeState(input_statePtr)
  ```

  **Реализация C:** [xxhash.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-426)

  Источник: [xxhash.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-174) · [LMX adapter: archive.lm2:2837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2837)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_83575a233cf6f418).

  <a id="reading-method-capi_83575a233cf6f418"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2898)

  **Форма вызова [`XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2898):**

  ```lm2
  archive.lz4\XXH32_hashFromCanonical(input_src)
  ```

  **Реализация C:** [xxhash.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-572)

  Источник: [xxhash.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-206) · [LMX adapter: archive.lm2:2893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2893)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_e2a6119f38bb68b7).

  <a id="reading-method-capi_e2a6119f38bb68b7"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L2252)

  **Форма вызова [`XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L2252):**

  ```lm2
  archive.lz4\XXH32_reset(input_statePtr input_seed)
  ```

  **Реализация C:** [xxhash.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-437)

  Источник: [xxhash.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-177) · [LMX adapter: archive.lm2:2245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2245)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_a0f7e7b9b288a477).

  <a id="reading-method-capi_a0f7e7b9b288a477"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L2229)

  **Форма вызова [`XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L2229):**

  ```lm2
  archive.lz4\XXH32_update(input_statePtr input_input input_length)
  ```

  **Реализация C:** [xxhash.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-515)

  Источник: [xxhash.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-178) · [LMX adapter: archive.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2220)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4ad88edf4fda95e9).

  <a id="reading-method-capi_4ad88edf4fda95e9"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH64`](../../docs/core_catalog/bindings/archive.lm2#L1557)

  Вычислив 64-битный хэш последовательности длиной "len", хранящейся по адресу memory "input". "seed" , можно использовать для предсказуемого изменения результата. Эта function работает быстрее в системах с разрядностью 64, но медленнее в системах с разрядностью 32 (см. тест).

  **Форма вызова [`XXH64`](../../docs/core_catalog/bindings/archive.lm2#L1557):**

  ```lm2
  archive.lz4\XXH64(input_input input_length input_seed)
  ```

  **Реализация C:** [xxhash.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-855)

  Источник: [xxhash.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-221) · [LMX adapter: archive.lm2:1545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1545) · [xxhash.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-226) · [LMX adapter: archive.lm2:1545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-1545)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_13faa360c257c582).

  <a id="reading-method-capi_13faa360c257c582"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2264)

  ====== Каноническое представление ======

  **Форма вызова [`XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2264):**

  ```lm2
  archive.lz4\XXH64_canonicalFromHash(input_dst input_hash)
  ```

  **Реализация C:** [xxhash.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-1018)

  Источник: [xxhash.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-1016) · [xxhash.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-240) · [LMX adapter: archive.lm2:2257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2257)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4850cb63b001141c).

  <a id="reading-method-capi_4850cb63b001141c"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2289)

  **Форма вызова [`XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2289):**

  ```lm2
  archive.lz4\XXH64_copyState(input_dst_state input_src_state)
  ```

  **Реализация C:** [xxhash.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-893)

  Источник: [xxhash.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-232) · [LMX adapter: archive.lm2:2283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2283)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_eb9459af6144c1f8).

  <a id="reading-method-capi_eb9459af6144c1f8"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L2700)

  ====== Потоковая передача хеша ======

  **Форма вызова [`XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L2700):**

  ```lm2
  archive.lz4\XXH64_createState()
  ```

  **Реализация C:** [xxhash.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-883)

  Источник: [xxhash.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-881) · [xxhash.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-230) · [LMX adapter: archive.lm2:2694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2694)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_a45be822702e4ae1).

  <a id="reading-method-capi_a45be822702e4ae1"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L2930)

  **Форма вызова [`XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L2930):**

  ```lm2
  archive.lz4\XXH64_digest(input_statePtr)
  ```

  **Реализация C:** [xxhash.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-1005)

  Источник: [xxhash.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-236) · [LMX adapter: archive.lm2:2924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2924)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_c568af6e247c2597).

  <a id="reading-method-capi_c568af6e247c2597"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2852)

  **Форма вызова [`XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2852):**

  ```lm2
  archive.lz4\XXH64_freeState(input_statePtr)
  ```

  **Реализация C:** [xxhash.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-887)

  Источник: [xxhash.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-231) · [LMX adapter: archive.lm2:2847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2847)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_e62966bfeb11cfe7).

  <a id="reading-method-capi_e62966bfeb11cfe7"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2919)

  **Форма вызова [`XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2919):**

  ```lm2
  archive.lz4\XXH64_hashFromCanonical(input_src)
  ```

  **Реализация C:** [xxhash.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-1025)

  Источник: [xxhash.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-241) · [LMX adapter: archive.lm2:2914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2914)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_6dc86d289022441e).

  <a id="reading-method-capi_6dc86d289022441e"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L2301)

  **Форма вызова [`XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L2301):**

  ```lm2
  archive.lz4\XXH64_reset(input_statePtr input_seed)
  ```

  **Реализация C:** [xxhash.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-898)

  Источник: [xxhash.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-234) · [LMX adapter: archive.lm2:2294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2294)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_882563d7a1ae60e3).

  <a id="reading-method-capi_882563d7a1ae60e3"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L2278)

  **Форма вызова [`XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L2278):**

  ```lm2
  archive.lz4\XXH64_update(input_statePtr input_input input_length)
  ```

  **Реализация C:** [xxhash.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-971)

  Источник: [xxhash.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-235) · [LMX adapter: archive.lm2:2269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2269)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2d6bc3e529cc381f).

  <a id="reading-method-capi_2d6bc3e529cc381f"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2723)

  ************************************ Версия *************************************

  **Форма вызова [`XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2723):**

  ```lm2
  archive.lz4\XXH_versionNumber()
  ```

  <a id="worked-capi_06f3187ba047c0ca"></a>
  **Пример на LMX · `XXH_versionNumber`**

  Проверим, совпадает ли числовая версия с сохранённой в `expectedVersion`.

  ```lm2
  versionCode :uint archive.lz4\XXH_versionNumber()
  sameVersion :int (versionCode = expectedVersion)
  ```

  При несовпадении у нас есть оба номера версии, их можно вывести вместе.

  **Реализация C:** [xxhash.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-257)

  Источник: [xxhash.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-149) · [LMX adapter: archive.lm2:2703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2703) · [xxhash.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.h&lang=ru#line-156) · [LMX adapter: archive.lm2:2703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-2703)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_06f3187ba047c0ca).

  <a id="reading-method-capi_06f3187ba047c0ca"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

### Хеширование SHA

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `p`, `digest`, `algo` | Состояние SHA, буфер итогового digest и идентификатор варианта алгоритма там, где операция его принимает. |

- [`archive.CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L6559)

  **Форма вызова [`CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L6559):**

  ```lm2
  archive.lzma_sdk\CPU_IsSupported_SHA()
  ```

  **Реализация C:** [CpuArch.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-474)

  Источник: [CpuArch.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-689) · [LMX adapter: archive.lm2:6506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6506)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c05ee90bf75eca6f).

  <a id="reading-method-capi_c05ee90bf75eca6f"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L6565)

  BoolInt CPU_IsSupported_SHA3(void) {возврат z7_sysctlbyname_Get_BoolInt("hw.optional.armv8_2_sha3"); }

  **Форма вызова [`CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L6565):**

  ```lm2
  archive.lzma_sdk\CPU_IsSupported_SHA1()
  ```

  **Реализация C:** [CpuArch.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-853)

  Источник: [CpuArch.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-840) · [CpuArch.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-704) · [LMX adapter: archive.lm2:6506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6506)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4a61c69e3932e676).

  <a id="reading-method-capi_4a61c69e3932e676"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L6570)

  **Форма вызова [`CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L6570):**

  ```lm2
  archive.lzma_sdk\CPU_IsSupported_SHA2()
  ```

  **Реализация C:** [CpuArch.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-854)

  Источник: [CpuArch.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-705) · [LMX adapter: archive.lm2:6506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6506)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_604b8db1da78dfef).

  <a id="reading-method-capi_604b8db1da78dfef"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L6575)

  **Форма вызова [`CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L6575):**

  ```lm2
  archive.lzma_sdk\CPU_IsSupported_SHA512()
  ```

  **Реализация C — варианты исходников:** [CpuArch.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-488) · [CpuArch.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-835)

  Источник: [CpuArch.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.h&lang=ru#line-690) · [LMX adapter: archive.lm2:6506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6506)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d09769f6217928f5).

  <a id="reading-method-capi_d09769f6217928f5"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L6651)

  вызовите Sha256Prepare() один раз при запуске программы. Он подготавливает все поддерживаемые реализации и определяет самую быструю реализацию.

  **Форма вызова [`Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L6651):**

  ```lm2
  archive.lzma_sdk\Sha256Prepare()
  ```

  Источник: [Sha256.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=ru#line-77) · [LMX adapter: archive.lm2:6635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6635) · [Sha256.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=ru#line-82) · [LMX adapter: archive.lm2:6635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-6635)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6058ff26ea4d79ba).

  <a id="reading-method-capi_6058ff26ea4d79ba"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L5690)

  **Форма вызова [`Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L5690):**

  ```lm2
  archive.lzma_sdk\Sha256_Final(input_p input_digest)
  ```

  Источник: [Sha256.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=ru#line-70) · [LMX adapter: archive.lm2:5684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5684)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1bf0462f6e2bb8cd).

  <a id="reading-method-capi_1bf0462f6e2bb8cd"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L7247)

  **Форма вызова [`Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L7247):**

  ```lm2
  archive.lzma_sdk\Sha256_Init(input_p)
  ```

  Источник: [Sha256.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=ru#line-68) · [LMX adapter: archive.lm2:7243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7243)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cac6b8088009928a).

  <a id="reading-method-capi_cac6b8088009928a"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L7252)

  **Форма вызова [`Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L7252):**

  ```lm2
  archive.lzma_sdk\Sha256_InitState(input_p)
  ```

  Источник: [Sha256.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=ru#line-67) · [LMX adapter: archive.lm2:7243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-7243)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_417b3d3b006effd9).

  <a id="reading-method-capi_417b3d3b006effd9"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L5718)

  Sha256_SetFunction()

  **Результат:** 0 - значение (алгоритм) не поддерживается, и func_UpdateBlocks не менялось. 1 - func_UpdateBlocks  был установлен в соответствии со значением (алгоритм).

  **Форма вызова [`Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L5718):**

  ```lm2
  archive.lzma_sdk\Sha256_SetFunction(input_p input_algo)
  ```

  <a id="worked-capi_ff5051eb8ecbf20d"></a>
  **Пример на LMX · `Sha256_SetFunction`**

  Соберём входные данные для `Sha256_SetFunction` в одном описании метода.

  ```lm2
  ReadSha256SetFunction:
      p :@archive.lzma_sdk\CSha256
      algo :uint
      return: archive.lzma_sdk\BoolInt
      run:
          return: archive.lzma_sdk\Sha256_SetFunction(p algo)
  ```

  При вызове `run` получим значение типа `BoolInt`. Его можно передать следующему методу с таким же типом входа.

  Источник: [Sha256.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=ru#line-58) · [LMX adapter: archive.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5708) · [Sha256.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=ru#line-65) · [LMX adapter: archive.lm2:5708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5708)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ff5051eb8ecbf20d).

  <a id="reading-method-capi_ff5051eb8ecbf20d"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

- [`archive.Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L5703)

  **Форма вызова [`Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L5703):**

  ```lm2
  archive.lzma_sdk\Sha256_Update(input_p input_data input_size)
  ```

  Источник: [Sha256.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FSha256.h&lang=ru#line-69) · [LMX adapter: archive.lm2:5695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=ru#line-5695)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1847108accd55c54).

  <a id="reading-method-capi_1847108accd55c54"></a>

  [По теме: Как lossless и lossy compression уменьшают данные](../read.html?doc=html/reading/compression.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
