# Контрольные суммы

Контрольные суммы — библиотеки LZMA SDK, miniz, xxHash, zip и zlib.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| zip | [Справка](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L269) | Создание, чтение и дополнение ZIP-архивов через дескриптор архива и явно открытую текущую запись. |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L3208) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L12007) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| xxHash | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L958) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L8372) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |

<a id="purpose-checksums"></a>
## Контрольные суммы

Однократная функция считает сумму всего буфера. Потоковые варианты обновляют состояние по частям; начальное значение и завершающее преобразование зависят от алгоритма. CRC, Adler, xxHash и SHA используют разные состояния и результаты.

### CRC и объединение контрольных сумм

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size`, `buf`, `ptr`, `len`, `buf_len` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `crc`, `crc1`, `crc2`, `op` | Предыдущая сумма при продолжении расчёта; для combine передают суммы двух частей и длину второй части, чтобы получить сумму их конкатенации. |
| `arg1`, `arg2`, `arg3` | В безымянных объявлениях zlib позиции crc32_combine/adler32_combine означают сумму первой части, сумму второй и длину второй части; в crc32/adler32 — начальную сумму, буфер и его длину. |

- [`archive\CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L6674)

  **Форма вызова [`CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L6674):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CRC32()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [CpuArch.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-787) · [CpuArch.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-825)

  Источник: [CpuArch.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L695)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_95ae6796c331c2a8).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6759)

  внешний UInt64 g_Crc64Table[];

  **Форма вызова [`Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6759):**

  ```lm2
  archive\lzma_sdk\Crc64GenerateTable()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [XzCrc64.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L13) · [XzCrc64.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bdf8aa0eb25c6746).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L4941)

  #define CRC64_UPDATE_BYTE(crc, b) (g_Crc64Table[((crc) ^ (b)) & 0xFF] ^ ((crc) >> 8))

  **Форма вызова [`Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L4941):**

  ```lm2
  archive\lzma_sdk\Crc64Update(input_crc input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [XzCrc64.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L19) · [XzCrc64.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d653177390a6a770).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L4980)

  **Форма вызова [`CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L4980):**

  ```lm2
  archive\lzma_sdk\CrcCalc(input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [7zCrc.c:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=ru#line-298)

  Источник: [7zCrc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bbee104113a18a45).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6800)

  Вызовите CrcGenerateTable один раз перед другими function CRC.

  **Форма вызова [`CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L6800):**

  ```lm2
  archive\lzma_sdk\CrcGenerateTable()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [7zCrc.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=ru#line-308)

  Источник: [7zCrc.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L13) · [7zCrc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_191acfa161c0b61d).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L4900)

  **Форма вызова [`CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L4900):**

  ```lm2
  archive\lzma_sdk\CrcUpdate(input_crc input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zCrc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ab260654a8551074).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12676)

  **Форма вызова [`crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12676):**

  ```lm2
  archive\zlib\crc32_combine(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crc32.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-981)

  Источник: [zlib.h:2031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2031) · [crc32.c:981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L981)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_1ed8b56517cc7169).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12655)

  **Форма вызова [`crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12655):**

  ```lm2
  archive\zlib\crc32_combine64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crc32.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-976)

  Источник: [zlib.h:1994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1994) · [crc32.c:976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L976)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a41f845b98b94ab5).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L13273)

  **Форма вызова [`crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L13273):**

  ```lm2
  archive\zlib\crc32_combine_gen(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crc32.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-964)

  Источник: [zlib.h:2032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2032) · [crc32.c:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L964)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_1edb3d5c722d3869).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L13253)

  **Форма вызова [`crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L13253):**

  ```lm2
  archive\zlib\crc32_combine_gen64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crc32.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-954)

  Источник: [zlib.h:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1995) · [crc32.c:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L954)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_593e8de0636544ff).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L13170)

  ZEXTERN uLong ZEXPORT crc32_combine_gen(z_off_t len2);

  **Форма вызова [`crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L13170):**

  ```lm2
  archive\zlib\crc32_combine_op(input_crc1 input_crc2 input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crc32.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-969)

  Источник: [zlib.h:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1893) · [zlib.h:1900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1900)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_b5abdd00091862fc).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L12634)

  Обновите работающий CRC-32  с помощью byte buf[0..len-1] и верните обновленное значение CRC-32. A CRC-32 , которое находится в диапазоне 32-битного integer без знака. Если buf равен Z_NULL, эта function возвращает необходимое начальное значение crc. Предварительное и постобусловливание (дополнение до единицы) выполняется внутри этой function, поэтому приложение не должно выполнять его.

  **Форма вызова [`crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L12634):**

  ```lm2
  archive\zlib\crc32_z(input_crc input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [crc32.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-508) · [crc32.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-626)

  Источник: [zlib.h:1859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1859) · [zlib.h:1876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_b0e53a585b0dc546).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L13116)

  ===================================================================== Эта function может использоваться ассемблерными версиями crc32() и для принудительной генерации таблиц CRC в многопоточном приложении.

  **Форма вызова [`get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L13116):**

  ```lm2
  archive\zlib\get_crc_table()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [crc32.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-482)

  Источник: [crc32.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L478) · [zlib.h:2046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2046)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_556216ec025c953e).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\crc32`](../../docs/core_catalog/bindings/archive.lm2#L8854)

  **Форма вызова [`crc32`](../../docs/core_catalog/bindings/archive.lm2#L8854):**

  ```lm2
  archive\miniz\crc32(input_crc input_ptr input_buf_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [miniz.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-578)

  Источник: [miniz.h:578](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d0506acf5bd86049).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: crc32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L578)

- [`archive\mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L8862)

  mz_crc32() возвращает исходное значение CRC-32 , которое будет использоваться при вызове с ptr==NULL.

  **Форма вызова [`mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L8862):**

  ```lm2
  archive\miniz\mz_crc32(input_crc input_ptr input_buf_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [miniz.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-70) · [miniz.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-95)

  Источник: [miniz.h:253](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L253) · [miniz.h:254](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_21c948acc80dbbdd).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_crc32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L254)

- [`archive\z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L7636)

  **Форма вызова [`z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L7636):**

  ```lm2
  archive\lzma_sdk\z7_GetFunc_CrcUpdate(input_algo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [7zCrc.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2F7zCrc.c&lang=ru#line-377)

  Источник: [7zCrc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a7286ebdd682fea0).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L781)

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

  Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT; во включённом miniz сохранены уведомления MIT и Unlicense. Пример не запускался (NOT_RUN). Условия запуска: Имена файлов или архива и режим командной строки задаются аргументами.

  **Форма вызова [`zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L781):**

  ```lm2
  archive\kuba_zip\zip_entry_crc32(input_zip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [zip.c:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fkuba_zip%2Fsrc%2Fzip.c&lang=ru#line-2393)

  Источник: [zip.h:362](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L362) · [zip.h:369](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_f38e3feb24123668).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: ZIP](https://ru.wikipedia.org/wiki/ZIP) · [Репозиторий: kuba_zip: zip_entry_crc32](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L369)

- [`archive\zlib\crc32`](../../docs/core_catalog/bindings/archive.lm2#L12600)

  ZEXTERN uLong ZEXPORT adler32_combine(uLong adler1, uLong adler2, z_off_t len2);

  **Форма вызова [`crc32`](../../docs/core_catalog/bindings/archive.lm2#L12600):**

  ```lm2
  archive\zlib\crc32(input_crc input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [crc32.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fcrc32.c&lang=ru#line-946)

  Источник: [zlib.h:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1846) · [zlib.h:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1858)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_339deaaf0dc42c50).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Циклический избыточный код](https://ru.wikipedia.org/wiki/%D0%A6%D0%B8%D0%BA%D0%BB%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9_%D0%B8%D0%B7%D0%B1%D1%8B%D1%82%D0%BE%D1%87%D0%BD%D1%8B%D0%B9_%D0%BA%D0%BE%D0%B4) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

<a id="example-capi_bbee104113a18a45"></a>
#### Шаблон вызова: `archive\CrcCalc`

Вычисление стандартной CRC-32 для девяти ASCII-байтов 123456789.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        const_void_ptr: data
        size_t: size
        return: archive\lzma_sdk\UInt32_Z7_FASTCALL
        run:
            return: archive\CrcCalc(data size)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | `"123456789"` — A readable nine-byte native buffer containing ASCII 123456789. |
| `size` | `9` — The byte count, excluding a terminating zero. |

Условия этого примера:

- Run CrcGenerateTable once before calculating a checksum; keep the input buffer alive for the call.
- Select the header profile that defines UInt32 and Z7_FASTCALL before compiling the native declaration.

Проверка ожидает нативный результат: `3421780262`.

[Пример LMX](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2#L54) · [Проверка LMX](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2#L68)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_21c948acc80dbbdd"></a>
#### Шаблон вызова: `archive\mz_crc32`

Вычисление окончательного CRC-32 для ASCII-строки 123456789.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        archive\miniz\mz_ulong: crc
        const_uchar_ptr: ptr
        size_t: buf_len
        return: archive\miniz\mz_ulong
        run:
            return: archive\mz_crc32(crc ptr buf_len)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `crc` | `0` — Initial CRC accumulator for a new input. |
| `ptr` | A readable byte buffer containing the nine ASCII digits 123456789. |
| `buf_len` | `9` — Exact input byte length. |

Условия этого примера:

- The checksum call borrows the bytes and allocates no archive or compressor state.

Проверка ожидает нативный результат: `3421780262`.

[Пример LMX](../../docs/core_catalog/bindings/systems_miniz.help.lm2#L57) · [Проверка LMX](../../docs/core_catalog/bindings/systems_miniz.help.lm2#L72)

Статус исполнения проверок: `NOT_RUN`.

### Adler-32

| Аргументы | Назначение и использование |
| --- | --- |
| `buf`, `ptr`, `len`, `buf_len` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `adler` | Предыдущая сумма при продолжении расчёта; для combine передают суммы двух частей и длину второй части, чтобы получить сумму их конкатенации. |
| `arg1`, `arg2`, `arg3` | В безымянных объявлениях zlib позиции crc32_combine/adler32_combine означают сумму первой части, сумму второй и длину второй части; в crc32/adler32 — начальную сумму, буфер и его длину. |

- [`archive\adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12669)

  **Форма вызова [`adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L12669):**

  ```lm2
  archive\zlib\adler32_combine(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [adler32.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-158)

  Источник: [zlib.h:2030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2030) · [adler32.c:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/adler32.c#L158)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_dcae325360586b57).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12648)

  **Форма вызова [`adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L12648):**

  ```lm2
  archive\zlib\adler32_combine64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [adler32.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-162)

  Источник: [zlib.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1993) · [adler32.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/adler32.c#L162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_6f13e96144726dd7).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L12617)

  Обновите работающую контрольную сумму Adler-32 byte buf[0..len-1] и верните обновленную контрольную сумму. Значение Adler-32 находится в диапазоне 32-битного integer без знака. Если buf равен Z_NULL, эта function возвращает необходимое начальное значение контрольной суммы.

  **Форма вызова [`adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L12617):**

  ```lm2
  archive\zlib\adler32_z(input_adler input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [adler32.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-61)

  Источник: [zlib.h:1820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1820) · [zlib.h:1839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_7c929f7e26849776).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

- [`archive\adler32`](../../docs/core_catalog/bindings/archive.lm2#L8833)

  **Форма вызова [`adler32`](../../docs/core_catalog/bindings/archive.lm2#L8833):**

  ```lm2
  archive\miniz\adler32(input_adler input_ptr input_buf_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [miniz.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.h&lang=ru#line-583)

  Источник: [miniz.h:583](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c59c05919ff2347f).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: adler32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L583)

- [`archive\mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L8841)

  mz_adler32() возвращает исходное значение adler-32, которое будет использоваться при вызове с ptr==NULL.

  **Форма вызова [`mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L8841):**

  ```lm2
  archive\miniz\mz_adler32(input_adler input_ptr input_buf_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [miniz.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz.c&lang=ru#line-40)

  Источник: [miniz.c:38](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.c#L38) · [miniz.h:249](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_b8b4c65c54f7017d).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: mz_adler32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L250)

- [`archive\tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L10368)

  **Форма вызова [`tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L10368):**

  ```lm2
  archive\miniz\tdefl_get_adler32(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [miniz_tdef.c:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiz%2Fminiz_tdef.c&lang=ru#line-1381)

  Источник: [miniz_tdef.h:179](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f35053ed03415d0f).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Deflate](https://ru.wikipedia.org/wiki/Deflate) · [Репозиторий: miniz: tdefl_get_adler32](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L179)

- [`archive\zlib\adler32`](../../docs/core_catalog/bindings/archive.lm2#L12586)

  Эти function не связаны со сжатием, но все равно экспортируются, поскольку могут быть полезны в приложениях, использующих библиотеку сжатия.

  **Форма вызова [`adler32`](../../docs/core_catalog/bindings/archive.lm2#L12586):**

  ```lm2
  archive\zlib\adler32(input_adler input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [adler32.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fzlib%2Fadler32.c&lang=ru#line-128)

  Источник: [zlib.h:1813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1813) · [zlib.h:1819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_8a8201965bb8d0b4).

  **По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Adler-32](https://ru.wikipedia.org/wiki/Adler-32) · [Википедия: Zlib](https://ru.wikipedia.org/wiki/Zlib) · [Репозиторий: zlib](https://github.com/madler/zlib)

### Хеширование xxHash

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `length` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `statePtr`, `seed`, `src_state`, `dst_state`, `hash`, `src`, `dst` | statePtr хранит потоковый хеш, seed задаёт начальное значение. copyState копирует состояние; canonical-преобразования переводят hash в переносимую байтовую запись и обратно. |

- [`archive\XXH32`](../../docs/core_catalog/bindings/archive.lm2#L1649)

  Вычислите 32-битовый хеш последовательности "length" byte, хранящихся по адресу memory "input". Memory между input и input+length должна быть допустимой (выделенной и доступной для чтения). "seed" можно использовать для предсказуемого изменения результата. Скорость на Core 2 Duo @ 3 GHz (один thread, тест SMHasher): 5.4 GB/s

  **Форма вызова [`XXH32`](../../docs/core_catalog/bindings/archive.lm2#L1649):**

  ```lm2
  archive\lz4\XXH32(input_input input_length input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-392)

  Источник: [xxhash.h:164](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L164) · [xxhash.h:169](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_333a3dcb43470d1b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L169)

- [`archive\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2290)

  type результатов XXH по умолчанию — это базовые unsigned bit 32 и 64. Каноническое представление соответствует удобочитаемому соглашению о записи, известному как big-endian (сначала большие цифры). Эти function позволяют преобразовывать результат хеширования в канонический format и обратно. Таким образом, хеш-значения могут быть записаны в файл или buffer, оставаясь сопоставимыми в разных системах.

  **Форма вызова [`XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2290):**

  ```lm2
  archive\lz4\XXH32_canonicalFromHash(input_dst input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-565)

  Источник: [xxhash.c:559](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L559) · [xxhash.h:205](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_74b63ddd20e0abce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_canonicalFromHash](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L205)

- [`archive\XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2315)

  **Форма вызова [`XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2315):**

  ```lm2
  archive\lz4\XXH32_copyState(input_dst_state input_src_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-432)

  Источник: [xxhash.h:175](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_839cae9e58b5db87).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_copyState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L175)

- [`archive\XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L2759)

  ====== Потоковая передача хеша ======

  **Форма вызова [`XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L2759):**

  ```lm2
  archive\lz4\XXH32_createState()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xxhash.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-422)

  Источник: [xxhash.c:420](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L420) · [xxhash.h:173](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2bc8cd91c141b3fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_createState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L173)

- [`archive\XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L2968)

  **Форма вызова [`XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L2968):**

  ```lm2
  archive\lz4\XXH32_digest(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-546)

  Источник: [xxhash.h:179](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_020d9f7dd118c06e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_digest](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L179)

- [`archive\XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2905)

  **Форма вызова [`XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2905):**

  ```lm2
  archive\lz4\XXH32_freeState(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-426)

  Источник: [xxhash.h:174](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_83575a233cf6f418).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_freeState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L174)

- [`archive\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2958)

  **Форма вызова [`XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2958):**

  ```lm2
  archive\lz4\XXH32_hashFromCanonical(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-572)

  Источник: [xxhash.h:206](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_e2a6119f38bb68b7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_hashFromCanonical](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L206)

- [`archive\XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L2327)

  **Форма вызова [`XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L2327):**

  ```lm2
  archive\lz4\XXH32_reset(input_statePtr input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-437)

  Источник: [xxhash.h:177](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_a0f7e7b9b288a477).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_reset](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L177)

- [`archive\XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L2304)

  **Форма вызова [`XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L2304):**

  ```lm2
  archive\lz4\XXH32_update(input_statePtr input_input input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-515)

  Источник: [xxhash.h:178](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4ad88edf4fda95e9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH32_update](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L178)

- [`archive\XXH64`](../../docs/core_catalog/bindings/archive.lm2#L1666)

  Вычислив 64-битный хэш последовательности длиной "len", хранящейся по адресу memory "input". "seed" , можно использовать для предсказуемого изменения результата. Эта function работает быстрее в системах с разрядностью 64, но медленнее в системах с разрядностью 32 (см. тест).

  **Форма вызова [`XXH64`](../../docs/core_catalog/bindings/archive.lm2#L1666):**

  ```lm2
  archive\lz4\XXH64(input_input input_length input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-855)

  Источник: [xxhash.h:221](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L221) · [xxhash.h:226](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_13faa360c257c582).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L226)

- [`archive\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2339)

  ====== Каноническое представление ======

  **Форма вызова [`XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2339):**

  ```lm2
  archive\lz4\XXH64_canonicalFromHash(input_dst input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-1018)

  Источник: [xxhash.c:1016](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L1016) · [xxhash.h:240](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4850cb63b001141c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_canonicalFromHash](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L240)

- [`archive\XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2364)

  **Форма вызова [`XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2364):**

  ```lm2
  archive\lz4\XXH64_copyState(input_dst_state input_src_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-893)

  Источник: [xxhash.h:232](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_eb9459af6144c1f8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_copyState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L232)

- [`archive\XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L2768)

  ====== Потоковая передача хеша ======

  **Форма вызова [`XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L2768):**

  ```lm2
  archive\lz4\XXH64_createState()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xxhash.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-883)

  Источник: [xxhash.c:881](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L881) · [xxhash.h:230](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_a45be822702e4ae1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_createState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L230)

- [`archive\XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L2988)

  **Форма вызова [`XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L2988):**

  ```lm2
  archive\lz4\XXH64_digest(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-1005)

  Источник: [xxhash.h:236](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_c568af6e247c2597).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_digest](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L236)

- [`archive\XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2915)

  **Форма вызова [`XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2915):**

  ```lm2
  archive\lz4\XXH64_freeState(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-887)

  Источник: [xxhash.h:231](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_e62966bfeb11cfe7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_freeState](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L231)

- [`archive\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2978)

  **Форма вызова [`XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L2978):**

  ```lm2
  archive\lz4\XXH64_hashFromCanonical(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-1025)

  Источник: [xxhash.h:241](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_6dc86d289022441e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_hashFromCanonical](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L241)

- [`archive\XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L2376)

  **Форма вызова [`XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L2376):**

  ```lm2
  archive\lz4\XXH64_reset(input_statePtr input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-898)

  Источник: [xxhash.h:234](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_882563d7a1ae60e3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_reset](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L234)

- [`archive\XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L2353)

  **Форма вызова [`XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L2353):**

  ```lm2
  archive\lz4\XXH64_update(input_statePtr input_input input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [xxhash.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-971)

  Источник: [xxhash.h:235](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2d6bc3e529cc381f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH64_update](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L235)

- [`archive\XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2791)

  ************************************ Версия *************************************

  **Форма вызова [`XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2791):**

  ```lm2
  archive\lz4\XXH_versionNumber()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [xxhash.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flz4%2Flib%2Fxxhash.c&lang=ru#line-257)

  Источник: [xxhash.h:149](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L149) · [xxhash.h:156](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_06f3187ba047c0ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZ4](https://ru.wikipedia.org/wiki/LZ4) · [Репозиторий: lz4: XXH_versionNumber](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L156)

### Хеширование SHA

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `p`, `digest`, `algo` | Состояние SHA, буфер итогового digest и идентификатор варианта алгоритма там, где операция его принимает. |

- [`archive\CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L6694)

  **Форма вызова [`CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L6694):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-474)

  Источник: [CpuArch.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L689)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c05ee90bf75eca6f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L6700)

  BoolInt CPU_IsSupported_SHA3(void) {возврат z7_sysctlbyname_Get_BoolInt("hw.optional.armv8_2_sha3"); }

  **Форма вызова [`CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L6700):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA1()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-853)

  Источник: [CpuArch.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L840) · [CpuArch.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4a61c69e3932e676).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L6705)

  **Форма вызова [`CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L6705):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA2()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [CpuArch.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-854)

  Источник: [CpuArch.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L705)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_604b8db1da78dfef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L6710)

  **Форма вызова [`CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L6710):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA512()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [CpuArch.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-488) · [CpuArch.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flzma_sdk%2FC%2FCpuArch.c&lang=ru#line-835)

  Источник: [CpuArch.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L690)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d09769f6217928f5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L6786)

  вызовите Sha256Prepare() один раз при запуске программы. Он подготавливает все поддерживаемые реализации и определяет самую быструю реализацию.

  **Форма вызова [`Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L6786):**

  ```lm2
  archive\lzma_sdk\Sha256Prepare()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [Sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L77) · [Sha256.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6058ff26ea4d79ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L5839)

  **Форма вызова [`Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L5839):**

  ```lm2
  archive\lzma_sdk\Sha256_Final(input_p input_digest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Sha256.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1bf0462f6e2bb8cd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L7362)

  **Форма вызова [`Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L7362):**

  ```lm2
  archive\lzma_sdk\Sha256_Init(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Sha256.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cac6b8088009928a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L7367)

  **Форма вызова [`Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L7367):**

  ```lm2
  archive\lzma_sdk\Sha256_InitState(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Sha256.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_417b3d3b006effd9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L5867)

  Sha256_SetFunction()

  **Результат:** 0 - значение (алгоритм) не поддерживается, и func_UpdateBlocks не менялось. 1 - func_UpdateBlocks  был установлен в соответствии со значением (алгоритм).

  **Форма вызова [`Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L5867):**

  ```lm2
  archive\lzma_sdk\Sha256_SetFunction(input_p input_algo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Sha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L58) · [Sha256.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ff5051eb8ecbf20d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

- [`archive\Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L5852)

  **Форма вызова [`Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L5852):**

  ```lm2
  archive\lzma_sdk\Sha256_Update(input_p input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1847108accd55c54).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: LZMA](https://ru.wikipedia.org/wiki/LZMA) · [Репозиторий: lzma_sdk](https://github.com/ip7z/7zip)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
