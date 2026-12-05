# Векторные представления

Векторные представления — модуль LMX Static Embeddings.

[Все группы операторов](../operators.ru.md)

Группа: `ml\embedding`.

Из готовой таблицы векторов выбираются строки по идентификаторам и вычисляется их среднее. Параметр `normalize` включает L2-нормализацию результата. Входом служат уже полученные идентификаторы и таблица `float` со строками одинаковой длины.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LMX Static Embeddings | [Справка](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/embeddings_static_embeddings.lm3) | Усреднение векторов из таблицы с необязательной L2-нормализацией. |

<a id="purpose-utilities"></a>
## Средний вектор и результат операции

`lmx_static_embeddings_encode_ids` записывает вектор в предоставленный массив. `lmx_embedding_status_string` поясняет возвращённый код результата.

- `ml\embedding\lmx_embedding_status_string`
- `ml\embedding\lmx_static_embeddings_encode_ids`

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

[Пример на LMX](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx#L70) · [Тест на LMX](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lmx#L102)


[Все группы операторов](../operators.ru.md)
