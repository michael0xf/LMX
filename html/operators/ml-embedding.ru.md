# Векторные представления

Векторные представления — модуль LMX Static Embeddings.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ml\embedding`.

Из готовой таблицы векторов выбираются строки по идентификаторам и вычисляется их среднее. Параметр `normalize` включает L2-нормализацию результата. Входом служат уже полученные идентификаторы и таблица `float` со строками одинаковой длины.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LMX Static Embeddings | [Справка](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L179) | Усреднение векторов из таблицы с необязательной L2-нормализацией. |

<a id="purpose-utilities"></a>
## Средний вектор и результат операции

`lmx_static_embeddings_encode_ids` записывает вектор в предоставленный массив. `lmx_embedding_status_string` поясняет возвращённый код результата.

| Аргументы | Назначение и использование |
| --- | --- |
| `table` | Таблица: `vocabulary_size` строк по `dimensions` float-значений, последовательно по строкам. |
| `ids`, `token_count` | Массив ID и его длина. Выбираются соответствующие строки; повторяющийся ID учитывается повторно. |
| `normalize` | 0 — средний вектор, 1 — его L2-нормализация; нулевой вектор сохраняется. |
| `output`, `output_count` | Буфер минимум из `dimensions` float-элементов; вместимость задаётся в элементах. |
| `status` | Код результата для текстового описания. |

- [`ml\embedding\lmx_embedding_status_string`](../../docs/core_catalog/bindings/ml.lm2#L187)

  **Форма вызова [`lmx_embedding_status_string`](../../docs/core_catalog/bindings/ml.lm2#L187):**

  ```lm2
  ml\embedding\static_embeddings\lmx_embedding_status_string(input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_static_embeddings.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.ru.md#method-capi_2d81a5a9e0f0d3cc).

- [`ml\embedding\lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/ml.lm2#L208)

  Среднее арифметическое строк, выбранных по идентификаторам, необязательно нормализованное по L2.

  **Форма вызова [`lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/ml.lm2#L208):**

  ```lm2
  ml\embedding\static_embeddings\lmx_static_embeddings_encode_ids(input_table input_ids input_token_count input_normalize input_output input_output_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [lmx_static_embeddings.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L27) · [lmx_static_embeddings.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.ru.md#method-capi_1366d11eaa6d7b12).

<a id="example-capi_1366d11eaa6d7b12"></a>
### Шаблон вызова: `ml\embedding\lmx_static_embeddings_encode_ids`

Усреднение строк [1, 0] и [0, 1] по ID [0, 1] без нормализации даёт [0.5, 0.5].

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_embeddings_static_embeddings_readonly_lmx_embedding_table_f0a06efe9e: table
        c.lmx_embeddings_static_embeddings_readonly_uint32_t_a151c2d01e: ids
        size_t: token_count
        int: normalize
        @float: output
        size_t: output_count
        return: c.lmx_embedding_status
        run:
            return: ml\embedding\lmx_static_embeddings_encode_ids(table ids token_count normalize output output_count)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `table` | lmx_embedding_table with values [1, 0, 0, 1], value_count=4, vocabulary_size=2 and dimensions=2. |
| `ids` | Two uint32_t elements [0, 1]. |
| `token_count` | `2` — Number of token IDs. |
| `normalize` | `0` — Keep the arithmetic mean without L2 normalization. |
| `output` | Writable non-overlapping buffer for two native floats. |
| `output_count` | `2` — Output capacity in float elements. |

Условия этого примера:

- All table, ID and output storage remains live until completion; output must not overlap inputs.

Проверка ожидает нативный результат: `0`.

Проверка наблюдает результат и выходные данные:

| Наблюдение | Ожидается |
| --- | --- |
| Read output[0] through an admitted float-buffer observer. | `0.5` |
| Read output[1] through an admitted float-buffer observer. | `0.5` |

[Пример LMX](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2#L75) · [Проверка LMX](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2#L105)

Статус исполнения проверок: `NOT_RUN`.
