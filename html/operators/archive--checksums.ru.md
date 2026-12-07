# Контрольные суммы

Контрольные суммы — библиотеки LZMA SDK, miniz, xxHash, zip и zlib.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| zip | [Справка](../../docs/core_catalog/bindings/archives_kuba_zip.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L189) | Создание, чтение и дополнение ZIP-архивов через дескриптор архива и явно открытую текущую запись. |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L2748) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L9878) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| xxHash | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L838) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L6768) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |

<a id="purpose-checksums"></a>
## Контрольные суммы

Однократная функция считает сумму всего буфера. Потоковые варианты обновляют состояние по частям; начальное значение и завершающее преобразование зависят от алгоритма. CRC, Adler, xxHash и SHA используют разные состояния и результаты.

### CRC и объединение контрольных сумм

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size`, `buf`, `ptr`, `len`, `buf_len` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `crc`, `crc1`, `crc2`, `op` | Предыдущая сумма при продолжении расчёта; для combine передают суммы двух частей и длину второй части, чтобы получить сумму их конкатенации. |
| `arg1`, `arg2`, `arg3` | В безымянных объявлениях zlib позиции crc32_combine/adler32_combine означают сумму первой части, сумму второй и длину второй части; в crc32/adler32 — начальную сумму, буфер и его длину. |

- [`archive\CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L5194)

  **Форма вызова [`CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L5194):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CRC32()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L695)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_95ae6796c331c2a8).

- [`archive\Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L5279)

  внешний UInt64 g_Crc64Table[];

  **Форма вызова [`Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L5279):**

  ```lm2
  archive\lzma_sdk\Crc64GenerateTable()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [XzCrc64.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L13) · [XzCrc64.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bdf8aa0eb25c6746).

- [`archive\Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L3472)

  #define CRC64_UPDATE_BYTE(crc, b) (g_Crc64Table[((crc) ^ (b)) & 0xFF] ^ ((crc) >> 8))

  **Форма вызова [`Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L3472):**

  ```lm2
  archive\lzma_sdk\Crc64Update(input_crc input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [XzCrc64.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L19) · [XzCrc64.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d653177390a6a770).

- [`archive\CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L3634)

  **Форма вызова [`CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L3634):**

  ```lm2
  archive\lzma_sdk\CrcCalc(input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zCrc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_bbee104113a18a45).

- [`archive\CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L5296)

  Вызовите CrcGenerateTable один раз перед другими function CRC.

  **Форма вызова [`CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L5296):**

  ```lm2
  archive\lzma_sdk\CrcGenerateTable()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [7zCrc.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L13) · [7zCrc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_191acfa161c0b61d).

- [`archive\CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L3431)

  **Форма вызова [`CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L3431):**

  ```lm2
  archive\lzma_sdk\CrcUpdate(input_crc input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zCrc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ab260654a8551074).

- [`archive\crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L10502)

  **Форма вызова [`crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L10502):**

  ```lm2
  archive\zlib\crc32_combine(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zlib.h:2031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_1ed8b56517cc7169).

- [`archive\crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L10481)

  **Форма вызова [`crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L10481):**

  ```lm2
  archive\zlib\crc32_combine64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zlib.h:1994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1994)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_a41f845b98b94ab5).

- [`archive\crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L10050)

  **Форма вызова [`crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L10050):**

  ```lm2
  archive\zlib\crc32_combine_gen(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zlib.h:2032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2032)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_1edb3d5c722d3869).

- [`archive\crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L10040)

  **Форма вызова [`crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L10040):**

  ```lm2
  archive\zlib\crc32_combine_gen64(input_arg1)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zlib.h:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1995)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_593e8de0636544ff).

- [`archive\crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L10017)

  ZEXTERN uLong ZEXPORT crc32_combine_gen(z_off_t len2);

  **Форма вызова [`crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L10017):**

  ```lm2
  archive\zlib\crc32_combine_op(input_crc1 input_crc2 input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zlib.h:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1893) · [zlib.h:1900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1900)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_b5abdd00091862fc).

- [`archive\crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L10460)

  Обновите работающий CRC-32  с помощью byte buf[0..len-1] и верните обновленное значение CRC-32. A CRC-32 , которое находится в диапазоне 32-битного integer без знака. Если buf равен Z_NULL, эта function возвращает необходимое начальное значение crc. Предварительное и постобусловливание (дополнение до единицы) выполняется внутри этой function, поэтому приложение не должно выполнять его.

  **Форма вызова [`crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L10460):**

  ```lm2
  archive\zlib\crc32_z(input_crc input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zlib.h:1859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1859) · [zlib.h:1876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_b0e53a585b0dc546).

- [`archive\get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L11106)

  ===================================================================== Эта function может использоваться ассемблерными версиями crc32() и для принудительной генерации таблиц CRC в многопоточном приложении.

  **Форма вызова [`get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L11106):**

  ```lm2
  archive\zlib\get_crc_table()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [crc32.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L478) · [zlib.h:2046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2046)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_556216ec025c953e).

- [`archive\crc32`](../../docs/core_catalog/bindings/archive.lm2#L7359)

  **Форма вызова [`crc32`](../../docs/core_catalog/bindings/archive.lm2#L7359):**

  ```lm2
  archive\miniz\crc32(input_crc input_ptr input_buf_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz.h:578](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_d0506acf5bd86049).

- [`archive\mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L7367)

  mz_crc32() возвращает исходное значение CRC-32 , которое будет использоваться при вызове с ptr==NULL.

  **Форма вызова [`mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L7367):**

  ```lm2
  archive\miniz\mz_crc32(input_crc input_ptr input_buf_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz.h:253](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L253) · [miniz.h:254](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_21c948acc80dbbdd).

- [`archive\z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L6072)

  **Форма вызова [`z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L6072):**

  ```lm2
  archive\lzma_sdk\z7_GetFunc_CrcUpdate(input_algo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [7zCrc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_a7286ebdd682fea0).

- [`archive\zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L300)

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

  **Форма вызова [`zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L300):**

  ```lm2
  archive\kuba_zip\zip_entry_crc32(input_zip)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zip.h:362](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L362) · [zip.h:369](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.ru.md#method-capi_f38e3feb24123668).

- [`archive\zlib\crc32`](../../docs/core_catalog/bindings/archive.lm2#L10426)

  ZEXTERN uLong ZEXPORT adler32_combine(uLong adler1, uLong adler2, z_off_t len2);

  **Форма вызова [`crc32`](../../docs/core_catalog/bindings/archive.lm2#L10426):**

  ```lm2
  archive\zlib\crc32(input_crc input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zlib.h:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1846) · [zlib.h:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1858)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_339deaaf0dc42c50).

<a id="example-capi_bbee104113a18a45"></a>
#### Шаблон вызова: `archive\CrcCalc`

Вычисление стандартной CRC-32 для девяти ASCII-байтов 123456789.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_archives_lzma_sdk_readonly_void_f4aa7d48b3: data
        size_t: size
        return: c.lmx_archives_lzma_sdk_UInt32_Z7_FASTCALL_57be016707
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

[Пример LMX](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2#L53) · [Проверка LMX](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lm2#L67)

Статус исполнения проверок: `NOT_RUN`.

<a id="example-capi_21c948acc80dbbdd"></a>
#### Шаблон вызова: `archive\mz_crc32`

Вычисление окончательного CRC-32 для ASCII-строки 123456789.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.mz_ulong: crc
        c.lmx_systems_miniz_readonly_unsigned_char_35cfb557ab: ptr
        size_t: buf_len
        return: c.mz_ulong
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

[Пример LMX](../../docs/core_catalog/bindings/systems_miniz.help.lm2#L56) · [Проверка LMX](../../docs/core_catalog/bindings/systems_miniz.help.lm2#L71)

Статус исполнения проверок: `NOT_RUN`.

### Adler-32

| Аргументы | Назначение и использование |
| --- | --- |
| `buf`, `ptr`, `len`, `buf_len` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `adler` | Предыдущая сумма при продолжении расчёта; для combine передают суммы двух частей и длину второй части, чтобы получить сумму их конкатенации. |
| `arg1`, `arg2`, `arg3` | В безымянных объявлениях zlib позиции crc32_combine/adler32_combine означают сумму первой части, сумму второй и длину второй части; в crc32/adler32 — начальную сумму, буфер и его длину. |

- [`archive\adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L10495)

  **Форма вызова [`adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L10495):**

  ```lm2
  archive\zlib\adler32_combine(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zlib.h:2030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2030)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_dcae325360586b57).

- [`archive\adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L10474)

  **Форма вызова [`adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L10474):**

  ```lm2
  archive\zlib\adler32_combine64(input_arg1 input_arg2 input_arg3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zlib.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1993)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_6f13e96144726dd7).

- [`archive\adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L10443)

  Обновите работающую контрольную сумму Adler-32 byte buf[0..len-1] и верните обновленную контрольную сумму. Значение Adler-32 находится в диапазоне 32-битного integer без знака. Если buf равен Z_NULL, эта function возвращает необходимое начальное значение контрольной суммы.

  **Форма вызова [`adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L10443):**

  ```lm2
  archive\zlib\adler32_z(input_adler input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zlib.h:1820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1820) · [zlib.h:1839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_7c929f7e26849776).

- [`archive\adler32`](../../docs/core_catalog/bindings/archive.lm2#L7338)

  **Форма вызова [`adler32`](../../docs/core_catalog/bindings/archive.lm2#L7338):**

  ```lm2
  archive\miniz\adler32(input_adler input_ptr input_buf_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz.h:583](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_c59c05919ff2347f).

- [`archive\mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L7346)

  mz_adler32() возвращает исходное значение adler-32, которое будет использоваться при вызове с ptr==NULL.

  **Форма вызова [`mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L7346):**

  ```lm2
  archive\miniz\mz_adler32(input_adler input_ptr input_buf_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz.c:38](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.c#L38) · [miniz.h:249](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_b8b4c65c54f7017d).

- [`archive\tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L8528)

  **Форма вызова [`tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L8528):**

  ```lm2
  archive\miniz\tdefl_get_adler32(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [miniz_tdef.h:179](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.ru.md#method-capi_f35053ed03415d0f).

- [`archive\zlib\adler32`](../../docs/core_catalog/bindings/archive.lm2#L10412)

  Эти function не связаны со сжатием, но все равно экспортируются, поскольку могут быть полезны в приложениях, использующих библиотеку сжатия.

  **Форма вызова [`adler32`](../../docs/core_catalog/bindings/archive.lm2#L10412):**

  ```lm2
  archive\zlib\adler32(input_adler input_buf input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [zlib.h:1813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1813) · [zlib.h:1819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.ru.md#method-capi_8a8201965bb8d0b4).

### Хеширование xxHash

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `length` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `statePtr`, `seed`, `src_state`, `dst_state`, `hash`, `src`, `dst` | statePtr хранит потоковый хеш, seed задаёт начальное значение. copyState копирует состояние; canonical-преобразования переводят hash в переносимую байтовую запись и обратно. |

- [`archive\XXH32`](../../docs/core_catalog/bindings/archive.lm2#L1279)

  Вычислите 32-битовый хеш последовательности "length" byte, хранящихся по адресу memory "input". Memory между input и input+length должна быть допустимой (выделенной и доступной для чтения). "seed" можно использовать для предсказуемого изменения результата. Скорость на Core 2 Duo @ 3 GHz (один thread, тест SMHasher): 5.4 GB/s

  **Форма вызова [`XXH32`](../../docs/core_catalog/bindings/archive.lm2#L1279):**

  ```lm2
  archive\lz4\XXH32(input_input input_length input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:164](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L164) · [xxhash.h:169](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_333a3dcb43470d1b).

- [`archive\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2067)

  type результатов XXH по умолчанию — это базовые unsigned bit 32 и 64. Каноническое представление соответствует удобочитаемому соглашению о записи, известному как big-endian (сначала большие цифры). Эти function позволяют преобразовывать результат хеширования в канонический format и обратно. Таким образом, хеш-значения могут быть записаны в файл или buffer, оставаясь сопоставимыми в разных системах.

  **Форма вызова [`XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2067):**

  ```lm2
  archive\lz4\XXH32_canonicalFromHash(input_dst input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.c:559](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L559) · [xxhash.h:205](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_74b63ddd20e0abce).

- [`archive\XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2078)

  **Форма вызова [`XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2078):**

  ```lm2
  archive\lz4\XXH32_copyState(input_dst_state input_src_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:175](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_839cae9e58b5db87).

- [`archive\XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L2372)

  ====== Потоковая передача хеша ======

  **Форма вызова [`XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L2372):**

  ```lm2
  archive\lz4\XXH32_createState()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [xxhash.c:420](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L420) · [xxhash.h:173](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2bc8cd91c141b3fd).

- [`archive\XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L922)

  **Форма вызова [`XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L922):**

  ```lm2
  archive\lz4\XXH32_digest(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:179](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_020d9f7dd118c06e).

- [`archive\XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2518)

  **Форма вызова [`XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2518):**

  ```lm2
  archive\lz4\XXH32_freeState(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:174](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_83575a233cf6f418).

- [`archive\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L912)

  **Форма вызова [`XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L912):**

  ```lm2
  archive\lz4\XXH32_hashFromCanonical(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:206](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_e2a6119f38bb68b7).

- [`archive\XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L2104)

  **Форма вызова [`XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L2104):**

  ```lm2
  archive\lz4\XXH32_reset(input_statePtr input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:177](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_a0f7e7b9b288a477).

- [`archive\XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L2092)

  **Форма вызова [`XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L2092):**

  ```lm2
  archive\lz4\XXH32_update(input_statePtr input_input input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:178](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4ad88edf4fda95e9).

- [`archive\XXH64`](../../docs/core_catalog/bindings/archive.lm2#L1262)

  Вычислив 64-битный хэш последовательности длиной "len", хранящейся по адресу memory "input". "seed" , можно использовать для предсказуемого изменения результата. Эта function работает быстрее в системах с разрядностью 64, но медленнее в системах с разрядностью 32 (см. тест).

  **Форма вызова [`XXH64`](../../docs/core_catalog/bindings/archive.lm2#L1262):**

  ```lm2
  archive\lz4\XXH64(input_input input_length input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:221](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L221) · [xxhash.h:226](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_13faa360c257c582).

- [`archive\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2116)

  ====== Каноническое представление ======

  **Форма вызова [`XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2116):**

  ```lm2
  archive\lz4\XXH64_canonicalFromHash(input_dst input_hash)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.c:1016](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L1016) · [xxhash.h:240](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_4850cb63b001141c).

- [`archive\XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2127)

  **Форма вызова [`XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2127):**

  ```lm2
  archive\lz4\XXH64_copyState(input_dst_state input_src_state)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:232](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_eb9459af6144c1f8).

- [`archive\XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L2381)

  ====== Потоковая передача хеша ======

  **Форма вызова [`XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L2381):**

  ```lm2
  archive\lz4\XXH64_createState()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [xxhash.c:881](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L881) · [xxhash.h:230](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_a45be822702e4ae1).

- [`archive\XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L942)

  **Форма вызова [`XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L942):**

  ```lm2
  archive\lz4\XXH64_digest(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:236](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_c568af6e247c2597).

- [`archive\XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2528)

  **Форма вызова [`XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2528):**

  ```lm2
  archive\lz4\XXH64_freeState(input_statePtr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:231](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_e62966bfeb11cfe7).

- [`archive\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L932)

  **Форма вызова [`XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L932):**

  ```lm2
  archive\lz4\XXH64_hashFromCanonical(input_src)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:241](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_6dc86d289022441e).

- [`archive\XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L2153)

  **Форма вызова [`XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L2153):**

  ```lm2
  archive\lz4\XXH64_reset(input_statePtr input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:234](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_882563d7a1ae60e3).

- [`archive\XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L2141)

  **Форма вызова [`XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L2141):**

  ```lm2
  archive\lz4\XXH64_update(input_statePtr input_input input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [xxhash.h:235](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_2d6bc3e529cc381f).

- [`archive\XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2404)

  ************************************ Версия *************************************

  **Форма вызова [`XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2404):**

  ```lm2
  archive\lz4\XXH_versionNumber()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [xxhash.h:149](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L149) · [xxhash.h:156](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.ru.md#method-capi_06f3187ba047c0ca).

### Хеширование SHA

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `p`, `digest`, `algo` | Состояние SHA, буфер итогового digest и идентификатор варианта алгоритма там, где операция его принимает. |

- [`archive\CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L5214)

  **Форма вызова [`CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L5214):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L689)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_c05ee90bf75eca6f).

- [`archive\CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L5220)

  BoolInt CPU_IsSupported_SHA3(void) {возврат z7_sysctlbyname_Get_BoolInt("hw.optional.armv8_2_sha3"); }

  **Форма вызова [`CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L5220):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA1()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L840) · [CpuArch.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_4a61c69e3932e676).

- [`archive\CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L5225)

  **Форма вызова [`CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L5225):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA2()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L705)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_604b8db1da78dfef).

- [`archive\CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L5230)

  **Форма вызова [`CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L5230):**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA512()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [CpuArch.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L690)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_d09769f6217928f5).

- [`archive\Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L5315)

  вызовите Sha256Prepare() один раз при запуске программы. Он подготавливает все поддерживаемые реализации и определяет самую быструю реализацию.

  **Форма вызова [`Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L5315):**

  ```lm2
  archive\lzma_sdk\Sha256Prepare()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [Sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L77) · [Sha256.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_6058ff26ea4d79ba).

- [`archive\Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L4572)

  **Форма вызова [`Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L4572):**

  ```lm2
  archive\lzma_sdk\Sha256_Final(input_p input_digest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Sha256.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1bf0462f6e2bb8cd).

- [`archive\Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L5882)

  **Форма вызова [`Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L5882):**

  ```lm2
  archive\lzma_sdk\Sha256_Init(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Sha256.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_cac6b8088009928a).

- [`archive\Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L5887)

  **Форма вызова [`Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L5887):**

  ```lm2
  archive\lzma_sdk\Sha256_InitState(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Sha256.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_417b3d3b006effd9).

- [`archive\Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L4587)

  Sha256_SetFunction()

  **Результат:** 0 - значение (алгоритм) не поддерживается, и func_UpdateBlocks не менялось. 1 - func_UpdateBlocks  был установлен в соответствии со значением (алгоритм).

  **Форма вызова [`Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L4587):**

  ```lm2
  archive\lzma_sdk\Sha256_SetFunction(input_p input_algo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Sha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L58) · [Sha256.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_ff5051eb8ecbf20d).

- [`archive\Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L4561)

  **Форма вызова [`Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L4561):**

  ```lm2
  archive\lzma_sdk\Sha256_Update(input_p input_data input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [Sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.ru.md#method-capi_1847108accd55c54).

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
