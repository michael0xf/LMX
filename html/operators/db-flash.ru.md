# Базы данных во flash-памяти

Базы данных во flash-памяти — библиотека FlashDB.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `db`, `key`, `itr`, `blob`, `kv` | База FlashDB, ключ или текущая запись итератора. Blob описывает данные и доступный буфер для значения переменной длины. |
| `cb`, `cb_arg`, `from`, `to` | Обработчики обхода, блокировки и времени с пользовательскими данными. from/to задают диапазон временных меток, status — состояние журнальной записи; cmd/arg передают управляющий запрос. |

- [`db\flash\fdb_blob_read`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L311)
- [`db\flash\fdb_kv_get`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L351)
- [`db\flash\fdb_kv_get_blob`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L364)
- [`db\flash\fdb_kv_get_obj`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L378)
- [`db\flash\fdb_kv_iterate`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L392)
- [`db\flash\fdb_kv_iterator_init`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L405)
- [`db\flash\fdb_tsl_iter`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L619)
- [`db\flash\fdb_tsl_iter_by_time`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L633)
- [`db\flash\fdb_tsl_iter_reverse`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L649)

<a id="purpose-write"></a>
## Запись и удаление

Ключи обновляются значениями или blob. Журнальные записи имеют отдельный статус, который меняют после обработки; доступ к flash выполняют обработчики приложения.

| Аргументы | Назначение и использование |
| --- | --- |
| `db`, `key`, `tsl`, `blob` | База FlashDB, ключ или текущая запись итератора. Blob описывает данные и доступный буфер для значения переменной длины. |
| `value` | Значение и его буфер, начальные пары key/value либо имя и путь хранилища. max_len ограничивает длину записи TSDB. |
| `lock`, `unlock`, `status` | Обработчики обхода, блокировки и времени с пользовательскими данными. from/to задают диапазон временных меток, status — состояние журнальной записи; cmd/arg передают управляющий запрос. |

- [`db\flash\fdb_kv_set`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L430)
- [`db\flash\fdb_kv_set_blob`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L444)
- [`db\flash\fdb_kv_set_default`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L458)
- [`db\flash\fdb_tsl_set_status`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L690)
- [`db\flash\lmx_fdb_set_callbacks`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L717)

<a id="purpose-storage"></a>
## Открытие и параметры хранилища

KVDB хранит пары ключ–значение, TSDB — записи с временными метками. Каждое хранилище инициализируют с его настройками и завершают соответствующей операцией; CRC обслуживает сохранность записей.

| Аргументы | Назначение и использование |
| --- | --- |
| `db`, `blob`, `key`, `kv`, `tsl` | База FlashDB, ключ или текущая запись итератора. Blob описывает данные и доступный буфер для значения переменной длины. |
| `name`, `path`, `value_buf`, `buf_len`, `buf`, `size`, `default_kv`, `max_len` | Значение и его буфер, начальные пары key/value либо имя и путь хранилища. max_len ограничивает длину записи TSDB. |
| `user_data`, `cmd`, `arg`, `get_time`, `status`, `from`, `to`, `timestamp` | Обработчики обхода, блокировки и времени с пользовательскими данными. from/to задают диапазон временных меток, status — состояние журнальной записи; cmd/arg передают управляющий запрос. |

- [`db\flash\fdb_blob_make`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L297)
- [`db\flash\fdb_calc_crc32`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L324)
- [`db\flash\fdb_kv_del`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L338)
- [`db\flash\fdb_kv_print`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L418)
- [`db\flash\fdb_kv_to_blob`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L470)
- [`db\flash\fdb_kvdb_check`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L483)
- [`db\flash\fdb_kvdb_control`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L495)
- [`db\flash\fdb_kvdb_deinit`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L509)
- [`db\flash\fdb_kvdb_init`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L521)
- [`db\flash\fdb_tsdb_control`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L537)
- [`db\flash\fdb_tsdb_deinit`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L551)
- [`db\flash\fdb_tsdb_init`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L563)
- [`db\flash\fdb_tsl_append`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L580)
- [`db\flash\fdb_tsl_append_with_ts`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L593)
- [`db\flash\fdb_tsl_clean`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L607)
- [`db\flash\fdb_tsl_max_blob_count`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L663)
- [`db\flash\fdb_tsl_query_count`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L675)
- [`db\flash\fdb_tsl_to_blob`](../../docs/core_catalog/bindings/storage_extra_flashdb.lm3#L704)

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
