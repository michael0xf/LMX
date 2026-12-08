# embeddings:static_embeddings — справка по методам

Закреплённая версия исходников: `1.0.0-lmx`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_2d81a5a9e0f0d3cc"></a>
## `lmx_embedding_status_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `status` | `lmx_embedding_status` | Статус операции эмбеддингов для преобразования в диагностическую строку. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * lmx_embedding_status_string ( lmx_embedding_status status )
```

**Нативный результат:** `const char *`.

**Форма вызова [`lmx_embedding_status_string`](../ml.lm2#L237):**

```lm2
ml\embedding\static_embeddings\lmx_embedding_status_string(input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lmx_static_embeddings.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=ru#line-64)

Источник: [lmx_static_embeddings.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L47)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное представление слов](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%B4%D1%81%D1%82%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D0%BB%D0%BE%D0%B2) · [Репозиторий: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)


<a id="method-capi_1366d11eaa6d7b12"></a>
## `lmx_static_embeddings_encode_ids`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `@const_lmx_embedding_table` | Неизменяемая построчная таблица эмбеддингов с размером словаря, размерностью вектора и числом доступных элементов. † |
| `ids` | `const_uint32_t_ptr` | Уже токенизированные индексы строк, векторы которых усредняются; повторные индексы учитываются повторно. † |
| `token_count` | `size_t` | Число индексов строк для усреднения; ноль даёт нулевой вектор. † |
| `normalize` | `int` | Ноль сохраняет среднее; единица применяет L2-нормализацию, сохраняя нулевое среднее нулевым. † |
| `output` | `@float` | Место для результата операции. † |
| `output_count` | `size_t` | Количество элементов `output`. † |

**Тип результата LMX:** `lmx_embedding_status`.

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

**Нативный результат:** `lmx_embedding_status`.

**Форма вызова [`lmx_static_embeddings_encode_ids`](../ml.lm2#L258):**

```lm2
ml\embedding\static_embeddings\lmx_static_embeddings_encode_ids(input_table input_ids input_token_count input_normalize input_output input_output_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [lmx_static_embeddings.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=ru#line-7)

Источник: [lmx_static_embeddings.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L27) · [lmx_static_embeddings.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/embeddings/include/lmx_static_embeddings.h#L42)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное представление слов](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%B4%D1%81%D1%82%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D0%BB%D0%BE%D0%B2) · [Репозиторий: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)
