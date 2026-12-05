# Базы данных во flash-памяти

Базы данных во flash-памяти — библиотека FlashDB.

[Все группы операторов](../operators.ru.md)

Группа: `db\flash`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| FlashDB | [Справка](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3) | [Каталог](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx) |

## Содержание

- [Поиск и чтение записей](#purpose-read)
- [Запись и удаление](#purpose-write)
- [Открытие и параметры хранилища](#purpose-storage)

<a id="purpose-read"></a>
## Поиск и чтение записей

- [`db\flash\fdb_blob_read`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L51)
- [`db\flash\fdb_kv_get`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L55)
- [`db\flash\fdb_kv_get_blob`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L56)
- [`db\flash\fdb_kv_get_obj`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L57)
- [`db\flash\fdb_kv_iterate`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L58)
- [`db\flash\fdb_kv_iterator_init`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L59)
- [`db\flash\fdb_tsl_iter`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L76)
- [`db\flash\fdb_tsl_iter_by_time`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L77)
- [`db\flash\fdb_tsl_iter_reverse`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L78)

<a id="purpose-write"></a>
## Запись и удаление

- [`db\flash\fdb_kv_set`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L61)
- [`db\flash\fdb_kv_set_blob`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L62)
- [`db\flash\fdb_kv_set_default`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L63)
- [`db\flash\fdb_tsl_set_status`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L81)
- [`db\flash\lmx_fdb_set_callbacks`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L84)

<a id="purpose-storage"></a>
## Открытие и параметры хранилища

- [`db\flash\fdb_blob_make`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L50)
- [`db\flash\fdb_calc_crc32`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L52)
- [`db\flash\fdb_kv_del`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L54)
- [`db\flash\fdb_kv_print`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L60)
- [`db\flash\fdb_kv_to_blob`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L64)
- [`db\flash\fdb_kvdb_check`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L65)
- [`db\flash\fdb_kvdb_control`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L66)
- [`db\flash\fdb_kvdb_deinit`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L67)
- [`db\flash\fdb_kvdb_init`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L68)
- [`db\flash\fdb_tsdb_control`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L69)
- [`db\flash\fdb_tsdb_deinit`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L70)
- [`db\flash\fdb_tsdb_init`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L71)
- [`db\flash\fdb_tsl_append`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L72)
- [`db\flash\fdb_tsl_append_with_ts`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L73)
- [`db\flash\fdb_tsl_clean`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L75)
- [`db\flash\fdb_tsl_max_blob_count`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L79)
- [`db\flash\fdb_tsl_query_count`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L80)
- [`db\flash\fdb_tsl_to_blob`](../../docs/core_catalog/catalog/storage_extra_flashdb.lmx#L82)

<a id="example-capi_53cb14645e095a52"></a>
### Пример: `db\flash\fdb_calc_crc32`

Вычисление стандартной CRC-32 девяти ASCII-байтов 123456789 с начальным значением 0.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_flashdb\capi_53cb14645e095a52(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_crc` | `0` — Начальное значение CRC для первого вызова. |
| `arg_buf` | Допустимый доступный для чтения девятибайтовый буфер с ASCII-байтами `123456789`. |
| `arg_size` | `9` — Число байтов без завершающего символа источника. |

Условия примера:

- Вход заимствуется только для чтения. Вычисление CRC не открывает и не меняет базу FlashDB.

В проверке примера ожидается: `3421780262`.

[Пример и проверка результата](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lmx)

[Все группы операторов](../operators.ru.md)
