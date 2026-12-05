# Базы данных во flash-памяти

Базы данных во flash-памяти — библиотека FlashDB.

[Все группы операторов](../operators.ru.md)

Группа: `db\flash`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| FlashDB | [Справка](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3) | Встраиваемое хранилище ключ/значение и временных рядов с CRC-защитой сохранённых записей. |

## Содержание

- [Поиск и чтение записей](#purpose-read)
- [Запись и удаление](#purpose-write)
- [Открытие и параметры хранилища](#purpose-storage)

<a id="purpose-read"></a>
## Поиск и чтение записей

FlashDB предоставляет поиск значения по ключу и обход журнала временных записей. Для blob отдельно задают буфер и проверяют фактический размер прочитанных данных.

- `db\flash\fdb_blob_read`
- `db\flash\fdb_kv_get`
- `db\flash\fdb_kv_get_blob`
- `db\flash\fdb_kv_get_obj`
- `db\flash\fdb_kv_iterate`
- `db\flash\fdb_kv_iterator_init`
- `db\flash\fdb_tsl_iter`
- `db\flash\fdb_tsl_iter_by_time`
- `db\flash\fdb_tsl_iter_reverse`

<a id="purpose-write"></a>
## Запись и удаление

Ключи обновляются значениями или blob. Журнальные записи имеют отдельный статус, который меняют после обработки; доступ к flash выполняют обработчики приложения.

- `db\flash\fdb_kv_set`
- `db\flash\fdb_kv_set_blob`
- `db\flash\fdb_kv_set_default`
- `db\flash\fdb_tsl_set_status`
- `db\flash\lmx_fdb_set_callbacks`

<a id="purpose-storage"></a>
## Открытие и параметры хранилища

KVDB хранит пары ключ–значение, TSDB — записи с временными метками. Каждое хранилище инициализируют с его настройками и завершают соответствующей операцией; CRC обслуживает сохранность записей.

- `db\flash\fdb_blob_make`
- `db\flash\fdb_calc_crc32`
- `db\flash\fdb_kv_del`
- `db\flash\fdb_kv_print`
- `db\flash\fdb_kv_to_blob`
- `db\flash\fdb_kvdb_check`
- `db\flash\fdb_kvdb_control`
- `db\flash\fdb_kvdb_deinit`
- `db\flash\fdb_kvdb_init`
- `db\flash\fdb_tsdb_control`
- `db\flash\fdb_tsdb_deinit`
- `db\flash\fdb_tsdb_init`
- `db\flash\fdb_tsl_append`
- `db\flash\fdb_tsl_append_with_ts`
- `db\flash\fdb_tsl_clean`
- `db\flash\fdb_tsl_max_blob_count`
- `db\flash\fdb_tsl_query_count`
- `db\flash\fdb_tsl_to_blob`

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

[Пример на LMX](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lmx#L69)

[Все группы операторов](../operators.ru.md)
