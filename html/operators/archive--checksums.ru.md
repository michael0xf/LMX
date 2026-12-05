# Контрольные суммы

Контрольные суммы — библиотеки LZMA SDK, miniz, xxHash, zip и zlib.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| zip | [Справка](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_kuba_zip.lm3) | Создание, чтение и дополнение ZIP-архивов через дескриптор архива и явно открытую текущую запись. |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archives_lzma_sdk.lm3) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_zlib.lm3) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| xxHash | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_lz4.lm3) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_miniz.lm3) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |

<a id="purpose-checksums"></a>
## Контрольные суммы

Однократная функция считает сумму всего буфера. Потоковые варианты обновляют состояние по частям; начальное значение и завершающее преобразование зависят от алгоритма. CRC, Adler, xxHash и SHA используют разные состояния и результаты.

### CRC и объединение контрольных сумм

- `archive\CPU_IsSupported_CRC32`
- `archive\Crc64GenerateTable`
- `archive\Crc64Update`
- `archive\CrcCalc`
- `archive\CrcGenerateTable`
- `archive\CrcUpdate`
- `archive\crc32_combine`
- `archive\crc32_combine64`
- `archive\crc32_combine_gen`
- `archive\crc32_combine_gen64`
- `archive\crc32_combine_op` — Объединить CRC как `crc32_combine()`, используя `op`, полученный из `len2` через `crc32_combine_gen()`.
- `archive\crc32_z` — Вычислить CRC-32 как `crc32()`, передав длину типа `size_t`.
- `archive\get_crc_table`
- `archive\miniz__crc32`
- `archive\mz_crc32` — Получить начальное значение CRC-32 при `ptr = NULL`.
- `archive\z7_GetFunc_CrcUpdate`
- `archive\zip_entry_crc32`
- `archive\zlib__crc32` — Обновить и вернуть контрольную сумму CRC-32 по байтам `buf[0..len-1]`.

<a id="example-capi_bbee104113a18a45"></a>
#### Пример: `archive\CrcCalc`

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

[Пример на LMX](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx#L55) · [Тест на LMX](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx#L77)

<a id="example-capi_21c948acc80dbbdd"></a>
#### Пример: `archive\mz_crc32`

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

[Пример на LMX](../../docs/core_catalog/bindings/systems_miniz.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/systems_miniz.help.lmx#L69)

### Adler-32

- `archive\adler32_combine`
- `archive\adler32_combine64`
- `archive\adler32_z` — Вычислить Adler-32 как `adler32()`, передав длину типа `size_t`.
- `archive\miniz__adler32`
- `archive\mz_adler32` — Получить начальное значение Adler-32 при `ptr = NULL`.
- `archive\tdefl_get_adler32`
- `archive\zlib__adler32` — Обновить и вернуть контрольную сумму Adler-32 по байтам `buf[0..len-1]`.

### Хеширование xxHash

- `archive\XXH32` — Вычислить 32-битный хеш `length` байтов по адресу `input`.
- `archive\XXH32_canonicalFromHash`
- `archive\XXH32_copyState`
- `archive\XXH32_createState`
- `archive\XXH32_digest`
- `archive\XXH32_freeState`
- `archive\XXH32_hashFromCanonical`
- `archive\XXH32_reset`
- `archive\XXH32_update`
- `archive\XXH64` — Вычислить 64-битный хеш `len` байтов по адресу `input`; `seed` предсказуемо изменяет результат.
- `archive\XXH64_canonicalFromHash`
- `archive\XXH64_copyState`
- `archive\XXH64_createState`
- `archive\XXH64_digest`
- `archive\XXH64_freeState`
- `archive\XXH64_hashFromCanonical`
- `archive\XXH64_reset`
- `archive\XXH64_update`
- `archive\XXH_versionNumber`

### Хеширование SHA

- `archive\CPU_IsSupported_SHA`
- `archive\CPU_IsSupported_SHA1`
- `archive\CPU_IsSupported_SHA2`
- `archive\CPU_IsSupported_SHA512`
- `archive\Sha256Prepare`
- `archive\Sha256_Final`
- `archive\Sha256_Init`
- `archive\Sha256_InitState`
- `archive\Sha256_SetFunction`
- `archive\Sha256_Update`

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
