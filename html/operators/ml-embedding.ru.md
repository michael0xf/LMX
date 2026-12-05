# Векторные представления

[Все группы операторов](../operators.ru.md)

Группа: `ml\embedding`.

<a id="library-embeddings-static-embeddings"></a>
## static_embeddings

Усреднение строк таблицы float вызывающего с построчным хранением и необязательной нормализацией. Токенизация и загрузка модели выполняются отдельно.

[Справка библиотеки](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/embeddings_static_embeddings.lm3) · [Каталог операций](../../docs/core_catalog/catalog/embeddings_static_embeddings.lmx)

### Пример

Усреднение строк [1, 0] и [0, 1] по ID [0, 1] без нормализации даёт [0.5, 0.5].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_embeddings_static_embeddings\capi_1366d11eaa6d7b12(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `table` | lmx\_embedding\_table with values \[1, 0, 0, 1\], value\_count=4, vocabulary\_size=2 and dimensions=2. |
| `ids` | Two uint32\_t elements \[0, 1\]. |
| `token_count` | `2` — Number of token IDs. |
| `normalize` | `0` — Keep the arithmetic mean without L2 normalization. |
| `output` | Writable non-overlapping buffer for two native floats. |
| `output_count` | `2` — Output capacity in float elements. |

Условия примера:

- Admit the lmx\_embedding\_status enum through an explicit typed projection; the saved plan exposes NativeValue.
- All table, ID and output storage remains live until completion; output must not overlap inputs.

В проверке примера ожидается: `0`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ml\embedding\lmx_embedding_status_string`](../../third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L47) | `const char * lmx_embedding_status_string ( lmx_embedding_status status )` |
| [`ml\embedding\lmx_static_embeddings_encode_ids`](../../third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L42) | `lmx_embedding_status lmx_static_embeddings_encode_ids ( const lmx_embedding_table * table , const uint32_t * ids , size_t token_count , int normalize , float * output , size_t output_count )` |

[Все группы операторов](../operators.ru.md)
