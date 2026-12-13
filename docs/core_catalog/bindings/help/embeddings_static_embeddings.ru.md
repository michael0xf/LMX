# embeddings:static_embeddings — справка по методам

Закреплённая версия исходников: `1.0.0-lmx`. Лицензия: MIT.

<a id="example"></a>
## Пример на LMX · `lmx_static_embeddings_encode_ids`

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

[`lmx_static_embeddings_encode_ids`](#method-capi_1366d11eaa6d7b12)

## Практические примеры

- [Усреднение векторов токенов](#scenario-more_science_mean_token_vector)

## Примеры вызовов

[`lmx_embedding_status_string`](#worked-capi_2d81a5a9e0f0d3cc)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_2d81a5a9e0f0d3cc"></a>
## `lmx_embedding_status_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `status` | `lmx_embedding_status` | Статус операции эмбеддингов для преобразования в диагностическую строку. † |

**Тип результата LMX:** `const: @char`.

```c
const char * lmx_embedding_status_string ( lmx_embedding_status status )
```

**Нативный результат:** `const char *`.

**Форма вызова [`lmx_embedding_status_string`](../ml.lm2#L233):**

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

**Реализация C:** [lmx_static_embeddings.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=ru#line-64)

Источник: [lmx_static_embeddings.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Finclude%2Flmx_static_embeddings.h&lang=ru#line-47) · [Адаптер LMX: ml.lm2:228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-228)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное представление слов](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%B5%D0%B4%D1%81%D1%82%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5_%D1%81%D0%BB%D0%BE%D0%B2) · [Репозиторий: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)


<a id="method-capi_1366d11eaa6d7b12"></a>
## `lmx_static_embeddings_encode_ids`

Среднее арифметическое строк, выбранных по идентификаторам, необязательно нормализованное по L2.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `table` | `const: @lmx_embedding_table` | Неизменяемая построчная таблица эмбеддингов с размером словаря, размерностью вектора и числом доступных элементов. † |
| `ids` | `const: @uint32_t` | Уже токенизированные индексы строк, векторы которых усредняются; повторные индексы учитываются повторно. † |
| `token_count` | `size_t` | Число индексов строк для усреднения; ноль даёт нулевой вектор. † |
| `normalize` | `int` | Ноль сохраняет среднее; единица применяет L2-нормализацию, сохраняя нулевое среднее нулевым. † |
| `output` | `@float` | Место для результата операции. † |
| `output_count` | `size_t` | Количество элементов `output`. † |

**Тип результата LMX:** `lmx_embedding_status`.

```c
lmx_embedding_status lmx_static_embeddings_encode_ids ( const lmx_embedding_table * table , const uint32_t * ids , size_t token_count , int normalize , float * output , size_t output_count )
```

**Нативный результат:** `lmx_embedding_status`.

**Форма вызова [`lmx_static_embeddings_encode_ids`](../ml.lm2#L266):**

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

**Реализация C:** [lmx_static_embeddings.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=ru#line-7)

Источник: [lmx_static_embeddings.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Finclude%2Flmx_static_embeddings.h&lang=ru#line-27) · [Адаптер LMX: ml.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-248) · [lmx_static_embeddings.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Finclude%2Flmx_static_embeddings.h&lang=ru#line-42) · [Адаптер LMX: ml.lm2:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=ru#line-248)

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

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mean_token_vector.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mean_token_vector.lm3&lang=ru&ref=main#line-1)
