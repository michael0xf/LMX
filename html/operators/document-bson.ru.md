# Документы BSON

Документы BSON — библиотека libbson.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\bson`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libbson | [Справка](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L17683) | Построение, обход и проверка BSON, включая Decimal128, OID и векторные значения. |

## Содержание

- [Построение документов](#purpose-building)
- [Значения и преобразования](#purpose-values)
- [Обход и поиск полей](#purpose-iteration)
- [Проверка и сравнение](#purpose-validation)
- [Чтение и запись](#purpose-io)
- [Память и контексты](#purpose-resources)

<a id="purpose-building"></a>
## Построение документов

Документ BSON состоит из именованных типизированных полей. Вложенные массивы и документы можно добавить готовыми либо построить между парными begin/end; array builder сам задаёт последовательные ключи массива.

### Последовательное построение массива

Array builder добавляет элементы в порядке вызовов и формирует числовые ключи BSON-массива.

| Аргументы | Назначение и использование |
| --- | --- |
| `bab`, `builder`, `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `value`, `child`, `iter`, `array`, `scope` | Добавляемое значение, готовый массив/документ или дочерний документ для пары begin/end. Child строится в памяти родителя и завершается соответствующим end. |
| `length`, `binary`, `subtype`, `javascript`, `oid`, `regex`, `options`, `regex_length` | Содержимое выбранного BSON-типа: binary с subtype и длиной, ObjectId, regex с опциями или timestamp из секунд и increment. |

- [`document\bson\bson_array_builder_append_array`](../../docs/core_catalog/bindings/document.lm2#L19040)

  **Форма вызова [`bson_array_builder_append_array`](../../docs/core_catalog/bindings/document.lm2#L19040):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_array(input_bab input_array)
  ```

  **Реализация C:** [bson.c:2599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2599)

  Источник: [bson.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-597) · [Адаптер LMX: document.lm2:19031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19031) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19031)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ada667ccff964679).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:597 (mongo_c_driver: bson_array_builder_append_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-597) · [Адаптер LMX: document.lm2:19031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19031)

- [`document\bson\bson_array_builder_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L19081)

  **Форма вызова [`bson_array_builder_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L19081):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_array_builder_begin(input_bab input_child)
  ```

  **Реализация C:** [bson.c:2818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2818)

  Источник: [bson.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1262) · [Адаптер LMX: document.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19072) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5c25ab3cfc0c7ece).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1262 (mongo_c_driver: bson_array_builder_append_array_builder_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1262) · [Адаптер LMX: document.lm2:19072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19072)

- [`document\bson\bson_array_builder_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L21038)

  **Форма вызова [`bson_array_builder_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L21038):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_array_builder_end(input_bab input_child)
  ```

  **Реализация C:** [bson.c:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2824)

  Источник: [bson.h:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1268) · [Адаптер LMX: document.lm2:21030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21030) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1364a91bc3c4e77f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1268 (mongo_c_driver: bson_array_builder_append_array_builder_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1268) · [Адаптер LMX: document.lm2:21030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21030)

- [`document\bson\bson_array_builder_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L19005)

  **Форма вызова [`bson_array_builder_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L19005):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_array_from_vector(input_bab input_iter)
  ```

  **Реализация C:** [bson.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2606)

  Источник: [bson.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-616) · [Адаптер LMX: document.lm2:18996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18996) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_927350e4683dedc4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:616 (mongo_c_driver: bson_array_builder_append_array_from_vector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-616) · [Адаптер LMX: document.lm2:18996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18996)

- [`document\bson\bson_array_builder_append_binary`](../../docs/core_catalog/bindings/document.lm2#L18769)

  **Форма вызова [`bson_array_builder_append_binary`](../../docs/core_catalog/bindings/document.lm2#L18769):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_binary(input_bab input_subtype input_binary input_length)
  ```

  **Реализация C:** [bson.c:2613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2613)

  Источник: [bson.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-638) · [Адаптер LMX: document.lm2:18757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18757) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2dd22ac80be014e1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:638 (mongo_c_driver: bson_array_builder_append_binary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-638) · [Адаптер LMX: document.lm2:18757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18757)

- [`document\bson\bson_array_builder_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L18786)

  **Форма вызова [`bson_array_builder_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L18786):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_binary_uninit(input_bab input_subtype input_binary input_length)
  ```

  **Реализация C:** [bson.c:2623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2623)

  Источник: [bson.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-662) · [Адаптер LMX: document.lm2:18774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18774) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_94b88d2df2cdbbbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:662 (mongo_c_driver: bson_array_builder_append_binary_uninit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-662) · [Адаптер LMX: document.lm2:18774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18774)

- [`document\bson\bson_array_builder_append_bool`](../../docs/core_catalog/bindings/document.lm2#L18943)

  **Форма вызова [`bson_array_builder_append_bool`](../../docs/core_catalog/bindings/document.lm2#L18943):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_bool(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2633)

  Источник: [bson.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-683) · [Адаптер LMX: document.lm2:18935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18935) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b809e34ea9bed012).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:683 (mongo_c_driver: bson_array_builder_append_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-683) · [Адаптер LMX: document.lm2:18935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18935)

- [`document\bson\bson_array_builder_append_code`](../../docs/core_catalog/bindings/document.lm2#L18799)

  **Форма вызова [`bson_array_builder_append_code`](../../docs/core_catalog/bindings/document.lm2#L18799):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_code(input_bab input_javascript)
  ```

  **Реализация C:** [bson.c:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2640)

  Источник: [bson.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-702) · [Адаптер LMX: document.lm2:18791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18791) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_744621fcfc374fd4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:702 (mongo_c_driver: bson_array_builder_append_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-702) · [Адаптер LMX: document.lm2:18791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18791)

- [`document\bson\bson_array_builder_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L18884)

  **Форма вызова [`bson_array_builder_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L18884):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_code_with_scope(input_bab input_javascript input_scope)
  ```

  **Реализация C:** [bson.c:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2647)

  Источник: [bson.h:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-723) · [Адаптер LMX: document.lm2:18873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18873) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a84c1cd60bef3251).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:723 (mongo_c_driver: bson_array_builder_append_code_with_scope)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-723) · [Адаптер LMX: document.lm2:18873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18873)

- [`document\bson\bson_array_builder_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L18923)

  **Форма вызова [`bson_array_builder_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L18923):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_date_time(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2790)

  Источник: [bson.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1189) · [Адаптер LMX: document.lm2:18915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18915) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_82da6e1d320c24ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1189 (mongo_c_driver: bson_array_builder_append_date_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1189) · [Адаптер LMX: document.lm2:18915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18915)

- [`document\bson\bson_array_builder_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L18868)

  **Форма вызова [`bson_array_builder_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L18868):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_dbpointer(input_bab input_collection input_oid)
  ```

  **Реализация C:** [bson.c:2654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2654)

  Источник: [bson.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-743) · [Адаптер LMX: document.lm2:18858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18858) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1c5d02e3f433b13c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:743 (mongo_c_driver: bson_array_builder_append_dbpointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-743) · [Адаптер LMX: document.lm2:18858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18858)

- [`document\bson\bson_array_builder_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L18991)

  **Форма вызова [`bson_array_builder_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L18991):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_decimal128(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2703)

  Источник: [bson.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-921) · [Адаптер LMX: document.lm2:18983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18983) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bf2bf15d5520b0d3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:921 (mongo_c_driver: bson_array_builder_append_decimal128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-921) · [Адаптер LMX: document.lm2:18983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18983)

- [`document\bson\bson_array_builder_append_document`](../../docs/core_catalog/bindings/document.lm2#L19053)

  **Форма вызова [`bson_array_builder_append_document`](../../docs/core_catalog/bindings/document.lm2#L19053):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_document(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2668)

  Источник: [bson.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-779) · [Адаптер LMX: document.lm2:19044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19044) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d2f50ece0a4a49e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:779 (mongo_c_driver: bson_array_builder_append_document)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-779) · [Адаптер LMX: document.lm2:19044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19044)

- [`document\bson\bson_array_builder_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L18957)

  **Форма вызова [`bson_array_builder_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L18957):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_document_begin(input_bab input_child)
  ```

  **Реализация C:** [bson.c:2675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2675)

  Источник: [bson.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-804) · [Адаптер LMX: document.lm2:18948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18948) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_02519f4e88645b68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:804 (mongo_c_driver: bson_array_builder_append_document_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-804) · [Адаптер LMX: document.lm2:18948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18948)

- [`document\bson\bson_array_builder_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L18965)

  **Форма вызова [`bson_array_builder_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L18965):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_document_end(input_bab input_child)
  ```

  **Реализация C:** [bson.c:2682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2682)

  Источник: [bson.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-820) · [Адаптер LMX: document.lm2:18948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18948) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f646393ffb18ced4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:820 (mongo_c_driver: bson_array_builder_append_document_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-820) · [Адаптер LMX: document.lm2:18948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18948)

- [`document\bson\bson_array_builder_append_double`](../../docs/core_catalog/bindings/document.lm2#L18897)

  **Форма вызова [`bson_array_builder_append_double`](../../docs/core_catalog/bindings/document.lm2#L18897):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_double(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2661)

  Источник: [bson.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-760) · [Адаптер LMX: document.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18889) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2bc765e694217ebe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:760 (mongo_c_driver: bson_array_builder_append_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-760) · [Адаптер LMX: document.lm2:18889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18889)

- [`document\bson\bson_array_builder_append_int32`](../../docs/core_catalog/bindings/document.lm2#L18910)

  **Фрагмент исходного примера:**

  ```c
  // bson_array_builder_t example ... begin
  bson_t parent = BSON_INITIALIZER;
  bson_array_builder_t *bab;

  bson_append_array_builder_begin(&parent, "foo", 3, &bab);
  bson_array_builder_append_int32(bab, 9);
  bson_array_builder_append_int32(bab, 8);
  bson_array_builder_append_int32(bab, 7);
  bson_append_array_builder_end(&parent, bab);

  char *str = bson_as_relaxed_extended_json(&parent, NULL);
  printf("%s\n", str); // Prints: { "foo" : [ 9, 8, 7 ] }
  bson_free(str);
  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_array_builder_append_int32`](../../docs/core_catalog/bindings/document.lm2#L18910):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_int32(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2689)

  Источник: [bson.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-885) · [Адаптер LMX: document.lm2:18902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18902) · [creating.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7313b4768635e3aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:885 (mongo_c_driver: bson_array_builder_append_int32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-885) · [Адаптер LMX: document.lm2:18902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18902)

- [`document\bson\bson_array_builder_append_int64`](../../docs/core_catalog/bindings/document.lm2#L18930)

  **Форма вызова [`bson_array_builder_append_int64`](../../docs/core_catalog/bindings/document.lm2#L18930):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_int64(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2696)

  Источник: [bson.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-903) · [Адаптер LMX: document.lm2:18915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18915) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9827922c69fd775e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:903 (mongo_c_driver: bson_array_builder_append_int64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-903) · [Адаптер LMX: document.lm2:18915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18915)

- [`document\bson\bson_array_builder_append_iter`](../../docs/core_catalog/bindings/document.lm2#L19013)

  **Форма вызова [`bson_array_builder_append_iter`](../../docs/core_catalog/bindings/document.lm2#L19013):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_iter(input_bab input_iter)
  ```

  **Реализация C:** [bson.c:2710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2710)

  Источник: [bson.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-941) · [Адаптер LMX: document.lm2:18996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18996) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_15d022f970615990).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:941 (mongo_c_driver: bson_array_builder_append_iter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-941) · [Адаптер LMX: document.lm2:18996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18996)

- [`document\bson\bson_array_builder_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L21048)

  **Форма вызова [`bson_array_builder_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L21048):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_maxkey(input_bab)
  ```

  **Реализация C:** [bson.c:2724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2724)

  Источник: [bson.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-981) · [Адаптер LMX: document.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21042) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_75b6f878e5dc252a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:981 (mongo_c_driver: bson_array_builder_append_maxkey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-981) · [Адаптер LMX: document.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21042)

- [`document\bson\bson_array_builder_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L21054)

  **Форма вызова [`bson_array_builder_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L21054):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_minkey(input_bab)
  ```

  **Реализация C:** [bson.c:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2717)

  Источник: [bson.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-961) · [Адаптер LMX: document.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21042) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_75ddf02020f1d6d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:961 (mongo_c_driver: bson_array_builder_append_minkey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-961) · [Адаптер LMX: document.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21042)

- [`document\bson\bson_array_builder_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L21060)

  **Форма вызова [`bson_array_builder_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L21060):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_now_utc(input_bab)
  ```

  **Реализация C:** [bson.c:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2797)

  Источник: [bson.h:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1208) · [Адаптер LMX: document.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21042) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1813a6c5ed51c3b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1208 (mongo_c_driver: bson_array_builder_append_now_utc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1208) · [Адаптер LMX: document.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21042)

- [`document\bson\bson_array_builder_append_null`](../../docs/core_catalog/bindings/document.lm2#L21066)

  **Форма вызова [`bson_array_builder_append_null`](../../docs/core_catalog/bindings/document.lm2#L21066):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_null(input_bab)
  ```

  <a id="worked-capi_987a0345c0bb7f75"></a>
  **Пример на LMX · `bson_array_builder_append_null`**

  Сохраним ответ `bson_array_builder_append_null` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document\bson\mongo_c_driver\bson_array_builder_append_null(bab)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson.c:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2731)

  Источник: [bson.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-998) · [Адаптер LMX: document.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21042) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_987a0345c0bb7f75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:998 (mongo_c_driver: bson_array_builder_append_null)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-998) · [Адаптер LMX: document.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21042)

- [`document\bson\bson_array_builder_append_oid`](../../docs/core_catalog/bindings/document.lm2#L19026)

  **Форма вызова [`bson_array_builder_append_oid`](../../docs/core_catalog/bindings/document.lm2#L19026):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_oid(input_bab input_oid)
  ```

  **Реализация C:** [bson.c:2738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2738)

  Источник: [bson.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1017) · [Адаптер LMX: document.lm2:19018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19018) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b80c74849c899d21).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1017 (mongo_c_driver: bson_array_builder_append_oid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1017) · [Адаптер LMX: document.lm2:19018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19018)

- [`document\bson\bson_array_builder_append_regex`](../../docs/core_catalog/bindings/document.lm2#L18813)

  **Форма вызова [`bson_array_builder_append_regex`](../../docs/core_catalog/bindings/document.lm2#L18813):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_regex(input_bab input_regex input_options)
  ```

  **Реализация C:** [bson.c:2745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2745)

  Источник: [bson.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1048) · [Адаптер LMX: document.lm2:18804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18804) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a170a646e14d11bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1048 (mongo_c_driver: bson_array_builder_append_regex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1048) · [Адаптер LMX: document.lm2:18804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18804)

- [`document\bson\bson_array_builder_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L18853)

  **Форма вызова [`bson_array_builder_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L18853):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_regex_w_len(input_bab input_regex input_regex_length input_options)
  ```

  **Реализация C:** [bson.c:2752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2752)

  Источник: [bson.h:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1080) · [Адаптер LMX: document.lm2:18841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18841) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6d244af6a444dec0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1080 (mongo_c_driver: bson_array_builder_append_regex_w_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1080) · [Адаптер LMX: document.lm2:18841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18841)

- [`document\bson\bson_array_builder_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L18828)

  **Форма вызова [`bson_array_builder_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L18828):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_symbol(input_bab input_value input_length)
  ```

  **Реализация C:** [bson.c:2769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2769)

  Источник: [bson.h:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1130) · [Адаптер LMX: document.lm2:18818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18818) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e333da4f0f148b7c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1130 (mongo_c_driver: bson_array_builder_append_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1130) · [Адаптер LMX: document.lm2:18818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18818)

- [`document\bson\bson_array_builder_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L19107)

  **Форма вызова [`bson_array_builder_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L19107):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_time_t(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2776)

  Источник: [bson.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1151) · [Адаптер LMX: document.lm2:19099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19099) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_02f36d7e30c2a10a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1151 (mongo_c_driver: bson_array_builder_append_time_t)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1151) · [Адаптер LMX: document.lm2:19099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19099)

- [`document\bson\bson_array_builder_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L19121)

  **Форма вызова [`bson_array_builder_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L19121):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_timestamp(input_bab input_timestamp input_increment)
  ```

  **Реализация C:** [bson.c:2804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2804)

  Источник: [bson.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1232) · [Адаптер LMX: document.lm2:19112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19112) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_27818f210082feaf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1232 (mongo_c_driver: bson_array_builder_append_timestamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1232) · [Адаптер LMX: document.lm2:19112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19112)

- [`document\bson\bson_array_builder_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L19094)

  **Форма вызова [`bson_array_builder_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L19094):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_timeval(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2783)

  Источник: [bson.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1170) · [Адаптер LMX: document.lm2:19086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19086) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_57c8cb9d5b173f1e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1170 (mongo_c_driver: bson_array_builder_append_timeval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1170) · [Адаптер LMX: document.lm2:19086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19086)

- [`document\bson\bson_array_builder_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L21072)

  **Форма вызова [`bson_array_builder_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L21072):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_undefined(input_bab)
  ```

  **Реализация C:** [bson.c:2811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2811)

  Источник: [bson.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1251) · [Адаптер LMX: document.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21042) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_895a48be22855a86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1251 (mongo_c_driver: bson_array_builder_append_undefined)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1251) · [Адаптер LMX: document.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21042)

- [`document\bson\bson_array_builder_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L18836)

  **Форма вызова [`bson_array_builder_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L18836):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_utf8(input_bab input_value input_length)
  ```

  **Реализация C:** [bson.c:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2762)

  Источник: [bson.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1106) · [Адаптер LMX: document.lm2:18818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18818) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_17cef4508d5295d1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1106 (mongo_c_driver: bson_array_builder_append_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1106) · [Адаптер LMX: document.lm2:18818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18818)

- [`document\bson\bson_array_builder_append_value`](../../docs/core_catalog/bindings/document.lm2#L19067)

  **Форма вызова [`bson_array_builder_append_value`](../../docs/core_catalog/bindings/document.lm2#L19067):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_value(input_bab input_value)
  ```

  **Реализация C:** [bson.c:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2592)

  Источник: [bson.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-577) · [Адаптер LMX: document.lm2:19058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19058) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_48ac620a98d1d7dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:577 (mongo_c_driver: bson_array_builder_append_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-577) · [Адаптер LMX: document.lm2:19058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19058)

- [`document\bson\bson_array_builder_append_vector_elements`](../../docs/core_catalog/bindings/document.lm2#L20913)

  **Форма вызова [`bson_array_builder_append_vector_elements`](../../docs/core_catalog/bindings/document.lm2#L20913):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_vector_elements(input_builder input_iter)
  ```

  **Реализация C:** [bson-vector.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-602)

  Источник: [bson-vector.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:20904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20904) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_018836c37459d594).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_array_builder_append_vector_float32_elements`](../../docs/core_catalog/bindings/document.lm2#L20873)

  **Форма вызова [`bson_array_builder_append_vector_float32_elements`](../../docs/core_catalog/bindings/document.lm2#L20873):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_vector_float32_elements(input_builder input_view)
  ```

  **Реализация C:** [bson-vector.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-570)

  Источник: [bson-vector.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:20865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20865) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4f1d6d129e0f4981).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_array_builder_append_vector_int8_elements`](../../docs/core_catalog/bindings/document.lm2#L20886)

  **Форма вызова [`bson_array_builder_append_vector_int8_elements`](../../docs/core_catalog/bindings/document.lm2#L20886):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_vector_int8_elements(input_builder input_view)
  ```

  **Реализация C:** [bson-vector.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-553)

  Источник: [bson-vector.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:20878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20878) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8ce0626cbfc14827).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_array_builder_append_vector_packed_bit_elements`](../../docs/core_catalog/bindings/document.lm2#L20899)

  **Форма вызова [`bson_array_builder_append_vector_packed_bit_elements`](../../docs/core_catalog/bindings/document.lm2#L20899):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_append_vector_packed_bit_elements(input_builder input_view)
  ```

  **Реализация C:** [bson-vector.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-585)

  Источник: [bson-vector.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:20891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20891) · [bson.c:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2540)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_02db472fe81aa4f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_array_builder_build`](../../docs/core_catalog/bindings/document.lm2#L18978)

  **Фрагмент исходного примера:**

  ```c
  bson_array_builder_t *bab = bson_array_builder_new();

  bson_array_builder_append_int32(bab, 9);
  bson_array_builder_append_int32(bab, 8);
  bson_array_builder_append_int32(bab, 7);
  bson_array_builder_build(bab, &out);

  char *str = bson_array_as_relaxed_extended_json(&out, NULL);
  printf("%s\n", str); // Prints: [ 9, 8, 7 ]
  bson_free(str);

  bson_array_builder_destroy(bab);
  // bson_array_builder_t top-level example ... end
  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_array_builder_build`](../../docs/core_catalog/bindings/document.lm2#L18978):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_build(input_bab input_out)
  ```

  **Реализация C:** [bson.c:2831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2831)

  Источник: [bson.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-566) · [Адаптер LMX: document.lm2:18969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18969) · [creating.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cde2fb8373c7681f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:566 (mongo_c_driver: bson_array_builder_build)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-566) · [Адаптер LMX: document.lm2:18969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18969)

- [`document\bson\bson_array_builder_destroy`](../../docs/core_catalog/bindings/document.lm2#L21081)

  **Фрагмент исходного примера:**

  ```c

        char *str = bson_array_as_relaxed_extended_json(&out, NULL);
        printf("%s\n", str); // Prints: [ 9, 8, 7 ]
        bson_free(str);

        bson_array_builder_destroy(bab);
        // bson_array_builder_t top-level example ... end
     }

     return 0;
  }
  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_array_builder_destroy`](../../docs/core_catalog/bindings/document.lm2#L21081):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_destroy(input_bab)
  ```

  **Реализация C:** [bson.c:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2844)

  Источник: [bson.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-569) · [Адаптер LMX: document.lm2:21076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21076) · [creating.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f1af81c47ed0e607).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:569 (mongo_c_driver: bson_array_builder_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-569) · [Адаптер LMX: document.lm2:21076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21076)

- [`document\bson\bson_array_builder_new`](../../docs/core_catalog/bindings/document.lm2#L20991)

  bson_array_builder_new можно использовать для создания array BSON верхнего уровня. Пример: `[1,2,3]`. Чтобы добавить field array в документ (пример: `{ "field": [1,2,3] }`), используйте `bson_append_array_builder_begin`.

  **Фрагмент исходного примера:**

  ```c
  }

  {
     // bson_array_builder_t top-level example ... begin
     bson_t out;
     bson_array_builder_t *bab = bson_array_builder_new();

     bson_array_builder_append_int32(bab, 9);
     bson_array_builder_append_int32(bab, 8);
     bson_array_builder_append_int32(bab, 7);
     bson_array_builder_build(bab, &out);

     char *str = bson_array_as_relaxed_extended_json(&out, NULL);
  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_array_builder_new`](../../docs/core_catalog/bindings/document.lm2#L20991):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_builder_new()
  ```

  **Реализация C:** [bson.c:2546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2546)

  Источник: [bson.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-557) · [Адаптер LMX: document.lm2:20984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20984) · [bson.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-561) · [Адаптер LMX: document.lm2:20984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20984)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c4b770e8779e3486).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:561 (mongo_c_driver: bson_array_builder_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-561) · [Адаптер LMX: document.lm2:20984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20984)

### Плотные векторные значения

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `view_out`, `view`, `element_count` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `binary_data`, `binary_data_len` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |

- [`document\bson\bson_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L19876)

  **Форма вызова [`bson_append_array_from_vector`](../../docs/core_catalog/bindings/document.lm2#L19876):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_from_vector(input_bson input_key input_key_length input_iter)
  ```

  **Реализация C:** [bson-vector.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-678)

  Источник: [bson.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-611) · [Адаптер LMX: document.lm2:19865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19865) · [bson.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-601) · [Адаптер LMX: document.lm2:19865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19865)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_288d72de02d1e680).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:611 (mongo_c_driver: bson_append_array_from_vector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-611) · [Адаптер LMX: document.lm2:19865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19865)

- [`document\bson\bson_append_array_from_vector_float32`](../../docs/core_catalog/bindings/document.lm2#L19596)

  **Форма вызова [`bson_append_array_from_vector_float32`](../../docs/core_catalog/bindings/document.lm2#L19596):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_from_vector_float32(input_bson input_key input_key_length input_view)
  ```

  **Реализация C:** [bson-vector.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-643)

  Источник: [bson-vector.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:19584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19584) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19584)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b800bef23686e8c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_array_from_vector_int8`](../../docs/core_catalog/bindings/document.lm2#L19613)

  **Форма вызова [`bson_append_array_from_vector_int8`](../../docs/core_catalog/bindings/document.lm2#L19613):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_from_vector_int8(input_bson input_key input_key_length input_view)
  ```

  **Реализация C:** [bson-vector.c:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-629)

  Источник: [bson-vector.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:19601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19601) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19601)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3dc26361beef8dcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_array_from_vector_packed_bit`](../../docs/core_catalog/bindings/document.lm2#L19630)

  **Форма вызова [`bson_append_array_from_vector_packed_bit`](../../docs/core_catalog/bindings/document.lm2#L19630):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_from_vector_packed_bit(input_bson input_key input_key_length input_view)
  ```

  **Реализация C:** [bson-vector.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-660)

  Источник: [bson-vector.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:19618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19618) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19618)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0d4f44d286916fcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_vector_float32_from_array`](../../docs/core_catalog/bindings/document.lm2#L19905)

  **Форма вызова [`bson_append_vector_float32_from_array`](../../docs/core_catalog/bindings/document.lm2#L19905):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_float32_from_array(input_bson input_key input_key_length input_iter input_error)
  ```

  **Реализация C:** [bson-vector.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-458)

  Источник: [bson-vector.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-226) · [Адаптер LMX: document.lm2:19889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19889) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19889)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9675704973f5bb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_vector_float32_uninit`](../../docs/core_catalog/bindings/document.lm2#L20047)

  **Форма вызова [`bson_append_vector_float32_uninit`](../../docs/core_catalog/bindings/document.lm2#L20047):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_float32_uninit(input_bson input_key input_key_length input_element_count input_view_out)
  ```

  **Реализация C:** [bson-vector.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-321)

  Источник: [bson-vector.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:20033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20033) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:20033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20033)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_114a3b2594e916da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_vector_int8_from_array`](../../docs/core_catalog/bindings/document.lm2#L19917)

  **Форма вызова [`bson_append_vector_int8_from_array`](../../docs/core_catalog/bindings/document.lm2#L19917):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_int8_from_array(input_bson input_key input_key_length input_iter input_error)
  ```

  **Реализация C:** [bson-vector.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-406)

  Источник: [bson-vector.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:19889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19889) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19889)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1b2f6c5788750083).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_vector_int8_uninit`](../../docs/core_catalog/bindings/document.lm2#L20066)

  **Форма вызова [`bson_append_vector_int8_uninit`](../../docs/core_catalog/bindings/document.lm2#L20066):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_int8_uninit(input_bson input_key input_key_length input_element_count input_view_out)
  ```

  **Реализация C:** [bson-vector.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-296)

  Источник: [bson-vector.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:20052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20052) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:20052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20052)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2d3c96f5cd9442dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_vector_packed_bit_from_array`](../../docs/core_catalog/bindings/document.lm2#L19929)

  **Форма вызова [`bson_append_vector_packed_bit_from_array`](../../docs/core_catalog/bindings/document.lm2#L19929):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_packed_bit_from_array(input_bson input_key input_key_length input_iter input_error)
  ```

  **Реализация C:** [bson-vector.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-500)

  Источник: [bson-vector.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:19889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19889) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19889)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_54e4bbfa7ba0ab29).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_append_vector_packed_bit_uninit`](../../docs/core_catalog/bindings/document.lm2#L20085)

  **Форма вызова [`bson_append_vector_packed_bit_uninit`](../../docs/core_catalog/bindings/document.lm2#L20085):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_vector_packed_bit_uninit(input_bson input_key input_key_length input_element_count input_view_out)
  ```

  **Реализация C:** [bson-vector.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-346)

  Источник: [bson-vector.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:20071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20071) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:20071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20071)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_aa68d0d4fb004f31).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20220)

  **Форма вызова [`bson_vector_float32_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20220):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_const_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **Реализация C:** [bson-vector.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-139)

  Источник: [bson-vector.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:20210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20210)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fbae0889daf04f65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_view_init`](../../docs/core_catalog/bindings/document.lm2#L20260)

  **Форма вызова [`bson_vector_float32_view_init`](../../docs/core_catalog/bindings/document.lm2#L20260):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **Реализация C:** [bson-vector.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-121)

  Источник: [bson-vector.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:20251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20251)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a973af5d055014c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20275)

  **Форма вызова [`bson_vector_int8_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20275):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  <a id="worked-capi_3d8c9848db716794"></a>
  **Пример на LMX · `bson_vector_int8_const_view_init`**

  Сохраним ответ `bson_vector_int8_const_view_init` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document\bson\mongo_c_driver\bson_vector_int8_const_view_init(view_out binary_data binary_data_len)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson-vector.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-101)

  Источник: [bson-vector.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-137) · [Адаптер LMX: document.lm2:20265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20265)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3d8c9848db716794).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_init`](../../docs/core_catalog/bindings/document.lm2#L20315)

  **Форма вызова [`bson_vector_int8_view_init`](../../docs/core_catalog/bindings/document.lm2#L20315):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **Реализация C:** [bson-vector.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-83)

  Источник: [bson-vector.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:20306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20306)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a86ca992f2b71f1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20330)

  **Форма вызова [`bson_vector_packed_bit_const_view_init`](../../docs/core_catalog/bindings/document.lm2#L20330):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **Реализация C:** [bson-vector.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-179)

  Источник: [bson-vector.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:20320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20320)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6953c3b99a81e101).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_init`](../../docs/core_catalog/bindings/document.lm2#L20370)

  **Форма вызова [`bson_vector_packed_bit_view_init`](../../docs/core_catalog/bindings/document.lm2#L20370):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_init(input_view_out input_binary_data input_binary_data_len)
  ```

  **Реализация C:** [bson-vector.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-159)

  Источник: [bson-vector.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:20361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20361)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2780fc8e44cb9b5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Вложенные документы и массивы

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `child`, `value`, `array` | Добавляемое значение, готовый массив/документ или дочерний документ для пары begin/end. Child строится в памяти родителя и завершается соответствующим end. |

- [`document\bson\bson_append_array`](../../docs/core_catalog/bindings/document.lm2#L19961)

  **Форма вызова [`bson_append_array`](../../docs/core_catalog/bindings/document.lm2#L19961):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array(input_bson input_key input_key_length input_array)
  ```

  **Реализация C:** [bson.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-659)

  Источник: [bson.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-592) · [Адаптер LMX: document.lm2:19950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19950) · [bson.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-583) · [Адаптер LMX: document.lm2:19950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19950)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c23578a4abd3540b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:592 (mongo_c_driver: bson_append_array)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-592) · [Адаптер LMX: document.lm2:19950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19950)

- [`document\bson\bson_append_array_begin`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_86d8096c51438810)

  **Форма вызова `bson_append_array_begin`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

  **Реализация C:** [bson.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-519)

  Источник: [bson.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-846) · [Описание LMX: databases_mongo_c_driver.lmx:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1055) · [bson.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-825) · [Описание LMX: databases_mongo_c_driver.lmx:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_86d8096c51438810).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:846 (mongo_c_driver: bson_append_array_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-846) · [Описание LMX: databases_mongo_c_driver.lmx:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1055)

- [`document\bson\bson_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L20012)

  **Фрагмент исходного примера:**

  ```c
  {
     // bson_array_builder_t example ... begin
     bson_t parent = BSON_INITIALIZER;
     bson_array_builder_t *bab;

     bson_append_array_builder_begin(&parent, "foo", 3, &bab);
     bson_array_builder_append_int32(bab, 9);
     bson_array_builder_append_int32(bab, 8);
     bson_array_builder_append_int32(bab, 7);
     bson_append_array_builder_end(&parent, bab);

     char *str = bson_as_relaxed_extended_json(&parent, NULL);
     printf("%s\n", str); // Prints: { "foo" : [ 9, 8, 7 ] }
  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_append_array_builder_begin`](../../docs/core_catalog/bindings/document.lm2#L20012):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_builder_begin(input_bson input_key input_key_length input_child)
  ```

  **Реализация C:** [bson.c:2854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2854)

  Источник: [bson.h:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1257) · [Адаптер LMX: document.lm2:19999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19999) · [creating.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_de0321af91c5d9ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1257 (mongo_c_driver: bson_append_array_builder_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1257) · [Адаптер LMX: document.lm2:19999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19999)

- [`document\bson\bson_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L20178)

  **Фрагмент исходного примера:**

  ```c

  bson_append_array_builder_begin(&parent, "foo", 3, &bab);
  bson_array_builder_append_int32(bab, 9);
  bson_array_builder_append_int32(bab, 8);
  bson_array_builder_append_int32(bab, 7);
  bson_append_array_builder_end(&parent, bab);

  char *str = bson_as_relaxed_extended_json(&parent, NULL);
  printf("%s\n", str); // Prints: { "foo" : [ 9, 8, 7 ] }
  bson_free(str);

  bson_destroy(&parent);
  // bson_array_builder_t example ... end
  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_append_array_builder_end`](../../docs/core_catalog/bindings/document.lm2#L20178):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_builder_end(input_bson input_child)
  ```

  **Реализация C:** [bson.c:2869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2869)

  Источник: [bson.h:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1265) · [Адаптер LMX: document.lm2:20169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20169) · [creating.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fad70e7a6561a1c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1265 (mongo_c_driver: bson_append_array_builder_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1265) · [Адаптер LMX: document.lm2:20169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20169)

- [`document\bson\bson_append_array_end`](../../docs/core_catalog/bindings/document.lm2#L21198)

  **Форма вызова [`bson_append_array_end`](../../docs/core_catalog/bindings/document.lm2#L21198):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_end(input_bson input_child)
  ```

  <a id="worked-capi_cee4358a3d95c185"></a>
  **Пример на LMX · `bson_append_array_end`**

  Сохраним ответ `bson_append_array_end` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document\bson\mongo_c_driver\bson_append_array_end(bson child)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-561)

  Источник: [bson.h:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-866) · [Адаптер LMX: document.lm2:21192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21192) · [bson.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-857) · [Адаптер LMX: document.lm2:21192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21192)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cee4358a3d95c185).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:866 (mongo_c_driver: bson_append_array_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-866) · [Адаптер LMX: document.lm2:21192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21192)

- [`document\bson\bson_append_array_unsafe_begin`](../../docs/core_catalog/bindings/document.lm2#L19836)

  **Форма вызова [`bson_append_array_unsafe_begin`](../../docs/core_catalog/bindings/document.lm2#L19836):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_array_unsafe_begin(input_bson input_key input_key_length input_child)
  ```

  **Реализация C:** [bson.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-528)

  Источник: [bson.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-851) · [Адаптер LMX: document.lm2:19823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19823) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19823)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_625e160f57c04665).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:851 (mongo_c_driver: bson_append_array_unsafe_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-851) · [Адаптер LMX: document.lm2:19823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19823)

- [`document\bson\bson_append_document`](../../docs/core_catalog/bindings/document.lm2#L19976)

  **Форма вызова [`bson_append_document`](../../docs/core_catalog/bindings/document.lm2#L19976):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_document(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1119)

  Источник: [bson.h:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-774) · [Адаптер LMX: document.lm2:19965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19965) · [bson.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-764) · [Адаптер LMX: document.lm2:19965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19965)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_aa3cdd1915db9347).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:774 (mongo_c_driver: bson_append_document)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-774) · [Адаптер LMX: document.lm2:19965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19965)

- [`document\bson\bson_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L19844)

  **Фрагмент исходного примера:**

  ```c
  {
     // bson_append_document_begin example ... begin
     bson_t parent = BSON_INITIALIZER;
     bson_t child;

     bson_append_document_begin(&parent, "foo", 3, &child);
     bson_append_int32(&child, "baz", 3, 1);
     bson_append_document_end(&parent, &child);

     char *str = bson_as_relaxed_extended_json(&parent, NULL);
     printf("%s\n", str); // Prints: { "foo" : { "baz" : 1 } }
     bson_free(str);

  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_append_document_begin`](../../docs/core_catalog/bindings/document.lm2#L19844):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_document_begin(input_bson input_key input_key_length input_child)
  ```

  **Реализация C:** [bson.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-596)

  Источник: [bson.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-799) · [Адаптер LMX: document.lm2:19823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19823) · [creating.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d6e24f4e86509837).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:799 (mongo_c_driver: bson_append_document_begin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-799) · [Адаптер LMX: document.lm2:19823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19823)

- [`document\bson\bson_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L21204)

  **Фрагмент исходного примера:**

  ```c
  bson_t parent = BSON_INITIALIZER;
  bson_t child;

  bson_append_document_begin(&parent, "foo", 3, &child);
  bson_append_int32(&child, "baz", 3, 1);
  bson_append_document_end(&parent, &child);

  char *str = bson_as_relaxed_extended_json(&parent, NULL);
  printf("%s\n", str); // Prints: { "foo" : { "baz" : 1 } }
  bson_free(str);

  bson_destroy(&parent);
  // bson_append_document_begin example ... end
  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_append_document_end`](../../docs/core_catalog/bindings/document.lm2#L21204):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_document_end(input_bson input_child)
  ```

  **Реализация C:** [bson.c:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-629)

  Источник: [bson.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-817) · [Адаптер LMX: document.lm2:21192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21192) · [creating.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_47cb74e6dc38adfb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:817 (mongo_c_driver: bson_append_document_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-817) · [Адаптер LMX: document.lm2:21192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21192)

### Скалярные поля

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `key_length` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `value`, `scope`, `iter` | Добавляемое значение, готовый массив/документ или дочерний документ для пары begin/end. Child строится в памяти родителя и завершается соответствующим end. |
| `length`, `binary`, `subtype`, `javascript`, `oid`, `regex`, `options`, `regex_length` | Содержимое выбранного BSON-типа: binary с subtype и длиной, ObjectId, regex с опциями или timestamp из секунд и increment. |

- [`document\bson\bson_append_binary`](../../docs/core_catalog/bindings/document.lm2#L19558)

  **Форма вызова [`bson_append_binary`](../../docs/core_catalog/bindings/document.lm2#L19558):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_binary(input_bson input_key input_key_length input_subtype input_binary input_length)
  ```

  **Реализация C:** [bson.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-804)

  Источник: [bson.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-632) · [Адаптер LMX: document.lm2:19543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19543) · [bson.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-791)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3ad0c947acc27329).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:632 (mongo_c_driver: bson_append_binary)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-632) · [Адаптер LMX: document.lm2:19543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19543)

- [`document\bson\bson_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L19579)

  **Форма вызова [`bson_append_binary_uninit`](../../docs/core_catalog/bindings/document.lm2#L19579):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_binary_uninit(input_bson input_key input_key_length input_subtype input_binary input_length)
  ```

  **Реализация C:** [bson.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-844)

  Источник: [bson.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-655) · [Адаптер LMX: document.lm2:19563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19563) · [bson.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-831)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_330949e13a7a6b60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:655 (mongo_c_driver: bson_append_binary_uninit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-655) · [Адаптер LMX: document.lm2:19563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19563)

- [`document\bson\bson_append_bool`](../../docs/core_catalog/bindings/document.lm2#L19818)

  **Форма вызова [`bson_append_bool`](../../docs/core_catalog/bindings/document.lm2#L19818):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_bool(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-879)

  Источник: [bson.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-678) · [Адаптер LMX: document.lm2:19807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19807) · [bson.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-669) · [Адаптер LMX: document.lm2:19807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19807)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8da70cb5a688286d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:678 (mongo_c_driver: bson_append_bool)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-678) · [Адаптер LMX: document.lm2:19807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19807)

- [`document\bson\bson_append_code`](../../docs/core_catalog/bindings/document.lm2#L19646)

  **Форма вызова [`bson_append_code`](../../docs/core_catalog/bindings/document.lm2#L19646):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_code(input_bson input_key input_key_length input_javascript)
  ```

  **Реализация C:** [bson.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-931)

  Источник: [bson.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-697) · [Адаптер LMX: document.lm2:19635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19635) · [bson.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-687) · [Адаптер LMX: document.lm2:19635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19635)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f7c39bdd1c4a3bcd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:697 (mongo_c_driver: bson_append_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-697) · [Адаптер LMX: document.lm2:19635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19635)

- [`document\bson\bson_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L19746)

  **Форма вызова [`bson_append_code_with_scope`](../../docs/core_catalog/bindings/document.lm2#L19746):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_code_with_scope(input_bson input_key input_key_length input_javascript input_scope)
  ```

  **Реализация C:** [bson.c:984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-984)

  Источник: [bson.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-717) · [Адаптер LMX: document.lm2:19733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19733) · [bson.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-706) · [Адаптер LMX: document.lm2:19733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19733)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f634c5b11530df6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:717 (mongo_c_driver: bson_append_code_with_scope)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-717) · [Адаптер LMX: document.lm2:19733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19733)

- [`document\bson\bson_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L19794)

  **Форма вызова [`bson_append_date_time`](../../docs/core_catalog/bindings/document.lm2#L19794):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_date_time(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1695)

  Источник: [bson.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1184) · [Адаптер LMX: document.lm2:19783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19783) · [bson.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1174) · [Адаптер LMX: document.lm2:19783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19783)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c58e7c8009ab340e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1184 (mongo_c_driver: bson_append_date_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1184) · [Адаптер LMX: document.lm2:19783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19783)

- [`document\bson\bson_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L19728)

  **Форма вызова [`bson_append_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L19728):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_dbpointer(input_bson input_key input_key_length input_collection input_oid)
  ```

  **Реализация C:** [bson.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1057)

  Источник: [bson.h:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-738) · [Адаптер LMX: document.lm2:19715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19715) · [bson.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-727) · [Адаптер LMX: document.lm2:19715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19715)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_300a3ab9d1679118).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:738 (mongo_c_driver: bson_append_dbpointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-738) · [Адаптер LMX: document.lm2:19715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19715)

- [`document\bson\bson_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L19860)

  **Форма вызова [`bson_append_decimal128`](../../docs/core_catalog/bindings/document.lm2#L19860):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_decimal128(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1225)

  Источник: [bson.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-916) · [Адаптер LMX: document.lm2:19849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19849) · [bson.h:907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-907) · [Адаптер LMX: document.lm2:19849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19849)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_df6791738468562c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:916 (mongo_c_driver: bson_append_decimal128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-916) · [Адаптер LMX: document.lm2:19849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19849)

- [`document\bson\bson_append_double`](../../docs/core_catalog/bindings/document.lm2#L19762)

  **Форма вызова [`bson_append_double`](../../docs/core_catalog/bindings/document.lm2#L19762):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_double(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1147)

  Источник: [bson.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-755) · [Адаптер LMX: document.lm2:19751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19751) · [bson.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-747) · [Адаптер LMX: document.lm2:19751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19751)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8edbaaff940637db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:755 (mongo_c_driver: bson_append_double)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-755) · [Адаптер LMX: document.lm2:19751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19751)

- [`document\bson\bson_append_int32`](../../docs/core_catalog/bindings/document.lm2#L19778)

  **Фрагмент исходного примера:**

  ```c
  // bson_append_document_begin example ... begin
  bson_t parent = BSON_INITIALIZER;
  bson_t child;

  bson_append_document_begin(&parent, "foo", 3, &child);
  bson_append_int32(&child, "baz", 3, 1);
  bson_append_document_end(&parent, &child);

  char *str = bson_as_relaxed_extended_json(&parent, NULL);
  printf("%s\n", str); // Prints: { "foo" : { "baz" : 1 } }
  bson_free(str);

  bson_destroy(&parent);
  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_append_int32`](../../docs/core_catalog/bindings/document.lm2#L19778):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_int32(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1173)

  Источник: [bson.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-880) · [Адаптер LMX: document.lm2:19767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19767) · [creating.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b7d22fef2ff1eebb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:880 (mongo_c_driver: bson_append_int32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-880) · [Адаптер LMX: document.lm2:19767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19767)

  <a id="scenario-more_data_bson_document"></a>
  **Собрать BSON-документ без соединения с сервером**

  BSON хранит поля документа вместе с их двоичными типами. Создадим локальный документ с именем датчика north и целой частотой 42; для этих операций сервер MongoDB не требуется.

  ```lm3
  include: "../bindings/document.lm2"
  include: "../bindings/standard.lm2"

  BsonDocument:
      return: int
      run:
          sensorDocument :@document\bson\mongo_c_driver\bson_t document\bson\bson_new()
          field :document\bson\mongo_c_driver\bson_iter_t
          length :uint32_t
          Standard\assert(sensorDocument != 0)
          Standard\assert(document\bson\bson_append_utf8(sensorDocument, "name", -1, "north", -1))
          Standard\assert(document\bson\bson_append_int32(sensorDocument, "rate", -1, 42))
          Standard\assert(document\bson\bson_iter_init_find(@field, sensorDocument, "rate") && document\bson\bson_iter_int32(@field) = 42)
          Standard\assert(document\bson\bson_iter_init_find(@field, sensorDocument, "name"))
          const: name :@char document\bson\bson_iter_utf8(@field, @length)
          Standard\assert(length = 5 && Standard\strcmp(name, "north") = 0)
          document\bson\bson_destroy(sensorDocument)
          Standard\puts("BSON sensor north: rate 42")
          return: 0
  ```

  Итератор находит поля по имени и возвращает ожидаемые значения. Строка принадлежит документу и читается до bson_destroy.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_bson_document.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_bson_document.lm3&lang=ru&ref=main#line-1)

- [`document\bson\bson_append_int64`](../../docs/core_catalog/bindings/document.lm2#L19802)

  **Форма вызова [`bson_append_int64`](../../docs/core_catalog/bindings/document.lm2#L19802):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_int64(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1199)

  Источник: [bson.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-898) · [Адаптер LMX: document.lm2:19783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19783) · [bson.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-889) · [Адаптер LMX: document.lm2:19783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19783)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_27de59c4bff59954).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:898 (mongo_c_driver: bson_append_int64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-898) · [Адаптер LMX: document.lm2:19783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19783)

- [`document\bson\bson_append_iter`](../../docs/core_catalog/bindings/document.lm2#L19884)

  **Форма вызова [`bson_append_iter`](../../docs/core_catalog/bindings/document.lm2#L19884):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_iter(input_bson input_key input_key_length input_iter)
  ```

  **Реализация C:** [bson.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1254)

  Источник: [bson.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-936) · [Адаптер LMX: document.lm2:19865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19865) · [bson.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-925) · [Адаптер LMX: document.lm2:19865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19865)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a954e29acf323b17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:936 (mongo_c_driver: bson_append_iter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-936) · [Адаптер LMX: document.lm2:19865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19865)

- [`document\bson\bson_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L19510)

  **Форма вызова [`bson_append_maxkey`](../../docs/core_catalog/bindings/document.lm2#L19510):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_maxkey(input_bson input_key input_key_length)
  ```

  **Реализация C:** [bson.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1406)

  Источник: [bson.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-976) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501) · [bson.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-965) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c67e5c8b5e90430d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:976 (mongo_c_driver: bson_append_maxkey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-976) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501)

- [`document\bson\bson_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L19517)

  **Форма вызова [`bson_append_minkey`](../../docs/core_catalog/bindings/document.lm2#L19517):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_minkey(input_bson input_key input_key_length)
  ```

  **Реализация C:** [bson.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1429)

  Источник: [bson.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-956) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501) · [bson.h:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-945) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bc2917a06b1044d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:956 (mongo_c_driver: bson_append_minkey)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-956) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501)

- [`document\bson\bson_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L19524)

  **Форма вызова [`bson_append_now_utc`](../../docs/core_catalog/bindings/document.lm2#L19524):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_now_utc(input_bson input_key input_key_length)
  ```

  **Реализация C:** [bson.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1684)

  Источник: [bson.h:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1203) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501) · [bson.h:1193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1193) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5bcd1805661d4baf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1203 (mongo_c_driver: bson_append_now_utc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1203) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501)

- [`document\bson\bson_append_null`](../../docs/core_catalog/bindings/document.lm2#L19531)

  **Форма вызова [`bson_append_null`](../../docs/core_catalog/bindings/document.lm2#L19531):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_null(input_bson input_key input_key_length)
  ```

  <a id="worked-capi_63bbe01d450d0ecc"></a>
  **Пример на LMX · `bson_append_null`**

  Сохраним ответ `bson_append_null` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document\bson\mongo_c_driver\bson_append_null(bson key key_length)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson.c:1452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1452)

  Источник: [bson.h:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-993) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501) · [bson.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-985) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_63bbe01d450d0ecc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:993 (mongo_c_driver: bson_append_null)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-993) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501)

- [`document\bson\bson_append_oid`](../../docs/core_catalog/bindings/document.lm2#L19945)

  **Форма вызова [`bson_append_oid`](../../docs/core_catalog/bindings/document.lm2#L19945):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_oid(input_bson input_key input_key_length input_oid)
  ```

  **Реализация C:** [bson.c:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1475)

  Источник: [bson.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1012) · [Адаптер LMX: document.lm2:19934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19934) · [bson.h:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1002) · [Адаптер LMX: document.lm2:19934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19934)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_61e61fba4f988619).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1012 (mongo_c_driver: bson_append_oid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1012) · [Адаптер LMX: document.lm2:19934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19934)

- [`document\bson\bson_append_regex`](../../docs/core_catalog/bindings/document.lm2#L19663)

  **Форма вызова [`bson_append_regex`](../../docs/core_catalog/bindings/document.lm2#L19663):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_regex(input_bson input_key input_key_length input_regex input_options)
  ```

  **Реализация C:** [bson.c:1500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1500)

  Источник: [bson.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1043) · [Адаптер LMX: document.lm2:19651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19651) · [bson.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1021) · [Адаптер LMX: document.lm2:19651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19651)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_105d417e6d8b9917).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1043 (mongo_c_driver: bson_append_regex)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1043) · [Адаптер LMX: document.lm2:19651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19651)

- [`document\bson\bson_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L19710)

  **Форма вызова [`bson_append_regex_w_len`](../../docs/core_catalog/bindings/document.lm2#L19710):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_regex_w_len(input_bson input_key input_key_length input_regex input_regex_length input_options)
  ```

  **Реализация C:** [bson.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1507)

  Источник: [bson.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1076) · [Адаптер LMX: document.lm2:19695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19695) · [bson.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1052) · [Адаптер LMX: document.lm2:19695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19695)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_89d7d417518eb74e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1076 (mongo_c_driver: bson_append_regex_w_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1076) · [Адаптер LMX: document.lm2:19695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19695)

- [`document\bson\bson_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L19681)

  **Форма вызова [`bson_append_symbol`](../../docs/core_catalog/bindings/document.lm2#L19681):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_symbol(input_bson input_key input_key_length input_value input_length)
  ```

  **Реализация C:** [bson.c:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1598)

  Источник: [bson.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1125) · [Адаптер LMX: document.lm2:19668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19668) · [bson.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1112) · [Адаптер LMX: document.lm2:19668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19668)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6b7cf28c01b0c486).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1125 (mongo_c_driver: bson_append_symbol)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1125) · [Адаптер LMX: document.lm2:19668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19668)

- [`document\bson\bson_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L20101)

  **Форма вызова [`bson_append_time_t`](../../docs/core_catalog/bindings/document.lm2#L20101):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_time_t(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1642)

  Источник: [bson.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1146) · [Адаптер LMX: document.lm2:20090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20090) · [bson.h:1136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1136) · [Адаптер LMX: document.lm2:20090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20090)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1101fa6c2b752813).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1146 (mongo_c_driver: bson_append_time_t)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1146) · [Адаптер LMX: document.lm2:20090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20090)

- [`document\bson\bson_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L20118)

  **Форма вызова [`bson_append_timestamp`](../../docs/core_catalog/bindings/document.lm2#L20118):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_timestamp(input_bson input_key input_key_length input_timestamp input_increment)
  ```

  **Реализация C:** [bson.c:1658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1658)

  Источник: [bson.h:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1227) · [Адаптер LMX: document.lm2:20106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20106) · [bson.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1212) · [Адаптер LMX: document.lm2:20106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20106)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b7350d493cb882df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1227 (mongo_c_driver: bson_append_timestamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1227) · [Адаптер LMX: document.lm2:20106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20106)

- [`document\bson\bson_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L20028)

  **Форма вызова [`bson_append_timeval`](../../docs/core_catalog/bindings/document.lm2#L20028):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_timeval(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1721)

  Источник: [bson.h:1165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1165) · [Адаптер LMX: document.lm2:20017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20017) · [bson.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1155) · [Адаптер LMX: document.lm2:20017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20017)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f6491ebf4d5df973).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1165 (mongo_c_driver: bson_append_timeval)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1165) · [Адаптер LMX: document.lm2:20017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20017)

- [`document\bson\bson_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L19538)

  **Форма вызова [`bson_append_undefined`](../../docs/core_catalog/bindings/document.lm2#L19538):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_undefined(input_bson input_key input_key_length)
  ```

  **Реализация C:** [bson.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1735)

  Источник: [bson.h:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1246) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501) · [bson.h:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1236) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1396984c546e9f83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1246 (mongo_c_driver: bson_append_undefined)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1246) · [Адаптер LMX: document.lm2:19501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19501)

- [`document\bson\bson_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L19690)

  **Форма вызова [`bson_append_utf8`](../../docs/core_catalog/bindings/document.lm2#L19690):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_utf8(input_bson input_key input_key_length input_value input_length)
  ```

  **Реализация C:** [bson.c:1554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1554)

  Источник: [bson.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1101) · [Адаптер LMX: document.lm2:19668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19668) · [bson.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1087) · [Адаптер LMX: document.lm2:19668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19668)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3c3e48fd6b2411ba).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1101 (mongo_c_driver: bson_append_utf8)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1101) · [Адаптер LMX: document.lm2:19668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19668)

- [`document\bson\bson_append_value`](../../docs/core_catalog/bindings/document.lm2#L19994)

  **Форма вызова [`bson_append_value`](../../docs/core_catalog/bindings/document.lm2#L19994):**

  ```lm2
  document\bson\mongo_c_driver\bson_append_value(input_bson input_key input_key_length input_value)
  ```

  **Реализация C:** [bson.c:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1758)

  Источник: [bson.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-572) · [Адаптер LMX: document.lm2:19981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19981) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19981)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1621ff04bb3e4191).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:572 (mongo_c_driver: bson_append_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-572) · [Адаптер LMX: document.lm2:19981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19981)

### Создание и копирование документа

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `iter`, `b`, `context` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `keylen`, `first_exclude` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `data`, `src`, `dst`, `length`, `buf`, `str`, `len`, `size` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `error`, `allow_multiple`, `fd`, `close_on_destroy`, `realloc_func`, `realloc_func_ctx`, `flags`, `mode` | Режим чтения/JSON-вывода, предел длины, диагностика и callbacks памяти. close_on_destroy определяет закрытие файлового дескриптора вместе с reader. |

- [`document\bson\bson_concat`](../../docs/core_catalog/bindings/document.lm2#L20192)

  **Форма вызова [`bson_concat`](../../docs/core_catalog/bindings/document.lm2#L20192):**

  ```lm2
  document\bson\mongo_c_driver\bson_concat(input_dst input_src)
  ```

  **Реализация C:** [bson.c:2521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2521)

  Источник: [bson.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1254) · [Адаптер LMX: document.lm2:20183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20183) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:20183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20183)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e1e41ec2f3b71a76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:1254 (mongo_c_driver: bson_concat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-1254) · [Адаптер LMX: document.lm2:20183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20183)

- [`document\bson\bson_context_new`](../../docs/core_catalog/bindings/document.lm2#L18033)

  **Форма вызова [`bson_context_new`](../../docs/core_catalog/bindings/document.lm2#L18033):**

  ```lm2
  document\bson\mongo_c_driver\bson_context_new(input_flags)
  ```

  **Реализация C:** [bson-context.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.c&lang=ru#line-312)

  Источник: [bson-context.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:18027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18027) · [bson-context.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:18027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18027)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_15b47c35928adc47).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_copy`](../../docs/core_catalog/bindings/document.lm2#L21588)

  **Форма вызова [`bson_copy`](../../docs/core_catalog/bindings/document.lm2#L21588):**

  ```lm2
  document\bson\mongo_c_driver\bson_copy(input_bson)
  ```

  **Реализация C:** [bson.c:2067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2067)

  Источник: [bson.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:21583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21583) · [bson.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-269) · [Адаптер LMX: document.lm2:21583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21583)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6d6edaad2cc5578a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:277 (mongo_c_driver: bson_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:21583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21583)

- [`document\bson\bson_copy_to`](../../docs/core_catalog/bindings/document.lm2#L20737)

  **Форма вызова [`bson_copy_to`](../../docs/core_catalog/bindings/document.lm2#L20737):**

  ```lm2
  document\bson\mongo_c_driver\bson_copy_to(input_src input_dst)
  ```

  **Реализация C:** [bson.c:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2079)

  Источник: [bson.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:20731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20731) · [bson.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:20731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20731)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_02d546972639ecc3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:288 (mongo_c_driver: bson_copy_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:20731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20731)

- [`document\bson\bson_copy_to_excluding_noinit`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_41cb49475db49c0b)

  **Форма вызова `bson_copy_to_excluding_noinit`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson.c:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2159)

  Источник: [bson.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-299) · [Описание LMX: databases_mongo_c_driver.lmx:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1160) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Описание LMX: databases_mongo_c_driver.lmx:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1160)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_41cb49475db49c0b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:299 (mongo_c_driver: bson_copy_to_excluding_noinit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-299) · [Описание LMX: databases_mongo_c_driver.lmx:1160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1160)

- [`document\bson\bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/bindings/document.lm2#L20754)

  **Форма вызова [`bson_copy_to_excluding_noinit_va`](../../docs/core_catalog/bindings/document.lm2#L20754):**

  ```lm2
  document\bson\mongo_c_driver\bson_copy_to_excluding_noinit_va(input_src input_dst input_first_exclude input_args)
  ```

  **Реализация C:** [bson.c:2137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2137)

  Источник: [bson.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-302) · [Адаптер LMX: document.lm2:20742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20742) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:20742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20742)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1b474b647316e458).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:302 (mongo_c_driver: bson_copy_to_excluding_noinit_va)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-302) · [Адаптер LMX: document.lm2:20742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20742)

- [`document\bson\bson_init`](../../docs/core_catalog/bindings/document.lm2#L21183)

  **Фрагмент исходного примера:**

  ```c
     return EXIT_FAILURE;
  }

  mongoc_client_set_error_api(client, 2);

  bson_init(&query);
  collection = mongoc_client_get_collection(client, "test", collection_name);
  cursor = mongoc_collection_find_with_opts(collection,
                                            &query,
                                            NULL,  /* additional options */
                                            NULL); /* read prefs, NULL for default */

  while (mongoc_cursor_next(cursor, &doc)) {
  ```

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_init`](../../docs/core_catalog/bindings/document.lm2#L21183):**

  ```lm2
  document\bson\mongo_c_driver\bson_init(input_b)
  ```

  **Реализация C:** [bson.c:1857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1857)

  Источник: [bson.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:21179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21179) · [example-client.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fexample-client.c&lang=ru#line-50)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ae4425d06b4845ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:205 (mongo_c_driver: bson_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-205) · [Адаптер LMX: document.lm2:21179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21179)

- [`document\bson\bson_init_from_json`](../../docs/core_catalog/bindings/document.lm2#L20136)

  **Форма вызова [`bson_init_from_json`](../../docs/core_catalog/bindings/document.lm2#L20136):**

  ```lm2
  document\bson\mongo_c_driver\bson_init_from_json(input_bson input_data input_len input_error)
  ```

  **Реализация C:** [bson-json.c:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2304)

  Источник: [bson.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:20123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20123) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:20123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20123)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2c7158b64156023a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:172 (mongo_c_driver: bson_init_from_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-172) · [Адаптер LMX: document.lm2:20123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20123)

- [`document\bson\bson_init_static`](../../docs/core_catalog/bindings/document.lm2#L20150)

  **Форма вызова [`bson_init_static`](../../docs/core_catalog/bindings/document.lm2#L20150):**

  ```lm2
  document\bson\mongo_c_driver\bson_init_static(input_b input_data input_length)
  ```

  **Реализация C:** [bson.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1893)

  Источник: [bson.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:20141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20141) · [bson.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-177) · [Адаптер LMX: document.lm2:20141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20141)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_589e61fe26ab993e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:188 (mongo_c_driver: bson_init_static)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-188) · [Адаптер LMX: document.lm2:20141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20141)

- [`document\bson\bson_iter_init`](../../docs/core_catalog/bindings/document.lm2#L19310)

  **Форма вызова [`bson_iter_init`](../../docs/core_catalog/bindings/document.lm2#L19310):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init(input_iter input_bson)
  ```

  **Реализация C:** [bson-iter.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-47)

  Источник: [bson-iter.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:19301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19301) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19301)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_23b0d6b6bba5c325).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_init_find`](../../docs/core_catalog/bindings/document.lm2#L19325)

  **Форма вызова [`bson_iter_init_find`](../../docs/core_catalog/bindings/document.lm2#L19325):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_find(input_iter input_bson input_key)
  ```

  **Реализация C:** [bson-iter.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-206)

  Источник: [bson-iter.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:19315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19315) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19315)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dfabb47221468d98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_init_find_case`](../../docs/core_catalog/bindings/document.lm2#L19333)

  **Форма вызова [`bson_iter_init_find_case`](../../docs/core_catalog/bindings/document.lm2#L19333):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_find_case(input_iter input_bson input_key)
  ```

  **Реализация C:** [bson-iter.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-266)

  Источник: [bson-iter.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:19315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19315) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19315)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a3393611f1c77b20).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_init_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L19350)

  **Форма вызова [`bson_iter_init_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L19350):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_find_w_len(input_iter input_bson input_key input_keylen)
  ```

  **Реализация C:** [bson-iter.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-236)

  Источник: [bson-iter.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:19338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19338) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19338)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e6b6c17efdea6aa4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L19198)

  **Форма вызова [`bson_iter_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L19198):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_from_data(input_iter input_data input_length)
  ```

  **Реализация C:** [bson-iter.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-92)

  Источник: [bson-iter.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-202) · [Адаптер LMX: document.lm2:19188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19188) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:19188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19188)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e2ba4bb5af7ba8ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_init_from_data_at_offset`](../../docs/core_catalog/bindings/document.lm2#L19216)

  **Форма вызова [`bson_iter_init_from_data_at_offset`](../../docs/core_catalog/bindings/document.lm2#L19216):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_init_from_data_at_offset(input_iter input_data input_length input_offset input_keylen)
  ```

  **Реализация C:** [bson-iter.c:2590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2590)

  Источник: [bson-iter.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:19203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19203) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:19203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19203)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f70a5d2e3f2c8168).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_data_reader_new`](../../docs/core_catalog/bindings/document.lm2#L18680)

  **Форма вызова [`bson_json_data_reader_new`](../../docs/core_catalog/bindings/document.lm2#L18680):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_data_reader_new(input_allow_multiple input_size)
  ```

  **Реализация C:** [bson-json.c:2247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2247)

  Источник: [bson-json.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:18672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18672)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9c9d0d4a3d5d23f4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_opts_new`](../../docs/core_catalog/bindings/document.lm2#L18256)

  **Форма вызова [`bson_json_opts_new`](../../docs/core_catalog/bindings/document.lm2#L18256):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_opts_new(input_mode input_max_len)
  ```

  **Реализация C:** [bson-json.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-404)

  Источник: [bson-json.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:18249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18249)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_81c7113963f9adf9).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_reader_new`](../../docs/core_catalog/bindings/document.lm2#L18698)

  **Форма вызова [`bson_json_reader_new`](../../docs/core_catalog/bindings/document.lm2#L18698):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_new(input_data input_cb input_dcb input_allow_multiple input_buf_size)
  ```

  **Реализация C:** [bson-json.c:2133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2133)

  Источник: [bson-json.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:18685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18685) · [bson-json.c:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2136)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a3b19f2dcdbc3344).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L18642)

  **Форма вызова [`bson_json_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L18642):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_new_from_fd(input_fd input_close_on_destroy)
  ```

  **Реализация C:** [bson-json.c:2382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2382)

  Источник: [bson-json.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:18635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18635)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1b688ec52799faf5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L18503)

  **Форма вызова [`bson_json_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L18503):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_new_from_file(input_filename input_error)
  ```

  **Реализация C:** [bson-json.c:2399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2399)

  Источник: [bson-json.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18495) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:18495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18495)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6fea08e9ed8f0a7a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_new`](../../docs/core_catalog/bindings/document.lm2#L21009)

  bson_new:

  **Результат:** Недавно выделенный bson_t, который следует освободить с помощью bson_destroy().

  **Форма вызова [`bson_new`](../../docs/core_catalog/bindings/document.lm2#L21009):**

  ```lm2
  document\bson\mongo_c_driver\bson_new()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделяет новую structure bson_t. Вызовите различные function bson_append_*(), чтобы добавить field в bson. Вы можете повторить bson_t в любое время, используя bson_iter_t и bson_iter_init().

  </details>

  **Реализация C:** [bson.c:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1931)

  Источник: [bson.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:21002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21002) · [bson.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:21002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21002)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_16f0a1130b980983).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:164 (mongo_c_driver: bson_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-164) · [Адаптер LMX: document.lm2:21002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21002)

- [`document\bson\bson_new_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L20842)

  **Форма вызова [`bson_new_from_buffer`](../../docs/core_catalog/bindings/document.lm2#L20842):**

  ```lm2
  document\bson\mongo_c_driver\bson_new_from_buffer(input_buf input_buf_len input_realloc_func input_realloc_func_ctx)
  ```

  **Реализация C:** [bson.c:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2016)

  Источник: [bson.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:20831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20831) · [bson.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-239) · [Адаптер LMX: document.lm2:20831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20831)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d3d4812aa711dd62).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:251 (mongo_c_driver: bson_new_from_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:20831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20831)

- [`document\bson\bson_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L18630)

  **Форма вызова [`bson_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L18630):**

  ```lm2
  document\bson\mongo_c_driver\bson_new_from_data(input_data input_length)
  ```

  **Реализация C:** [bson.c:1991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1991)

  Источник: [bson.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:18623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18623) · [bson.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:18623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18623)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f3e1e2a499113a02).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:234 (mongo_c_driver: bson_new_from_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-234) · [Адаптер LMX: document.lm2:18623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18623)

- [`document\bson\bson_new_from_json`](../../docs/core_catalog/bindings/document.lm2#L18607)

  **Форма вызова [`bson_new_from_json`](../../docs/core_catalog/bindings/document.lm2#L18607):**

  ```lm2
  document\bson\mongo_c_driver\bson_new_from_json(input_data input_len input_error)
  ```

  **Реализация C:** [bson-json.c:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2270)

  Источник: [bson.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:18597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18597) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:18597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18597)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c49ec1d0553b01ab).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:168 (mongo_c_driver: bson_new_from_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:18597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18597)

- [`document\bson\bson_oid_copy`](../../docs/core_catalog/bindings/document.lm2#L20661)

  **Форма вызова [`bson_oid_copy`](../../docs/core_catalog/bindings/document.lm2#L20661):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_copy(input_src input_dst)
  ```

  **Реализация C:** [bson-oid.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-213)

  Источник: [bson-oid.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:20655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20655)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6ec278566a2052c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_copy_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20670)

  bson_oid_copy_unsafe:

  **Форма вызова [`bson_oid_copy_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20670):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_copy_unsafe(input_src input_dst)
  ```

  **Реализация в заголовке:** [bson-oid.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:20655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20655)

  Источник: [bson-oid.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-124) · [Адаптер LMX: document.lm2:20655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20655) · [bson-oid.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:20655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20655)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6407199d4da10429).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_init`](../../docs/core_catalog/bindings/document.lm2#L19462)

  **Форма вызова [`bson_oid_init`](../../docs/core_catalog/bindings/document.lm2#L19462):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_init(input_oid input_context)
  ```

  **Реализация C:** [bson-oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-82)

  Источник: [bson-oid.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:19456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19456)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c3298f1f82d38e15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L19451)

  **Форма вызова [`bson_oid_init_from_data`](../../docs/core_catalog/bindings/document.lm2#L19451):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_init_from_data(input_oid input_data)
  ```

  **Реализация C:** [bson-oid.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-103)

  Источник: [bson-oid.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:19445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19445)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c65b565aad2600a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_init_from_string`](../../docs/core_catalog/bindings/document.lm2#L19430)

  **Форма вызова [`bson_oid_init_from_string`](../../docs/core_catalog/bindings/document.lm2#L19430):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_init_from_string(input_oid input_str)
  ```

  **Реализация C:** [bson-oid.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-114)

  Источник: [bson-oid.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-52) · [Адаптер LMX: document.lm2:19424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19424)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_66c67186ced119db).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_init_from_string_unsafe`](../../docs/core_catalog/bindings/document.lm2#L19440)

  bson_oid_init_from_string_unsafe:

  **Форма вызова [`bson_oid_init_from_string_unsafe`](../../docs/core_catalog/bindings/document.lm2#L19440):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_init_from_string_unsafe(input_oid input_str)
  ```

  **Реализация в заголовке:** [bson-oid.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:19424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19424)

  Источник: [bson-oid.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:19424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19424) · [bson-oid.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:19424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19424)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3ec5b41843bf1303).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L18619)

  **Форма вызова [`bson_reader_new_from_data`](../../docs/core_catalog/bindings/document.lm2#L18619):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_new_from_data(input_data input_length)
  ```

  **Реализация C:** [bson-reader.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-521)

  Источник: [bson-reader.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:18612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18612) · [bson-reader.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-507)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c379ca0372ff8292).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L18653)

  **Форма вызова [`bson_reader_new_from_fd`](../../docs/core_catalog/bindings/document.lm2#L18653):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_new_from_fd(input_fd input_close_on_destroy)
  ```

  **Реализация C:** [bson-reader.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-292)

  Источник: [bson-reader.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:18646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18646) · [bson-reader.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-279)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ea83eae1a7083409).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L18515)

  **Форма вызова [`bson_reader_new_from_file`](../../docs/core_catalog/bindings/document.lm2#L18515):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_new_from_file(input_path input_error)
  ```

  **Реализация C:** [bson-reader.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-768)

  Источник: [bson-reader.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:18507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18507) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:18507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18507)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_61e6cd9a1a795d41).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_new_from_handle`](../../docs/core_catalog/bindings/document.lm2#L18716)

  --------------------------------------------------------------------------

  **Результат:** Вновь выделенный bson_reader_t в случае успеха, в противном случае NULL.
  Освободите успешный результат с помощью bson_reader_destroy().

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`bson_reader_new_from_handle`](../../docs/core_catalog/bindings/document.lm2#L18716):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_new_from_handle(input_handle input_rf input_df)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  bson_reader_new_from_handle --

  Выделяет и инициализирует новый bson_reader_t с использованием переданного
  opaque handle.

  Parameters:

  </details>

  **Реализация C:** [bson-reader.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-163)

  Источник: [bson-reader.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-139) · [bson-reader.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:18703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18703)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9a5ed374b45c27d0).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reinit`](../../docs/core_catalog/bindings/document.lm2#L21188)

  **Форма вызова [`bson_reinit`](../../docs/core_catalog/bindings/document.lm2#L21188):**

  ```lm2
  document\bson\mongo_c_driver\bson_reinit(input_b)
  ```

  **Реализация C:** [bson.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1874)

  Источник: [bson.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:21179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21179) · [bson.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-210) · [Адаптер LMX: document.lm2:21179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21179)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dac63a2d3e95552e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:218 (mongo_c_driver: bson_reinit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:21179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21179)

- [`document\bson\bson_sized_new`](../../docs/core_catalog/bindings/document.lm2#L21691)

  **Форма вызова [`bson_sized_new`](../../docs/core_catalog/bindings/document.lm2#L21691):**

  ```lm2
  document\bson\mongo_c_driver\bson_sized_new(input_size)
  ```

  <a id="worked-capi_3e2380ee66efd6c6"></a>
  **Пример на LMX · `bson_sized_new`**

  Сохраним адрес, возвращённый `bson_sized_new`, и проверим его перед обращением к данным.

  ```lm2
  address :@document\bson\mongo_c_driver\bson_t document\bson\mongo_c_driver\bson_sized_new(size)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [bson.c:1952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-1952)

  Источник: [bson.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-264) · [Адаптер LMX: document.lm2:21686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21686) · [bson.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:21686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21686)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3e2380ee66efd6c6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:264 (mongo_c_driver: bson_sized_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-264) · [Адаптер LMX: document.lm2:21686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21686)

- [`document\bson\bson_value_copy`](../../docs/core_catalog/bindings/document.lm2#L20826)

  **Форма вызова [`bson_value_copy`](../../docs/core_catalog/bindings/document.lm2#L20826):**

  ```lm2
  document\bson\mongo_c_driver\bson_value_copy(input_src input_dst)
  ```

  **Реализация C:** [bson-value.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-value.c&lang=ru#line-29)

  Источник: [bson-value.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-value.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:20818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20818) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [Адаптер LMX: document.lm2:20818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20818)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7ff4cbfd50dee2fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_writer_new`](../../docs/core_catalog/bindings/document.lm2#L20860)

  **Форма вызова [`bson_writer_new`](../../docs/core_catalog/bindings/document.lm2#L20860):**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_new(input_buf input_buflen input_offset input_realloc_func input_realloc_func_ctx)
  ```

  **Реализация C:** [bson-writer.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-62)

  Источник: [bson-writer.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:20847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20847) · [bson-writer.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-46)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bc74c9a6aa814cf5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-values"></a>
## Значения и преобразования

OID, Decimal128, строки и векторы имеют отдельные представления. Extended JSON переводит BSON в текст с выбранной степенью сохранения информации о типах.

### JSON-представление и чтение документов

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `reader` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `length`, `data`, `len` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `opts`, `error` | Режим чтения/JSON-вывода, предел длины, диагностика и callbacks памяти. close_on_destroy определяет закрытие файлового дескриптора вместе с reader. |

- [`document\bson\bson_array_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20767)

  **Форма вызова [`bson_array_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20767):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_as_canonical_extended_json(input_bson input_length)
  ```

  **Реализация C:** [bson.c:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2477)

  Источник: [bson.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-551) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_385f84f4905aff9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:551 (mongo_c_driver: bson_array_as_canonical_extended_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-551) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759)

- [`document\bson\bson_array_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20774)

  **Форма вызова [`bson_array_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20774):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_as_legacy_extended_json(input_bson input_length)
  ```

  **Реализация C:** [bson.c:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2461)

  Источник: [bson.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3af1ad69afeff830).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:541 (mongo_c_driver: bson_array_as_legacy_extended_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759)

- [`document\bson\bson_array_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20781)

  **Фрагмент исходного примера:**

  ```c
     bson_array_builder_append_int32(bab, 9);
     bson_array_builder_append_int32(bab, 8);
     bson_array_builder_append_int32(bab, 7);
     bson_array_builder_build(bab, &out);

     char *str = bson_array_as_relaxed_extended_json(&out, NULL);
     printf("%s\n", str); // Prints: [ 9, 8, 7 ]
     bson_free(str);

     bson_array_builder_destroy(bab);
     // bson_array_builder_t top-level example ... end
  }

  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_array_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20781):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_as_relaxed_extended_json(input_bson input_length)
  ```

  **Реализация C:** [bson.c:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2469)

  Источник: [bson.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-546) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759) · [creating.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_46846cb1066ea3a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:546 (mongo_c_driver: bson_array_as_relaxed_extended_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-546) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759)

- [`document\bson\bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20787)

  **Фрагмент исходного примера:**

  ```c
  {
     bson_t *b;
     char *j;

     b = BCON_NEW("hello", BCON_UTF8("bson!"));
     j = bson_as_canonical_extended_json(b, NULL);
     printf("%s\n", j);

     bson_free(j);
     bson_destroy(b);

     return 0;
  }
  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20787):**

  ```lm2
  document\bson\mongo_c_driver\bson_as_canonical_extended_json(input_bson input_length)
  ```

  **Реализация C:** [bson.c:2437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2437)

  Источник: [bson.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759) · [hello_bson.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fhello_bson.c&lang=ru#line-28)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_25d289b90608df01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:496 (mongo_c_driver: bson_as_canonical_extended_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759)

- [`document\bson\bson_as_json_with_opts`](../../docs/core_catalog/bindings/document.lm2#L20813)

  **Форма вызова [`bson_as_json_with_opts`](../../docs/core_catalog/bindings/document.lm2#L20813):**

  ```lm2
  document\bson\mongo_c_driver\bson_as_json_with_opts(input_bson input_length input_opts)
  ```

  **Реализация C:** [bson.c:2400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2400)

  Источник: [bson.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-474) · [Адаптер LMX: document.lm2:20804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20804) · [bson.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-456) · [Адаптер LMX: document.lm2:20804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20804)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a7a3d7dfe32787d9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:474 (mongo_c_driver: bson_as_json_with_opts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-474) · [Адаптер LMX: document.lm2:20804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20804)

- [`document\bson\bson_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20793)

  **Форма вызова [`bson_as_legacy_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20793):**

  ```lm2
  document\bson\mongo_c_driver\bson_as_legacy_extended_json(input_bson input_length)
  ```

  **Реализация C:** [bson.c:2445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2445)

  Источник: [bson.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-514) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759) · [bson.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-501) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fcd89a35c82a6e88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:514 (mongo_c_driver: bson_as_legacy_extended_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-514) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759)

- [`document\bson\bson_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20799)

  **Фрагмент исходного примера:**

  ```c

     bson_append_document_begin(&parent, "foo", 3, &child);
     bson_append_int32(&child, "baz", 3, 1);
     bson_append_document_end(&parent, &child);

     char *str = bson_as_relaxed_extended_json(&parent, NULL);
     printf("%s\n", str); // Prints: { "foo" : { "baz" : 1 } }
     bson_free(str);

     bson_destroy(&parent);
     // bson_append_document_begin example ... end
  }

  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_as_relaxed_extended_json`](../../docs/core_catalog/bindings/document.lm2#L20799):**

  ```lm2
  document\bson\mongo_c_driver\bson_as_relaxed_extended_json(input_bson input_length)
  ```

  **Реализация C:** [bson.c:2453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2453)

  Источник: [bson.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759) · [creating.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fcreating.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_052eae64cf706020).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:536 (mongo_c_driver: bson_as_relaxed_extended_json)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-536) · [Адаптер LMX: document.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20759)

- [`document\bson\bson_json_data_reader_ingest`](../../docs/core_catalog/bindings/document.lm2#L19403)

  **Форма вызова [`bson_json_data_reader_ingest`](../../docs/core_catalog/bindings/document.lm2#L19403):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_data_reader_ingest(input_reader input_data input_len)
  ```

  **Реализация C:** [bson-json.c:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2257)

  Источник: [bson-json.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:19395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19395)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5b51aa55706d94dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_opts_destroy`](../../docs/core_catalog/bindings/document.lm2#L21141)

  **Форма вызова [`bson_json_opts_destroy`](../../docs/core_catalog/bindings/document.lm2#L21141):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_opts_destroy(input_opts)
  ```

  **Реализация C:** [bson-json.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-419)

  Источник: [bson-json.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:21137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21137) · [bson-json.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-419)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_c8b46c5b442327f1).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_opts_set_outermost_array`](../../docs/core_catalog/bindings/document.lm2#L19390)

  **Форма вызова [`bson_json_opts_set_outermost_array`](../../docs/core_catalog/bindings/document.lm2#L19390):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_opts_set_outermost_array(input_opts input_is_outermost_array)
  ```

  **Реализация C:** [bson-json.c:2213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2213)

  Источник: [bson-json.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:19383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19383)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dc09ce35fbac9dbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L21150)

  **Форма вызова [`bson_json_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L21150):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_destroy(input_reader)
  ```

  **Реализация C:** [bson-json.c:2166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2166)

  Источник: [bson-json.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-79) · [Адаптер LMX: document.lm2:21146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21146)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e4f65e99cf1349f4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_json_reader_read`](../../docs/core_catalog/bindings/document.lm2#L19419)

  **Форма вызова [`bson_json_reader_read`](../../docs/core_catalog/bindings/document.lm2#L19419):**

  ```lm2
  document\bson\mongo_c_driver\bson_json_reader_read(input_reader input_bson input_error)
  ```

  **Реализация C:** [bson-json.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.c&lang=ru#line-2040)

  Источник: [bson-json.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-json.h&lang=ru#line-81) · [Адаптер LMX: document.lm2:19408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19408) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:19408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19408)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dd83901bd53965b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_set_destroy_func`](../../docs/core_catalog/bindings/document.lm2#L19473)

  **Форма вызова [`bson_reader_set_destroy_func`](../../docs/core_catalog/bindings/document.lm2#L19473):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_set_destroy_func(input_reader input_func)
  ```

  **Реализация C:** [bson-reader.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-366)

  Источник: [bson-reader.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-103) · [Адаптер LMX: document.lm2:19467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19467)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cdc1f46e3553adad).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_set_read_func`](../../docs/core_catalog/bindings/document.lm2#L19484)

  **Форма вызова [`bson_reader_set_read_func`](../../docs/core_catalog/bindings/document.lm2#L19484):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_set_read_func(input_reader input_func)
  ```

  **Реализация C:** [bson-reader.c:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-335)

  Источник: [bson-reader.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-101) · [Адаптер LMX: document.lm2:19478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19478) · [bson-reader.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-309)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0d5471d36c1c330a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_utf8_escape_for_json`](../../docs/core_catalog/bindings/document.lm2#L18477)

  **Форма вызова [`bson_utf8_escape_for_json`](../../docs/core_catalog/bindings/document.lm2#L18477):**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_escape_for_json(input_utf8 input_utf8_len)
  ```

  <a id="worked-capi_938bc0703f6911dc"></a>
  **Пример на LMX · `bson_utf8_escape_for_json`**

  Сохраним адрес, возвращённый `bson_utf8_escape_for_json`, и проверим его перед обращением к данным.

  ```lm2
  address :@char document\bson\mongo_c_driver\bson_utf8_escape_for_json(utf8 utf8_len)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [bson-utf8.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-217)

  Источник: [bson-utf8.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:18470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18470) · [bson-utf8.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-204)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_938bc0703f6911dc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### ObjectId и Decimal128

| Аргументы | Назначение и использование |
| --- | --- |
| `oid`, `oid1`, `oid2`, `dec`, `str`, `string`, `len`, `length` | ObjectId или Decimal128 и их текстовое представление. ObjectId записывается 24 шестнадцатеричными символами; функции сравнения получают два OID. |

- [`document\bson\bson_decimal128_from_string`](../../docs/core_catalog/bindings/document.lm2#L18490)

  **Форма вызова [`bson_decimal128_from_string`](../../docs/core_catalog/bindings/document.lm2#L18490):**

  ```lm2
  document\bson\mongo_c_driver\bson_decimal128_from_string(input_string input_dec)
  ```

  **Реализация C:** [bson-decimal128.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.c&lang=ru#line-448)

  Источник: [bson-decimal128.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:18482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18482) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:18482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18482)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d102000482ecbead).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_decimal128_from_string_w_len`](../../docs/core_catalog/bindings/document.lm2#L18465)

  **Форма вызова [`bson_decimal128_from_string_w_len`](../../docs/core_catalog/bindings/document.lm2#L18465):**

  ```lm2
  document\bson\mongo_c_driver\bson_decimal128_from_string_w_len(input_string input_len input_dec)
  ```

  **Реализация C:** [bson-decimal128.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.c&lang=ru#line-481)

  Источник: [bson-decimal128.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:18455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18455) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:18455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18455)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4687f7f88da3e190).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_decimal128_to_string`](../../docs/core_catalog/bindings/document.lm2#L20423)

  **Форма вызова [`bson_decimal128_to_string`](../../docs/core_catalog/bindings/document.lm2#L20423):**

  ```lm2
  document\bson\mongo_c_driver\bson_decimal128_to_string(input_dec input_str)
  ```

  **Реализация C:** [bson-decimal128.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.c&lang=ru#line-131)

  Источник: [bson-decimal128.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-decimal128.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:20416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20416) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:20416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20416)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_97be4b1508bb3303).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_compare`](../../docs/core_catalog/bindings/document.lm2#L21483)

  **Форма вызова [`bson_oid_compare`](../../docs/core_catalog/bindings/document.lm2#L21483):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_compare(input_oid1 input_oid2)
  ```

  **Реализация C:** [bson-oid.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-191)

  Источник: [bson-oid.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:21477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21477)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_544d783a73a094e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_compare_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21494)

  bson_oid_compare_unsafe:

  **Результат:** integer < 0, если @oid1 меньше @oid2. Ноль, если они равны.
  integer > 0, если @oid1 больше @oid2.

  **Форма вызова [`bson_oid_compare_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21494):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_compare_unsafe(input_oid1 input_oid2)
  ```

  **Реализация в заголовке:** [bson-oid.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:21477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21477)

  Источник: [bson-oid.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:21477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21477) · [bson-oid.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:21477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21477)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_58ac9aa634226614).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_equal`](../../docs/core_catalog/bindings/document.lm2#L21504)

  **Форма вызова [`bson_oid_equal`](../../docs/core_catalog/bindings/document.lm2#L21504):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_equal(input_oid1 input_oid2)
  ```

  **Реализация C:** [bson-oid.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-202)

  Источник: [bson-oid.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21498)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0bb5775a7421fcdb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_equal_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21514)

  bson_oid_equal_unsafe:

  **Результат:** true, если @oid1 и @oid2 равны; в противном случае ложь.

  **Форма вызова [`bson_oid_equal_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21514):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_equal_unsafe(input_oid1 input_oid2)
  ```

  <a id="worked-capi_4c00eede778f1dfd"></a>
  **Пример на LMX · `bson_oid_equal_unsafe`**

  Сохраним ответ `bson_oid_equal_unsafe` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document\bson\mongo_c_driver\bson_oid_equal_unsafe(oid1 oid2)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [bson-oid.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21498)

  Источник: [bson-oid.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21498) · [bson-oid.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:21498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21498)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4c00eede778f1dfd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_get_time_t`](../../docs/core_catalog/bindings/document.lm2#L21523)

  **Форма вызова [`bson_oid_get_time_t`](../../docs/core_catalog/bindings/document.lm2#L21523):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_get_time_t(input_oid)
  ```

  **Реализация C:** [bson-oid.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-125)

  Источник: [bson-oid.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:21518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21518)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0da7e12e0aa2050d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_get_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21530)

  bson_oid_get_time_t_unsafe:

  **Результат:** time_t, содержащий timestamp создания UNIX.

  **Форма вызова [`bson_oid_get_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21530):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_get_time_t_unsafe(input_oid)
  ```

  **Реализация в заголовке:** [bson-oid.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:21518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21518)

  Источник: [bson-oid.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:21518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21518) · [bson-oid.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:21518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21518)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_590bfc24e9dbc2b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_hash`](../../docs/core_catalog/bindings/document.lm2#L21539)

  **Форма вызова [`bson_oid_hash`](../../docs/core_catalog/bindings/document.lm2#L21539):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_hash(input_oid)
  ```

  **Реализация C:** [bson-oid.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-182)

  Источник: [bson-oid.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-46) · [Адаптер LMX: document.lm2:21534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21534)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ea4c4998906e5d06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_hash_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21549)

  bson_oid_hash_unsafe:

  **Результат:** uint32_t, содержащий хеш-код.

  **Форма вызова [`bson_oid_hash_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21549):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_hash_unsafe(input_oid)
  ```

  **Реализация в заголовке:** [bson-oid.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:21534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21534)

  Источник: [bson-oid.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:21534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21534) · [bson-oid.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:21534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21534)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5cb7fd1d724f8eeb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_is_valid`](../../docs/core_catalog/bindings/document.lm2#L18555)

  **Форма вызова [`bson_oid_is_valid`](../../docs/core_catalog/bindings/document.lm2#L18555):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_is_valid(input_str input_length)
  ```

  **Реализация C:** [bson-oid.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-224)

  Источник: [bson-oid.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:18548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18548)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3d648f6f66147eba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_parse_hex_char`](../../docs/core_catalog/bindings/document.lm2#L18184)

  bson_oid_parse_hex_char:

  **Результат:** integer между 0 и 15.

  **Форма вызова [`bson_oid_parse_hex_char`](../../docs/core_catalog/bindings/document.lm2#L18184):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_parse_hex_char(input_hex)
  ```

  **Реализация в заголовке:** [bson-oid.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:18175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18175)

  Источник: [bson-oid.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:18175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18175) · [bson-oid.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:18175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18175)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b507257395e7b727).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_oid_to_string`](../../docs/core_catalog/bindings/document.lm2#L20650)

  **Форма вызова [`bson_oid_to_string`](../../docs/core_catalog/bindings/document.lm2#L20650):**

  ```lm2
  document\bson\mongo_c_driver\bson_oid_to_string(input_oid input_str)
  ```

  **Реализация C:** [bson-oid.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.c&lang=ru#line-134)

  Источник: [bson-oid.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-oid.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:20644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20644)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5484ce8e8cf58652).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### UTF-8

| Аргументы | Назначение и использование |
| --- | --- |
| `utf8`, `utf8_len`, `len`, `unichar`, `allow_null` | UTF-8 с длиной в байтах либо одна кодовая точка Unicode. allow_null разрешает байт NUL внутри проверяемого диапазона. |

- [`document\bson\bson_utf8_from_unichar`](../../docs/core_catalog/bindings/document.lm2#L18269)

  **Форма вызова [`bson_utf8_from_unichar`](../../docs/core_catalog/bindings/document.lm2#L18269):**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_from_unichar(input_unichar input_utf8 input_len)
  ```

  **Реализация C:** [bson-utf8.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-358)

  Источник: [bson-utf8.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:18261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18261)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_41d16f89f6f004dd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_utf8_get_char`](../../docs/core_catalog/bindings/document.lm2#L18222)

  **Форма вызова [`bson_utf8_get_char`](../../docs/core_catalog/bindings/document.lm2#L18222):**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_get_char(input_utf8)
  ```

  **Реализация C:** [bson-utf8.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-280)

  Источник: [bson-utf8.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:18217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18217) · [bson-utf8.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-268)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_53681e44c21d31fa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_utf8_next_char`](../../docs/core_catalog/bindings/document.lm2#L18213)

  **Форма вызова [`bson_utf8_next_char`](../../docs/core_catalog/bindings/document.lm2#L18213):**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_next_char(input_utf8)
  ```

  **Реализация C:** [bson-utf8.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-321)

  Источник: [bson-utf8.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=ru#line-38) · [Адаптер LMX: document.lm2:18208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18208) · [bson-utf8.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-309)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_73a2bbd8935ee33b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_utf8_validate`](../../docs/core_catalog/bindings/document.lm2#L18580)

  **Форма вызова [`bson_utf8_validate`](../../docs/core_catalog/bindings/document.lm2#L18580):**

  ```lm2
  document\bson\mongo_c_driver\bson_utf8_validate(input_utf8 input_utf8_len input_allow_null)
  ```

  <a id="worked-capi_8d00c5b16d2bf8be"></a>
  **Пример на LMX · `bson_utf8_validate`**

  Сохраним ответ `bson_utf8_validate` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document\bson\mongo_c_driver\bson_utf8_validate(utf8 utf8_len allow_null)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson-utf8.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-66)

  Источник: [bson-utf8.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:18571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18571) · [bson-utf8.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-utf8.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8d00c5b16d2bf8be).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Представления, память и сведения о версии

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `view`, `v`, `value`, `key`, `vtable`, `error`, `domain`, `code` | Значение/представление BSON, ключ поиска либо таблица аллокаторов. Domain/code и format формируют диагностическую ошибку. |

- [`document\bson\bson_context_get_default`](../../docs/core_catalog/bindings/document.lm2#L20999)

  **Форма вызова [`bson_context_get_default`](../../docs/core_catalog/bindings/document.lm2#L20999):**

  ```lm2
  document\bson\mongo_c_driver\bson_context_get_default()
  ```

  **Реализация C:** [bson-context.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.c&lang=ru#line-337)

  Источник: [bson-context.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.h&lang=ru#line-58) · [Адаптер LMX: document.lm2:20994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20994)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9536a00f9d8450ac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_get_data`](../../docs/core_catalog/bindings/document.lm2#L21579)

  **Форма вызова [`bson_get_data`](../../docs/core_catalog/bindings/document.lm2#L21579):**

  ```lm2
  document\bson\mongo_c_driver\bson_get_data(input_bson)
  ```

  **Реализация C:** [bson.c:2320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2320)

  Источник: [bson.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-353) · [Адаптер LMX: document.lm2:21574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21574) · [bson.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-346) · [Адаптер LMX: document.lm2:21574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21574)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_81c1dccd6b0d0fd2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:353 (mongo_c_driver: bson_get_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-353) · [Адаптер LMX: document.lm2:21574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21574)

- [`document\bson\bson_get_major_version`](../../docs/core_catalog/bindings/document.lm2#L20958)

  bson_get_major_version:

  **Форма вызова [`bson_get_major_version`](../../docs/core_catalog/bindings/document.lm2#L20958):**

  ```lm2
  document\bson\mongo_c_driver\bson_get_major_version()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата основной версии библиотеки во время выполнения.

  </details>

  **Реализация C:** [bson-version-functions.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-27)

  Источник: [bson-version-functions.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-21) · [bson-version-functions.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=ru#line-29) · [Адаптер LMX: document.lm2:20952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20952)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_198a741c0cd2d423).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_get_micro_version`](../../docs/core_catalog/bindings/document.lm2#L20964)

  bson_get_micro_version:

  **Форма вызова [`bson_get_micro_version`](../../docs/core_catalog/bindings/document.lm2#L20964):**

  ```lm2
  document\bson\mongo_c_driver\bson_get_micro_version()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата микроверсии библиотеки во время выполнения.

  </details>

  **Реализация C:** [bson-version-functions.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-49)

  Источник: [bson-version-functions.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-43) · [bson-version-functions.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:20952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20952)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_644d8d6ec642bb68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_get_minor_version`](../../docs/core_catalog/bindings/document.lm2#L20970)

  bson_get_minor_version:

  **Форма вызова [`bson_get_minor_version`](../../docs/core_catalog/bindings/document.lm2#L20970):**

  ```lm2
  document\bson\mongo_c_driver\bson_get_minor_version()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата дополнительной версии библиотеки во время выполнения.

  </details>

  **Реализация C:** [bson-version-functions.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-38)

  Источник: [bson-version-functions.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-32) · [bson-version-functions.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=ru#line-31) · [Адаптер LMX: document.lm2:20952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20952)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3477be4ff319dfda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_get_monotonic_time`](../../docs/core_catalog/bindings/document.lm2#L20981)

  --------------------------------------------------------------------------

  **Результат:** Монотонные часы в микросекундах.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`bson_get_monotonic_time`](../../docs/core_catalog/bindings/document.lm2#L20981):**

  ```lm2
  document\bson\mongo_c_driver\bson_get_monotonic_time()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  bson_get_monotonic_time --

  Возвращает монотонное системное время, если оно доступно. По возможности
  используются monotonic clock. Однако некоторые системы могут
  не поддерживать такую возможность.

  </details>

  **Реализация C:** [bson-clock.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.c&lang=ru#line-114)

  Источник: [bson-clock.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.c&lang=ru#line-95) · [bson-clock.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:20973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20973)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4a769ac09f1854f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_get_version`](../../docs/core_catalog/bindings/document.lm2#L20949)

  bson_get_version:

  **Форма вызова [`bson_get_version`](../../docs/core_catalog/bindings/document.lm2#L20949):**

  ```lm2
  document\bson\mongo_c_driver\bson_get_version()
  ```

  <a id="worked-capi_7ee1338abd8c6261"></a>
  **Пример на LMX · `bson_get_version`**

  Сохраним адрес, возвращённый `bson_get_version`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char document\bson\mongo_c_driver\bson_get_version()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вспомогательная function для возврата строковой версии библиотеки во время выполнения.

  </details>

  **Реализация C:** [bson-version-functions.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-60)

  Источник: [bson-version-functions.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-54) · [bson-version-functions.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:20933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7ee1338abd8c6261).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_has_field`](../../docs/core_catalog/bindings/document.lm2#L20726)

  **Форма вызова [`bson_has_field`](../../docs/core_catalog/bindings/document.lm2#L20726):**

  ```lm2
  document\bson\mongo_c_driver\bson_has_field(input_bson input_key)
  ```

  **Реализация C:** [bson.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2347)

  Источник: [bson.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-378) · [Адаптер LMX: document.lm2:20719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20719) · [bson.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-368) · [Адаптер LMX: document.lm2:20719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20719)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5f44bfe8a2946141).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:378 (mongo_c_driver: bson_has_field)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-378) · [Адаптер LMX: document.lm2:20719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20719)

- [`document\bson\bson_is_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L21713)

  **Форма вызова [`bson_is_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L21713):**

  ```lm2
  document\bson\mongo_c_driver\bson_is_power_of_two(input_v)
  ```

  **Реализация в заголовке:** [bson-types.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-466) · [Адаптер LMX: document.lm2:21708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21708)

  Источник: [bson-types.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-466) · [Адаптер LMX: document.lm2:21708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21708)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_88e7b6a8dd1bdc55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_mem_set_vtable`](../../docs/core_catalog/bindings/document.lm2#L21472)

  --------------------------------------------------------------------------

  **Результат:** Нет.

  Побочные эффекты:
  Нет.

  --------------------------------------------------------------------------

  **Форма вызова [`bson_mem_set_vtable`](../../docs/core_catalog/bindings/document.lm2#L21472):**

  ```lm2
  document\bson\mongo_c_driver\bson_mem_set_vtable(input_vtable)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  bson_mem_set_vtable --

  function изменяет используемую allocation vtable.

  Её необходимо вызвать в самом начале работы
  процесса, прежде чем default allocator
  выделит какую-либо memory.

  </details>

  **Реализация C:** [memory.c:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-482)

  Источник: [memory.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-461) · [memory.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:21466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21466)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cb4e6427fa92f7b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_next_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L21703)

  bson_next_power_of_two:

  **Результат:** Очередная сила 2 от @v.

  **Форма вызова [`bson_next_power_of_two`](../../docs/core_catalog/bindings/document.lm2#L21703):**

  ```lm2
  document\bson\mongo_c_driver\bson_next_power_of_two(input_v)
  ```

  **Реализация в заголовке:** [bson-types.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:21695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21695)

  Источник: [bson-types.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:21695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21695) · [bson-types.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:21695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21695)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_540eb701685154e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_set_error`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a2e8e6ae5474efe1)

  **Форма вызова `bson_set_error`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [error.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.c&lang=ru#line-67)

  Источник: [error.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-45) · [Описание LMX: databases_mongo_c_driver.lmx:1309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1309) · [error.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-29) · [Описание LMX: databases_mongo_c_driver.lmx:1309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1309)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a2e8e6ae5474efe1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_value_destroy`](../../docs/core_catalog/bindings/document.lm2#L21234)

  **Форма вызова [`bson_value_destroy`](../../docs/core_catalog/bindings/document.lm2#L21234):**

  ```lm2
  document\bson\mongo_c_driver\bson_value_destroy(input_value)
  ```

  **Реализация C:** [bson-value.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-value.c&lang=ru#line-152)

  Источник: [bson-value.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-value.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:21229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21229) · [bson-types.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-263) · [Адаптер LMX: document.lm2:21229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21229)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a3f2ffe826b515df).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_binary_view_impl_as_const`](../../docs/core_catalog/bindings/document.lm2#L18045)

  Деталь реализации. Получите константную ссылку из неконстантной ссылки без повторной проверки.

  **Форма вызова [`bson_vector_binary_view_impl_as_const`](../../docs/core_catalog/bindings/document.lm2#L18045):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_binary_view_impl_as_const(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:18038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18038)

  Источник: [bson-vector.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-65) · [Адаптер LMX: document.lm2:18038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18038) · [bson-vector.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:18038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18038)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_62db4ed9dd33d10d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18065)

  **Форма вызова [`bson_vector_float32_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18065):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_as_const(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:18060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18060)

  Источник: [bson-vector.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-117) · [Адаптер LMX: document.lm2:18060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18060)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ca81305b1753ef36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18103)

  **Форма вызова [`bson_vector_int8_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18103):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_as_const(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:18098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18098)

  Источник: [bson-vector.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:18098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18098)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_91d503d7c4fb4325).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18151)

  **Форма вызова [`bson_vector_packed_bit_view_as_const`](../../docs/core_catalog/bindings/document.lm2#L18151):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_as_const(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:18146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18146)

  Источник: [bson-vector.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:18146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18146)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5e208409477d38d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="example-capi_198a741c0cd2d423"></a>
#### Пример на LMX · `bson_get_major_version`

Проверим, относится ли библиотека для двоичных документов BSON к ветке 2.x.

```lm2
BsonSeriesTwo:
    return: int
    run:
        major :int document\bson\mongo_c_driver\bson_get_major_version()
        return: major = 2
```

Версия 2.5.9 имеет старший номер 2. Последующие исправления в этой ветке не меняют результат проверки.

[`bson_get_major_version`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_198a741c0cd2d423) · [Исходные данные](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2#L41) · [Проверка вызова](../../docs/core_catalog/bindings/databases_mongo_c_driver.help.lm2#L53)

**Практические примеры**

- [Собрать BSON-документ без соединения с сервером](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#scenario-more_data_bson_document)

<a id="purpose-iteration"></a>
## Обход и поиск полей

Итератор указывает на одно поле документа. Его сначала инициализируют и перемещают к нужному полю, затем проверяют тип и читают значение; рекурсивный обход входит во вложенный документ или массив.

### Переход, поиск и посещение полей

| Аргументы | Назначение и использование |
| --- | --- |
| `iter` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `key`, `keylen`, `dotkey` | Имя поля и длина имени в байтах; key_length допускает −1 для строки с NUL. dotkey задаёт путь для поиска потомка, first_exclude — первый исключаемый ключ при копировании. |
| `descendant`, `child`, `visitor`, `data` | Descendant/child получают итератор найденного или вложенного поля. Visitor задаёт обработчики типов, data передаётся им как пользовательский контекст. |

- [`document\bson\bson_iter_find`](../../docs/core_catalog/bindings/document.lm2#L19148)

  **Форма вызова [`bson_iter_find`](../../docs/core_catalog/bindings/document.lm2#L19148):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_find(input_iter input_key)
  ```

  **Реализация C:** [bson-iter.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-338)

  Источник: [bson-iter.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-281) · [Адаптер LMX: document.lm2:19141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19141) · [bson-iter.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-338)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_60720ea7833f6ad3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_find_case`](../../docs/core_catalog/bindings/document.lm2#L19154)

  **Форма вызова [`bson_iter_find_case`](../../docs/core_catalog/bindings/document.lm2#L19154):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_find_case(input_iter input_key)
  ```

  **Реализация C:** [bson-iter.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-367)

  Источник: [bson-iter.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-289) · [Адаптер LMX: document.lm2:19141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19141) · [bson-iter.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-367)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5ed59baac22c2e70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_find_descendant`](../../docs/core_catalog/bindings/document.lm2#L19183)

  **Форма вызова [`bson_iter_find_descendant`](../../docs/core_catalog/bindings/document.lm2#L19183):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_find_descendant(input_iter input_dotkey input_descendant)
  ```

  **Реализация C:** [bson-iter.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-402)

  Источник: [bson-iter.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-293) · [Адаптер LMX: document.lm2:19173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19173) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:19173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19173)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_42b1efdee2c467bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L19168)

  **Форма вызова [`bson_iter_find_w_len`](../../docs/core_catalog/bindings/document.lm2#L19168):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_find_w_len(input_iter input_key input_keylen)
  ```

  **Реализация C:** [bson-iter.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-297)

  Источник: [bson-iter.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:19159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19159) · [bson-iter.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-297)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b9ecd3bd881d1b44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_key`](../../docs/core_catalog/bindings/document.lm2#L21309)

  **Форма вызова [`bson_iter_key`](../../docs/core_catalog/bindings/document.lm2#L21309):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_key(input_iter)
  ```

  **Реализация C:** [bson-iter.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-455)

  Источник: [bson-iter.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-350) · [Адаптер LMX: document.lm2:21303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21303) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21303)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9fbe7e321df42efe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L21453)

  **Форма вызова [`bson_iter_key_len`](../../docs/core_catalog/bindings/document.lm2#L21453):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_key_len(input_iter)
  ```

  **Реализация C:** [bson-iter.c:2576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2576)

  Источник: [bson-iter.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-353) · [Адаптер LMX: document.lm2:21447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21447) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21447)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cb79603ed85b9dfc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_key_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21316)

  bson_iter_key_unsafe:

  **Результат:** string, которую не следует изменять или освобождать.

  **Форма вызова [`bson_iter_key_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21316):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_key_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-365) · [Адаптер LMX: document.lm2:21303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21303)

  Источник: [bson-iter.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-356) · [Адаптер LMX: document.lm2:21303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21303) · [bson-iter.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-365) · [Адаптер LMX: document.lm2:21303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21303)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_90b8873a8bcdf0fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_next`](../../docs/core_catalog/bindings/document.lm2#L21112)

  **Форма вызова [`bson_iter_next`](../../docs/core_catalog/bindings/document.lm2#L21112):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_next(input_iter)
  ```

  <a id="worked-capi_dceece65b10dd4fa"></a>
  **Пример на LMX · `bson_iter_next`**

  Сохраним ответ `bson_iter_next` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document\bson\mongo_c_driver\bson_iter_next(iter)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson-iter.c:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-843)

  Источник: [bson-iter.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:21106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21106) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21106)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dceece65b10dd4fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_offset`](../../docs/core_catalog/bindings/document.lm2#L21132)

  **Форма вызова [`bson_iter_offset`](../../docs/core_catalog/bindings/document.lm2#L21132):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_offset(input_iter)
  ```

  **Реализация C:** [bson-iter.c:2622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2622)

  Источник: [bson-iter.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-548) · [Адаптер LMX: document.lm2:21126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21126) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21126)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_883de86d45c3f591).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_binary`](../../docs/core_catalog/bindings/document.lm2#L19136)

  **Форма вызова [`bson_iter_overwrite_binary`](../../docs/core_catalog/bindings/document.lm2#L19136):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_binary(input_iter input_subtype input_binary_len input_binary)
  ```

  **Реализация C:** [bson-iter.c:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-964)

  Источник: [bson-iter.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:19126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19126) · [bson-iter.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-949)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_378ef0171070989e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_bool`](../../docs/core_catalog/bindings/document.lm2#L19271)

  **Форма вызова [`bson_iter_overwrite_bool`](../../docs/core_catalog/bindings/document.lm2#L19271):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_bool(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2306)

  Источник: [bson-iter.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-529) · [Адаптер LMX: document.lm2:19264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19264) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:19264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19264)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f804b16bda2b027d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_date_time`](../../docs/core_catalog/bindings/document.lm2#L19252)

  **Форма вызова [`bson_iter_overwrite_date_time`](../../docs/core_catalog/bindings/document.lm2#L19252):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_date_time(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2341)

  Источник: [bson-iter.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-541) · [Адаптер LMX: document.lm2:19245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19245) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:19245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19245)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f2945e39f08023af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_decimal128`](../../docs/core_catalog/bindings/document.lm2#L19284)

  **Форма вызова [`bson_iter_overwrite_decimal128`](../../docs/core_catalog/bindings/document.lm2#L19284):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_decimal128(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2455)

  Источник: [bson-iter.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-525) · [Адаптер LMX: document.lm2:19276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19276) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:19276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19276)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b75b4273557bfd99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_double`](../../docs/core_catalog/bindings/document.lm2#L19228)

  **Форма вызова [`bson_iter_overwrite_double`](../../docs/core_catalog/bindings/document.lm2#L19228):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_double(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2427)

  Источник: [bson-iter.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-521) · [Адаптер LMX: document.lm2:19221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19221) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:19221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19221)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_eac57ea174cf5de9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_int32`](../../docs/core_catalog/bindings/document.lm2#L19240)

  **Форма вызова [`bson_iter_overwrite_int32`](../../docs/core_catalog/bindings/document.lm2#L19240):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_int32(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2369)

  Источник: [bson-iter.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:19233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19233) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:19233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19233)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1e21253425891569).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_int64`](../../docs/core_catalog/bindings/document.lm2#L19259)

  **Форма вызова [`bson_iter_overwrite_int64`](../../docs/core_catalog/bindings/document.lm2#L19259):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_int64(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2398)

  Источник: [bson-iter.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-517) · [Адаптер LMX: document.lm2:19245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19245) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:19245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19245)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_05cb96b26fa648b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_oid`](../../docs/core_catalog/bindings/document.lm2#L19296)

  **Форма вызова [`bson_iter_overwrite_oid`](../../docs/core_catalog/bindings/document.lm2#L19296):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_oid(input_iter input_value)
  ```

  **Реализация C:** [bson-iter.c:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2318)

  Источник: [bson-iter.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:19289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19289) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:19289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19289)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_87aed7d9cf859057).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_overwrite_timestamp`](../../docs/core_catalog/bindings/document.lm2#L19378)

  **Форма вызова [`bson_iter_overwrite_timestamp`](../../docs/core_catalog/bindings/document.lm2#L19378):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_overwrite_timestamp(input_iter input_timestamp input_increment)
  ```

  **Реализация C:** [bson-iter.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2329)

  Источник: [bson-iter.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-537) · [Адаптер LMX: document.lm2:19370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19370) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:19370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19370)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_50ff7e52c29b311e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_recurse`](../../docs/core_catalog/bindings/document.lm2#L20478)

  **Форма вызова [`bson_iter_recurse`](../../docs/core_catalog/bindings/document.lm2#L20478):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_recurse(input_iter input_child)
  ```

  **Реализация C:** [bson-iter.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-155)

  Источник: [bson-iter.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-509) · [Адаптер LMX: document.lm2:20469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20469) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:20469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20469)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_754c3b01dc0afd9d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_type`](../../docs/core_catalog/bindings/document.lm2#L21292)

  **Форма вызова [`bson_iter_type`](../../docs/core_catalog/bindings/document.lm2#L21292):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_type(input_iter)
  ```

  **Реализация C:** [bson-iter.c:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-481)

  Источник: [bson-iter.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-488) · [Адаптер LMX: document.lm2:21286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21286) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21286)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1e409c8e9d83e5e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_type_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21299)

  bson_iter_type_unsafe:

  **Результат:** А bson_type_t.

  **Форма вызова [`bson_iter_type_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21299):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_type_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-500) · [Адаптер LMX: document.lm2:21286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21286)

  Источник: [bson-iter.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-491) · [Адаптер LMX: document.lm2:21286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21286) · [bson-iter.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-500) · [Адаптер LMX: document.lm2:21286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21286)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_81d3cf6e81973718).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_visit_all`](../../docs/core_catalog/bindings/document.lm2#L19365)

  **Форма вызова [`bson_iter_visit_all`](../../docs/core_catalog/bindings/document.lm2#L19365):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_visit_all(input_iter input_visitor input_data)
  ```

  **Реализация C:** [bson-iter.c:2016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2016)

  Источник: [bson-iter.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-545) · [Адаптер LMX: document.lm2:19355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19355) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:19355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19355)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a57051ccec106266).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Чтение типизированного значения

| Аргументы | Назначение и использование |
| --- | --- |
| `iter`, `writer`, `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `length`, `array_len`, `array`, `document_len`, `document`, `binary_len`, `binary`, `subtype` | Места для прочитанного значения и его длины. Диапазоны массива, документа, binary и scope ссылаются на данные BSON; их время жизни связано с документом. |
| `view_out`, `dec`, `tv`, `collection_len`, `collection`, `timestamp`, `increment`, `iter_a` | Представление вектора, Decimal128, время или части специального значения; iter_a/iter_b задают два binary-значения для проверки равенства. |

- [`document\bson\bson_iter_array`](../../docs/core_catalog/bindings/document.lm2#L20600)

  **Форма вызова [`bson_iter_array`](../../docs/core_catalog/bindings/document.lm2#L20600):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_array(input_iter input_array_len input_array)
  ```

  **Реализация C:** [bson-iter.c:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1968)

  Источник: [bson-iter.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-121) · [Адаптер LMX: document.lm2:20592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20592) · [bson-iter.c:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1929)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7fc1997b6e04254d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_as_bool`](../../docs/core_catalog/bindings/document.lm2#L21396)

  **Форма вызова [`bson_iter_as_bool`](../../docs/core_catalog/bindings/document.lm2#L21396):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_as_bool(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1123)

  Источник: [bson-iter.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-476) · [Адаптер LMX: document.lm2:21390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21390) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5f2c994278443913).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_as_double`](../../docs/core_catalog/bindings/document.lm2#L21326)

  **Форма вызова [`bson_iter_as_double`](../../docs/core_catalog/bindings/document.lm2#L21326):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_as_double(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1197)

  Источник: [bson-iter.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-176) · [Адаптер LMX: document.lm2:21320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21320) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21320)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3012111229181444).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_as_int64`](../../docs/core_catalog/bindings/document.lm2#L21367)

  **Форма вызова [`bson_iter_as_int64`](../../docs/core_catalog/bindings/document.lm2#L21367):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_as_int64(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1296)

  Источник: [bson-iter.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:21361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21361) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21361)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4bd51adc930a1dd8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_binary`](../../docs/core_catalog/bindings/document.lm2#L20493)

  **Форма вызова [`bson_iter_binary`](../../docs/core_catalog/bindings/document.lm2#L20493):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_binary(input_iter input_subtype input_binary_len input_binary)
  ```

  **Реализация C:** [bson-iter.c:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-886)

  Источник: [bson-iter.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-125) · [Адаптер LMX: document.lm2:20483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20483) · [bson-iter.c:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-874)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_231af2806ceba699).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_binary_equal`](../../docs/core_catalog/bindings/document.lm2#L21273)

  **Форма вызова [`bson_iter_binary_equal`](../../docs/core_catalog/bindings/document.lm2#L21273):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_binary_equal(input_iter_a input_iter_b)
  ```

  **Реализация C:** [bson-iter.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1055)

  Источник: [bson-iter.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:21267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21267) · [bson-iter.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1041)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cfc8f8a00dd45d1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_binary_subtype`](../../docs/core_catalog/bindings/document.lm2#L21282)

  **Форма вызова [`bson_iter_binary_subtype`](../../docs/core_catalog/bindings/document.lm2#L21282):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_binary_subtype(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1025)

  Источник: [bson-iter.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:21277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21277) · [bson-iter.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1011)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_db5c235298410eb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_bool`](../../docs/core_catalog/bindings/document.lm2#L21402)

  **Форма вызова [`bson_iter_bool`](../../docs/core_catalog/bindings/document.lm2#L21402):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_bool(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1090)

  Источник: [bson-iter.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-452) · [Адаптер LMX: document.lm2:21390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21390) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7ed3b77373d21200).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_bool_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21409)

  bson_iter_bool_unsafe:

  **Результат:** истина или ложь.

  **Форма вызова [`bson_iter_bool_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21409):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_bool_unsafe(input_iter)
  ```

  <a id="worked-capi_bea4310726c3eb09"></a>
  **Пример на LMX · `bson_iter_bool_unsafe`**

  Сохраним ответ `bson_iter_bool_unsafe` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document\bson\mongo_c_driver\bson_iter_bool_unsafe(iter)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [bson-iter.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:21390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21390)

  Источник: [bson-iter.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-455) · [Адаптер LMX: document.lm2:21390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21390) · [bson-iter.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:21390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21390)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bea4310726c3eb09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_code`](../../docs/core_catalog/bindings/document.lm2#L20539)

  **Форма вызова [`bson_iter_code`](../../docs/core_catalog/bindings/document.lm2#L20539):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_code(input_iter input_length)
  ```

  **Реализация C:** [bson-iter.c:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1525)

  Источник: [bson-iter.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:20532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20532) · [bson-iter.c:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1511)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ea092c5ff93272a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_code_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20548)

  bson_iter_code_unsafe:

  **Результат:** string, которую не следует изменять или освобождать.

  **Форма вызова [`bson_iter_code_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20548):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_code_unsafe(input_iter input_length)
  ```

  **Реализация в заголовке:** [bson-iter.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:20532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20532)

  Источник: [bson-iter.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:20532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20532) · [bson-iter.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:20532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20532)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_66ddf140c5fb4ac8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_codewscope`](../../docs/core_catalog/bindings/document.lm2#L20639)

  **Форма вызова [`bson_iter_codewscope`](../../docs/core_catalog/bindings/document.lm2#L20639):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_codewscope(input_iter input_length input_scope_len input_scope)
  ```

  **Реализация C:** [bson-iter.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1574)

  Источник: [bson-iter.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:20629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20629) · [bson-iter.c:1556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1556)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_161596caa78aa80d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_date_time`](../../docs/core_catalog/bindings/document.lm2#L21373)

  **Форма вызова [`bson_iter_date_time`](../../docs/core_catalog/bindings/document.lm2#L21373):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_date_time(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1738)

  Источник: [bson-iter.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-399) · [Адаптер LMX: document.lm2:21361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21361) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21361)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_083d8c0e3bb92064).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L20587)

  **Форма вызова [`bson_iter_dbpointer`](../../docs/core_catalog/bindings/document.lm2#L20587):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_dbpointer(input_iter input_collection_len input_collection input_oid)
  ```

  **Реализация C:** [bson-iter.c:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1641)

  Источник: [bson-iter.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:20577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20577) · [bson-iter.c:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1624)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_7e172cf3a97caab2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_decimal128`](../../docs/core_catalog/bindings/document.lm2#L20450)

  **Форма вызова [`bson_iter_decimal128`](../../docs/core_catalog/bindings/document.lm2#L20450):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_decimal128(input_iter input_dec)
  ```

  **Реализация C:** [bson-iter.c:1334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1334)

  Источник: [bson-iter.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:20441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20441) · [bson-types.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:20441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20441)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9864a79c00423727).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_decimal128_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20464)

  bson_iter_decimal128_unsafe:

  **Результат:** А #bson_decimal128_t.

  **Форма вызова [`bson_iter_decimal128_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20464):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_decimal128_unsafe(input_iter input_dec)
  ```

  **Реализация в заголовке:** [bson-iter.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-334) · [Адаптер LMX: document.lm2:20454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20454)

  Источник: [bson-iter.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-325) · [Адаптер LMX: document.lm2:20454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20454) · [bson-iter.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-334) · [Адаптер LMX: document.lm2:20454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20454)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6fc1c17a31589647).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_document`](../../docs/core_catalog/bindings/document.lm2#L20612)

  **Форма вызова [`bson_iter_document`](../../docs/core_catalog/bindings/document.lm2#L20612):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_document(input_iter input_document_len input_document)
  ```

  **Реализация C:** [bson-iter.c:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1907)

  Источник: [bson-iter.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:20604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20604) · [bson-iter.c:1867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1867)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4a139b12bf88197b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_double`](../../docs/core_catalog/bindings/document.lm2#L21332)

  **Форма вызова [`bson_iter_double`](../../docs/core_catalog/bindings/document.lm2#L21332):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_double(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1164)

  Источник: [bson-iter.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:21320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21320) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21320)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8c31f236d85eee8b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_double_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21340)

  bson_iter_double_unsafe:

  **Результат:** А double.

  **Форма вызова [`bson_iter_double_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21340):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_double_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:21320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21320)

  Источник: [bson-iter.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:21320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21320) · [bson-iter.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:21320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21320)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_220c2b386a0d3a03).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_dup_utf8`](../../docs/core_catalog/bindings/document.lm2#L20572)

  **Форма вызова [`bson_iter_dup_utf8`](../../docs/core_catalog/bindings/document.lm2#L20572):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_dup_utf8(input_iter input_length)
  ```

  **Реализация C:** [bson-iter.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1479)

  Источник: [bson-iter.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-395) · [Адаптер LMX: document.lm2:20564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20564) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:20564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20564)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2e0e6b897c42b812).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_int32`](../../docs/core_catalog/bindings/document.lm2#L21350)

  **Форма вызова [`bson_iter_int32`](../../docs/core_catalog/bindings/document.lm2#L21350):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_int32(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1233)

  Источник: [bson-iter.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:21344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21344) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21344)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9e261f56da985841).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_int32_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21357)

  bson_iter_int32_unsafe:

  **Результат:** 32-битное integer со знаком.

  **Форма вызова [`bson_iter_int32_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21357):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_int32_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:21344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21344)

  Источник: [bson-iter.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-224) · [Адаптер LMX: document.lm2:21344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21344) · [bson-iter.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:21344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21344)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_03bcc75a88ce6f6c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_int64`](../../docs/core_catalog/bindings/document.lm2#L21379)

  **Форма вызова [`bson_iter_int64`](../../docs/core_catalog/bindings/document.lm2#L21379):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_int64(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1262)

  Источник: [bson-iter.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-249) · [Адаптер LMX: document.lm2:21361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21361) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21361)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6139a0c23082e5f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_int64_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21386)

  bson_iter_int64_unsafe:

  **Результат:** 64-битное integer со знаком.

  **Форма вызова [`bson_iter_int64_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21386):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_int64_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:21361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21361)

  Источник: [bson-iter.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:21361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21361) · [bson-iter.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:21361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21361)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6646ea38eedead56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_oid`](../../docs/core_catalog/bindings/document.lm2#L21419)

  **Форма вызова [`bson_iter_oid`](../../docs/core_catalog/bindings/document.lm2#L21419):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_oid(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1366)

  Источник: [bson-iter.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-301) · [Адаптер LMX: document.lm2:21413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21413) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21413)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_90bc50d20e7565f2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_oid_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21426)

  bson_iter_oid_unsafe:

  **Результат:** #bson_oid_t, который не следует изменять или освобождать.

  **Форма вызова [`bson_iter_oid_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21426):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_oid_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:21413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21413)

  Источник: [bson-iter.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:21413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21413) · [bson-iter.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-313) · [Адаптер LMX: document.lm2:21413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21413)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8f5c53f88a373ac2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_regex`](../../docs/core_catalog/bindings/document.lm2#L20436)

  **Форма вызова [`bson_iter_regex`](../../docs/core_catalog/bindings/document.lm2#L20436):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_regex(input_iter input_options)
  ```

  **Реализация C:** [bson-iter.c:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1396)

  Источник: [bson-iter.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-480) · [Адаптер LMX: document.lm2:20428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20428) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:20428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20428)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_63b4cc432c5c727b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_symbol`](../../docs/core_catalog/bindings/document.lm2#L20554)

  **Форма вызова [`bson_iter_symbol`](../../docs/core_catalog/bindings/document.lm2#L20554):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_symbol(input_iter input_length)
  ```

  **Реализация C:** [bson-iter.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1699)

  Источник: [bson-iter.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-484) · [Адаптер LMX: document.lm2:20532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20532) · [bson-iter.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1684)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5c122c1d25eb062c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_time_t`](../../docs/core_catalog/bindings/document.lm2#L21436)

  **Форма вызова [`bson_iter_time_t`](../../docs/core_catalog/bindings/document.lm2#L21436):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_time_t(input_iter)
  ```

  **Реализация C:** [bson-iter.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1768)

  Источник: [bson-iter.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-403) · [Адаптер LMX: document.lm2:21430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21430) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21430)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_013820a5ce7b99ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21443)

  bson_iter_time_t_unsafe:

  **Результат:** time_t, содержащий количество секунд, прошедших с эпохи UNIX в UTC.

  **Форма вызова [`bson_iter_time_t_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21443):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_time_t_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-416) · [Адаптер LMX: document.lm2:21430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21430)

  Источник: [bson-iter.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-406) · [Адаптер LMX: document.lm2:21430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21430) · [bson-iter.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-416) · [Адаптер LMX: document.lm2:21430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21430)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_49fa56c8628c589e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_timestamp`](../../docs/core_catalog/bindings/document.lm2#L20624)

  **Форма вызова [`bson_iter_timestamp`](../../docs/core_catalog/bindings/document.lm2#L20624):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_timestamp(input_iter input_timestamp input_increment)
  ```

  **Реализация C:** [bson-iter.c:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1803)

  Источник: [bson-iter.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:20617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20617) · [bson-iter.c:1790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1790)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a11dbe54a4e44afd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_timeval`](../../docs/core_catalog/bindings/document.lm2#L20520)

  **Форма вызова [`bson_iter_timeval`](../../docs/core_catalog/bindings/document.lm2#L20520):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_timeval(input_iter input_tv)
  ```

  **Реализация C:** [bson-iter.c:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1849)

  Источник: [bson-iter.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:20513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20513) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:20513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20513)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f7b4100bed66fa49).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_timeval_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20527)

  bson_iter_timeval_unsafe:

  **Форма вызова [`bson_iter_timeval_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20527):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_timeval_unsafe(input_iter input_tv)
  ```

  **Реализация в заголовке:** [bson-iter.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-434) · [Адаптер LMX: document.lm2:20513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20513)

  Источник: [bson-iter.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-426) · [Адаптер LMX: document.lm2:20513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20513) · [bson-iter.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-434) · [Адаптер LMX: document.lm2:20513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20513)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fe8f9fca4fe74911).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_utf8`](../../docs/core_catalog/bindings/document.lm2#L20560)

  **Форма вызова [`bson_iter_utf8`](../../docs/core_catalog/bindings/document.lm2#L20560):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_utf8(input_iter input_length)
  ```

  **Реализация C:** [bson-iter.c:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1439)

  Источник: [bson-iter.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:20532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20532) · [bson-iter.c:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-1426)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_73c32af600cde95b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_utf8_len_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21461)

  bson_iter_utf8_len_unsafe:

  **Форма вызова [`bson_iter_utf8_len_unsafe`](../../docs/core_catalog/bindings/document.lm2#L21461):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_utf8_len_unsafe(input_iter)
  ```

  **Реализация в заголовке:** [bson-iter.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:21447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21447)

  Источник: [bson-iter.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-95) · [Адаптер LMX: document.lm2:21447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21447) · [bson-iter.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:21447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21447)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dce0fdbd6471e48e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_utf8_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20508)

  bson_iter_utf8_unsafe:

  **Результат:** string, которую не следует изменять или освобождать.

  **Форма вызова [`bson_iter_utf8_unsafe`](../../docs/core_catalog/bindings/document.lm2#L20508):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_utf8_unsafe(input_iter input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Аналогично bson_iter_utf8(), но не выполняет проверку целостности.

  </details>

  **Реализация в заголовке:** [bson-iter.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:20498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20498)

  Источник: [bson-iter.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-377) · [Адаптер LMX: document.lm2:20498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20498) · [bson-iter.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-385) · [Адаптер LMX: document.lm2:20498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20498)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f9b17180c191a23b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_iter_value`](../../docs/core_catalog/bindings/document.lm2#L21122)

  **Форма вызова [`bson_iter_value`](../../docs/core_catalog/bindings/document.lm2#L21122):**

  ```lm2
  document\bson\mongo_c_driver\bson_iter_value(input_iter)
  ```

  **Реализация C:** [bson-iter.c:2489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.c&lang=ru#line-2489)

  Источник: [bson-iter.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-iter.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:21116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21116) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:21116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_663bcdd3e8ffb134).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20233)

  **Форма вызова [`bson_vector_float32_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20233):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_const_view_from_iter(input_view_out input_iter)
  ```

  **Реализация C:** [bson-vector.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-246)

  Источник: [bson-vector.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:20225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20225) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:20225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20225)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d282e9e237746148).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20246)

  **Форма вызова [`bson_vector_float32_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20246):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_from_iter(input_view_out input_iter)
  ```

  **Реализация C:** [bson-vector.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-231)

  Источник: [bson-vector.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-168) · [Адаптер LMX: document.lm2:20238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20238) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:20238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20238)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d782c8895d9b5983).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20288)

  **Форма вызова [`bson_vector_int8_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20288):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_from_iter(input_view_out input_iter)
  ```

  **Реализация C:** [bson-vector.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-215)

  Источник: [bson-vector.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:20280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20280) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:20280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20280)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2ae7dfaef2a8eb28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20301)

  **Форма вызова [`bson_vector_int8_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20301):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_from_iter(input_view_out input_iter)
  ```

  **Реализация C:** [bson-vector.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-200)

  Источник: [bson-vector.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-162) · [Адаптер LMX: document.lm2:20293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20293) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:20293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20293)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fb33562af4103ed7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20343)

  **Форма вызова [`bson_vector_packed_bit_const_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20343):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_from_iter(input_view_out input_iter)
  ```

  **Реализация C:** [bson-vector.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-278)

  Источник: [bson-vector.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-177) · [Адаптер LMX: document.lm2:20335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20335) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:20335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20335)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8bb7360351cc38c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20356)

  **Форма вызова [`bson_vector_packed_bit_view_from_iter`](../../docs/core_catalog/bindings/document.lm2#L20356):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_from_iter(input_view_out input_iter)
  ```

  **Реализация C:** [bson-vector.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.c&lang=ru#line-263)

  Источник: [bson-vector.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:20348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20348) · [bson-types.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-types.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:20348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20348)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_3be2163b2ec7801d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_writer_begin`](../../docs/core_catalog/bindings/document.lm2#L20382)

  **Форма вызова [`bson_writer_begin`](../../docs/core_catalog/bindings/document.lm2#L20382):**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_begin(input_writer input_bson)
  ```

  **Реализация C:** [bson-writer.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-160)

  Источник: [bson-writer.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:20375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20375) · [bson-writer.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-148)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f61df43bfd84a702).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L21252)

  **Форма вызова [`bson_writer_destroy`](../../docs/core_catalog/bindings/document.lm2#L21252):**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_destroy(input_writer)
  ```

  **Реализация C:** [bson-writer.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-101)

  Источник: [bson-writer.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:21248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21248) · [bson-writer.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-101)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_96b092e589d3e14a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_writer_end`](../../docs/core_catalog/bindings/document.lm2#L21257)

  **Форма вызова [`bson_writer_end`](../../docs/core_catalog/bindings/document.lm2#L21257):**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_end(input_writer)
  ```

  **Реализация C:** [bson-writer.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-231)

  Источник: [bson-writer.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:21248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21248)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d8530b64ad19b28d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_writer_get_length`](../../docs/core_catalog/bindings/document.lm2#L21244)

  **Форма вызова [`bson_writer_get_length`](../../docs/core_catalog/bindings/document.lm2#L21244):**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_get_length(input_writer)
  ```

  **Реализация C:** [bson-writer.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-130)

  Источник: [bson-writer.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:21239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21239)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bfbc5722981dc64d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_writer_rollback`](../../docs/core_catalog/bindings/document.lm2#L21262)

  **Форма вызова [`bson_writer_rollback`](../../docs/core_catalog/bindings/document.lm2#L21262):**

  ```lm2
  document\bson\mongo_c_driver\bson_writer_rollback(input_writer)
  ```

  **Реализация C:** [bson-writer.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.c&lang=ru#line-262)

  Источник: [bson-writer.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-writer.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:21248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21248)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_9f966290e99f37de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-validation"></a>
## Проверка и сравнение

Проверка BSON выявляет нарушения формата и может вернуть позицию ошибки. Сравнение документов и подсчёт ключей выполняют отдельные задачи и не заменяют валидацию.

| Аргументы | Назначение и использование |
| --- | --- |
| `bson` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `flags`, `offset`, `error`, `other`, `required_major`, `required_minor`, `required_micro` | Флаги проверки BSON и место ошибки/байтового смещения. Other задаёт второй документ для сравнения, тройка required_* — минимальную проверяемую версию. |

- [`document\bson\bson_check_version`](../../docs/core_catalog/bindings/document.lm2#L18244)

  bson_check_version:

  **Форма вызова [`bson_check_version`](../../docs/core_catalog/bindings/document.lm2#L18244):**

  ```lm2
  document\bson\mongo_c_driver\bson_check_version(input_required_major input_required_minor input_required_micro)
  ```

  <a id="worked-capi_4af9a5c5b9c069a3"></a>
  **Пример на LMX · `bson_check_version`**

  Программа рассчитывает на libbson версии 1.20.0 или новее.

  ```lm2
  int:
      major := 1
      minor := 20
      patch := 0
  compatible :native_bool document\bson\mongo_c_driver\bson_check_version(major minor patch)
  ```

  Проверить версию можно один раз перед обработкой документов.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Истинно, если версия libmongoc больше или равна требуемой версии.

  </details>

  **Реализация C:** [bson-version-functions.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-72)

  Источник: [bson-version-functions.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.c&lang=ru#line-65) · [bson-version-functions.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-version-functions.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:18236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18236)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4af9a5c5b9c069a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_compare`](../../docs/core_catalog/bindings/document.lm2#L21560)

  **Форма вызова [`bson_compare`](../../docs/core_catalog/bindings/document.lm2#L21560):**

  ```lm2
  document\bson\mongo_c_driver\bson_compare(input_bson input_other)
  ```

  **Реализация C:** [bson.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2364)

  Источник: [bson.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-392) · [Адаптер LMX: document.lm2:21554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21554) · [bson.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-383) · [Адаптер LMX: document.lm2:21554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21554)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d9543cd59bfd5bb8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:392 (mongo_c_driver: bson_compare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-392) · [Адаптер LMX: document.lm2:21554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21554)

- [`document\bson\bson_count_keys`](../../docs/core_catalog/bindings/document.lm2#L21597)

  **Форма вызова [`bson_count_keys`](../../docs/core_catalog/bindings/document.lm2#L21597):**

  ```lm2
  document\bson\mongo_c_driver\bson_count_keys(input_bson)
  ```

  **Реализация C:** [bson.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2329)

  Источник: [bson.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-363) · [Адаптер LMX: document.lm2:21592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21592) · [bson.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-358) · [Адаптер LMX: document.lm2:21592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21592)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_38a53c6d47b65faa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:363 (mongo_c_driver: bson_count_keys)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-363) · [Адаптер LMX: document.lm2:21592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21592)

- [`document\bson\bson_equal`](../../docs/core_catalog/bindings/document.lm2#L21570)

  **Форма вызова [`bson_equal`](../../docs/core_catalog/bindings/document.lm2#L21570):**

  ```lm2
  document\bson\mongo_c_driver\bson_equal(input_bson input_other)
  ```

  **Реализация C:** [bson.c:2393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2393)

  Источник: [bson.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:21564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21564) · [bson.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-396) · [Адаптер LMX: document.lm2:21564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21564)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a5c0b524c7263fa1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:404 (mongo_c_driver: bson_equal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:21564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21564)

- [`document\bson\bson_validate`](../../docs/core_catalog/bindings/document.lm2#L20698)

  **Форма вызова [`bson_validate`](../../docs/core_catalog/bindings/document.lm2#L20698):**

  ```lm2
  document\bson\mongo_c_driver\bson_validate(input_bson input_flags input_offset)
  ```

  **Реализация C:** [bson.c:2485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2485)

  Источник: [bson.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:20689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20689) · [bson.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-409) · [Адаптер LMX: document.lm2:20689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20689)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f7eba4bbe6a5ce0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:418 (mongo_c_driver: bson_validate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-418) · [Адаптер LMX: document.lm2:20689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20689)

- [`document\bson\bson_validate_with_error`](../../docs/core_catalog/bindings/document.lm2#L20684)

  **Форма вызова [`bson_validate_with_error`](../../docs/core_catalog/bindings/document.lm2#L20684):**

  ```lm2
  document\bson\mongo_c_driver\bson_validate_with_error(input_bson input_flags input_error)
  ```

  **Реализация C:** [bson.c:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2492)

  Источник: [bson.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:20675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20675) · [bson.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:20675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20675)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a91a6e7c6643e407).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:432 (mongo_c_driver: bson_validate_with_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-432) · [Адаптер LMX: document.lm2:20675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20675)

- [`document\bson\bson_validate_with_error_and_offset`](../../docs/core_catalog/bindings/document.lm2#L20714)

  **Форма вызова [`bson_validate_with_error_and_offset`](../../docs/core_catalog/bindings/document.lm2#L20714):**

  ```lm2
  document\bson\mongo_c_driver\bson_validate_with_error_and_offset(input_bson input_flags input_offset input_error)
  ```

  **Реализация C:** [bson.c:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2498)

  Источник: [bson.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:20703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20703) · [bson.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-437) · [Адаптер LMX: document.lm2:20703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20703)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_893399d2ad94433b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:448 (mongo_c_driver: bson_validate_with_error_and_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-448) · [Адаптер LMX: document.lm2:20703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20703)

<a id="purpose-io"></a>
## Чтение и запись

Reader последовательно читает документы BSON из источника. Векторные представления отдельно читают и записывают элементы упакованных массивов; их доступный диапазон задаётся самим представлением.

| Аргументы | Назначение и использование |
| --- | --- |
| `reader` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `view`, `element_count`, `vector_offset_elements`, `values_out`, `values` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `byte_count`, `vector_offset_bytes`, `packed_values_out`, `packed_values` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |
| `reader`, `reached_eof` | Reader хранит позицию чтения последовательности BSON; reached_eof получает признак достижения конца источника. |

- [`document\bson\bson_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L21168)

  **Форма вызова [`bson_reader_destroy`](../../docs/core_catalog/bindings/document.lm2#L21168):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_destroy(input_reader)
  ```

  **Реализация C:** [bson-reader.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-631)

  Источник: [bson-reader.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-99) · [Адаптер LMX: document.lm2:21164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21164)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_530fa5aaf2af062d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_read`](../../docs/core_catalog/bindings/document.lm2#L19496)

  **Форма вызова [`bson_reader_read`](../../docs/core_catalog/bindings/document.lm2#L19496):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_read(input_reader input_reached_eof)
  ```

  **Реализация C:** [bson-reader.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-691)

  Источник: [bson-reader.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-105) · [Адаптер LMX: document.lm2:19489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-19489)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a93f3f0b240c1035).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_reset`](../../docs/core_catalog/bindings/document.lm2#L21174)

  --------------------------------------------------------------------------

  **Форма вызова [`bson_reader_reset`](../../docs/core_catalog/bindings/document.lm2#L21174):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_reset(input_reader)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  bson_reader_reset --

  Восстанавливает начальное состояние reader. Допустимо только для readers,
  созданных через bson_reader_new_from_data.

  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [bson-reader.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-807)

  Источник: [bson-reader.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-795) · [bson-reader.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:21164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21164)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_cd991c412aca93ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reader_tell`](../../docs/core_catalog/bindings/document.lm2#L21160)

  **Форма вызова [`bson_reader_tell`](../../docs/core_catalog/bindings/document.lm2#L21160):**

  ```lm2
  document\bson\mongo_c_driver\bson_reader_tell(input_reader)
  ```

  **Реализация C:** [bson-reader.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.c&lang=ru#line-730)

  Источник: [bson-reader.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-reader.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:21155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21155)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ff0e9829707e4d03).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L18284)

  **Форма вызова [`bson_vector_float32_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L18284):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_const_view_read(input_view input_values_out input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-427) · [Адаптер LMX: document.lm2:18274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18274)

  Источник: [bson-vector.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-427) · [Адаптер LMX: document.lm2:18274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18274)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_49738668c52ab27a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_view_read`](../../docs/core_catalog/bindings/document.lm2#L18314)

  **Форма вызова [`bson_vector_float32_view_read`](../../docs/core_catalog/bindings/document.lm2#L18314):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_read(input_view input_values_out input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-454) · [Адаптер LMX: document.lm2:18304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18304)

  Источник: [bson-vector.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-454) · [Адаптер LMX: document.lm2:18304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18304)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_071a738bf19846f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_view_write`](../../docs/core_catalog/bindings/document.lm2#L18299)

  **Форма вызова [`bson_vector_float32_view_write`](../../docs/core_catalog/bindings/document.lm2#L18299):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_write(input_view input_values input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:18289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18289)

  Источник: [bson-vector.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-464) · [Адаптер LMX: document.lm2:18289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18289)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e5b2c30042a57bf6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L18329)

  **Форма вызова [`bson_vector_int8_const_view_read`](../../docs/core_catalog/bindings/document.lm2#L18329):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_read(input_view input_values_out input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:18319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18319)

  Источник: [bson-vector.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:18319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18319)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8b7f90294351613e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_read`](../../docs/core_catalog/bindings/document.lm2#L18360)

  **Форма вызова [`bson_vector_int8_view_read`](../../docs/core_catalog/bindings/document.lm2#L18360):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_read(input_view input_values_out input_element_count input_vector_offset_elements)
  ```

  <a id="worked-capi_90d39ee2f8f07c6e"></a>
  **Пример на LMX · `bson_vector_int8_view_read`**

  Сохраним ответ `bson_vector_int8_view_read` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document\bson\mongo_c_driver\bson_vector_int8_view_read(view values_out element_count vector_offset_elements)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация в заголовке:** [bson-vector.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:18349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18349)

  Источник: [bson-vector.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-397) · [Адаптер LMX: document.lm2:18349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18349)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_90d39ee2f8f07c6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_write`](../../docs/core_catalog/bindings/document.lm2#L18344)

  **Форма вызова [`bson_vector_int8_view_write`](../../docs/core_catalog/bindings/document.lm2#L18344):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_write(input_view input_values input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-407) · [Адаптер LMX: document.lm2:18334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18334)

  Источник: [bson-vector.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-407) · [Адаптер LMX: document.lm2:18334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18334)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ff764d4190bd224a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L18390)

  **Форма вызова [`bson_vector_packed_bit_const_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L18390):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_read_packed(input_view input_packed_values_out input_byte_count input_vector_offset_bytes)
  ```

  **Реализация в заголовке:** [bson-vector.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-491) · [Адаптер LMX: document.lm2:18380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18380)

  Источник: [bson-vector.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-491) · [Адаптер LMX: document.lm2:18380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18380)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_d9dbf36bd8f5f825).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L18450)

  **Форма вызова [`bson_vector_packed_bit_view_read_packed`](../../docs/core_catalog/bindings/document.lm2#L18450):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_read_packed(input_view input_packed_values_out input_byte_count input_vector_offset_bytes)
  ```

  **Реализация в заголовке:** [bson-vector.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:18440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18440)

  Источник: [bson-vector.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-508) · [Адаптер LMX: document.lm2:18440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18440)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0a72c7dc0e57ee90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_write_packed`](../../docs/core_catalog/bindings/document.lm2#L18435)

  **Форма вызова [`bson_vector_packed_bit_view_write_packed`](../../docs/core_catalog/bindings/document.lm2#L18435):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_write_packed(input_view input_packed_values input_byte_count input_vector_offset_bytes)
  ```

  **Реализация в заголовке:** [bson-vector.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-518) · [Адаптер LMX: document.lm2:18425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18425)

  Источник: [bson-vector.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-518) · [Адаптер LMX: document.lm2:18425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18425)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f8cd8f6b4ab95c83).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

<a id="purpose-resources"></a>
## Память и контексты

Создание, копирование и уничтожение определяют владение документом и его памятью. Представление над внешним буфером сохраняет зависимость от этого буфера; выделенные строки и документы освобождаются своими функциями.

### Документы и контексты

| Аргументы | Назначение и использование |
| --- | --- |
| `bson`, `context`, `ctx` | Документ, array builder, reader/writer или итератор BSON. Итератор и вложенный builder работают с памятью своего документа. |
| `mem`, `num_bytes`, `src`, `dst`, `length`, `total_size`, `steal` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |

- [`document\bson\bson_bcon_magic`](../../docs/core_catalog/bindings/document.lm2#L20938)

  **Форма вызова [`bson_bcon_magic`](../../docs/core_catalog/bindings/document.lm2#L20938):**

  ```lm2
  document\bson\mongo_c_driver\bson_bcon_magic()
  ```

  **Реализация C:** [bson-bcon.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-186)

  Источник: [bson-bcon.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-241) · [Адаптер LMX: document.lm2:20933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2da404cb00ffaa6d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_bcone_magic`](../../docs/core_catalog/bindings/document.lm2#L20943)

  **Форма вызова [`bson_bcone_magic`](../../docs/core_catalog/bindings/document.lm2#L20943):**

  ```lm2
  document\bson\mongo_c_driver\bson_bcone_magic()
  ```

  **Реализация C:** [bson-bcon.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.c&lang=ru#line-193)

  Источник: [bson-bcon.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-bcon.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:20933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20933)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_42961195e2900d40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_context_destroy`](../../docs/core_catalog/bindings/document.lm2#L21090)

  **Форма вызова [`bson_context_destroy`](../../docs/core_catalog/bindings/document.lm2#L21090):**

  ```lm2
  document\bson\mongo_c_driver\bson_context_destroy(input_context)
  ```

  **Реализация C:** [bson-context.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.c&lang=ru#line-324)

  Источник: [bson-context.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:21086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21086) · [bson-context.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-context.c&lang=ru#line-324)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_28f9bee9cd4b332f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_destroy`](../../docs/core_catalog/bindings/document.lm2#L21212)

  **Фрагмент исходного примера:**

  ```c
     b = BCON_NEW("hello", BCON_UTF8("bson!"));
     j = bson_as_canonical_extended_json(b, NULL);
     printf("%s\n", j);

     bson_free(j);
     bson_destroy(b);

     return 0;
  }
  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_destroy`](../../docs/core_catalog/bindings/document.lm2#L21212):**

  ```lm2
  document\bson\mongo_c_driver\bson_destroy(input_bson)
  ```

  **Реализация C:** [bson.c:2173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2173)

  Источник: [bson.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:21208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21208) · [hello_bson.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fhello_bson.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a6e2a3766da26d22).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:312 (mongo_c_driver: bson_destroy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:21208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21208)

- [`document\bson\bson_destroy_with_steal`](../../docs/core_catalog/bindings/document.lm2#L20164)

  **Форма вызова [`bson_destroy_with_steal`](../../docs/core_catalog/bindings/document.lm2#L20164):**

  ```lm2
  document\bson\mongo_c_driver\bson_destroy_with_steal(input_bson input_steal input_length)
  ```

  **Реализация C:** [bson.c:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2281)

  Источник: [bson.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-341) · [Адаптер LMX: document.lm2:20155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20155) · [bson.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-323) · [Адаптер LMX: document.lm2:20155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20155)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_19f51a373b833db6).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:341 (mongo_c_driver: bson_destroy_with_steal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-341) · [Адаптер LMX: document.lm2:20155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20155)

- [`document\bson\bson_realloc`](../../docs/core_catalog/bindings/document.lm2#L18728)

  **Форма вызова [`bson_realloc`](../../docs/core_catalog/bindings/document.lm2#L18728):**

  ```lm2
  document\bson\mongo_c_driver\bson_realloc(input_mem input_num_bytes)
  ```

  **Реализация C:** [memory.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-331)

  Источник: [memory.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:18721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18721) · [memory.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-317)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_dca9b99ba2bc004e).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_realloc_ctx`](../../docs/core_catalog/bindings/document.lm2#L18752)

  **Форма вызова [`bson_realloc_ctx`](../../docs/core_catalog/bindings/document.lm2#L18752):**

  ```lm2
  document\bson\mongo_c_driver\bson_realloc_ctx(input_mem input_num_bytes input_ctx)
  ```

  **Реализация C:** [memory.c:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-380)

  Источник: [memory.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:18743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18743) · [memory.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-366)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_546760db6d4ab1b2).

  **По теме:** [DevDocs: realloc (связанная операция C)](https://devdocs.io/c/memory/realloc) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_reserve_buffer`](../../docs/core_catalog/bindings/document.lm2#L20205)

  **Форма вызова [`bson_reserve_buffer`](../../docs/core_catalog/bindings/document.lm2#L20205):**

  ```lm2
  document\bson\mongo_c_driver\bson_reserve_buffer(input_bson input_total_size)
  ```

  **Реализация C:** [bson.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2195)

  Источник: [bson.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:20197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20197) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:20197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20197)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bfdef6ba1038f29e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:315 (mongo_c_driver: bson_reserve_buffer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-315) · [Адаптер LMX: document.lm2:20197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20197)

- [`document\bson\bson_steal`](../../docs/core_catalog/bindings/document.lm2#L21224)

  **Форма вызова [`bson_steal`](../../docs/core_catalog/bindings/document.lm2#L21224):**

  ```lm2
  document\bson\mongo_c_driver\bson_steal(input_dst input_src)
  ```

  <a id="worked-capi_f89c3aedbc0fa77f"></a>
  **Пример на LMX · `bson_steal`**

  Сохраним ответ `bson_steal` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document\bson\mongo_c_driver\bson_steal(dst src)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson.c:2238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.c&lang=ru#line-2238)

  Источник: [bson.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:21216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21216) · [bson_t.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson_t.h&lang=ru#line-27) · [Адаптер LMX: document.lm2:21216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21216)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f89c3aedbc0fa77f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Исходник C: bson.h:318 (mongo_c_driver: bson_steal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:21216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21216)

### Представления векторных данных

| Аргументы | Назначение и использование |
| --- | --- |
| `view`, `element_count`, `vector_offset_elements`, `unpacked_values_out`, `unpacked_values` | Представление плотного вектора и массив элементов. element_count и vector_offset_elements измеряются в элементах; view_out получает созданное представление. |
| `byte_1` | Двоичное или упакованное представление вектора. Длины и смещения с bytes/byte измеряются в байтах, отдельно от количества логических элементов. |

- [`document\bson\bson_vector_float32_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L21642)

  **Форма вызова [`bson_vector_float32_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L21642):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_binary_data_length(input_element_count)
  ```

  **Реализация в заголовке:** [bson-vector.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-290) · [Адаптер LMX: document.lm2:21637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21637)

  Источник: [bson-vector.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-290) · [Адаптер LMX: document.lm2:21637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21637)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8fa4cb0003d844c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18055)

  **Форма вызова [`bson_vector_float32_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18055):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_const_view_length(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:18050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18050)

  Источник: [bson-vector.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:18050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18050)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_aae533d3138c9d7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_float32_view_length`](../../docs/core_catalog/bindings/document.lm2#L18074)

  **Форма вызова [`bson_vector_float32_view_length`](../../docs/core_catalog/bindings/document.lm2#L18074):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_float32_view_length(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:18069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18069)

  Источник: [bson-vector.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:18069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18069)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a694413a97304186).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L21647)

  **Форма вызова [`bson_vector_int8_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L21647):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_binary_data_length(input_element_count)
  ```

  **Реализация в заголовке:** [bson-vector.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:21637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21637)

  Источник: [bson-vector.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:21637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21637)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_f6dd3041ca17404f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18093)

  **Форма вызова [`bson_vector_int8_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18093):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_length(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-310) · [Адаптер LMX: document.lm2:18088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18088)

  Источник: [bson-vector.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-310) · [Адаптер LMX: document.lm2:18088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18088)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1a476afbe0805e3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_const_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L18084)

  **Форма вызова [`bson_vector_int8_const_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L18084):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_const_view_pointer(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:18079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18079)

  Источник: [bson-vector.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:18079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18079)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_819ecd7973b6411b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_length`](../../docs/core_catalog/bindings/document.lm2#L18121)

  **Форма вызова [`bson_vector_int8_view_length`](../../docs/core_catalog/bindings/document.lm2#L18121):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_length(input_view)
  ```

  <a id="worked-capi_bb82b5c5ae26e2db"></a>
  **Пример на LMX · `bson_vector_int8_view_length`**

  Сравним результат `bson_vector_int8_view_length` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t document\bson\mongo_c_driver\bson_vector_int8_view_length(view)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация в заголовке:** [bson-vector.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-316) · [Адаптер LMX: document.lm2:18116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18116)

  Источник: [bson-vector.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-316) · [Адаптер LMX: document.lm2:18116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18116)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bb82b5c5ae26e2db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_int8_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L18112)

  **Форма вызова [`bson_vector_int8_view_pointer`](../../docs/core_catalog/bindings/document.lm2#L18112):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_int8_view_pointer(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:18107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18107)

  Источник: [bson-vector.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:18107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18107)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_000b0b5b3488b1ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L21652)

  **Форма вызова [`bson_vector_packed_bit_binary_data_length`](../../docs/core_catalog/bindings/document.lm2#L21652):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_binary_data_length(input_element_count)
  ```

  **Реализация в заголовке:** [bson-vector.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:21637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21637)

  Источник: [bson-vector.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:21637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21637)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_89f4665c901cb77c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18131)

  **Форма вызова [`bson_vector_packed_bit_const_view_length`](../../docs/core_catalog/bindings/document.lm2#L18131):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_length(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-367) · [Адаптер LMX: document.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18126)

  Источник: [bson-vector.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-367) · [Адаптер LMX: document.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18126)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_52926d65db195ae6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L18136)

  **Форма вызова [`bson_vector_packed_bit_const_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L18136):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_length_bytes(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-334) · [Адаптер LMX: document.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18126)

  Источник: [bson-vector.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-334) · [Адаптер LMX: document.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18126)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_71432da79d9af501).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_padding`](../../docs/core_catalog/bindings/document.lm2#L18141)

  **Форма вызова [`bson_vector_packed_bit_const_view_padding`](../../docs/core_catalog/bindings/document.lm2#L18141):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_padding(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-353) · [Адаптер LMX: document.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18126)

  Источник: [bson-vector.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-353) · [Адаптер LMX: document.lm2:18126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18126)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_de3eb2f9cc7a610d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_const_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L18375)

  **Форма вызова [`bson_vector_packed_bit_const_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L18375):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_const_view_unpack_bool(input_view input_unpacked_values_out input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-545) · [Адаптер LMX: document.lm2:18365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18365)

  Источник: [bson-vector.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-545) · [Адаптер LMX: document.lm2:18365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18365)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_da9453cd8327d741).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_length`](../../docs/core_catalog/bindings/document.lm2#L18160)

  **Форма вызова [`bson_vector_packed_bit_view_length`](../../docs/core_catalog/bindings/document.lm2#L18160):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_length(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-373) · [Адаптер LMX: document.lm2:18155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18155)

  Источник: [bson-vector.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-373) · [Адаптер LMX: document.lm2:18155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18155)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_584ea7a0fe10932f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L18165)

  **Форма вызова [`bson_vector_packed_bit_view_length_bytes`](../../docs/core_catalog/bindings/document.lm2#L18165):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_length_bytes(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-340) · [Адаптер LMX: document.lm2:18155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18155)

  Источник: [bson-vector.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-340) · [Адаптер LMX: document.lm2:18155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18155)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_78451cac02c23346).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_pack_bool`](../../docs/core_catalog/bindings/document.lm2#L18420)

  **Форма вызова [`bson_vector_packed_bit_view_pack_bool`](../../docs/core_catalog/bindings/document.lm2#L18420):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_pack_bool(input_view input_unpacked_values input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-577) · [Адаптер LMX: document.lm2:18410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18410)

  Источник: [bson-vector.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-577) · [Адаптер LMX: document.lm2:18410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18410)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_12cc31872596b9ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_padding`](../../docs/core_catalog/bindings/document.lm2#L18170)

  **Форма вызова [`bson_vector_packed_bit_view_padding`](../../docs/core_catalog/bindings/document.lm2#L18170):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_padding(input_view)
  ```

  **Реализация в заголовке:** [bson-vector.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-361) · [Адаптер LMX: document.lm2:18155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18155)

  Источник: [bson-vector.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-361) · [Адаптер LMX: document.lm2:18155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18155)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2ac84c13b13b1fda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_packed_bit_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L18405)

  **Форма вызова [`bson_vector_packed_bit_view_unpack_bool`](../../docs/core_catalog/bindings/document.lm2#L18405):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_packed_bit_view_unpack_bool(input_view input_unpacked_values_out input_element_count input_vector_offset_elements)
  ```

  **Реализация в заголовке:** [bson-vector.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-567) · [Адаптер LMX: document.lm2:18395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18395)

  Источник: [bson-vector.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-567) · [Адаптер LMX: document.lm2:18395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18395)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5d00866c7dec6006).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vector_padding_from_header_byte_1`](../../docs/core_catalog/bindings/document.lm2#L21724)

  Деталь реализации, не являющаяся частью документированного API.

  **Форма вызова [`bson_vector_padding_from_header_byte_1`](../../docs/core_catalog/bindings/document.lm2#L21724):**

  ```lm2
  document\bson\mongo_c_driver\bson_vector_padding_from_header_byte_1(input_byte_1)
  ```

  **Реализация в заголовке:** [bson-vector.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-347) · [Адаптер LMX: document.lm2:21718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21718)

  Источник: [bson-vector.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-345) · [Адаптер LMX: document.lm2:21718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21718) · [bson-vector.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-vector.h&lang=ru#line-347) · [Адаптер LMX: document.lm2:21718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21718)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_03854bb73eabd964).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

### Память и строки

| Аргументы | Назначение и использование |
| --- | --- |
| `str`, `size`, `num_bytes`, `mem`, `src`, `dst`, `buf` | Исходный документ/байты и назначение копирования, длина или запрашиваемая ёмкость. Операции steal передают владение буфером; обычное представление над внешней памятью её не присваивает. |
| `format`, `alignment`, `num_elems`, `elem_size`, `varargs`, `args`, `ap`, `strv` | Выравнивание/число/размер элементов для памяти, формат и значения для строки либо основание разбора числа. Endptr указывает на первый непрочитанный символ. |

- [`document\bson\bson_aligned_alloc`](../../docs/core_catalog/bindings/document.lm2#L21627)

  **Форма вызова [`bson_aligned_alloc`](../../docs/core_catalog/bindings/document.lm2#L21627):**

  ```lm2
  document\bson\mongo_c_driver\bson_aligned_alloc(input_alignment input_num_bytes)
  ```

  **Реализация C:** [memory.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-181)

  Источник: [memory.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-47) · [Адаптер LMX: document.lm2:21621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21621) · [memory.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-167)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_0dc0ec9621f3915e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_aligned_alloc0`](../../docs/core_catalog/bindings/document.lm2#L21633)

  **Форма вызова [`bson_aligned_alloc0`](../../docs/core_catalog/bindings/document.lm2#L21633):**

  ```lm2
  document\bson\mongo_c_driver\bson_aligned_alloc0(input_alignment input_num_bytes)
  ```

  **Реализация C:** [memory.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-219)

  Источник: [memory.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:21621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21621) · [memory.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8523a42aa2053927).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_array_alloc`](../../docs/core_catalog/bindings/document.lm2#L21676)

  **Форма вызова [`bson_array_alloc`](../../docs/core_catalog/bindings/document.lm2#L21676):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_alloc(input_num_elems input_elem_size)
  ```

  **Реализация C:** [memory.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-257)

  Источник: [memory.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:21670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21670) · [memory.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-247)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e6cf5a9def3d52b8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_array_alloc0`](../../docs/core_catalog/bindings/document.lm2#L21682)

  **Форма вызова [`bson_array_alloc0`](../../docs/core_catalog/bindings/document.lm2#L21682):**

  ```lm2
  document\bson\mongo_c_driver\bson_array_alloc0(input_num_elems input_elem_size)
  ```

  **Реализация C:** [memory.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-292)

  Источник: [memory.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:21670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21670) · [memory.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-279)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_de5be01d1056143a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_ascii_strtoll`](../../docs/core_catalog/bindings/document.lm2#L18532)

  --------------------------------------------------------------------------

  **Результат:** Результат конвертации.

  Побочные эффекты:
  errno будет установлен в случае ошибки.

  --------------------------------------------------------------------------

  **Форма вызова [`bson_ascii_strtoll`](../../docs/core_catalog/bindings/document.lm2#L18532):**

  ```lm2
  document\bson\mongo_c_driver\bson_ascii_strtoll(input_str input_endptr input_base)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  bson_ascii_strtoll --

  Переносимая реализация strtoll.

  Преобразует string в 64-bit signed integer по заданному основанию,
  которое должно быть 16, 10 или 8. Начальные whitespace игнорируются.

  Если в base передан 0, основание определяется по начальным
  символам string. Числа base-16 начинаются с "0x" или "0X", числа base-8 —
  с "0", числа base-10 — с цифры от 1 до 9.

  Если `is` не NULL, ему будет присвоен адрес первого недопустимого символа @s или его нулевого завершающего byte, если вся string была допустимой.

  Если обнаружено недопустимое значение, errno будет установлено в EINVAL и будет возвращен ноль. Если число выходит за пределы диапазона, errno устанавливается в ERANGE и возвращается LLONG_MAX или LLONG_MIN.

  </details>

  **Реализация C:** [bson-string.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-432)

  Источник: [bson-string.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-400) · [bson-string.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:18520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18520)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ed2b18609a08565d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_error_clear`](../../docs/core_catalog/bindings/document.lm2#L21101)

  Сбросьте содержимое bson_error_t, чтобы указать отсутствие ошибок.

  **Форма вызова [`bson_error_clear`](../../docs/core_catalog/bindings/document.lm2#L21101):**

  ```lm2
  document\bson\mongo_c_driver\bson_error_clear(input_error)
  ```

  **Реализация в заголовке:** [error.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:21095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21095)

  Источник: [error.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:21095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21095) · [error.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-60) · [Адаптер LMX: document.lm2:21095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21095)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1bee20b5b919b4c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_free`](../../docs/core_catalog/bindings/document.lm2#L21025)

  **Фрагмент исходного примера:**

  ```c

     b = BCON_NEW("hello", BCON_UTF8("bson!"));
     j = bson_as_canonical_extended_json(b, NULL);
     printf("%s\n", j);

     bson_free(j);
     bson_destroy(b);

     return 0;
  }
  ```

  Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_free`](../../docs/core_catalog/bindings/document.lm2#L21025):**

  ```lm2
  document\bson\mongo_c_driver\bson_free(input_mem)
  ```

  **Реализация C:** [memory.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-413)

  Источник: [memory.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:21021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21021) · [hello_bson.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fexamples%2Fhello_bson.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_ce721265f77302ba).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_gettimeofday`](../../docs/core_catalog/bindings/document.lm2#L21616)

  **Форма вызова [`bson_gettimeofday`](../../docs/core_catalog/bindings/document.lm2#L21616):**

  ```lm2
  document\bson\mongo_c_driver\bson_gettimeofday(input_tv)
  ```

  **Реализация C:** [bson-clock.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.c&lang=ru#line-49)

  Источник: [bson-clock.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-clock.h&lang=ru#line-35) · [Адаптер LMX: document.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21611)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_01dd1d52d8504049).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_isspace`](../../docs/core_catalog/bindings/document.lm2#L18232)

  **Форма вызова [`bson_isspace`](../../docs/core_catalog/bindings/document.lm2#L18232):**

  ```lm2
  document\bson\mongo_c_driver\bson_isspace(input_c)
  ```

  <a id="worked-capi_066c3c725df59ae6"></a>
  **Пример на LMX · `bson_isspace`**

  Сохраним ответ `bson_isspace` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool document\bson\mongo_c_driver\bson_isspace(c)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [bson-string.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-552)

  Источник: [bson-string.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:18227](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18227)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_066c3c725df59ae6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_malloc`](../../docs/core_catalog/bindings/document.lm2#L21661)

  **Форма вызова [`bson_malloc`](../../docs/core_catalog/bindings/document.lm2#L21661):**

  ```lm2
  document\bson\mongo_c_driver\bson_malloc(input_num_bytes)
  ```

  **Реализация C:** [memory.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-101)

  Источник: [memory.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:21656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21656) · [memory.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-88)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_321d694deec0d88f).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_malloc0`](../../docs/core_catalog/bindings/document.lm2#L21666)

  **Форма вызова [`bson_malloc0`](../../docs/core_catalog/bindings/document.lm2#L21666):**

  ```lm2
  document\bson\mongo_c_driver\bson_malloc0(input_num_bytes)
  ```

  **Реализация C:** [memory.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-139)

  Источник: [memory.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:21656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21656) · [memory.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-126)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_fc2459ffeddf997d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_mem_restore_vtable`](../../docs/core_catalog/bindings/document.lm2#L21016)

  **Форма вызова [`bson_mem_restore_vtable`](../../docs/core_catalog/bindings/document.lm2#L21016):**

  ```lm2
  document\bson\mongo_c_driver\bson_mem_restore_vtable()
  ```

  **Реализация C:** [memory.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-502)

  Источник: [memory.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:21012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21012)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e1e33f9faac13c42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_snprintf`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_778040cac0392684)

  **Форма вызова `bson_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [bson-string.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-382)

  Источник: [bson-string.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-51) · [Описание LMX: databases_mongo_c_driver.lmx:1312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1312)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_778040cac0392684).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strcasecmp`](../../docs/core_catalog/bindings/document.lm2#L18195)

  **Форма вызова [`bson_strcasecmp`](../../docs/core_catalog/bindings/document.lm2#L18195):**

  ```lm2
  document\bson\mongo_c_driver\bson_strcasecmp(input_s1 input_s2)
  ```

  **Реализация C:** [bson-string.c:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-541)

  Источник: [bson-string.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-63) · [Адаптер LMX: document.lm2:18189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18189)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_8cfc1764244052f0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strdup`](../../docs/core_catalog/bindings/document.lm2#L18204)

  **Фрагмент исходного примера:**

  ```c
  mongoc_init();

  port = (argc == 3) ? atoi(argv[2]) : 27017;

  if (!strncmp(argv[1], "mongodb://", 10) || !strncmp(argv[1], "mongodb+srv://", 14)) {
     host_and_port = bson_strdup(argv[1]);
  } else {
     host_and_port = bson_strdup_printf("mongodb://%s:%hu", argv[1], port);
  }

  uri = mongoc_uri_new_with_error(host_and_port, &error);
  if (!uri) {
     fprintf(stderr,
  ```

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Форма вызова [`bson_strdup`](../../docs/core_catalog/bindings/document.lm2#L18204):**

  ```lm2
  document\bson\mongo_c_driver\bson_strdup(input_str)
  ```

  **Реализация C:** [bson-string.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-55)

  Источник: [bson-string.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-33) · [Адаптер LMX: document.lm2:18199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18199) · [mongoc-ping.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fmongoc-ping.c&lang=ru#line-47)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_b8d3f61ecb807f09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strdup_printf`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_5d22b1f93b2295e8)

  **Форма вызова `bson_strdup_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Фрагмент исходного примера:**

  ```c
  port = (argc == 3) ? atoi(argv[2]) : 27017;

  if (!strncmp(argv[1], "mongodb://", 10) || !strncmp(argv[1], "mongodb+srv://", 14)) {
     host_and_port = bson_strdup(argv[1]);
  } else {
     host_and_port = bson_strdup_printf("mongodb://%s:%hu", argv[1], port);
  }

  uri = mongoc_uri_new_with_error(host_and_port, &error);
  if (!uri) {
     fprintf(stderr,
             "failed to parse URI\n"
             "error message: %s\n",
  ```

  Используйте отдельную базу MongoDB без обязательных TLS и SCRAM. Адрес подключения задаётся в командной строке. Лицензия примера — Apache-2.0 plus bundled third-party notices.

  **Реализация C:** [bson-string.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-144)

  Источник: [bson-string.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-36) · [Описание LMX: databases_mongo_c_driver.lmx:1318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fdatabases_mongo_c_driver.lmx&lang=ru#line-1318) · [mongoc-ping.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fmongo_c_driver%2Fsrc%2Flibmongoc%2Fexamples%2Fmongoc-ping.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_5d22b1f93b2295e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strdupv_printf`](../../docs/core_catalog/bindings/document.lm2#L18592)

  **Форма вызова [`bson_strdupv_printf`](../../docs/core_catalog/bindings/document.lm2#L18592):**

  ```lm2
  document\bson\mongo_c_driver\bson_strdupv_printf(input_format input_args)
  ```

  **Реализация C:** [bson-string.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-94)

  Источник: [bson-string.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:18585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18585)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a398e58eaba01f15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strerror_r`](../../docs/core_catalog/bindings/document.lm2#L18667)

  **Форма вызова [`bson_strerror_r`](../../docs/core_catalog/bindings/document.lm2#L18667):**

  ```lm2
  document\bson\mongo_c_driver\bson_strerror_r(input_err_code input_buf input_buflen)
  ```

  **Реализация C:** [error.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.c&lang=ru#line-108)

  Источник: [error.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Ferror.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:18658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18658)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_1a72513c40a92232).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strfreev`](../../docs/core_catalog/bindings/document.lm2#L21606)

  **Форма вызова [`bson_strfreev`](../../docs/core_catalog/bindings/document.lm2#L21606):**

  ```lm2
  document\bson\mongo_c_driver\bson_strfreev(input_strv)
  ```

  **Реализация C:** [bson-string.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-209)

  Источник: [bson-string.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:21602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-21602)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_e0b229260942ada1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strncpy`](../../docs/core_catalog/bindings/document.lm2#L20395)

  **Форма вызова [`bson_strncpy`](../../docs/core_catalog/bindings/document.lm2#L20395):**

  ```lm2
  document\bson\mongo_c_driver\bson_strncpy(input_dst input_src input_size)
  ```

  **Реализация C:** [bson-string.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-277)

  Источник: [bson-string.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:20387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20387)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_bf099c62810f0df3).

  **По теме:** [DevDocs: strncpy (связанная операция C)](https://devdocs.io/c/string/byte/strncpy) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strndup`](../../docs/core_catalog/bindings/document.lm2#L18566)

  **Форма вызова [`bson_strndup`](../../docs/core_catalog/bindings/document.lm2#L18566):**

  ```lm2
  document\bson\mongo_c_driver\bson_strndup(input_str input_n_bytes)
  ```

  **Реализация C:** [bson-string.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-177)

  Источник: [bson-string.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:18559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18559)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_4e72824d94d09843).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_strnlen`](../../docs/core_catalog/bindings/document.lm2#L18544)

  **Форма вызова [`bson_strnlen`](../../docs/core_catalog/bindings/document.lm2#L18544):**

  ```lm2
  document\bson\mongo_c_driver\bson_strnlen(input_s input_maxlen)
  ```

  **Реализация C:** [bson-string.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-238)

  Источник: [bson-string.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:18537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18537)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_6b4bafea9a23068a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_uint32_to_string`](../../docs/core_catalog/bindings/document.lm2#L20929)

  **Форма вызова [`bson_uint32_to_string`](../../docs/core_catalog/bindings/document.lm2#L20929):**

  ```lm2
  document\bson\mongo_c_driver\bson_uint32_to_string(input_value input_strptr input_str input_size)
  ```

  **Реализация C:** [bson-keys.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-keys.c&lang=ru#line-128)

  Источник: [bson-keys.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-keys.h&lang=ru#line-32) · [Адаптер LMX: document.lm2:20918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20918) · [bson-keys.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-keys.c&lang=ru#line-113)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2ca1bf6dc6048906).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_vsnprintf`](../../docs/core_catalog/bindings/document.lm2#L20411)

  **Форма вызова [`bson_vsnprintf`](../../docs/core_catalog/bindings/document.lm2#L20411):**

  ```lm2
  document\bson\mongo_c_driver\bson_vsnprintf(input_str input_size input_format input_ap)
  ```

  **Реализация C:** [bson-string.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.c&lang=ru#line-321)

  Источник: [bson-string.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fbson-string.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:20400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-20400)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_a8b9a1ea0a24e75a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

- [`document\bson\bson_zero_free`](../../docs/core_catalog/bindings/document.lm2#L18738)

  **Форма вызова [`bson_zero_free`](../../docs/core_catalog/bindings/document.lm2#L18738):**

  ```lm2
  document\bson\mongo_c_driver\bson_zero_free(input_mem input_size)
  ```

  **Реализация C:** [memory.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-442)

  Источник: [memory.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.h&lang=ru#line-61) · [Адаптер LMX: document.lm2:18732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-18732) · [memory.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmongo_c_driver%2Fsrc%2Flibbson%2Fsrc%2Fbson%2Fmemory.c&lang=ru#line-429)

  [Полная справка](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.ru.md#method-capi_2ca7242b6effe33b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: BSON](https://ru.wikipedia.org/wiki/BSON) · [Википедия: MongoDB](https://ru.wikipedia.org/wiki/MongoDB) · [Репозиторий: mongo_c_driver](https://github.com/mongodb/mongo-c-driver)

[Все группы операторов](../operators.ru.md)
