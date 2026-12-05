# Контрольные суммы

Контрольные суммы — библиотеки LZMA SDK, miniz, xxHash, zip и zlib.

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `archive`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| zip | [Справка](../../docs/core_catalog/bindings/archives_kuba_zip.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L269) | Создание, чтение и дополнение ZIP-архивов через дескриптор архива и явно открытую текущую запись. |
| LZMA SDK | [Справка](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L3441) | Кодирование LZMA/LZMA2, архивные операции и контрольные суммы. |
| zlib | [Справка](../../docs/core_catalog/bindings/base_zlib.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L13469) | Сжатие DEFLATE/zlib, контрольные суммы и потоковое состояние. |
| xxHash | [Справка](../../docs/core_catalog/bindings/systems_lz4.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L1123) | Быстрое сжатие блоков без потерь. |
| miniz | [Справка](../../docs/core_catalog/bindings/systems_miniz.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/archive.lm2#L9339) | Deflate, zlib-совместимое сжатие, ZIP и самостоятельные операции контрольных сумм. |

<a id="purpose-checksums"></a>
## Контрольные суммы

Однократная функция считает сумму всего буфера. Потоковые варианты обновляют состояние по частям; начальное значение и завершающее преобразование зависят от алгоритма. CRC, Adler, xxHash и SHA используют разные состояния и результаты.

### CRC и объединение контрольных сумм

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size`, `buf`, `ptr`, `len`, `buf_len` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `crc`, `crc1`, `crc2`, `op` | Предыдущая сумма при продолжении расчёта; для combine передают суммы двух частей и длину второй части, чтобы получить сумму их конкатенации. |
| `arg1`, `arg2`, `arg3` | В безымянных объявлениях zlib позиции crc32_combine/adler32_combine означают сумму первой части, сумму второй и длину второй части; в crc32/adler32 — начальную сумму, буфер и его длину. |

- [`archive\CPU_IsSupported_CRC32`](../../docs/core_catalog/bindings/archive.lm2#L19029)
- [`archive\Crc64GenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L19044)
- [`archive\Crc64Update`](../../docs/core_catalog/bindings/archive.lm2#L19045)
- [`archive\CrcCalc`](../../docs/core_catalog/bindings/archive.lm2#L19046)
- [`archive\CrcGenerateTable`](../../docs/core_catalog/bindings/archive.lm2#L19047)
- [`archive\CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L19048)
- [`archive\crc32_combine`](../../docs/core_catalog/bindings/archive.lm2#L19417)
- [`archive\crc32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L19418)
- [`archive\crc32_combine_gen`](../../docs/core_catalog/bindings/archive.lm2#L19419)
- [`archive\crc32_combine_gen64`](../../docs/core_catalog/bindings/archive.lm2#L19420)
- [`archive\crc32_combine_op`](../../docs/core_catalog/bindings/archive.lm2#L19421) — Объединить CRC как `crc32_combine()`, используя `op`, полученный из `len2` через `crc32_combine_gen()`.
- [`archive\crc32_z`](../../docs/core_catalog/bindings/archive.lm2#L19422) — Вычислить CRC-32 как `crc32()`, передав длину типа `size_t`.
- [`archive\get_crc_table`](../../docs/core_catalog/bindings/archive.lm2#L19535)
- [`archive\crc32`](../../docs/core_catalog/bindings/archive.lm2#L19416)
- [`archive\mz_crc32`](../../docs/core_catalog/bindings/archive.lm2#L19653) — Получить начальное значение CRC-32 при `ptr = NULL`.
- [`archive\z7_GetFunc_CrcUpdate`](../../docs/core_catalog/bindings/archive.lm2#L19844)
- [`archive\zip_entry_crc32`](../../docs/core_catalog/bindings/archive.lm2#L19884)
- [`archive\zlib\crc32`](../../docs/core_catalog/bindings/archive.lm2#L15280) — Обновить и вернуть контрольную сумму CRC-32 по байтам `buf[0..len-1]`.

<a id="example-capi_bbee104113a18a45"></a>
#### Пример: `archive\CrcCalc`

Вычисление стандартной CRC-32 для девяти ASCII-байтов 123456789.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: archive\lzma_sdk\prepared\CrcCalc(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx#L57) · [Тест на LMX](../../docs/core_catalog/bindings/archives_lzma_sdk.help.lmx#L78)

<a id="example-capi_21c948acc80dbbdd"></a>
#### Пример: `archive\mz_crc32`

Вычисление окончательного CRC-32 для ASCII-строки 123456789.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: archive\miniz\prepared\mz_crc32(request := activeRequest)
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

[Пример на LMX](../../docs/core_catalog/bindings/systems_miniz.help.lmx#L54) · [Тест на LMX](../../docs/core_catalog/bindings/systems_miniz.help.lmx#L70)

### Adler-32

| Аргументы | Назначение и использование |
| --- | --- |
| `buf`, `ptr`, `len`, `buf_len` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `adler` | Предыдущая сумма при продолжении расчёта; для combine передают суммы двух частей и длину второй части, чтобы получить сумму их конкатенации. |
| `arg1`, `arg2`, `arg3` | В безымянных объявлениях zlib позиции crc32_combine/adler32_combine означают сумму первой части, сумму второй и длину второй части; в crc32/adler32 — начальную сумму, буфер и его длину. |

- [`archive\adler32_combine`](../../docs/core_catalog/bindings/archive.lm2#L19369)
- [`archive\adler32_combine64`](../../docs/core_catalog/bindings/archive.lm2#L19370)
- [`archive\adler32_z`](../../docs/core_catalog/bindings/archive.lm2#L19371) — Вычислить Adler-32 как `adler32()`, передав длину типа `size_t`.
- [`archive\adler32`](../../docs/core_catalog/bindings/archive.lm2#L19368)
- [`archive\mz_adler32`](../../docs/core_catalog/bindings/archive.lm2#L19649) — Получить начальное значение Adler-32 при `ptr = NULL`.
- [`archive\tdefl_get_adler32`](../../docs/core_catalog/bindings/archive.lm2#L19773)
- [`archive\zlib\adler32`](../../docs/core_catalog/bindings/archive.lm2#L15270) — Обновить и вернуть контрольную сумму Adler-32 по байтам `buf[0..len-1]`.

### Хеширование xxHash

| Аргументы | Назначение и использование |
| --- | --- |
| `input`, `length` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `statePtr`, `seed`, `src_state`, `dst_state`, `hash`, `src`, `dst` | statePtr хранит потоковый хеш, seed задаёт начальное значение. copyState копирует состояние; canonical-преобразования переводят hash в переносимую байтовую запись и обратно. |

- [`archive\XXH32`](../../docs/core_catalog/bindings/archive.lm2#L19292) — Вычислить 32-битный хеш `length` байтов по адресу `input`.
- [`archive\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L19293)
- [`archive\XXH32_copyState`](../../docs/core_catalog/bindings/archive.lm2#L19294)
- [`archive\XXH32_createState`](../../docs/core_catalog/bindings/archive.lm2#L19295)
- [`archive\XXH32_digest`](../../docs/core_catalog/bindings/archive.lm2#L19296)
- [`archive\XXH32_freeState`](../../docs/core_catalog/bindings/archive.lm2#L19297)
- [`archive\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L19298)
- [`archive\XXH32_reset`](../../docs/core_catalog/bindings/archive.lm2#L19299)
- [`archive\XXH32_update`](../../docs/core_catalog/bindings/archive.lm2#L19300)
- [`archive\XXH64`](../../docs/core_catalog/bindings/archive.lm2#L19301) — Вычислить 64-битный хеш `len` байтов по адресу `input`; `seed` предсказуемо изменяет результат.
- [`archive\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/archive.lm2#L19302)
- [`archive\XXH64_copyState`](../../docs/core_catalog/bindings/archive.lm2#L19303)
- [`archive\XXH64_createState`](../../docs/core_catalog/bindings/archive.lm2#L19304)
- [`archive\XXH64_digest`](../../docs/core_catalog/bindings/archive.lm2#L19305)
- [`archive\XXH64_freeState`](../../docs/core_catalog/bindings/archive.lm2#L19306)
- [`archive\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/archive.lm2#L19307)
- [`archive\XXH64_reset`](../../docs/core_catalog/bindings/archive.lm2#L19308)
- [`archive\XXH64_update`](../../docs/core_catalog/bindings/archive.lm2#L19309)
- [`archive\XXH_versionNumber`](../../docs/core_catalog/bindings/archive.lm2#L19310)

### Хеширование SHA

| Аргументы | Назначение и использование |
| --- | --- |
| `data`, `size` | Байты, по которым вычисляется контрольная сумма, и их длина в байтах. Потоковый update добавляет эту порцию к ранее накопленному состоянию. |
| `p`, `digest`, `algo` | Состояние SHA, буфер итогового digest и идентификатор варианта алгоритма там, где операция его принимает. |

- [`archive\CPU_IsSupported_SHA`](../../docs/core_catalog/bindings/archive.lm2#L19033)
- [`archive\CPU_IsSupported_SHA1`](../../docs/core_catalog/bindings/archive.lm2#L19034)
- [`archive\CPU_IsSupported_SHA2`](../../docs/core_catalog/bindings/archive.lm2#L19035)
- [`archive\CPU_IsSupported_SHA512`](../../docs/core_catalog/bindings/archive.lm2#L19036)
- [`archive\Sha256Prepare`](../../docs/core_catalog/bindings/archive.lm2#L19264)
- [`archive\Sha256_Final`](../../docs/core_catalog/bindings/archive.lm2#L19265)
- [`archive\Sha256_Init`](../../docs/core_catalog/bindings/archive.lm2#L19266)
- [`archive\Sha256_InitState`](../../docs/core_catalog/bindings/archive.lm2#L19267)
- [`archive\Sha256_SetFunction`](../../docs/core_catalog/bindings/archive.lm2#L19268)
- [`archive\Sha256_Update`](../../docs/core_catalog/bindings/archive.lm2#L19269)

[Все группы операторов](../operators.ru.md) · [Архивы и сжатие](archive.ru.md)
