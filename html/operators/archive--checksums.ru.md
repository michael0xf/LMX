# Контрольные суммы

Контрольные суммы — библиотеки LZMA SDK, miniz, xxHash, zip и zlib.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| zip | [Справка](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_kuba_zip.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_kuba_zip.lmx) |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | [Каталог](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx) |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_zlib.lm3) | [Каталог](../../docs/core_catalog/catalog/base_zlib.lmx) |
| xxHash | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_lz4.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_lz4.lmx) |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_miniz.lm3) | [Каталог](../../docs/core_catalog/catalog/systems_miniz.lmx) |

<a id="purpose-checksums"></a>
## Контрольные суммы

- [`archive\CPU_IsSupported_CRC32`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L136)
- [`archive\CPU_IsSupported_SHA`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L140)
- [`archive\CPU_IsSupported_SHA1`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L142)
- [`archive\CPU_IsSupported_SHA2`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L144)
- [`archive\CPU_IsSupported_SHA512`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L145)
- [`archive\Crc64GenerateTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L160)
- [`archive\Crc64Update`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L161)
- [`archive\CrcCalc`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L162)
- [`archive\CrcGenerateTable`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L163)
- [`archive\CrcUpdate`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L164)
- [`archive\MatchFinder_Init_HighHash`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L324)
- [`archive\MatchFinder_Init_LowHash`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L325)
- [`archive\Sha256Prepare`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L439)
- [`archive\Sha256_Final`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L440)
- [`archive\Sha256_Init`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L441)
- [`archive\Sha256_InitState`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L442)
- [`archive\Sha256_SetFunction`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L443)
- [`archive\Sha256_Update`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L444)
- [`archive\XXH32`](../../docs/core_catalog/catalog/systems_lz4.lmx#L167) — Вычислить 32-битный хеш `length` байтов по адресу `input`.
- [`archive\XXH32_canonicalFromHash`](../../docs/core_catalog/catalog/systems_lz4.lmx#L168)
- [`archive\XXH32_copyState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L169)
- [`archive\XXH32_createState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L170)
- [`archive\XXH32_digest`](../../docs/core_catalog/catalog/systems_lz4.lmx#L171)
- [`archive\XXH32_freeState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L172)
- [`archive\XXH32_hashFromCanonical`](../../docs/core_catalog/catalog/systems_lz4.lmx#L173)
- [`archive\XXH32_reset`](../../docs/core_catalog/catalog/systems_lz4.lmx#L174)
- [`archive\XXH32_update`](../../docs/core_catalog/catalog/systems_lz4.lmx#L175)
- [`archive\XXH64`](../../docs/core_catalog/catalog/systems_lz4.lmx#L176) — Вычислить 64-битный хеш `len` байтов по адресу `input`; `seed` предсказуемо изменяет результат.
- [`archive\XXH64_canonicalFromHash`](../../docs/core_catalog/catalog/systems_lz4.lmx#L177)
- [`archive\XXH64_copyState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L178)
- [`archive\XXH64_createState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L179)
- [`archive\XXH64_digest`](../../docs/core_catalog/catalog/systems_lz4.lmx#L180)
- [`archive\XXH64_freeState`](../../docs/core_catalog/catalog/systems_lz4.lmx#L181)
- [`archive\XXH64_hashFromCanonical`](../../docs/core_catalog/catalog/systems_lz4.lmx#L182)
- [`archive\XXH64_reset`](../../docs/core_catalog/catalog/systems_lz4.lmx#L183)
- [`archive\XXH64_update`](../../docs/core_catalog/catalog/systems_lz4.lmx#L184)
- [`archive\XXH_versionNumber`](../../docs/core_catalog/catalog/systems_lz4.lmx#L187)
- [`archive\adler32_combine`](../../docs/core_catalog/catalog/base_zlib.lmx#L53)
- [`archive\adler32_combine64`](../../docs/core_catalog/catalog/base_zlib.lmx#L54)
- [`archive\adler32_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L55) — Вычислить Adler-32 как `adler32()`, передав длину типа `size_t`.
- [`archive\crc32_combine`](../../docs/core_catalog/catalog/base_zlib.lmx#L65)
- [`archive\crc32_combine64`](../../docs/core_catalog/catalog/base_zlib.lmx#L66)
- [`archive\crc32_combine_gen`](../../docs/core_catalog/catalog/base_zlib.lmx#L68)
- [`archive\crc32_combine_gen64`](../../docs/core_catalog/catalog/base_zlib.lmx#L69)
- [`archive\crc32_combine_op`](../../docs/core_catalog/catalog/base_zlib.lmx#L70) — Объединить CRC как `crc32_combine()`, используя `op`, полученный из `len2` через `crc32_combine_gen()`.
- [`archive\crc32_z`](../../docs/core_catalog/catalog/base_zlib.lmx#L71) — Вычислить CRC-32 как `crc32()`, передав длину типа `size_t`.
- [`archive\get_crc_table`](../../docs/core_catalog/catalog/base_zlib.lmx#L92)
- [`archive\miniz__adler32`](../../docs/core_catalog/catalog/systems_miniz.lmx#L65)
- [`archive\miniz__crc32`](../../docs/core_catalog/catalog/systems_miniz.lmx#L70)
- [`archive\mz_adler32`](../../docs/core_catalog/catalog/systems_miniz.lmx#L86) — Получить начальное значение Adler-32 при `ptr = NULL`.
- [`archive\mz_crc32`](../../docs/core_catalog/catalog/systems_miniz.lmx#L91) — Получить начальное значение CRC-32 при `ptr = NULL`.
- [`archive\tdefl_get_adler32`](../../docs/core_catalog/catalog/systems_miniz.lmx#L199)
- [`archive\z7_GetFunc_CrcUpdate`](../../docs/core_catalog/catalog/archives_lzma_sdk.lmx#L602)
- [`archive\zip_entry_crc32`](../../docs/core_catalog/catalog/archives_kuba_zip.lmx#L52)
- [`archive\zlib__adler32`](../../docs/core_catalog/catalog/base_zlib.lmx#L51) — Обновить и вернуть контрольную сумму Adler-32 по байтам `buf[0..len-1]`.
- [`archive\zlib__crc32`](../../docs/core_catalog/catalog/base_zlib.lmx#L63) — Обновить и вернуть контрольную сумму CRC-32 по байтам `buf[0..len-1]`.

<a id="example-capi_bbee104113a18a45"></a>
### Пример: `archive\CrcCalc`

Вычисление стандартной CRC-32 для девяти ASCII-байтов 123456789.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_archives_lzma_sdk\capi_bbee104113a18a45(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `data` | `"123456789"` — Доступный для чтения нативный буфер из девяти ASCII-байтов `123456789`. |
| `size` | `9` — Число байтов без завершающего нуля. |

Условия примера:

- Перед обработкой запросов контрольной суммы один раз вызовите `CrcGenerateTable`; входной буфер должен жить до завершения вызова.
- В просмотренном объявлении возвращаемый `UInt32` скрыт за `Z7_FASTCALL`. Перед декодированием результата требуется его точный беззнаковый 32-битный ABI.

В проверке примера ожидается: `3421780262`.

[Пример и проверка результата](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx)

<a id="example-capi_21c948acc80dbbdd"></a>
### Пример: `archive\mz_crc32`

Вычисление окончательного CRC-32 для ASCII-строки 123456789.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_miniz\capi_21c948acc80dbbdd(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_crc` | `0` — Начальный накопитель CRC для нового входа. |
| `arg_ptr` | Доступный для чтения байтовый буфер с девятью ASCII-цифрами `123456789`. |
| `arg_buf_len` | `9` — Точная длина входа в байтах. |

Условия примера:

- Вызов контрольной суммы заимствует байты и не выделяет состояние архива или компрессора.

В проверке примера ожидается: `3421780262`.

[Пример и проверка результата](../../docs/core_catalog/bindings/systems_miniz.help.lmx)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
