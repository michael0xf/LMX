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

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_CRC32()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [CpuArch.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L695)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_95ae6796c331c2a8).

- [`archive\Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L5279)

  extern UInt64 g_Crc64Table[];

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Crc64GenerateTable()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [XzCrc64.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L13) · [XzCrc64.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L15)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bdf8aa0eb25c6746).

- [`archive\Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L3472)

  #define CRC64_UPDATE_BYTE(crc, b) (g_Crc64Table[((crc) ^ (b)) & 0xFF] ^ ((crc) >> 8))

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Crc64Update(crc := input_crc; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [XzCrc64.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L19) · [XzCrc64.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/XzCrc64.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d653177390a6a770).

- [`archive\CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L3634)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CrcCalc(data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [7zCrc.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_bbee104113a18a45).

- [`archive\CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L5296)

  Call CrcGenerateTable one time before other CRC functions

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CrcGenerateTable()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [7zCrc.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L13) · [7zCrc.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_191acfa161c0b61d).

- [`archive\CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L3431)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CrcUpdate(crc := input_crc; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [7zCrc.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ab260654a8551074).

- [`archive\crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L10502)

  **Форма вызова:**

  ```lm2
  archive\zlib\crc32_combine(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:2031](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2031)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_1ed8b56517cc7169).

- [`archive\crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L10481)

  **Форма вызова:**

  ```lm2
  archive\zlib\crc32_combine64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1994)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_a41f845b98b94ab5).

- [`archive\crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L10050)

  **Форма вызова:**

  ```lm2
  archive\zlib\crc32_combine_gen(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:2032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2032)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_1edb3d5c722d3869).

- [`archive\crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L10040)

  **Форма вызова:**

  ```lm2
  archive\zlib\crc32_combine_gen64(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1995)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_593e8de0636544ff).

- [`archive\crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L10017)

  ZEXTERN uLong ZEXPORT crc32_combine_gen(z_off_t len2);

  **Форма вызова:**

  ```lm2
  archive\zlib\crc32_combine_op(crc1 := input_crc1; crc2 := input_crc2; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1893) · [zlib.h:1900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1900)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b5abdd00091862fc).

- [`archive\crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L10460)

  Update a running CRC-32 with the bytes buf[0..len-1] and return the updated CRC-32. A CRC-32 value is in the range of a 32-bit unsigned integer. If buf is Z_NULL, this function returns the required initial value for the crc. Pre- and post-conditioning (one's complement) is performed within this function so it shouldn't be done by the application.

  **Форма вызова:**

  ```lm2
  archive\zlib\crc32_z(crc := input_crc; buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1859) · [zlib.h:1876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_b0e53a585b0dc546).

- [`archive\get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L11106)

  ========================================================================= This function can be used by asm versions of crc32(), and to force the generation of the CRC tables in a threaded application.

  **Форма вызова:**

  ```lm2
  archive\zlib\get_crc_table()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crc32.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/crc32.c#L478) · [zlib.h:2046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2046)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_556216ec025c953e).

- [`archive\crc32`](../../docs/core_catalog/bindings/archive.lm2#L7359)

  **Форма вызова:**

  ```lm2
  archive\miniz\crc32(crc := input_crc; ptr := input_ptr; buf_len := input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.h:578](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L578)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_d0506acf5bd86049).

- [`archive\mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L7367)

  mz_crc32() returns the initial CRC-32 value to use when called with ptr==NULL.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_crc32(crc := input_crc; ptr := input_ptr; buf_len := input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.h:253](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L253) · [miniz.h:254](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_21c948acc80dbbdd).

- [`archive\z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L6072)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\z7_GetFunc_CrcUpdate(algo := input_algo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [7zCrc.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/7zCrc.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_a7286ebdd682fea0).

- [`archive\zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L300)

  Returns CRC-32 checksum of the current zip entry.

  **Результат:** the CRC-32 checksum.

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT; bundled miniz retains MIT and Unlicense notices. Execution: NOT_RUN. Source prerequisites: Имена файлов/архива и режим CLI задаются аргументами.

  Источник: [zip.h:362](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L362) · [zip.h:369](https://github.com/kuba--/zip/blob/5f68005531b1505129baa27de2dfbf26c0d4172a/src/zip.h#L369)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_kuba_zip.md#method-capi_f38e3feb24123668).

- [`archive\zlib\crc32`](../../docs/core_catalog/bindings/archive.lm2#L10426)

  ZEXTERN uLong ZEXPORT adler32_combine(uLong adler1, uLong adler2, z_off_t len2);

  **Форма вызова:**

  ```lm2
  archive\zlib\crc32(crc := input_crc; buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1846) · [zlib.h:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1858)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_339deaaf0dc42c50).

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
            return: archive\CrcCalc(data := data; size := size)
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
            return: archive\mz_crc32(crc := crc; ptr := ptr; buf_len := buf_len)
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

  **Форма вызова:**

  ```lm2
  archive\zlib\adler32_combine(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:2030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L2030)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_dcae325360586b57).

- [`archive\adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L10474)

  **Форма вызова:**

  ```lm2
  archive\zlib\adler32_combine64(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1993)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_6f13e96144726dd7).

- [`archive\adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L10443)

  Update a running Adler-32 checksum with the bytes buf[0..len-1] and return the updated checksum. An Adler-32 value is in the range of a 32-bit unsigned integer. If buf is Z_NULL, this function returns the required initial value for the checksum.

  **Форма вызова:**

  ```lm2
  archive\zlib\adler32_z(adler := input_adler; buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1820) · [zlib.h:1839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1839)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_7c929f7e26849776).

- [`archive\adler32`](../../docs/core_catalog/bindings/archive.lm2#L7338)

  **Форма вызова:**

  ```lm2
  archive\miniz\adler32(adler := input_adler; ptr := input_ptr; buf_len := input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.h:583](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L583)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_c59c05919ff2347f).

- [`archive\mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L7346)

  mz_adler32() returns the initial adler-32 value to use when called with ptr==NULL.

  **Форма вызова:**

  ```lm2
  archive\miniz\mz_adler32(adler := input_adler; ptr := input_ptr; buf_len := input_buf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz.c:38](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.c#L38) · [miniz.h:249](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz.h#L249)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_b8b4c65c54f7017d).

- [`archive\tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L8528)

  **Форма вызова:**

  ```lm2
  archive\miniz\tdefl_get_adler32(d := input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [miniz_tdef.h:179](https://github.com/richgel999/miniz/blob/77d0dce8627735138c51770d1799a1ef48f2117d/miniz_tdef.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_miniz.md#method-capi_f35053ed03415d0f).

- [`archive\zlib\adler32`](../../docs/core_catalog/bindings/archive.lm2#L10412)

  These functions are not related to compression but are exported anyway because they might be useful in applications using the compression library.

  **Форма вызова:**

  ```lm2
  archive\zlib\adler32(adler := input_adler; buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [zlib.h:1813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1813) · [zlib.h:1819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/zlib/zlib.h#L1819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_zlib.md#method-capi_8a8201965bb8d0b4).

### Хеширование xxHash

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `length` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `statePtr`, `seed`, `src_state`, `dst_state`, `hash`, `src`, `dst` | statePtr хранит потоковый хеш, seed задаёт начальное значение. copyState копирует состояние; canonical-преобразования переводят hash в переносимую байтовую запись и обратно. |

- [`archive\XXH32`](../../docs/core_catalog/bindings/archive.lm2#L1279)

  Calculate the 32-bit hash of sequence "length" bytes stored at memory address "input". The memory between input & input+length must be valid (allocated and read-accessible). "seed" can be used to alter the result predictably. Speed on Core 2 Duo @ 3 GHz (single thread, SMHasher benchmark) : 5.4 GB/s

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH32(input := input_input; length := input_length; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:164](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L164) · [xxhash.h:169](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_333a3dcb43470d1b).

- [`archive\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2067)

  Default XXH result types are basic unsigned 32 and 64 bits. The canonical representation follows human-readable write convention, aka big-endian (large digits first). These functions allow transformation of hash result into and from its canonical format. This way, hash values can be written into a file or buffer, remaining comparable across different systems.

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH32_canonicalFromHash(dst := input_dst; hash := input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.c:559](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L559) · [xxhash.h:205](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L205)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_74b63ddd20e0abce).

- [`archive\XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2078)

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH32_copyState(dst_state := input_dst_state; src_state := input_src_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:175](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_839cae9e58b5db87).

- [`archive\XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L2372)

  ====== Hash streaming ======

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH32_createState()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xxhash.c:420](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L420) · [xxhash.h:173](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2bc8cd91c141b3fd).

- [`archive\XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L922)

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH32_digest(statePtr := input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:179](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L179)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_020d9f7dd118c06e).

- [`archive\XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2518)

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH32_freeState(statePtr := input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:174](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_83575a233cf6f418).

- [`archive\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L912)

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH32_hashFromCanonical(src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:206](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_e2a6119f38bb68b7).

- [`archive\XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L2104)

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH32_reset(statePtr := input_statePtr; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:177](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_a0f7e7b9b288a477).

- [`archive\XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L2092)

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH32_update(statePtr := input_statePtr; input := input_input; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:178](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L178)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4ad88edf4fda95e9).

- [`archive\XXH64`](../../docs/core_catalog/bindings/archive.lm2#L1262)

  Calculate the 64-bit hash of sequence of length "len" stored at memory address "input". "seed" can be used to alter the result predictably. This function runs faster on 64-bit systems, but slower on 32-bit systems (see benchmark).

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH64(input := input_input; length := input_length; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:221](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L221) · [xxhash.h:226](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L226)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_13faa360c257c582).

- [`archive\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L2116)

  ====== Canonical representation ======

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH64_canonicalFromHash(dst := input_dst; hash := input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.c:1016](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L1016) · [xxhash.h:240](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L240)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_4850cb63b001141c).

- [`archive\XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L2127)

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH64_copyState(dst_state := input_dst_state; src_state := input_src_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:232](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_eb9459af6144c1f8).

- [`archive\XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L2381)

  ====== Hash Streaming ======

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH64_createState()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xxhash.c:881](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.c#L881) · [xxhash.h:230](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L230)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_a45be822702e4ae1).

- [`archive\XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L942)

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH64_digest(statePtr := input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:236](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L236)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_c568af6e247c2597).

- [`archive\XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L2528)

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH64_freeState(statePtr := input_statePtr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:231](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L231)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_e62966bfeb11cfe7).

- [`archive\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L932)

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH64_hashFromCanonical(src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:241](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_6dc86d289022441e).

- [`archive\XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L2153)

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH64_reset(statePtr := input_statePtr; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:234](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_882563d7a1ae60e3).

- [`archive\XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L2141)

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH64_update(statePtr := input_statePtr; input := input_input; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [xxhash.h:235](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L235)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_2d6bc3e529cc381f).

- [`archive\XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L2404)

  ************************************ Version *************************************

  **Форма вызова:**

  ```lm2
  archive\lz4\XXH_versionNumber()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [xxhash.h:149](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L149) · [xxhash.h:156](https://github.com/lz4/lz4/blob/aa4647fad575d01a874aaaadcdbe8e6a40e072f5/lib/xxhash.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_lz4.md#method-capi_06f3187ba047c0ca).

### Хеширование SHA

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `p`, `digest`, `algo` | Состояние SHA, буфер итогового digest и идентификатор варианта алгоритма там, где операция его принимает. |

- [`archive\CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L5214)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [CpuArch.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L689)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_c05ee90bf75eca6f).

- [`archive\CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L5220)

  BoolInt CPU_IsSupported_SHA3(void) { return z7_sysctlbyname_Get_BoolInt("hw.optional.armv8_2_sha3"); }

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA1()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [CpuArch.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.c#L840) · [CpuArch.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_4a61c69e3932e676).

- [`archive\CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L5225)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA2()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [CpuArch.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L705)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_604b8db1da78dfef).

- [`archive\CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L5230)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\CPU_IsSupported_SHA512()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [CpuArch.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/CpuArch.h#L690)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_d09769f6217928f5).

- [`archive\Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L5315)

  call Sha256Prepare() once at program start. It prepares all supported implementations, and detects the fastest implementation.

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Sha256Prepare()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [Sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L77) · [Sha256.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_6058ff26ea4d79ba).

- [`archive\Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L4572)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Sha256_Final(p := input_p; digest := input_digest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Sha256.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1bf0462f6e2bb8cd).

- [`archive\Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L5882)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Sha256_Init(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Sha256.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_cac6b8088009928a).

- [`archive\Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L5887)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Sha256_InitState(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Sha256.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_417b3d3b006effd9).

- [`archive\Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L4587)

  Sha256_SetFunction()

  **Результат:** 0 - (algo) value is not supported, and func_UpdateBlocks was not changed
  1 - func_UpdateBlocks was set according (algo) value.

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Sha256_SetFunction(p := input_p; algo := input_algo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Sha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L58) · [Sha256.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_ff5051eb8ecbf20d).

- [`archive\Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L4561)

  **Форма вызова:**

  ```lm2
  archive\lzma_sdk\Sha256_Update(p := input_p; data := input_data; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [Sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lzma_sdk/C/Sha256.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/archives_lzma_sdk.md#method-capi_1847108accd55c54).

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
