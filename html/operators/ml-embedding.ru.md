# Векторные представления

Векторные представления — модуль LMX Static Embeddings.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ml\embedding`.

Из готовой таблицы векторов выбираются строки по идентификаторам и вычисляется их среднее. Параметр `normalize` включает L2-нормализацию результата. Входом служат уже полученные идентификаторы и таблица `float` со строками одинаковой длины.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LMX Static Embeddings | [Справка](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L209) | Усреднение векторов из таблицы с необязательной L2-нормализацией. |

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

- [`ml\embedding\lmx_embedding_status_string`](../../docs/core_catalog/bindings/ml.lm2#L237)

  **Форма вызова [`lmx_embedding_status_string`](../../docs/core_catalog/bindings/ml.lm2#L237):**

  ```lm2
  ml\embedding\static_embeddings\lmx_embedding_status_string(input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lmx_static_embeddings.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=ru#line-64)

  Источник: [lmx_static_embeddings.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.ru.md#method-capi_2d81a5a9e0f0d3cc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное представление слов](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%B4%D1%81%D1%82%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D0%BB%D0%BE%D0%B2) · [Репозиторий: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)

- [`ml\embedding\lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/ml.lm2#L258)

  Среднее арифметическое строк, выбранных по идентификаторам, необязательно нормализованное по L2.

  **Форма вызова [`lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/ml.lm2#L258):**

  ```lm2
  ml\embedding\static_embeddings\lmx_static_embeddings_encode_ids(input_table input_ids input_token_count input_normalize input_output input_output_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [lmx_static_embeddings.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=ru#line-7)

  Источник: [lmx_static_embeddings.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L27) · [lmx_static_embeddings.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.ru.md#method-capi_1366d11eaa6d7b12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное представление слов](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%B4%D1%81%D1%82%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D0%BB%D0%BE%D0%B2) · [Репозиторий: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)

<a id="example-capi_1366d11eaa6d7b12"></a>
### Шаблон вызова: `ml\embedding\lmx_static_embeddings_encode_ids`

Усреднение строк [1, 0] и [0, 1] по ID [0, 1] без нормализации даёт [0.5, 0.5].

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @ml\embedding\static_embeddings\const_lmx_embedding_table: table
        const_uint32_t_ptr: ids
        size_t: token_count
        int: normalize
        @float: output
        size_t: output_count
        return: ml\embedding\static_embeddings\lmx_embedding_status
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

[Пример LMX](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2#L76) · [Проверка LMX](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2#L106)

Статус исполнения проверок: `NOT_RUN`.
