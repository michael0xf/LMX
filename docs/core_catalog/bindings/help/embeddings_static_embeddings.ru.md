# embeddings:static_embeddings — справка по методам

Закреплённая версия исходников: `1.0.0-lmx`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_2d81a5a9e0f0d3cc"></a>
## `lmx_embedding_status_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `status` | `lmx_embedding_status` | Параметр исходного C-объявления. |

```c
const char * lmx_embedding_status_string ( lmx_embedding_status status )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
ml\embedding\static_embeddings\lmx_embedding_status_string(status := input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_static_embeddings.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L47)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1366d11eaa6d7b12"></a>
## `lmx_static_embeddings_encode_ids`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `table` | `const lmx_embedding_table *` | Параметр исходного C-объявления. |
| `ids` | `const uint32_t *` | Параметр исходного C-объявления. |
| `token_count` | `size_t` | Параметр исходного C-объявления. |
| `normalize` | `int` | Параметр исходного C-объявления. |
| `output` | `float *` | Параметр исходного C-объявления. |
| `output_count` | `size_t` | Параметр исходного C-объявления. |

```c
lmx_embedding_status lmx_static_embeddings_encode_ids ( const lmx_embedding_table * table , const uint32_t * ids , size_t token_count , int normalize , float * output , size_t output_count )
```

Среднее арифметическое строк, выбранных по идентификаторам, необязательно нормализованное по L2.

Идентификаторы уже токенизированы и отфильтрованы вызывающим абонентом. Повторяющиеся идентификаторы учитываются повторно. Никакой неизвестный/специальный/pad-token здесь не рассматривается особым образом.
normalize должно быть 0 или 1. Пустая последовательность возвращает нулевой вектор и OK; ids может быть NULL только тогда, когда token_count равен нулю. Нулевое среднее остается нулевым.
output_count должен быть не меньше table->dimensions; лишние элементы нетронуты.

Вывод не должен перекрываться с table, table->values или ids. Все buffer должны фактически содержать заявленное количество элементов. Таблица доступна read-only; глобальное состояние, распределение, доступ к файлам или загрузка модели не используются.
В возврате, отличном от OK, содержимое вывода не указано и не должно использоваться.
Для среднего значения используется аккумулятор double. Результатом являются числа с плавающей запятой C, а не обещание побитового вывода NumPy/Model2Vec.

**Native result:** `lmx_embedding_status`.

**Форма вызова:**

```lm2
ml\embedding\static_embeddings\lmx_static_embeddings_encode_ids(table := input_table; ids := input_ids; token_count := input_token_count; normalize := input_normalize; output := input_output; output_count := input_output_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lmx_static_embeddings.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L27) · [lmx_static_embeddings.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L42)
