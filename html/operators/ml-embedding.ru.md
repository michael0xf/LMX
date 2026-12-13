# Векторные представления

Векторные представления — модуль LMX Static Embeddings.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `ml\embedding`.

Из готовой таблицы векторов выбираются строки по идентификаторам и вычисляется их среднее. Параметр `normalize` включает L2-нормализацию результата. Входом служат уже полученные идентификаторы и таблица `float` со строками одинаковой длины.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| LMX Static Embeddings | [Справка](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/ml.lm2#L218) | Усреднение векторов из таблицы с необязательной L2-нормализацией. |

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

- [`ml\embedding\lmx_embedding_status_string`](../../docs/core_catalog/bindings/ml.lm2#L238)

  **Форма вызова [`lmx_embedding_status_string`](../../docs/core_catalog/bindings/ml.lm2#L238):**

  ```lm2
  ml\embedding\static_embeddings\lmx_embedding_status_string(input_status)
  ```

  <a id="worked-capi_2d81a5a9e0f0d3cc"></a>
  **Пример на LMX · `lmx_embedding_status_string`**

  Сохраним адрес, возвращённый `lmx_embedding_status_string`, и проверим его перед обращением к данным.

  ```lm2
  const: @char: address := ml\embedding\static_embeddings\lmx_embedding_status_string(status)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [lmx_static_embeddings.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=ru#line-64)

  Источник: [lmx_static_embeddings.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Finclude%2Flmx_static_embeddings.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-233)

  [Полная справка](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.ru.md#method-capi_2d81a5a9e0f0d3cc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное представление слов](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%B4%D1%81%D1%82%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D0%BB%D0%BE%D0%B2) · [Репозиторий: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)

- [`ml\embedding\lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/ml.lm2#L273)

  Среднее арифметическое строк, выбранных по идентификаторам, необязательно нормализованное по L2.

  **Форма вызова [`lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/ml.lm2#L273):**

  ```lm2
  ml\embedding\static_embeddings\lmx_static_embeddings_encode_ids(input_table input_ids input_token_count input_normalize input_output input_output_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Идентификаторы уже токенизированы и отфильтрованы вызывающим абонентом. Повторяющиеся идентификаторы учитываются повторно. Никакой неизвестный/специальный/pad-token здесь не рассматривается особым образом.
  normalize должно быть 0 или 1. Пустая последовательность возвращает нулевой вектор и OK; ids может быть NULL только тогда, когда token_count равен нулю. Нулевое среднее остается нулевым.
  output_count должен быть не меньше table->dimensions; лишние элементы нетронуты.

  Вывод не должен перекрываться с table, table->values или ids. Все buffer должны фактически содержать заявленное количество элементов. Таблица доступна read-only; глобальное состояние, распределение, доступ к файлам или загрузка модели не используются.
  В возврате, отличном от OK, содержимое вывода не указано и не должно использоваться.
  Для среднего значения используется аккумулятор double. Результатом являются числа с плавающей запятой C, а не обещание побитового вывода NumPy/Model2Vec.

  </details>

  **Реализация C:** [lmx_static_embeddings.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=ru#line-7)

  Источник: [lmx_static_embeddings.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Finclude%2Flmx_static_embeddings.h&lang=ru#line-27) · [Адаптер LMX: ml.lm2:255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-255) · [lmx_static_embeddings.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Finclude%2Flmx_static_embeddings.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-255)

  [Полная справка](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.ru.md#method-capi_1366d11eaa6d7b12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное представление слов](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%B4%D1%81%D1%82%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D0%BB%D0%BE%D0%B2) · [Репозиторий: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)

  <a id="scenario-more_science_mean_token_vector"></a>
  **Усреднение векторов токенов**

  У двух токенов векторы [3,0] и [0,3]. Усредним выбранные строки таблицы и нормируем результат до единичной длины.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"
  include: "../bindings/extensions/embeddings_static_embeddings.lm2"

  MeanTokenVector:
      return: int
      run:
          [4]float: values := [3, 0, 0, 3]
          [2]uint32_t: ids := [0, 1]
          # Vocabulary table with two vectors, each containing two coordinates.
          StaticEmbeddingsNative\Table: table
          table\values := @values[0]
          table\value_count := 4
          table\vocabulary_size := 2
          table\dimensions := 2
          [2]float: out
          Standard\assert(ml\embedding\lmx_static_embeddings_encode_ids(@table @ids[0] 2 1 @out[0] 2) = StaticEmbeddingsNative\okay())
          Standard\assert(math\fabsf(out[0] - 0.7071067811865475) < 1e-6)
          Standard\assert(math\fabsf(out[1] - out[0]) < 1e-6)
          Standard\assert(math\fabsf(out[0] * out[0] + out[1] * out[1] - 1) < 1e-6)
          Standard\puts("normalized mean = [1/sqrt(2), 1/sqrt(2)]")
          return: 0
  ```

  Средний вектор [1.5,1.5] превращается в [1/√2,1/√2]. Проверим обе координаты и длину; идентификаторы токенов уже подготовлены вызывающей программой.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mean_token_vector.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mean_token_vector.lm3&lang=ru&ref=main#line-1)

<a id="example-capi_1366d11eaa6d7b12"></a>
### Пример на LMX · `lmx_static_embeddings_encode_ids`

Пусть две строки таблицы задают векторы (1, 0) и (0, 1). Передадим номера строк 0 и 1, выделим два числа для результата и отключим нормировку длины.

```lm2
MeanVector:
    const: @ml\embedding\static_embeddings\lmx_embedding_table: table
    const: @uint32_t: ids
    @float: output
    return: ml\embedding\static_embeddings\lmx_embedding_status
    run:
        size_t: count := 2
        int: normalize := 0
        size_t: capacity := 2
        return: ml\embedding\static_embeddings\lmx_static_embeddings_encode_ids(table ids count normalize output capacity)
```

Код 0 означает успех. В `output` окажется среднее по каждой координате, то есть (0,5, 0,5).

[`lmx_static_embeddings_encode_ids`](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.ru.md#method-capi_1366d11eaa6d7b12) · [Исходные данные](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2#L87) · [Проверка вызова](../../docs/core_catalog/bindings/embeddings_static_embeddings.help.lm2#L120)

**Практические примеры**

- [Усреднение векторов токенов](../../docs/core_catalog/bindings/help/embeddings_static_embeddings.ru.md#scenario-more_science_mean_token_vector)
