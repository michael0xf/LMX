# Векторные представления

Векторные представления — модуль LMX Static Embeddings.

[Все группы операторов](../operators.ru.md)

Группа: `ml\embedding`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| LMX Static Embeddings | [Справка](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/embeddings_static_embeddings.lm3) | [Каталог](../../docs/core_catalog/catalog/embeddings_static_embeddings.lmx) |

<a id="purpose-utilities"></a>
## Параметры и служебные операции

- [`ml\embedding\lmx_embedding_status_string`](../../docs/core_catalog/catalog/embeddings_static_embeddings.lmx#L41)
- [`ml\embedding\lmx_static_embeddings_encode_ids`](../../docs/core_catalog/catalog/embeddings_static_embeddings.lmx#L42)

<a id="example-capi_1366d11eaa6d7b12"></a>
### Пример: `ml\embedding\lmx_static_embeddings_encode_ids`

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
| `table` | `lmx_embedding_table` со значениями `[1, 0, 0, 1]`, `value_count = 4`, `vocabulary_size = 2` и `dimensions = 2`. |
| `ids` | Два элемента `uint32_t`: `[0, 1]`. |
| `token_count` | `2` — Число идентификаторов токенов. |
| `normalize` | `0` — Сохранить среднее арифметическое без L2-нормализации. |
| `output` | Доступный для записи буфер двух нативных `float`, не перекрывающийся с входом. |
| `output_count` | `2` — Ёмкость выходного буфера в элементах `float`. |

Условия примера:

- Для перечисления `lmx_embedding_status` требуется явное типизированное извлечение: сохранённый план предоставляет `NativeValue`.
- Хранилища таблицы, идентификаторов и выхода должны жить до завершения операции. Выход не должен перекрываться с входами.

В проверке примера ожидается: `0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx)

[Все группы операторов](../operators.ru.md)
